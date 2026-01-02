import math

def part_1_2(filename: str)-> list[int]:
    with open(filename) as file:
        lines = [line.split() for line in file if line.strip()]
        *rowData, symbols = lines
        columns = list(zip(*rowData))
        columns = [[int(x) for x in col] for col in columns]
        operation = {'+': sum, '*': math.prod}
        results = [operation[sym](col) for sym, col in zip(symbols, columns)]
        return results


def part_1(filename: str)-> list[int]:
    with open(filename) as file:
        lines = file.readlines()
        last_line_index = len(lines)-1
        symbols = []
        
        for line_index, line in enumerate(lines):
            # last line should be processed differently 
            if line_index == last_line_index:
                symbols = line.strip().split()
                break
                
            characters = line.strip().split()
            
            # if this is the first line, we now know how many numbers 
            # per line to expect, and can now initialise the list of lists
            if line_index == 0:
                # minus one again as the last line of the file 
                # is not integer data                
                transpose = [[0] * (last_line_index) for _ in range(0, len(characters))]
            
            for (character_index, character) in enumerate(characters):                
                transpose[character_index][line_index] = int(character)
        
        subtotals = []
        
        for (symbol_index, symbol) in enumerate(symbols):
            result = transpose[symbol_index]
            if symbol == '*':
                subtotals.append(math.prod(result))
            if symbol == '+':
                subtotals.append(sum(result))
        
        return subtotals
    

def part_2(filename: str)-> list[int]:
    with open(filename) as file:
        *rowData, symbols = [line for line in file.readlines() if line]

        rowData = list(zip(*rowData))
                
        operators = {'*': math.prod, '+': sum}

        intermediate = []
        current_column = []
        
        for item in rowData:
            l = ''.join(item)
            try:
                current_column.append(int(l))
            except ValueError:
                intermediate.append(current_column)
                current_column = []
                continue
        
        if len(current_column)>0:
            try:
                current_column.append(int(l))
            except ValueError:
                print("No columns detected")
        
    return [operators[sym.strip()](i) for sym ,i in zip(symbols.split(), intermediate) ]