def pattern_works(length: int, line: str):
    for i in range(length):
        chars = set(line[i::length]) - {"?"}
        if len(chars) > 1:
            return False
    return True
