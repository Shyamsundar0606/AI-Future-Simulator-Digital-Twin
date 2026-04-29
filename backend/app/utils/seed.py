from app.core.security import hash_password
from app.db.database import Base, SessionLocal, engine
from app.db.models import Profile, Scenario, SimulationResult, User


def seed_demo_data() -> None:
    Base.metadata.create_all(bind=engine)
    db = SessionLocal()
    try:
        user = db.query(User).filter(User.email == "shyamsundar@example.com").first()
        if not user:
            user = User(
                name="Shyamsundar Sasikumar",
                email="shyamsundar@example.com",
                password_hash=hash_password("Password123!"),
            )
            db.add(user)
            db.flush()
        profile = db.query(Profile).filter(Profile.user_id == user.id).first()
        if not profile:
            db.add(
                Profile(
                    user_id=user.id,
                    education="Master's in Computer Security at EPITA, Paris",
                    skills="Python, Linux, networking, Flask, FastAPI, React basics, machine learning basics",
                    interests="AI agents, applied AI, full-stack AI products",
                    goals="Become job-ready for AI or AI-related roles",
                    habits="Consistent project-based learning and technical writing",
                    time_availability="Medium",
                    preferred_countries="France, India, Remote",
                    career_interests="AI Security Engineer, SOC Analyst / Detection Engineer, Cybersecurity Startup Founder",
                    risk_tolerance="Medium",
                )
            )
        existing = db.query(Scenario).filter(Scenario.user_id == user.id).first()
        if not existing:
            for title in ["AI Security Engineer", "SOC Analyst / Detection Engineer", "Cybersecurity Startup Founder"]:
                scenario = Scenario(
                    user_id=user.id,
                    title=title,
                    description=f"Demo path for {title}",
                    category="Demo Career",
                )
                db.add(scenario)
                db.flush()
                db.add(
                    SimulationResult(
                        user_id=user.id,
                        scenario_id=scenario.id,
                        summary=f"Demo simulation for {title}. Run a new simulation for fresh personalized output.",
                        strengths="- Python\n- Linux\n- Security background",
                        weaknesses="- Needs more public portfolio proof",
                        opportunities="- Build AI security demos\n- Target roles in France, India, and remote teams",
                        risks="- Splitting focus across too many paths",
                        skill_gaps="- Advanced detection engineering\n- Production AI evaluation",
                        roadmap_7_days="- Pick one demo project\n- Set weekly build blocks",
                        roadmap_30_days="- Ship an MVP\n- Publish a case study",
                        roadmap_6_months="- Build two advanced portfolio projects",
                        roadmap_2_years="- Own a niche in AI security systems",
                        score=82,
                    )
                )
        db.commit()
    finally:
        db.close()


if __name__ == "__main__":
    seed_demo_data()
