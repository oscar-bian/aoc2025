from days.six import part_1, part_1_2, part_2


def test_part_1_example():
    assert sum(part_1('./inputs/six/example.txt')) == 4277556
    
def test_part_1_puzzle():
    assert sum(part_1('./inputs/six/puzzle.txt')) == 5381996914800
    
def test_part_1_2_example():
    assert sum(part_1_2('./inputs/six/example.txt')) == 4277556
    
def test_part_1_puzzle():
    assert sum(part_1_2('./inputs/six/puzzle.txt')) == 5381996914800

def test_part_2_example():
    assert sum(part_2('./inputs/six/example.txt')) == 3263827

def test_part_2_puzzle():
    assert sum(part_2('./inputs/six/puzzle.txt')) == 9627174150897

