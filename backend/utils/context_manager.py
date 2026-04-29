class ContextManager:
    def __init__(self):
        self.context = {}

    def add(self, key, value):
        self.context[key] = value

    def get(self):
        return self.context