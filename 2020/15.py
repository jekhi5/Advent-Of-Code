def get_next_num(cur_turn_num, most_recent_num, map):
	return (cur_turn_num - 1) - map[most_recent_num] if most_recent_num in map else 0

def solution(starting_nums, final_turn):
	starting_nums = starting_nums.split(',')
	starting_nums = [int(i) for i in starting_nums]
	# Omit the final starting num to be added after calculating the next num
	map = {num: idx + 1 for idx, num in enumerate(starting_nums[0:len(starting_nums) - 1])}

	first_live_turn = len(starting_nums) + 1
	last_num_said = starting_nums[-1]

	for cur_turn_num in range(first_live_turn, final_turn + 1):
		cur_num = get_next_num(cur_turn_num, last_num_said, map)
		map[last_num_said] = cur_turn_num - 1
		last_num_said = cur_num

	return cur_num

file = open("15.txt")
starting_nums = file.read()
file.close()

print("Solution for part 1: ", solution(starting_nums, 2020))
print("Solution for part 2: ", solution(starting_nums, 30000000))