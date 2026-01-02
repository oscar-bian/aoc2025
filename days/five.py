def part_1(filename: str) -> int:
    total = 0
    with open(filename, 'r') as file:

        fresh_ids_ranges: list[list[int]] = []

        for line in file.readlines():
            range_maybe = line.strip().split("-")

            if len(range_maybe) == 2:
                range_start, range_end = int(
                    range_maybe[0]), int(range_maybe[1])
                fresh_ids_ranges.append([range_start, range_end])

            if len(range_maybe) == 1 and range_maybe[0] == '':
                continue

            if len(range_maybe) == 1 and range_maybe[0] != '':
                id = int(range_maybe[0])
                for [start, end] in fresh_ids_ranges:
                    if id >= start and id <= end:
                        total += 1
                        break

    return total


def part_2(filename: str) -> int:
    fresh_ids_ranges: list[list[int]] = []

    # collect all ranges
    with open(filename, 'r') as file:
        for line in file.readlines():
            range_maybe = line.strip().split("-")

            if len(range_maybe) == 2:
                range_start, range_end = int(
                    range_maybe[0]), int(range_maybe[1])
                fresh_ids_ranges.append([range_start, range_end])

            if len(range_maybe) == 1 and range_maybe[0] == '':
                break
    
    # sort ranges in ascending order (range start)
    fresh_ids_ranges.sort()
    
    # merge overlapping ranges
    merged_ranges = []
    
    indices_to_skip = []
        
    for i in range(0, len(fresh_ids_ranges)):
        if i in indices_to_skip:
            continue
        
        current_start, current_end = fresh_ids_ranges[i]

        # iterate over all other ranges, excluding the current range
        for j in range(i+1,len(fresh_ids_ranges)):
            # if a range has been merged or ignored
            # we should not consider it again
            if j in indices_to_skip:
                continue
                    
            next_start, next_end = fresh_ids_ranges[j]
            
            # because the ranges are sorted, 
            # if the end of the current range is less than 
            # the start of the next one, we can exit the loop
            # as no other range merging will be needed
            if current_end < next_start:
                break
            
            # if the next range start is contained in the current range
            # we can merge the next range into the current range
            # and continue processing
            # the merged range should no longer be considered in further iterations
            if current_end > next_start and current_end < next_end:
                current_end = next_end
                indices_to_skip.append(j)
        
        indices_to_skip.append(j)
        merged_ranges.append([current_start, current_end])

    # compute number of range elements
    total = sum([end-start+1 for [start,end] in merged_ranges])
    
    return total
