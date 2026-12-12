from functools import reduce

with open("input.txt", "r") as file:
    seen = {}

    for line in file:
        if not line.strip():
            break

        number = int(line.strip())

        seen[number] = seen.get(number, 0) + 1

        print(number)

    sorted_dict = sorted(seen.items(), key=lambda item: item[1], reverse=True)
    print(sorted_dict[:3])

    sum = reduce(lambda result, current: result * current[0], sorted_dict[:3], 1)
    print(sum)
