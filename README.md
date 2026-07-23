# Automaton Playground

A Python library for constructing, simulating, and visualising finite automata,
pushdown automata, Turing machines, and formal languages.

## Features

- [x] DFA
- [x] Shortlex enumeration
- [ ] NFA
- [ ] ε-NFA
- [ ] PDA
- [ ] CFG
- [ ] Regex
- [ ] Turing Machines
- [ ] DFA minimization
- [ ] Thompson construction

## Installation

```bash
git clone https://github.com/juhil-aslaliya/Automaton_Playground.git
cd Automaton_Playground
pip install -e .
```

## Quick Start

Build a DFA that accepts strings over `{a, b}` containing an odd number of `a`s:

```python
from Automaton_Playground.automata.dfa import DFA
from Automaton_Playground.structures.state import State

q0 = State("q0")   # even count of a's (start)
q1 = State("q1")   # odd count of a's  (accept)

dfa = DFA()
dfa.states.update({q0, q1})
dfa.start_states.add(q0)
dfa.accepting_states.add(q1)
dfa.alphabet = {"a", "b"}

dfa.add_transition(q0, "a", q1)
dfa.add_transition(q0, "b", q0)
dfa.add_transition(q1, "a", q0)
dfa.add_transition(q1, "b", q1)

print(dfa.run("aba"))   # True  — one net 'a'
print(dfa.run("aa"))    # False — two a's cancel out
```

### Shortlex enumeration

Generate all words over an alphabet in shortlex (length-then-lex) order:

```python
from Automaton_Playground.languages.enumeration import shortlex

for word in shortlex({"a", "b"}, max_length=3):
    print(repr(word))
# '', 'a', 'b', 'aa', 'ab', 'ba', 'bb', 'aaa', ...
```

## Project Structure

```
Automaton_Playground/
├── automata/
│   ├── base.py          # Automaton base class
│   └── dfa.py           # Deterministic Finite Automaton
├── structures/
│   ├── state.py         # State node
│   └── edge.py          # Labelled edge
├── languages/
│   └── enumeration.py   # Shortlex word generation
├── examples/
│   └── simple_dfa.py    # Runnable example
└── tests/
    ├── conftest.py
    ├── factories.py     # Reusable automaton builders
    ├── test_dfa.py
    └── test_enumeration.py
```

## Running Tests

```bash
pytest
```

## License

MIT — see [LICENSE](LICENSE).
