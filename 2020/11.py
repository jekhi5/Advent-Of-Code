def count_visible(grid, center_row, center_col):
	total = 0

	for dir in range(8):
		row_diff = None
		col_diff = None
		# Each index from 0-7 represents the search direction moving 
		# clockwise where 0 is up and to the left
		match dir:
			# Up left
			case 0: row_diff, col_diff = (-1, -1)
			# Straight up
			case 1: row_diff, col_diff = (-1, 0)
			 # Up right
			case 2: row_diff, col_diff = (-1, 1)
			# Straight right
			case 3: row_diff, col_diff = (0, 1)
			# Down right
			case 4: row_diff, col_diff = (1, 1)
			# Straight down
			case 5: row_diff, col_diff = (1, 0)
			# Down left
			case 6: row_diff, col_diff = (1, -1)
			# Straight left
			case 7: row_diff, col_diff = (0, -1)


		cur_row = center_row + row_diff
		cur_col = center_col + col_diff
		while (
			cur_row >= 0 
			and cur_row < len(grid)
			and cur_col >= 0 
			and cur_col < len(grid[0])
		):
			status = grid[cur_row][cur_col]
			if status == 1:
				total += 1
				break
			if status == 0:
				break

			cur_row += row_diff
			cur_col += col_diff

	return total

def count_surrounding(grid, center_row, center_col):
	total = 0

	row_min_idx = max(center_row - 1, 0)
	row_max_idx = min(center_row + 2, len(grid))
	row_range = grid[row_min_idx:row_max_idx]

	col_min_idx = max(center_col - 1, 0)
	col_max_idx = min(center_col + 2, len(grid[center_row]))

	adjusted_center_row = 0 if center_row - 1 == -1 else 1
	adjusted_center_col = 0 if center_col - 1 == -1 else 1

	for row_idx, row in enumerate(row_range):
		col_range = row[col_min_idx:col_max_idx]
		for col_idx, chair_status in enumerate(col_range):
			if row_idx == adjusted_center_row and col_idx == adjusted_center_col: 
				continue
			total += chair_status if chair_status != "." else 0

	return total

def iterate_model(grid, will_change_seats_val, count_func):
	new_grid = []
	for row_idx, row in enumerate(grid):
		new_row = []
		for col_idx, chair_status in enumerate(row):
			if chair_status == ".": # Floor
				new_row.append(".")
			if chair_status == 1: # Seat occupied
				if count_func(grid, row_idx, col_idx) >= will_change_seats_val:
					new_row.append(0)
				else:
					new_row.append(1)
			if chair_status == 0: # Seat empty
				if count_func(grid, row_idx, col_idx) == 0:
					new_row.append(1)
				else:
					new_row.append(0)

		new_grid.append(new_row)

	return new_grid

def print_grid(grid):
	for row in grid:
		print("".join([str(c) for c in row]))
	print()

def solution(lines, is_part_one=True):
	# Seat filled = 1
	# Seat empty = 0
	# Floor = None
	old_grid = [
		[1 if chair == "L" else "." for chair in line if chair != "\n"] # All seats will be filled after first pass
		for line in lines
	]

	will_change_seats_val = 4 if is_part_one else 5
	count_func = count_surrounding if is_part_one else count_visible

	new_grid = iterate_model(old_grid, will_change_seats_val, count_func)
	
	while new_grid != old_grid:
		old_grid = new_grid
		new_grid = iterate_model(old_grid, will_change_seats_val, count_func)

	filled_seats_per_row = [
		sum(
			[
			 chair_status 
			 if chair_status == 1 
			 else 0 
			 for chair_status in row
			]
		   ) for row in old_grid
		]
	total = sum(filled_seats_per_row)
	return total

file = open("11.txt")
lines = file.readlines()
file.close()

print("Solution for part 1: ", solution(lines, True))
print("Solution for part 2: ", solution(lines, False))