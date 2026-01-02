
def inspect_range_part_1(start: str, end: str) -> list[int]:
    results = []
    for n in range(int(start), int(end)+1):
        curr = str(n)
        l = len(curr)
        if l % 2 == 0:
            k = l // 2
            if curr[k:] == curr[:k]:
                results.append(n)
    
    return results


def part1(file_path: str) -> int:
    with open(file_path) as file:
        invalid_ids_sum=0
        id_ranges = file.read().split(",")
        for id_range in id_ranges:
            [start, end] = id_range.split("-")
            res = inspect_range_part_1(start, end)
            if len(res) > 0:
                invalid_ids_sum += sum(res)
            
    return invalid_ids_sum



def inspect_range_part_2(start: str, end: str) -> list[int]:
    results = []
    for n in range(int(start), int(end)+1):
        curr = str(n)
        l = len(curr)
        for i in range(1,l//2+1):
            sub_sequence = curr[0:i]
            full_sequence = sub_sequence * (l//i)
            if full_sequence == curr:
                results.append(n)
                break
    
    return results


def part2(file_path: str) -> int:
    with open(file_path) as file:
        invalid_ids_sum=0
        id_ranges = file.read().split(",")
        for id_range in id_ranges:
            [start, end] = id_range.split("-")
            res = inspect_range_part_2(start, end)
            if len(res) > 0:
                invalid_ids_sum += sum(res)
            
    return invalid_ids_sum
