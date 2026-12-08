# Find the shortest repeating substring
# Begin with the first char and incrementally
# expand the substring you're testing until it matches
# the whole way through (can be cut off at end).

# If a char is a wildcard, it should take the place of
# the first char it comes in contact with that is non-wild. IE:
# For, `o??v???y`, a substring being tested could initially be
# `o_` where "_" is the wildcard. When checking it's reproducibility
# you'd compare it first to index 0, 1: `o_`, pass; then indices 2, 3:
# `_v`, aha! Also a pass, but now the "_" in the substring being tested
# should be replaced with the letter `v` as that's what it was required
# to be at the first spot. If it later is unmatchable to another letter,
# then the substring being testing is not the proper length and should be
# discarded.

# If a substring makes it all the way through the string, it's a match and
# the len should be counted. Beginning with a substring of 1 and only growing
# on failure ensures that the the first substring reported is the shortest.


def fill_wildcards(substr, target_seg):
    for i, c in enumerate(substr):
        if c == "?":
            new_substr = substr[0:i] + target_seg[i]
            if i < len(substr) - 1:
                new_substr += substr[i + 1 :]

            substr = new_substr

    return substr


def is_repeating(substr, target_str):
    assert len(substr) <= len(target_str), f"{substr=} | {target_str=}"

    prior_idx = 0

    # Iterate over target str by chunks the size of substr
    for cur_idx in range(len(substr), len(target_str) + 1, len(substr)):
        target_seg = target_str[prior_idx:cur_idx]
        if "?" in substr:
            substr = fill_wildcards(substr, target_seg)

        # Important to backfill wildcards in the substr with what we may have
        # filled in earlier. IE: if a substr initially was `??y`, and an earlier
        # target segment caused one wild to be filled to `o?y`, a later comparison
        # of substr `o?y` against the target_seg `??y` wll fail
        if substr != fill_wildcards(target_seg, substr):
            return False

        prior_idx = cur_idx

    # Get last partial segment if len(substr) isn't factor of len(target_str)
    if prior_idx < len(target_str):
        target_seg = target_str[prior_idx:]
        substr_seg = substr[: len(target_seg)]

        if "?" in substr_seg:
            substr_seg = fill_wildcards(substr_seg, target_seg)

        if substr_seg != fill_wildcards(target_seg, substr_seg):
            return False
        substr = substr_seg + substr[len(target_seg) :]

    return True


def find_shortest_substr(string):
    num_wilds = 0
    cur_substr = ""

    for c in string:
        cur_substr += c
        if is_repeating(cur_substr, string):
            return cur_substr


def solution(lines, is_part_one):
    result = 0
    single_line = ""
    for line in lines:
        if is_part_one:
            substr = find_shortest_substr(line)
            result += len(substr)
        else:
            single_line += line

    if not is_part_one:
        substr = find_shortest_substr(single_line)
        result = len(substr)

    return result


file = open("inputs/4.txt")
lines = file.readlines()
lines = [l.strip("\n") for l in lines if l != "\n"]
file.close()

print("Solution for part 1: ", solution(lines, True))
print("Solution for part 2: ", solution(lines, False))
