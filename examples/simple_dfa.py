from Automaton_Playground.automata.dfa import DFA
from Automaton_Playground.structures.state import State
from Automaton_Playground.tests.factories import even_number_of_as

dfa = even_number_of_as()

print(dfa.run("aba"))