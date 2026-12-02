def read_input_file(filename: str) -> str:
    with open(filename, 'r') as file:
        return file.read().strip()

def read_input_lines(filename: str) -> list[str]:
    return read_input_file(filename).splitlines()
