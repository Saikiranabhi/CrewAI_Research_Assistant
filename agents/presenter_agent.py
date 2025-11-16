from utils.gemini_client import gemini_generate

class PresenterAgent:
    """Summarizes the analysis into a presentation-style output."""

    def run(self, analysis_text):
        prompt = f"Summarize the following analysis in a structured, clear presentation format:\n\n{analysis_text}"
        summary = gemini_generate(prompt)
        return summary
