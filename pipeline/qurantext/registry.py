"""The hand-written registry: which muṣḥafs exist, and the frozen word numbers.

``registry/mushafs.json`` names every muṣḥaf by id and says which text and
layers it is built from.  No list of muṣḥafs is kept in code.

``registry/word-numbers.csv`` holds the shared number of every word.  The build
reads the numbers from it and never counts them afresh, so an input that would
renumber a word stops the build instead of moving every number after it.
"""

from __future__ import annotations

import csv
import hashlib
import json
from functools import lru_cache

from . import paths

REGISTRY = paths.ROOT / "registry"


class RegistryError(ValueError):
    """The registry and the data do not agree."""


@lru_cache(maxsize=1)
def load() -> dict:
    return json.loads((REGISTRY / "mushafs.json").read_text(encoding="utf-8"))


@lru_cache(maxsize=1)
def word_numbers() -> dict[str, int]:
    """``key -> number`` for every word that has a number."""
    with (REGISTRY / "word-numbers.csv").open(encoding="utf-8", newline="") as f:
        rows = list(csv.DictReader(f))
    if [int(r["number"]) for r in rows] != list(range(1, len(rows) + 1)):
        raise RegistryError("word-numbers.csv is not 1 … n in order")
    out = {r["key"]: int(r["number"]) for r in rows}
    if len(out) != len(rows):
        raise RegistryError("word-numbers.csv holds a key twice")
    return out


def assign_numbers(keys: list[str], frozen: dict[str, int] | None = None) -> list[int]:
    """The frozen number of each key, the keys being in the order of the text.

    Every frozen word has to be there, once, in its place: a word that is gone,
    new or moved is an error for a person to settle, never a reason to renumber.
    """
    frozen = word_numbers() if frozen is None else frozen
    new = [k for k in keys if k not in frozen]
    gone = sorted(frozen.keys() - set(keys), key=frozen.get)
    if new or gone:
        raise RegistryError(
            f"the word numbers are frozen: {len(new)} word(s) have no number (first: {new[:3]}) and "
            f"{len(gone)} numbered word(s) are missing (first: {gone[:3]}). If a correction changed the "
            "letters of a word, change its key in registry/word-numbers.csv and keep its number.")
    numbers = [frozen[k] for k in keys]
    if numbers != sorted(numbers):
        at = next(i for i in range(1, len(numbers)) if numbers[i] < numbers[i - 1])
        raise RegistryError(f"the word numbers are frozen: {keys[at]} is out of its place")
    return numbers


def words_sha256(words: list[str]) -> str:
    return hashlib.sha256("\n".join(words).encode("utf-8")).hexdigest()


def numbers_sha256(runs: list[tuple[int, int]]) -> str:
    """Over one line per printed word: ``n``, or ``first-last`` where it covers more."""
    lines = (str(a) if a == b else f"{a}-{b}" for a, b in runs)
    return hashlib.sha256("\n".join(lines).encode("utf-8")).hexdigest()
