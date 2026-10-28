"""
Lab 12: Higher Order Functions -- starter.

Complete my_map, my_filter, my_reduce, and process_pipeline below.
See the assignment, Part B, for the full
requirements.

THE PURITY CLAUSE: no `x = ...` assignment statement anywhere in this
file (function parameters, `return`, `lambda`, comprehensions, and
`a if cond else b` are all fine). One assignment statement anywhere
is an automatic 0 on Part B -- see test_hof.py, which scans this file
with Python's `ast` module before running a single test.
"""

from typing import Callable, List, Optional


def my_map(func: Callable, seq: list) -> list:
    """Pure recursion, no built-in map(). Base case: empty sequence -> []."""
    # TODO
    raise NotImplementedError


def my_filter(pred: Callable, seq: list) -> list:
    """Pure recursion, no built-in filter(). Base case: empty sequence -> []."""
    # TODO
    raise NotImplementedError


def my_reduce(func: Callable, seq: list, initial):
    """Pure recursion, no built-in functools.reduce(). Base case: empty sequence -> initial."""
    # TODO
    raise NotImplementedError


def process_pipeline(readings: List[Optional[float]]) -> float:
    """
    Compose my_filter, my_map, and my_reduce (in that order) via
    function composition -- no hand-rolled loop:
      1. Filter out invalid readings: None, or outside [0, 1000].
      2. Map valid readings from Celsius to Fahrenheit: f = c * 9/5 + 32.
      3. Reduce the converted readings into their average.
    Return 0.0 if there are no valid readings (avoid dividing by zero).
    """
    # TODO
    raise NotImplementedError
