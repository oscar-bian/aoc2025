from days.four import part_1, part_2

def test_part_one_example():
    assert part_1("./inputs/four/example.txt") == 13

def test_part_one_puzzle():
    assert part_1("./inputs/four/puzzle.txt") == 1547

def test_part_two_example():
    assert part_2("./inputs/four/example.txt") == 43

def test_part_two_puzzle():
    assert part_2("./inputs/four/puzzle.txt") == 8948