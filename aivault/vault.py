import json
import os

class Vault:
    def __init__(self, path="vault.json"):
        self.path = path
        self.notes = self.load()

    def load(self):
        if os.path.exists(self.path):
            with open(self.path, "r") as f:
                return json.load(f)
        return {}

    def save(self):
        with open(self.path, "w") as f:
            json.dump(self.notes, f, indent=2)

    def add(self, title, content):
        self.notes[title] = content
        self.save()

    def read(self, title):
        return self.notes.get(title)

    def list_notes(self):
        return list(self.notes.keys())
