import pytest

from .factories import even_number_of_as


@pytest.fixture
def dfa():
    return even_number_of_as()