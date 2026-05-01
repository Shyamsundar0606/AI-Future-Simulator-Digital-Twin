import json
import re

from app.core.llm_client import ollama_client
from app.resume.profile_builder import build_profile_from_resume, confidence_score, missing_profile_fields


SKILL_KEYWORDS = [
    "Python",
    "Linux",
    "Networking",
    "Flask",
    "FastAPI",
    "React",
    "Machine Learning",
    "AI",
    "Cybersecurity",
    "SQL",
    "Docker",
    "JavaScript",
    "Detection Engineering",
    "SOC",
    "Cloud",
]

INTEREST_KEYWORDS = [
    "AI agents",
    "Applied AI",
    "Cybersecurity",
    "Full-stack AI",
    "Machine learning",
    "Security",
    "Automation",
]


async def parse_resume_text(raw_text: str) -> dict:
    fallback = fallback_parse_resume(raw_text)
    llm_output = await ollama_client.generate(_prompt(raw_text), fallback=fallback)
    parsed = build_profile_from_resume({**fallback, **_coerce_dict(llm_output)})
    return {
        "parsed_profile": parsed,
        "confidence_score": confidence_score(parsed),
        "missing_fields": missing_profile_fields(parsed),
    }


def fallback_parse_resume(raw_text: str) -> dict:
    text = raw_text.strip()
    lower = text.lower()
    email_match = re.search(r"[\w.\-+]+@[\w\-]+(?:\.[\w\-]+)+", text)
    skills = [skill for skill in SKILL_KEYWORDS if skill.lower() in lower]
    interests = [interest for interest in INTEREST_KEYWORDS if interest.lower() in lower]
    education = _section_or_line(text, ["education", "academic background"])
    projects = _section_or_line(text, ["projects", "academic projects", "personal projects"])
    experience = _section_or_line(text, ["experience", "work experience", "professional experience"])

    degree_match = re.search(
        r"((?:master|m\.?sc|bachelor|b\.?sc|engineering|degree)[^\n,.]{0,120})",
        text,
        flags=re.IGNORECASE,
    )
    if not education and degree_match:
        education = degree_match.group(1).strip()

    domains = []
    if any(word in lower for word in ["security", "cyber", "soc", "detection"]):
        domains.append("Cybersecurity")
    if any(word in lower for word in ["ai", "machine learning", "llm", "agents"]):
        domains.append("Applied AI")
    if any(word in lower for word in ["fastapi", "react", "full-stack", "full stack"]):
        domains.append("Full-stack AI products")

    career_focus = []
    if "security" in lower and "ai" in lower:
        career_focus.append("AI Security Engineer")
    if "soc" in lower or "detection" in lower:
        career_focus.append("SOC Analyst / Detection Engineer")
    if "ai" in lower:
        career_focus.append("AI Engineer")

    return {
        "name": _guess_name(text),
        "email": email_match.group(0) if email_match else "",
        "education": education,
        "skills": skills,
        "projects": projects,
        "experience": experience,
        "interests": interests or domains,
        "career_focus": ", ".join(career_focus) or ", ".join(domains),
        "career_interests": career_focus,
        "preferred_domains": domains,
        "preferred_countries": _preferred_countries(text),
        "goals": "Become job-ready for AI or AI security roles" if "ai" in lower else "",
    }


def _prompt(raw_text: str) -> str:
    clipped = raw_text[:8000]
    return f"""
You are a local resume parser for a personal digital twin app. Return only valid JSON.
Extract these keys as strings or arrays:
name, email, education, skills, projects, experience, interests, career_focus,
career_interests, preferred_domains, preferred_countries, goals.
Resume text:
{clipped}
"""


def _coerce_dict(value) -> dict:
    if isinstance(value, dict):
        return value
    if isinstance(value, str):
        try:
            loaded = json.loads(value)
            return loaded if isinstance(loaded, dict) else {}
        except json.JSONDecodeError:
            return {}
    return {}


def _guess_name(text: str) -> str:
    for line in text.splitlines()[:8]:
        clean = line.strip()
        if clean and "@" not in clean and len(clean.split()) <= 5 and not any(char.isdigit() for char in clean):
            return clean
    return ""


def _section_or_line(text: str, headers: list[str]) -> str:
    lines = [line.strip() for line in text.splitlines()]
    for index, line in enumerate(lines):
        normalized = line.lower().strip(":")
        if any(header == normalized or header in normalized for header in headers):
            body = []
            for next_line in lines[index + 1 : index + 8]:
                if re.match(r"^[A-Z][A-Za-z /&+-]{2,30}:?$", next_line) and body:
                    break
                if next_line:
                    body.append(next_line)
            return "\n".join(body).strip()
    return ""


def _preferred_countries(text: str) -> str:
    countries = []
    for country in ["France", "India", "Remote", "United States", "Germany", "Netherlands"]:
        if country.lower() in text.lower():
            countries.append(country)
    return ", ".join(countries)
