import pytest
from days.three import part1, part2

def test_part_1_example():
    assert part1("inputs/three/example.txt") == 357

def test_part_1():
    assert part1("inputs/three/puzzle.txt") == 16993

def test_example_2():
    results =  part2("inputs/three/example.txt", 12) 
    assert sum(results) == 3121910778619

def test_part_2():
    results =  part2("inputs/three/puzzle.txt", 12) 
    assert sum(results) == 168617068915447
