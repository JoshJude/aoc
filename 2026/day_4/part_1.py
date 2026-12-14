from shared import pattern_works

count = 0


with open("input.txt", "r") as file:
    while line := file.readline().strip():
        for length in range(1, len(line) + 1):
            if pattern_works(length, line):
                print(line, length)
                count = count + length
                break

print("Instruction count:", count)
