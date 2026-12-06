def get_all_parents(graph, bag_name, seen_parents=set()):
    this_bag_parents = graph[bag_name]["parents"]
    worth_checking = this_bag_parents.difference(seen_parents)

    new_parents = set()
    for parent in worth_checking:
        parents_to_add = get_all_parents(
            graph, parent, seen_parents.union({parent}).union(new_parents)
        )
        new_parents = new_parents.union(parents_to_add)

    return seen_parents.union(worth_checking).union(new_parents)


def count_total_inside(graph, bag_name):
    total = 0

    for child in graph[bag_name]["children"]:
        bags_in_child = count_total_inside(graph, child["bag_name"])
        total += (bags_in_child + 1) * child["amt"]  # +1 for the child bag itself

    return total


def parse_new_rule(rule, graph: dict):
    first_space = rule.index(" ")
    second_space = rule.index(" ", first_space + 1)
    outer_bag_color = rule[0:second_space]
    children_list = []

    if "contain no" not in rule:  # IE if the bag contains sub-bags
        first_amt_idx = (
            rule.index("contain ") + 7 + 1  # The 8 letters in "contain" plus the space
        )
        post_first_amt_idx = rule.index(" ", first_amt_idx)
        first_amt = int(rule[first_amt_idx:post_first_amt_idx])

        first_space = rule.index(" ", post_first_amt_idx + 1)
        second_space = rule.index(" ", first_space + 1)
        first_contains = rule[post_first_amt_idx + 1 : second_space]

        children_list.append({"bag_name": first_contains, "amt": first_amt})
        if first_contains in graph:
            graph[first_contains]["parents"].add(outer_bag_color)
        else:
            graph[first_contains] = {
                "children": [],
                "parents": {outer_bag_color},
            }

        rest = rule[second_space:]
        while ", " in rest:  # There are multiple sub bags

            next_amt_idx = rest.index(", ") + 1 + 1  # The comma and the space
            post_next_amt_idx = rest.index(" ", next_amt_idx)
            next_amt = int(rest[next_amt_idx:post_next_amt_idx])

            first_space = rest.index(" ", post_next_amt_idx + 1)
            second_space = rest.index(" ", first_space + 1)
            next_contains = rest[post_next_amt_idx + 1 : second_space]

            children_list.append({"bag_name": next_contains, "amt": next_amt})

            if next_contains in graph:
                graph[next_contains]["parents"].add(outer_bag_color)
            else:
                graph[next_contains] = {
                    "children": [],
                    "parents": {outer_bag_color},
                }

            rest = rest[second_space:]

    if outer_bag_color in graph:
        graph[outer_bag_color]["children"] = (
            graph[outer_bag_color]["children"] + children_list
        )
    else:
        graph[outer_bag_color] = {
            "children": children_list,
            "parents": set(),  # All bags that reference it
        }

    return graph


def solution(lines, part=1):
    graph = {}
    for rule in lines:
        graph = parse_new_rule(rule, graph)

    result = (
        len(get_all_parents(graph, "shiny gold"))
        if part == 1
        else count_total_inside(graph, "shiny gold")
    )
    return result


file = open("inputs/7.txt")
lines = file.readlines()
file.close()

print("Solution for part 1: ", solution(lines, 1))
print("Solution for part 2: ", solution(lines, 2))
