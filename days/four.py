def part_1(filename: str)->list[int]: 
    total = 0
    
    with open(filename, 'r') as file:
        grid = [list(line.strip()) for line in file.readlines()]        
        for line in range(0, len(grid)):
            for col in range(0, len(grid[line])):
                if grid[line][col] == '.':
                    continue
                
                neighbors = [
                    #top
                    (line-1, col-1), (line-1, col), (line-1, col+1),
                    # side
                    (line,col-1), (line,col+1),
                    # bottom
                    (line+1, col-1), (line+1, col), (line+1, col+1)
                ]         
                valid_neighbors = [(line,col) for (line,col) in neighbors if line >= 0 and col >= 0 and line < len(grid) and col < len(grid[0]) ]
                
                neighbors_with_paper = [grid[line][col] for (line, col) in valid_neighbors if grid[line][col] == '@']
                if len(neighbors_with_paper) < 4:
                    total += 1                
    return total


def part_2(filename: str)->list[int]: 
    loops = 0
    total = 0
    
    with open(filename, 'r') as file:
        grid = [list(line.strip()) for line in file.readlines()]
        paper_coordinates = []
        
        while loops < 1e5:
    
            subtotal = 0
            for line in range(0, len(grid)):
                for col in range(0, len(grid[line])):
                    if grid[line][col] == '.' or grid[line][col] == 'x':
                        continue
                    
                    neighbors = [
                        #top
                        (line-1, col-1), (line-1, col), (line-1, col+1),
                        # side
                        (line,col-1), (line,col+1),
                        # bottom
                        (line+1, col-1), (line+1, col), (line+1, col+1)
                    ]         
                    current_valid_neighbors = [(line,col) for (line,col) in neighbors if line >= 0 and col >= 0 and line < len(grid) and col < len(grid[0]) ]
                                    
                    neighbors_with_paper = [grid[line][col] for (line, col) in current_valid_neighbors if grid[line][col] == '@']
                    if len(neighbors_with_paper) < 4:
                        paper_coordinates.append((line, col))
                        subtotal += 1
            
            if len(paper_coordinates) == 0:
                break
            
            for (line, col) in paper_coordinates:
                grid[line][col] = 'x'
            
            total += subtotal
            paper_coordinates = []
            loops += 1
            
    return total