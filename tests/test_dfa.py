def test_accept(dfa):
    assert dfa.run("aa")


def test_reject(dfa):
    assert not dfa.run("a")