def solution(lines, is_part_one=True, preamble_len=None, part_one_solution=None):
	lines = [int(line) for line in lines]
	if is_part_one:
		assert preamble_len is not None
		preamble = lines[0:preamble_len]
		rest = lines[preamble_len:]
		map = {}

		window = preamble

		for num in preamble:
			map[num] = [num + other for other in preamble if other != num]

		for num in rest:
			found = False
			for check_num in window:
				if num in map[check_num]:
					found = True
					break

			if not found:
				return num

			window = window[1:]
			new_entry = [num + other for other in window]
			window.append(num)
			map[num] = new_entry
	else:
		assert part_one_solution is not None
		starting_idx = 0
		while starting_idx < len(lines):
			cur_total = 0
			for ending_idx, num in enumerate(lines[starting_idx:]):
				if cur_total == part_one_solution:
					range = lines[starting_idx:ending_idx + starting_idx] # We have a sliding window so ending_idx is just the index in the window 
					return min(range) + max(range)
				elif cur_total > part_one_solution:
					starting_idx += 1
					break
				else:
					cur_total += num


file = open("9.txt")
lines = file.readlines()
file.close()

part_one_solution = solution(lines, True, preamble_len=25)

print("Solution for part 1: ", part_one_solution)
print("Solution for part 2: ", solution(lines, False, part_one_solution=part_one_solution))