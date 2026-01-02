def part_1(filename: str)-> int:
    with open(filename) as file:
        lines = [line.strip() for line in file.readlines() if line.strip()]
    
    split_count = 0
    start_index = (len(lines[0]) -1) // 2
    
    beam_indices = {start_index}
    
    for line_index, line in enumerate(lines[2:], start=2):
        if line_index % 2 == 0:
            beam_splitter_indices = {char_index for char_index, char in enumerate(line) if char == '^'}
        else: 
            # the beam splits if the beam splitter matches the 
            # index of the beam 
            beam_splitting = beam_indices & beam_splitter_indices
            split_count += len(beam_splitting)
            # new beam indices
            # the set of index on either side of the beam splitter, if the splitter is in line with a previous beam
            new_beams = {b-1 for b in beam_splitting} | {b+1 for b in beam_splitting}
            # the total new index set is all new indices, and the indices of the beams that were not split
            beam_indices = (beam_indices - beam_splitting) | new_beams
            
    return split_count

# WIP
def part_2(filename: str)->list[int]:
    with open(filename) as file:
        lines = [line.strip() for line in file.readlines() if line.strip()]
        
    l = len(lines[0])
    s = (l-1)//2
    
    k = 0
    
    results = [0 for _ in range(l)]
    results[s] = 1
    beam_indices = {s}
    
    for line_index, line in enumerate(lines[2:], start=2):
        if line_index % 2 == 0:
            indices_of_beam_splitter = {char_index for char_index, char in enumerate(line) if char == '^'}
        else:
            splits = beam_indices & indices_of_beam_splitter
            
            new_beam_indices = {i - 1 for i in splits} | {i+1 for i in splits}
            # combine new beam indices + substract splits from old indices to "keep" non split beams
            beam_indices = new_beam_indices | (beam_indices - splits)
            k+=len(beam_indices)
            
            for bi in new_beam_indices:
                results[bi-1] += 1
    return sum(results)