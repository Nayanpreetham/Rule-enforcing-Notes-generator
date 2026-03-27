import os
from config.settings import settings

class RuleEnforcerAgent:
    def __init__(self):
        self.rules_file = "memory/rules.txt"

    def read_rules(self):
        if os.path.exists(self.rules_file):
            with open(self.rules_file, 'r') as f:
                return [line.strip() for line in f if line.strip()]
        return []

    def add_rule(self, rule):
        with open(self.rules_file, 'a', encoding='utf-8') as f:
            f.write(f"\n- {rule}\n")