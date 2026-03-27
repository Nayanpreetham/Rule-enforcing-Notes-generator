import os
import json
from datetime import datetime
from agents.rule_enforcer import RuleEnforcerAgent

class FeedbackLoopAgent:
    def __init__(self):
        self.feedback_dir = "memory/feedback_log"
        self.rule_enforcer = RuleEnforcerAgent()

    def process_feedback(self, feedback):
        # Log feedback
        timestamp = datetime.now().isoformat().replace(':', '-')
        feedback_entry = {
            "timestamp": timestamp,
            "feedback": feedback
        }
        os.makedirs(self.feedback_dir, exist_ok=True)
        with open(os.path.join(self.feedback_dir, f"feedback_{timestamp}.json"), 'w') as f:
            json.dump(feedback_entry, f)

        # Extract new rules from feedback (simple implementation)
        if "always" in feedback.lower() or "never" in feedback.lower():
            self.rule_enforcer.add_rule(feedback)