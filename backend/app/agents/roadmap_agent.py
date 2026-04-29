class RoadmapAgent:
    def run(self, scenario: dict, simulation: dict) -> dict:
        title = scenario["title"]
        return {
            "roadmap_7_days": "\n".join(
                [
                    f"- Define one portfolio outcome for {title}",
                    "- Audit current skills against the listed gaps",
                    "- Set a weekly schedule with 3 focused build blocks",
                ]
            ),
            "roadmap_30_days": "\n".join(
                [
                    "- Ship a small end-to-end project and publish a short case study",
                    "- Practice 10 role-specific interview questions",
                    "- Contact 10 people working in the target role",
                ]
            ),
            "roadmap_6_months": "\n".join(
                [
                    "- Build two deeper projects with authentication, data, and deployment-ready docs",
                    "- Create a public learning log and project walkthroughs",
                    "- Apply weekly and refine based on recruiter or mentor feedback",
                ]
            ),
            "roadmap_2_years": "\n".join(
                [
                    "- Become strong enough to own ambiguous projects in the target field",
                    "- Develop a niche that combines domain knowledge with AI systems",
                    "- Grow a network, portfolio, and track record that creates inbound opportunities",
                ]
            ),
        }
