import pytest
from days.two import part1, part2

def test_example_1():
    assert part1('inputs/two/example.txt') == 1227775554

def test_part_1():
    assert part1('inputs/two/puzzle.txt') == 23534117921

def test_example_2():
    assert part2('inputs/two/example.txt') == 4174379265

def test_part_2():
    assert part2('inputs/two/puzzle.txt') == 31755323497
