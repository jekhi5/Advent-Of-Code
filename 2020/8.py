def run(instrs, track_idxs=False):
    nop_idxs = []
    jmp_idxs = []

    acc = 0
    idx = 0
    cur_instr = instrs[idx]
    while not cur_instr[2]:
        match cur_instr[0]:
            case "acc":
                acc += cur_instr[1]
            case "jmp":
                jmp_idxs.append(idx)
                idx += cur_instr[1] - 1
            case "nop":
                nop_idxs.append(idx)

        idx += 1
        cur_instr[2] = True
        if idx == len(instrs):
            break
        cur_instr = instrs[idx]

    if track_idxs:
        return (acc, nop_idxs, jmp_idxs, idx == len(instrs))
    else:
        return (acc, idx == len(instrs))


def solution(lines, part=1):
    instrs = []
    for line in lines:
        instr, amt = line.split(" ")
        amt = int(amt[1:]) if amt[0] == "+" else -int(amt[1:])
        instrs.append([instr, amt, False])

    acc, nop_idxs, jmp_idxs, terminated = run(instrs, track_idxs=True)

    if part == 1:
        return acc

    acc = 0
    idx = 0
    cur_list = nop_idxs
    cur_instr_to_change = "nop"
    while not terminated:
        instrs = [[instr[0], instr[1], False] for instr in instrs]

        if idx >= len(cur_list):
            cur_list = jmp_idxs
            cur_instr_to_change = "jmp"
            idx = 0

        instr_to_change_idx = cur_list[idx]

        new_instr = "jmp" if cur_instr_to_change == "nop" else "nop"
        instrs[instr_to_change_idx][0] = new_instr

        acc, terminated = run(instrs)

        instrs[instr_to_change_idx][0] = (
            "nop" if cur_instr_to_change == "nop" else "jmp"
        )
        idx += 1

    return acc


file = open("inputs/8.txt")
lines = file.readlines()
file.close()

print("Solution for part 1: ", solution(lines, 1))
print("Solution for part 2: ", solution(lines, 2))
