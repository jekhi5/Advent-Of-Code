def get_split(i, j, idx_i, idx_j, e):
	if i + j + i > 2020:
		return e[:idx_i]
	elif i + j + j > 2020:
		return e[idx_i + 1:idx_j]
	elif i + j + j < 2020:
		return e[idx_j + 1:]

def main(is_part_1):
	with open("/Users/jacob.kline/Desktop/test.txt") as f:
		expenses = f.readlines()
		expenses = [int(i) for i in expenses]
		expenses.sort()

		for idx_i, i in enumerate(expenses[:len(expenses) - 2]):
			for idx_j, j in enumerate(expenses[idx_i + 1:]):
				if is_part_1 and i + j == 2020: return i * j
				elif i + j >= 2020: break

				if not is_part_1:
					for p in get_split(i, j, idx_i, idx_j, expenses):
						if i + j + p == 2020: return i * j * p
						if i + j + p > 2020: break


print(main(False))