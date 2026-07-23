from itertools import product
from collections.abc import Iterable, Iterator

def words_of_length(alphabet, length):
    if length < 0:
        raise ValueError("Length must be non-negative.")
    alphabet = tuple(sorted(alphabet))
    for word_tuple in product(alphabet, repeat=length):
        yield "".join(word_tuple)

def shortlex(alphabet:Iterable[str], max_length:int, include_empty:bool=True) -> Iterator[str]:
    if include_empty:
        yield ""
    for length in range(1, max_length + 1):
        yield from words_of_length(alphabet, length)