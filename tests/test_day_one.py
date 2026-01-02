import pytest
from days.one import part1, part2

def test_example_2():
    assert part1('inputs/one/example.txt') == 3

def test_part_1():
    assert part1('inputs/one/puzzle.txt') == 1023

def test_example_2():
    assert part2('inputs/one/example.txt') == 6

def test_part_2():
    assert part2('inputs/one/puzzle.txt') == 5899