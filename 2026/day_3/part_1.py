forest = []

with open("input.txt", "r") as file:
    while line := file.readline().strip():
        row = [True if char == "#" else False for char in line]
        forest.append(row)

count = 0

for ay, row in enumerate(forest):
    for ax, tree_found in enumerate(row):
        if tree_found:
            bx = ax + 1
            by = ay + 1

            while bx < len(forest[0]) and by < len(forest):

                if forest[by][bx] and forest[ay][bx] and forest[by][ax]:
                    count = count + 1

                bx = bx + 1
                by = by + 1


print(count)
