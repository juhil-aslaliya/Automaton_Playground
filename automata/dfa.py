from .base import Automaton

class DFA(Automaton):

    def __init__(self):
        super().__init__()
        self.alphabet = set()
        self.transition = {}

    def add_transition(self, source, symbol, target):
        self.transition[(source, symbol)] = target

    def delta(self, state, symbol):
        return self.transition[(state, symbol)]
    
    def run(self, word):
        current = next(iter(self.start_states))
        for c in word:
            current = self.delta(current, c)
        return current in self.accepting_states