from Automaton_Playground.languages.enumeration import shortlex

def test_empty():
    words = list(shortlex({"a", "b"}, 0))
    assert words == [""]

def test_length_one():
    words = list(shortlex({"a", "b"}, 1))
    assert words == ["", "a", "b"]

def test_length_two():
    words = list(shortlex({"a", "b"}, 2))
    assert words == ["", "a", "b", "aa", "ab", "ba", "bb"]
