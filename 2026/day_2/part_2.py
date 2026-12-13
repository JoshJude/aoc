seq = "roygbv"
reordered = ""
pos = 0
total = 0

with open("input.txt", "r") as file:
    counts = {}

    for char in file.read().strip():
        counts[char] = counts.get(char, 0) + 1

    for colour in "rvbgyo":
        if not counts.get(colour):
            continue

        target_pos = seq.index(colour)
        total = total + ((target_pos - pos - 1) % len(seq)) + 1
        full_loops = counts[colour] - 1
        total = total + (full_loops * len(seq))
        pos = target_pos

print("Total distance travelled: ", total)
