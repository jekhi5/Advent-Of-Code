def solution(instrs, is_part_one):
    instrs = instrs.strip("\n")

    order = ["r", "o", "y", "g", "b", "v"]

    counts = {}
    for letter in order:
        counts[letter] = len([i for i in instrs if i == letter])

    total_distance = 0
    cur_index = 0
    for instr in instrs:
        if is_part_one:
            new_index = order.index(instr)
            total_distance += (
                new_index - cur_index
                if new_index > cur_index
                else (len(order) - cur_index) + new_index
            )
            cur_index = new_index
        else:
            if counts[order[cur_index]] > 0:
                total_distance += len(order)
                counts[order[cur_index]] -= 1
                continue

            for l in reversed(order):
                if counts[l] > 0:
                    new_index = order.index(l)
                    total_distance += (
                        new_index - cur_index
                        if new_index > cur_index
                        else (len(order) - cur_index) + new_index
                    )
                    counts[l] -= 1
                    cur_index = new_index
                    break

    return total_distance


file = open("inputs/2.txt")
input = file.read()
file.close()

print("Solution for part 1: ", solution(input, True))
print("Solution for part 1: ", solution(input, False))
