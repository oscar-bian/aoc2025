def get_lines(filename: str)->list[str]:
    with open(filename) as file:
        lines = [line.strip() for line in file.readlines() if line.strip()]        
    return lines
