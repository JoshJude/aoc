forest = []

with open("input.txt", "r") as file:
    while line := file.readline().strip():
        row = [True if char == "#" else False for char in line]
        forest.append(row)

count = 0


def is_valid(x, y):
    return x >= 0 and x < len(forest[0]) and y >= 0 and y < len(forest)


# Square has corners A, B, C, D
#
# ##A####
# #####B#
# #######
# #D#####
# ####C##
#
# Get x and y offset of another tree B with relation to A then we can check C and D for a square
# A: (2, 0)
# B: (5, 1)
# x_offset = 3
# y_offset = 1
# C: (Ax + x_offset - y_offset, Ay + y_offset + x_offset) = (2 + 3 - 1, 0 + 1 + 3) = (4, 4)
# D: (Ax - y_offset, Ay + x_offset) = (2 - 1, 0 + 3) = (1, 3)

for ay, row in enumerate(forest):
    for ax, tree_found in enumerate(row):
        if tree_found:

            for by, b_row in enumerate(forest[ay:], start=ay):
                for bx, corner_found in enumerate(b_row[ax + 1 :], start=ax + 1):
                    if corner_found:
                        x_offset = bx - ax
                        y_offset = by - ay

                        cx = ax + x_offset - y_offset
                        cy = ay + x_offset + y_offset
                        dx = ax - y_offset
                        dy = ay + x_offset

                        if (
                            is_valid(cx, cy)
                            and is_valid(dx, dy)
                            and forest[cy][cx]
                            and forest[dy][dx]
                        ):
                            count = count + 1


print(count)
