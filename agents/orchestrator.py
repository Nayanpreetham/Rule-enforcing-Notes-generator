from agents.retrieval import RetrievalAgent
from agents.notes_generator import NotesGeneratorAgent
from agents.rule_enforcer import RuleEnforcerAgent
from agents.feedback_loop import FeedbackLoopAgent
import os
import json
from datetime import datetime

class OrchestratorAgent:
    def __init__(self):
        self.retrieval = RetrievalAgent()
        self.generator = NotesGeneratorAgent()
        self.enforcer = RuleEnforcerAgent()
        self.feedback = FeedbackLoopAgent()
        self.retrieval.load_index()

    def add_document(self, file_path):
        # Process document
        if file_path.endswith('.txt'):
            with open(file_path, 'r') as f:
                text = f.read()
        elif file_path.endswith('.pdf'):
            from PyPDF2 import PdfReader
            reader = PdfReader(file_path)
            text = ""
            for page in reader.pages:
                text += page.extract_text()
        else:
            raise ValueError("Unsupported file type")
        self.retrieval.add_documents([text])
        self.retrieval.save_index()

    def generate_notes(self, query):
        rules = self.enforcer.read_rules()
        chunks = self.retrieval.retrieve(query)
        notes = self.generator.generate_notes(chunks, rules)
        self.save_notes(notes, query)
        return notes

    def add_feedback(self, feedback):
        self.feedback.process_feedback(feedback)

    def save_notes(self, notes, query):
        timestamp = datetime.now().isoformat().replace(':', '-')
        entry = {
            "timestamp": timestamp,
            "query": query,
            "notes": notes
        }
        os.makedirs("memory/notes_history", exist_ok=True)
        with open(f"memory/notes_history/notes_{timestamp}.json", 'w') as f:
            json.dump(entry, f)