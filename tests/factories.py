from Automaton_Playground.automata.dfa import DFA
from Automaton_Playground.structures.state import State


def even_number_of_as():
    q0 = State("q0")
    q1 = State("q1")

    dfa = DFA()

    dfa.states.update({q0, q1})
    dfa.start_states.add(q0)
    dfa.accepting_states.add(q0)

    dfa.alphabet = {"a", "b"}

    dfa.add_transition(q0, "a", q1)
    dfa.add_transition(q0, "b", q0)
    dfa.add_transition(q1, "a", q0)
    dfa.add_transition(q1, "b", q1)

    return dfa