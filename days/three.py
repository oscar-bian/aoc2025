def part1(file_path: str) -> int:
    results = []
    with open(file_path) as file:
        lines = file.readlines()
        for line in lines:
            readings = list(line.strip())
            first_digit = max(readings[:-1])
            first_digit_index = readings.index(first_digit)

            sub_list = readings[first_digit_index+1:]
            second_digit = max(sub_list)
            results.append(int(first_digit+second_digit))    
    return sum(results)


def part2(file_path: str, number_of_digits: int) -> int:
    results = []
    with open(file_path) as file:
        lines = file.readlines()
        for line in lines:
            readings = list(line.strip())
            
            
            n = len(readings)
            starting_index = 0
            end_index = n - number_of_digits + 1
            line_max_joltage = ''
            
            while True:
                if len(line_max_joltage) == number_of_digits:
                    break
                
                if end_index > n:
                    raise Exception("end range index bigger than length of reading array")
                
                sub_list = readings[starting_index:end_index]
                
                if len(sub_list) == 0:
                    raise Exception("empty sublist")
                
                sub_list_max = max(sub_list)
                index_sub_list_max = sub_list.index(sub_list_max)
                
                line_max_joltage += sub_list_max
                
                starting_index += (index_sub_list_max + 1)
                count_of_remaining_digits = number_of_digits - len(line_max_joltage)
                
                end_index =  n - count_of_remaining_digits + 1
            
            results.append(int(line_max_joltage))

            
    return results
