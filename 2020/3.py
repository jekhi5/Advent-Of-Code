def traverse(grid, row_diff, col_diff):
    total = 0
    cur_spot = (0, 0)
    width = len(grid[0]) - 1
    for _ in range(0, len(grid), row_diff):
        row = cur_spot[0]
        col = cur_spot[1]

        if grid[row][col] == "#":
            total += 1

        cur_spot = (
            row + row_diff,
            (col + col_diff) % width if col + col_diff >= width else col + col_diff,
        )

    return total


def solution(lines, part=1):
    grid = [list(line) for line in lines]

    part_one_slopes = [(1, 3)]
    part_two_slopes = [(1, 1), (1, 3), (1, 5), (1, 7), (2, 1)]

    totals = [
        traverse(grid, slope[0], slope[1])
        for slope in (part_one_slopes if part == 1 else part_two_slopes)
    ]
    total = 1
    for t in totals:
        total *= t
    return total


file = open("inputs/3.txt")
lines = file.readlines()
file.close()

print("Solution for part 1: ", solution(lines, 1))
print("Solution for part 2: ", solution(lines, 2))
