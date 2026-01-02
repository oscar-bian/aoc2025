

def part1(file_path: str) -> int:
    initial_position = 50
    counter = 0
    with open(file_path, 'r') as file:
        lines = file.readlines()
        for line in lines:
            direction, count = line[0].strip(), int(line[1:].strip())

            if direction == 'R':
                initial_position = (initial_position + count) % 100
            elif direction == 'L':
                initial_position = (initial_position - count) % 100
            else:
                print("Unknown direction")

            if initial_position == 0:
                counter += 1

    return counter


def part2(file_path: str) -> int:
    counter = 0
    position = 50
    
    with open(file_path, 'r') as file:
        for line in file.readlines():
            direction, count = line[0].strip(), int(line[1:].strip())     
            current_position = position
            if direction == 'R':
                position = (position + count) % 100
                # if position is lesser, even though we added
                if position < current_position and position != 0 and current_position != 0:
                    counter += 1
            elif direction == 'L':
                position = (position - count) % 100
                if position > current_position and position != 0 and current_position != 0:
                    counter += 1
            else:
                print("Unknown direction")

            if position == 0:
                counter += 1
            
            counter += count // 100

    return counter
