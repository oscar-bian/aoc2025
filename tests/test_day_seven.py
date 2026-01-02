from days.seven import part_1, part_2

def test_example_part_1():
    assert part_1('./inputs/seven/example.txt') == 21

def test_puzzle_part_1():
    assert part_1('./inputs/seven/puzzle.txt') == 1490

def test_example_part_2():
    paths = part_2('./inputs/seven/example.txt')
    print(paths)
    assert paths == 40

def test_puzzle_part_2():
    splits = part_2('./inputs/seven/puzzle.txt')
    assert sum(splits) == 3053 
