seq = "roygbv"
pos = 0
total = 0

with open("input.txt", "r") as file:
    for char in file.read().strip():
        target_pos = seq.index(char)
        distance = ((target_pos - pos - 1) % len(seq)) + 1
        print(seq[pos], char, distance)
        pos = target_pos
        total = total + distance

print("Total distance travelled: ", total)
