def parse_section(code, upper, lower, maximum_section):
    if code == "":
        return -1
    assert maximum_section % 2 == 1  # must be given odd number
    upper_bound = maximum_section + 1  # Subtract 1 at the end
    lower_bound = 0
    for l in list(code):
        # print(f"{l=}; {upper_bound=}; {lower_bound=}")
        if l == lower:
            upper_bound = (upper_bound + lower_bound) / 2
        elif l == upper:
            lower_bound = (upper_bound + lower_bound) / 2
        else:
            raise ValueError(f"Row letter must be '{upper}' or '{lower}', got {l}")
        # print(f"{l=}; {upper_bound=}; {lower_bound=}")
        # print()

    return int(upper_bound - 1)  # Started with max section val + 1


def parse_seat(seat):
    seat = seat.strip("\n")
    if seat == "\n":
        return 0
    row = parse_section(seat[0:7], "B", "F", 127)
    col = parse_section(seat[7:], "R", "L", 7)

    return (row, col)


def solution(lines, part=1):
    result = -1
    seats = []
    for seat in lines:
        row, col = parse_seat(seat)
        id = (row * 8) + col
        if part == 1:
            result = max(id, result)
        else:
            seats.append(id)

    if part == 1:
        return result
    else:
        seats.sort()
        prev = seats[0]
        for seat in seats[1:]:
            if seat - prev == 2:
                return int((seat + prev) / 2)
            prev = seat


file = open("inputs/5.txt")
lines = file.readlines()
file.close()

print("Solution for part 1: ", solution(lines, 1))
print("Solution for part 2: ", solution(lines, 2))
