from app.agents.profile_agent import split_items


KEYWORDS = {
    "AI Engineer": ["python", "fastapi", "react", "machine learning", "ai", "linux"],
    "Data Scientist": ["python", "machine learning", "statistics", "sql", "data"],
    "Startup Founder": ["product", "sales", "ai", "full-stack", "risk"],
    "Product Manager": ["product", "communication", "roadmap", "user research"],
    "Research Engineer": ["python", "machine learning", "research", "math"],
    "Freelancer": ["portfolio", "client", "react", "fastapi", "communication"],
    "AI Security Engineer": ["python", "linux", "networking", "security", "ai", "fastapi"],
    "SOC Analyst / Detection Engineer": ["linux", "networking", "security", "detection", "python"],
    "Cybersecurity Startup Founder": ["security", "startup", "product", "ai", "networking"],
}


class SimulationAgent:
    def run(self, profile_context: dict, scenario: dict, rag_context: dict | None = None) -> dict:
        title = scenario["title"]
        searchable_profile = " ".join(
            [
                " ".join(profile_context.get("skills", [])),
                " ".join(profile_context.get("interests", [])),
                " ".join(profile_context.get("goals", [])),
                " ".join(profile_context.get("career_interests", [])),
                profile_context.get("education", ""),
            ]
        ).lower()
        interests = [interest.lower() for interest in profile_context.get("interests", [])]
        target_keywords = KEYWORDS.get(title, [word.lower() for word in title.split()])
        matched = [kw for kw in target_keywords if kw in searchable_profile]
        gaps = [kw for kw in target_keywords if kw not in matched]

        skill_fit = min(100, 35 + len(matched) * 12)
        interest_fit = 80 if any(word in " ".join(interests) for word in title.lower().split()) else 65
        risk_level = self._risk_score(title, profile_context.get("risk_tolerance", "Medium"))
        learning_effort = max(35, 85 - len(gaps) * 9)
        time_feasibility = self._time_score(profile_context.get("time_availability", ""))
        market = self._market_score(title)
        score = round(
            skill_fit * 0.25
            + market * 0.2
            + learning_effort * 0.15
            + risk_level * 0.15
            + time_feasibility * 0.1
            + interest_fit * 0.15,
            1,
        )

        sources = rag_context.get("sources", []) if rag_context else []
        opportunities = self._opportunities(title)
        risks = self._risks(title)
        if sources:
            opportunities += "\n- Use uploaded career knowledge to target the most relevant requirements"
            risks += "\n- Validate recommendations against the uploaded source documents before execution"

        return {
            "summary": f"{title} is a {self._fit_label(score)} path with clear next steps from the current profile.",
            "strengths": self._sentences(profile_context.get("strengths", [])),
            "weaknesses": self._sentences(profile_context.get("limitations", [])),
            "opportunities": opportunities,
            "risks": risks,
            "skill_gaps": self._sentences(gaps[:6] or ["Advanced portfolio proof", "Interview-ready storytelling"]),
            "score": score,
            "score_breakdown": {
                "skill_fit": skill_fit,
                "market_opportunity": market,
                "learning_effort": learning_effort,
                "risk_level": risk_level,
                "time_feasibility": time_feasibility,
                "personal_interest_fit": interest_fit,
            },
        }

    def _risk_score(self, title: str, tolerance: str) -> int:
        risky = "founder" in title.lower() or "startup" in title.lower() or "freelancer" in title.lower()
        if risky and tolerance.lower() == "low":
            return 45
        if risky and tolerance.lower() == "medium":
            return 65
        return 82 if risky else 78

    def _time_score(self, time_availability: str) -> int:
        text = time_availability.lower()
        if "low" in text or "5" in text:
            return 55
        if "high" in text or "20" in text:
            return 88
        return 72

    def _market_score(self, title: str) -> int:
        if "ai" in title.lower() or "security" in title.lower() or "data" in title.lower():
            return 88
        if "product" in title.lower():
            return 76
        return 70

    def _opportunities(self, title: str) -> str:
        return self._sentences(
            [
                f"Build a portfolio project directly mapped to {title} interviews",
                "Use local AI tooling as a differentiator",
                "Convert learning into public demos, writeups, and measurable outcomes",
            ]
        )

    def _risks(self, title: str) -> str:
        risks = ["Trying to learn too many topics at once", "Not shipping enough visible proof"]
        if "founder" in title.lower() or "startup" in title.lower():
            risks.append("Building before validating a painful customer problem")
        return self._sentences(risks)

    def _fit_label(self, score: float) -> str:
        if score >= 82:
            return "high-fit"
        if score >= 68:
            return "promising"
        return "stretch"

    def _sentences(self, items: list[str]) -> str:
        return "\n".join(f"- {item.title() if len(item) < 18 else item}" for item in items)
