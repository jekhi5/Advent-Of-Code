from functools import reduce
from operator import mul


def solution(input, is_part_one):
    cardinality = {}

    for id in lines:
        int_id = int(id)
        if int_id in cardinality:
            cardinality[int_id] += 1
        else:
            cardinality[int_id] = 1

    c_list = []
    for k, v in cardinality.items():
        c_list.append((k, v))

    c_list.sort(key=lambda tup: tup[1], reverse=is_part_one)
    sub_list = [int(id) for (id, count) in c_list[0:3]]

    return reduce(mul, sub_list, 1)


file = open("inputs/1.txt")
lines = file.readlines()
file.close()

print("Solution for part 1: ", solution(input, True))
print("Solution for part 1: ", solution(input, False))
