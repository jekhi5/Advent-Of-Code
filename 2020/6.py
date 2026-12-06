def solution(input, part=1):
    groups = input.split("\n\n")
    count = 0
    for group in groups:
        responses = group.split("\n")
        all_qs = set()
        for response in responses:
            all_qs.update(response)

        if part == 1:
            count += len(all_qs)
            continue

        question_totals = dict.fromkeys(all_qs, 0)
        for response in responses:
            for r in response:
                question_totals[r] += 1
        for v in question_totals.values():
            if v == len(responses):
                count += 1
    return count


file = open("inputs/6.txt")
lines = file.read()
file.close()

print("Solution for part 1: ", solution(lines, 1))
print("Solution for part 2: ", solution(lines, 2))
