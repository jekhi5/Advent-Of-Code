def main(is_part_1):
	with open("/Users/jacob.kline/Desktop/test2.txt") as f:
		total = 0
		ps = f.readlines()

		for p in ps:
			dash_idx = p.index("-")
			space_idx = p.index(" ")
			first, second, chr, pword = int(p[0:dash_idx]), int(p[dash_idx + 1:space_idx]), p[space_idx + 1:space_idx + 2], p[space_idx + 4:]
			
			if is_part_1:
				pword = [c for c in pword if c == chr]
				pword_len = len(pword)
				if pword_len >= first and pword_len <= second: total +=1
			else:
				if pword[first - 1] == chr and pword[second - 1] != chr: total += 1
				elif pword[first - 1] != chr and pword[second - 1] == chr: total += 1

	return total
		


print(main(True))
print(main(False))