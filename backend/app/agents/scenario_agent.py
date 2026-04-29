from app.db.models import Profile


DEFAULT_PATHS = [
    "AI Engineer",
    "Data Scientist",
    "Startup Founder",
    "Product Manager",
    "Research Engineer",
    "Freelancer",
]


class ScenarioAgent:
    def run(self, profile: Profile, selected_paths: list[str] | None = None) -> list[dict]:
        paths = selected_paths or DEFAULT_PATHS
        scenarios = []
        for path in paths:
            scenarios.append(
                {
                    "title": path,
                    "description": self._description(path, profile),
                    "category": "Career",
                }
            )
        return scenarios

    def _description(self, path: str, profile: Profile) -> str:
        base = f"Explore a future as a {path} using {profile.skills or 'current skills'}."
        if "startup" in path.lower():
            return f"{base} Focus on validating a small AI product, customers, and sustainable risk."
        if "security" in path.lower() or "soc" in path.lower():
            return f"{base} Combine security fundamentals with automation, detection, and AI workflows."
        if "ai" in path.lower():
            return f"{base} Build practical full-stack AI systems with local models and production habits."
        return f"{base} Build evidence through portfolio projects, networking, and targeted learning."
