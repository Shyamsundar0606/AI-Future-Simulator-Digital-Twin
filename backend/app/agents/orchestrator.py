from datetime import datetime, timezone

from app.agents.critic_agent import CriticAgent
from app.agents.profile_agent import ProfileAgent
from app.agents.roadmap_agent import RoadmapAgent
from app.agents.scenario_agent import ScenarioAgent
from app.agents.simulation_agent import SimulationAgent
from app.core.llm_client import ollama_client
from app.db.models import Profile
from app.rag.rag_service import retrieve_for_simulation


class SimulationOrchestrator:
    def __init__(self) -> None:
        self.profile_agent = ProfileAgent()
        self.scenario_agent = ScenarioAgent()
        self.simulation_agent = SimulationAgent()
        self.roadmap_agent = RoadmapAgent()
        self.critic_agent = CriticAgent()

    async def run(self, profile: Profile, selected_paths: list[str], custom_scenarios: list[dict], db=None, user_id: int | None = None) -> dict:
        activities = []
        profile_context = self.profile_agent.run(profile)
        activities.append(
            self._activity(
                "Profile Agent",
                1,
                "Analyzed user background, skills, interests, and goals",
                profile.education or "Profile education and experience",
                self._profile_output(profile_context),
            )
        )
        scenarios = custom_scenarios or self.scenario_agent.run(profile, selected_paths)
        activities.append(
            self._activity(
                "Scenario Agent",
                2,
                "Generated future career paths",
                ", ".join(selected_paths) if selected_paths else "Default path generation",
                f"Created {', '.join(scenario['title'] for scenario in scenarios)} paths",
            )
        )
        results = []
        for scenario in scenarios:
            rag_context = retrieve_for_simulation(db, user_id, scenario["title"], profile_context["summary"]) if db and user_id else {"sources": [], "context": ""}
            fallback = self._fallback_result(profile_context, scenario, rag_context)
            scenario_activities = [
                self._activity(
                    "Simulation Agent",
                    3,
                    f"Simulated the {scenario['title']} path",
                    self._rag_input_summary(profile_context["summary"], rag_context),
                    f"Estimated fit score {fallback['score']}/100 with key risks and opportunities",
                )
            ]
            llm_result = await ollama_client.generate(self._prompt(profile_context, scenario, rag_context), fallback=fallback)
            merged = {**fallback, **{k: v for k, v in llm_result.items() if v}}
            roadmap = self.roadmap_agent.run(scenario, merged)
            merged.update(roadmap)
            scenario_activities.append(
                self._activity(
                    "Roadmap Agent",
                    4,
                    "Created short and long-term execution roadmaps",
                    f"{scenario['title']} simulation output",
                    "Generated 7-day, 30-day, 6-month, and 2-year roadmaps using local knowledge where available",
                )
            )
            reviewed = self.critic_agent.run(merged)
            scenario_activities.append(
                self._activity(
                    "Critic Agent",
                    5,
                    "Reviewed final output for clarity and practicality",
                    reviewed["summary"],
                    f"Finalized recommendation with score {reviewed['score']}/100",
                )
            )
            results.append({**reviewed, "activities": activities + scenario_activities})

        best = max(results, key=lambda item: item["score"]) if results else None
        return {
            "overall_recommendation": (
                f"Start with {best['title']} because it currently has the strongest score and clearest execution path."
                if best
                else "Create a profile and choose at least one path to simulate."
            ),
            "profile_context": profile_context,
            "scenarios": scenarios,
            "results": results,
        }

    def _fallback_result(self, profile_context: dict, scenario: dict, rag_context: dict | None = None) -> dict:
        simulation = self.simulation_agent.run(profile_context, scenario, rag_context)
        return {"title": scenario["title"], "source": "fallback", "rag_sources": rag_context.get("sources", []) if rag_context else [], **simulation}

    def _prompt(self, profile_context: dict, scenario: dict, rag_context: dict | None = None) -> str:
        return f"""
You are a local career simulation agent. Return only valid JSON.
Profile: {profile_context}
Scenario: {scenario}
Local career knowledge context:
{rag_context.get('context', '') if rag_context else ''}
Required keys: title, summary, strengths, weaknesses, opportunities, risks, skill_gaps, score.
Score must be 0-100 and consider skill_fit, market_opportunity, learning_effort, risk_level,
time_feasibility, and personal_interest_fit.
Keep advice practical and specific.
"""

    def _activity(
        self,
        agent_name: str,
        step_order: int,
        action: str,
        input_summary: str,
        output_summary: str,
        status: str = "completed",
    ) -> dict:
        now = datetime.now(timezone.utc)
        return {
            "agent_name": agent_name,
            "step_order": step_order,
            "status": status,
            "action": action,
            "input_summary": input_summary[:500],
            "output_summary": output_summary[:500],
            "started_at": now,
            "completed_at": now,
        }

    def _profile_output(self, profile_context: dict) -> str:
        strengths = ", ".join(profile_context.get("strengths", [])[:3])
        interests = ", ".join(profile_context.get("interests", [])[:3])
        return f"Detected strengths in {strengths or 'current skills'} with interests in {interests or 'future growth'}"

    def _rag_input_summary(self, profile_summary: str, rag_context: dict) -> str:
        sources = rag_context.get("sources", [])
        if not sources:
            return profile_summary
        names = ", ".join(source["filename"] for source in sources[:3])
        return f"{profile_summary}. Retrieved local career knowledge from {names}"
