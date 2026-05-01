PROFILE_FIELDS = [
    "education",
    "skills",
    "interests",
    "goals",
    "habits",
    "time_availability",
    "preferred_countries",
    "career_interests",
    "risk_tolerance",
]


def as_text(value) -> str:
    if isinstance(value, list):
        return ", ".join(str(item).strip() for item in value if str(item).strip())
    if value is None:
        return ""
    return str(value).strip()


def build_profile_from_resume(parsed: dict) -> dict:
    career_focus = as_text(parsed.get("career_focus"))
    interests = as_text(parsed.get("interests") or parsed.get("preferred_domains"))
    career_interests = as_text(parsed.get("career_interests") or career_focus)
    goals = as_text(parsed.get("goals")) or (
        f"Become job-ready for {career_focus} roles" if career_focus else "Become job-ready for relevant AI roles"
    )

    return {
        "education": as_text(parsed.get("education")),
        "skills": as_text(parsed.get("skills")),
        "interests": interests,
        "goals": goals,
        "habits": as_text(parsed.get("habits")) or "Project-based learning and consistent portfolio building",
        "time_availability": as_text(parsed.get("time_availability")) or "Medium",
        "preferred_countries": as_text(parsed.get("preferred_countries")),
        "career_interests": career_interests,
        "risk_tolerance": as_text(parsed.get("risk_tolerance")) or "Medium",
        "name": as_text(parsed.get("name")),
        "email": as_text(parsed.get("email")),
        "projects": as_text(parsed.get("projects")),
        "experience": as_text(parsed.get("experience")),
        "career_focus": career_focus,
        "preferred_domains": as_text(parsed.get("preferred_domains")),
    }


def missing_profile_fields(profile: dict) -> list[str]:
    required = ["education", "skills", "interests", "goals", "career_interests"]
    return [field for field in required if not as_text(profile.get(field))]


def confidence_score(profile: dict) -> float:
    required = ["education", "skills", "interests", "goals", "career_interests"]
    optional = ["projects", "experience", "email", "preferred_domains"]
    filled_required = sum(1 for field in required if as_text(profile.get(field)))
    filled_optional = sum(1 for field in optional if as_text(profile.get(field)))
    return round(min(100, filled_required / len(required) * 80 + filled_optional / len(optional) * 20), 1)
