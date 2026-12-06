def can_connect(this_adapter, next_adapter):
	assert next_adapter > this_adapter
	return next_adapter - this_adapter <= 3 and next_adapter - this_adapter >= 1


def build_graph(lines):
	connector_graph = {}

	# for loop range is 0th to second to last (IE all but the deivce)
	for idx, this_adptr in enumerate(lines[0:-1]): 
		connections = [lines[idx + 1]] # Can always connect to neighbor by def

		for next_adapter in lines[idx + 2:idx + 4]:
			if can_connect(this_adptr, next_adapter):
				connections.append(next_adapter)
	
		connector_graph[this_adptr] = {
			"conns": connections,
			"paths_from_here": None
			}

	connector_graph[max(lines)] = {
		"conns": [], # Device has no downstream connections
		}

	return connector_graph
	

def count_all_paths(graph, cur_node, target):
	"""
	graph: a dictionary of structure: {int: {"conns": List[int], "paths_from_here": None | int}}
	cur_node: a node in the graph
	target: the target node in the graph

	Returns the number of discrete paths through the graph
	"""
	if cur_node == target:
		return 1

	paths_from_here = graph[cur_node]["paths_from_here"]

	if paths_from_here is not None:
		return paths_from_here

	conns = graph[cur_node]["conns"]
	total_paths = 0
	for conn in conns:
		paths_from_conn = graph[cur_node]["paths_from_here"]

		if paths_from_conn is not None:
			total_paths += paths_from_conn
		else:
			total_paths += count_all_paths(graph, conn, target)

	graph[cur_node]["paths_from_here"] = total_paths

	return total_paths


def solution(lines, is_part_one=True):
	lines = [int(num) for num in lines]
	device = max(lines) + 3 # The device
	lines.insert(0, 0) # The charger
	lines.append(device) 

	lines.sort()

	if is_part_one:
		nums_1 = lines[0:len(lines) - 1]
		nums_2 = lines[1:]

		tups = list(zip(nums_1, nums_2))

		result = [tup[1] - tup[0] for tup in tups]

		results_1 = [r for r in result if r == 1]
		one_count = len(results_1)
		three_count = len(result) - len(results_1) # results_3 would just be the difference
		return one_count * three_count
	else:
		graph = build_graph(lines)

		total_paths = count_all_paths(graph, 0, device)

		return total_paths


file = open("10.txt")
lines = file.readlines()
file.close()

print("Solution for part 1: ", solution(lines, True))
print("Solution for part 2: ", solution(lines, False))