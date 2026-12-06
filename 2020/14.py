from math import pow

def apply_mask(mask, val, is_part_one):
	assert len(mask) == len(val)
	passthrough_val = 'X' if is_part_one else '0'

	result = ''
	for mask_val, given_val in zip(mask, val):
		if mask_val == passthrough_val:
			result += given_val
		else:
			result += mask_val
	return result

def convert_to_binary(val):
	bin_val_str = bin(int(val)).replace('0b', '')
	num_leading_zeros = max(0, 36 - len(bin_val_str))
	full_result = ('0' * num_leading_zeros) + bin_val_str
	return full_result

def get_all_addrs(masked_addr):
	# The index must be reversed because MSB is index=0
	floating_idxs = [36 - i - 1 for i, char in enumerate(masked_addr) if char == 'X']
	starting_bin_addr = ''
	for char in masked_addr:
		starting_bin_addr += char if char != 'X' else '1'

	starting_dec_addr = int('0b' + starting_bin_addr, 2)

	addrs = [starting_dec_addr]

	for idx in floating_idxs:
		new_addrs = []
		for addr in addrs:
			new_addr = int(addr - pow(2, idx))
			new_addrs.append(new_addr)

		addrs += new_addrs

	return addrs

def solution(lines, is_part_one):
	mem = {} # addr_loc: Int -> value List[Int]

	mask = '0' * 36
	for cmd_str in lines:
		cmd_str = cmd_str.rstrip("\n")
		cmd, _, val = cmd_str.split(" ")

		# The "mem[addr]" case
		if '[' in cmd:
			addr = int(cmd[cmd.index('[') + 1:cmd.index(']')])
			addr = str(int(addr)) # Validate `addr` contains only number
			if is_part_one:
				bin_val = convert_to_binary(val)
				masked_str_val = apply_mask(mask, bin_val, True)
				final_val = '0b' + ''.join(masked_str_val)

				mem[addr] = final_val
			else:
				bin_addr = convert_to_binary(addr)
				masked_str_addr = apply_mask(mask, bin_addr, False)
				addrs_to_write = get_all_addrs(masked_str_addr)

				for a in addrs_to_write:
					mem[a] = int(val)
		elif cmd == "mask":
			mask = val
		else:
			raise ValueError(f"Expected `mem[addr] = ...` or `mask = ...` but got: {cmd} = {val}")

	vals = None
	if is_part_one:
		vals = [int(val, 2) for val in mem.values()]
	else:
		vals = mem.values()

	return sum(vals)

file = open("14.txt")
lines = file.readlines()
file.close()

print("Solution for part 1: ", solution(lines, True))
print("Solution for part 2: ", solution(lines, False))