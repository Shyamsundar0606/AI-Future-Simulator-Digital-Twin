class CriticAgent:
    def run(self, result: dict) -> dict:
        result["summary"] = result["summary"].strip()
        if result["score"] >= 80:
            result["summary"] += " Prioritize this path unless personal constraints change."
        elif result["score"] < 65:
            result["summary"] += " Treat this as a longer-term option while building missing fundamentals."
        else:
            result["summary"] += " It is practical if executed with a narrow portfolio focus."
        if result.get("rag_sources"):
            result["summary"] += f" This recommendation uses {len(result['rag_sources'])} uploaded knowledge source(s)."
        return result
