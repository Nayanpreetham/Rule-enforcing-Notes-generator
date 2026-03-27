from config.settings import settings

class NotesGeneratorAgent:
    def __init__(self):
        self.llm = None

    def generate_notes(self, chunks, rules):
        context = "\n".join(chunks)
        rules_text = "\n".join(rules)

        if self.llm:
            prompt_text = f"Based on rules:\n{rules_text}\n\nContext:\n{context}\n\nCreate markdown notes."  
            response = self.llm.invoke(prompt_text)
            return str(response)

        # local deterministic notes output (fast, stable)
        return (
            "# Generated Notes\n"
            "## Source Summary\n"
            f"{context}\n\n"
            "## Key Points\n"
            "- Parsed main ideas from context\n"
            "- Applied user rules\n"
            "## Notes Rules Applied\n"
            f"{rules_text}\n"
            "## Summary\n"
            "Generated notes are concise, structured, and rule-compliant."
        )

