def is_square(grid, start_row, start_col, side_length):
    """
    Returns if given coords is a square.
    ASSUMES: grid[start_row][start_col] == '#'
    """
    return (
        grid[start_row + side_length][start_col]
        == "#"  # bottom left of square (top left checked above)
        and grid[start_row][start_col + side_length] == "#"  # top right of square
        and grid[start_row + side_length][start_col + side_length] == "#"
    )  # bottom right of square


def solution(lines, is_part_one):
    grid = [list(line) for line in lines]

    total_squares = 0

    # Don't check final row or col as square cannot start there
    for start_row, row in enumerate(grid[: len(grid) - 1]):
        for start_col, spot in enumerate(row[: len(row) - 1]):
            if spot != "#":
                continue

            row_bound = len(grid) - start_row
            col_bound = len(row) - start_col
            for side_length in range(1, min(row_bound, col_bound)):
                if is_square(grid, start_row, start_col, side_length):
                    total_squares += 1

            # Searching for angled squares:
            if not is_part_one and start_row > 0:

                # Can only go right as much as can go down.
                # Top vertex will never be on right edge (hence the -1 in `(len(grid) - 1)`)
                num_elems_downward = len(grid) - start_row
                allowable_rightward_movement = start_col + num_elems_downward
                max_rightward_movement = min(
                    allowable_rightward_movement, len(grid) - 1
                )

                for scanning_col in range(start_col + 1, max_rightward_movement):
                    num_elems_rightward = len(row) - scanning_col
                    row_bound = start_row - (
                        num_elems_rightward - 1
                    )  # subtract 1 bc bottom vertex can't be on right edge
                    # else the right vertex would be out of bounds
                    if start_row < num_elems_rightward - 1:
                        row_bound = 0

                    # Can only go up as much as can go right
                    for cur_row in range(start_row - 1, row_bound - 1, -1):
                        if grid[cur_row][scanning_col] != "#":
                            continue

                        bottom_row = start_row + (scanning_col - start_col)
                        bottom_col = start_col + (start_row - cur_row)
                        right_row = bottom_row - (start_row - cur_row)
                        right_col = bottom_col + scanning_col - start_col

                        # We know the left square and the top square are vertices as checked above
                        if (
                            grid[bottom_row][bottom_col] == "#"  # Bottom vertex
                            and grid[right_row][right_col] == "#"
                        ):  # Right vertex
                            total_squares += 1

    return total_squares


file = open("inputs/3.txt")
lines = file.readlines()
lines = [l.strip("\n") for l in lines if l != "\n"]
file.close()

print("Solution for part 1: ", solution(lines, True))
print("Solution for part 2: ", solution(lines, False))
