from shared import pattern_works

count = 0

with open("input.txt", "r") as file:
    input = file.read().replace("\n", "")

    for length in range(1, len(input) + 1):
        if pattern_works(length, input):
            count = count + length
            break

print("Instruction count:", count)
