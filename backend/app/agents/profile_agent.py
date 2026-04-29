from app.db.models import Profile


def split_items(value: str) -> list[str]:
    return [item.strip() for item in value.replace("\n", ",").split(",") if item.strip()]


class ProfileAgent:
    def run(self, profile: Profile) -> dict:
        skills = split_items(profile.skills)
        interests = split_items(profile.interests)
        goals = split_items(profile.goals)
        strengths = skills[:6] or ["Clear motivation to build a stronger career profile"]
        limitations = []
        if len(skills) < 5:
            limitations.append("Skill profile needs more depth and proof through projects")
        if "low" in profile.time_availability.lower():
            limitations.append("Limited weekly time may slow execution")
        if not limitations:
            limitations.append("Needs focused prioritization to avoid spreading effort too thin")

        return {
            "summary": (
                f"{profile.education}. Interested in {', '.join(interests) or 'career growth'} "
                f"with goals around {', '.join(goals) or 'future readiness'}."
            ),
            "skills": skills,
            "interests": interests,
            "goals": goals,
            "education": profile.education,
            "career_interests": split_items(profile.career_interests),
            "strengths": strengths,
            "limitations": limitations,
            "risk_tolerance": profile.risk_tolerance,
            "time_availability": profile.time_availability,
        }
