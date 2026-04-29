from app.agents.critic_agent import CriticAgent
from app.agents.profile_agent import ProfileAgent
from app.agents.roadmap_agent import RoadmapAgent
from app.agents.scenario_agent import ScenarioAgent
from app.agents.simulation_agent import SimulationAgent
from app.core.llm_client import ollama_client
from app.db.models import Profile


class SimulationOrchestrator:
    def __init__(self) -> None:
        self.profile_agent = ProfileAgent()
        self.scenario_agent = ScenarioAgent()
        self.simulation_agent = SimulationAgent()
        self.roadmap_agent = RoadmapAgent()
        self.critic_agent = CriticAgent()

    async def run(self, profile: Profile, selected_paths: list[str], custom_scenarios: list[dict]) -> dict:
        profile_context = self.profile_agent.run(profile)
        scenarios = custom_scenarios or self.scenario_agent.run(profile, selected_paths)
        results = []
        for scenario in scenarios:
            fallback = self._fallback_result(profile_context, scenario)
            llm_result = await ollama_client.generate(self._prompt(profile_context, scenario), fallback=fallback)
            merged = {**fallback, **{k: v for k, v in llm_result.items() if v}}
            merged.update(self.roadmap_agent.run(scenario, merged))
            results.append(self.critic_agent.run(merged))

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

    def _fallback_result(self, profile_context: dict, scenario: dict) -> dict:
        simulation = self.simulation_agent.run(profile_context, scenario)
        return {"title": scenario["title"], "source": "fallback", **simulation}

    def _prompt(self, profile_context: dict, scenario: dict) -> str:
        return f"""
You are a local career simulation agent. Return only valid JSON.
Profile: {profile_context}
Scenario: {scenario}
Required keys: title, summary, strengths, weaknesses, opportunities, risks, skill_gaps, score.
Score must be 0-100 and consider skill_fit, market_opportunity, learning_effort, risk_level,
time_feasibility, and personal_interest_fit.
Keep advice practical and specific.
"""
