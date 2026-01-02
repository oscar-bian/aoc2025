from days.five import part_1, part_2

def test_part_1_example():
    assert part_1("./inputs/five/example.txt") == 3
    
def test_part_1_puzzle():
    assert part_1("./inputs/five/puzzle.txt") == 525
    
def test_part_2_example():
    assert part_2("./inputs/five/example.txt") == 14

def test_part_2_puzzle():
    assert part_2("./inputs/five/puzzle.txt") != 369334129152576
    assert part_2("./inputs/five/puzzle.txt") != 378661413228214