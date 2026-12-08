from functools import reduce

MAX_LENGTH = 4
MAX_PRESSES = 3


class op:
    def __init__(self, op, max_length=None, val=None, additional_val=None):
        self.op = op
        self.max_length = max_length
        self.val = int(val) if val is not None else None
        self.additional_val = (
            int(additional_val) if additional_val is not None else None
        )

    def perform(self, arg):
        match self.op:
            case "append":
                assert self.val is not None, f"self.val cannot be None for `append` op!"

                result = arg + str(self.val)
                should_truncate = self.max_length and len(result) > self.max_length
                return arg if should_truncate else result
            case "mul":
                assert self.val is not None, f"self.val cannot be None for `mul` op!"

                result = str(int(arg) * self.val)
                should_truncate = self.max_length and len(result) > self.max_length
                return arg if should_truncate else result
            case "div":
                assert self.val is not None, f"self.val cannot be None for `div` op!"

                return str(int(arg) // self.val)
            case "transform":
                assert (
                    self.val is not None
                ), f"self.val cannot be None for `transform` op!"
                assert (
                    self.additional_val is not None
                ), f"self.additional_val cannot be None for `transform` op!"

                new_str = ""
                str_val1 = str(self.val)
                str_val2 = str(self.additional_val)
                for c in arg:
                    if c == str_val1:
                        new_str += str_val2
                    else:
                        new_str += c

                return new_str
            case "oct":
                result = str(oct(int(arg)))[2:]  # Remove leading `0o`
                should_truncate = self.max_length and len(result) > self.max_length
                return arg if should_truncate else result
            case "bksp":
                if len(arg) == 1:
                    return "0"
                else:
                    return arg[: len(arg) - 1]

    def __str__(self):
        return f"{self.op=} | {self.val=} | {self.additional_val=}"


def convert_to_op(instr, set_max_length):
    if instr == "oct" or instr == "bksp":
        return op(instr, max_length=(MAX_LENGTH if set_max_length else None))

    if "->" in instr:
        val1 = instr[: instr.index("-")]
        val2 = instr[instr.index(">") + 1 :]
        return op("transform", val=val1, additional_val=val2)

    if "*" in instr:
        return op(
            "mul", max_length=(MAX_LENGTH if set_max_length else None), val=instr[1:]
        )

    if "/" in instr:
        return op("div", val=instr[1:])

    return op("append", max_length=(MAX_LENGTH if set_max_length else None), val=instr)


def solution(instrs, is_part_one):
    ops = [convert_to_op(instr, not is_part_one) for instr in instrs]

    results = {0: set("0")}  # Number of button presses -> all possible results
    cur_num_presses = 0
    while (
        # For part one, just iterate the max number of presses
        (is_part_one and (cur_num_presses < MAX_PRESSES))
        or
        # For part 2, iterate until pressing all buttons on all possible previous iterations
        # yields no difference in results
        (
            not is_part_one
            and (
                cur_num_presses == 0
                or (
                    results[cur_num_presses].difference(results[cur_num_presses - 1])
                    != set()
                )
            )
        )
    ):

        cur_num_presses += 1
        new_results = set()
        for op in ops:
            for elem in results[cur_num_presses - 1]:
                new_results.add(op.perform(elem))

        results[cur_num_presses] = new_results

    all_results = reduce(set.union, results.values(), set())
    all_int_results = {int(r) for r in all_results}
    return sum(all_int_results)


file = open("inputs/5.txt")
instrs = file.read().split(" ")
instrs = [i.strip("[]\n") for i in instrs if i != "\n"]
file.close()

print("Solution for part 1: ", solution(instrs, True))
print("Solution for part 2: ", solution(instrs, False))
