def solution(lines, is_part_one=True):
    arrival_time = int(lines[0])
    bus_ids = [int(id) for id in lines[1].split(",") if id != "x"]

    # The trip number each bus will be on for its first trip _after_ your arrival
    trip_number_post_arrival = []
    for id in bus_ids:
        total_trip_count_post_arrival = None
        if arrival_time % id == 0:
            return id * 0  # You'll get on a bus immediately upon arrival
        trip_number_post_arrival.append(int(arrival_time / id) + 1)

    time_earliest_dep = [
        (id * trip_num) for id, trip_num in zip(bus_ids, trip_number_post_arrival)
    ]

    earliest_bus_idx = time_earliest_dep.index(min(time_earliest_dep))
    assert time_earliest_dep[earliest_bus_idx] > arrival_time

    return bus_ids[earliest_bus_idx] * (
        time_earliest_dep[earliest_bus_idx] - arrival_time
    )


# def solution(lines, is_part_one=True):
#     arrival_time = int(lines[0])
#     bus_ids = [int(id) for id in lines[1].split(",") if id != "x"]

#     # The trip number each bus will be on for its first trip _after_ your arrival
#     trip_number_post_arrival = []
#     for id in bus_ids:
#         total_trip_count_post_arrival = None
#         if arrival_time % id == 0:
#             return id * 0  # You'll get on a bus immediately upon arrival
#         trip_number_post_arrival.append(int(arrival_time / id) + 1)

#     time_earliest_dep = [
#         (id * trip_num) for id, trip_num in zip(bus_ids, trip_number_post_arrival)
#     ]

#     earliest_bus_idx = time_earliest_dep.index(min(time_earliest_dep))
#     assert time_earliest_dep[earliest_bus_idx] > arrival_time

#     return bus_ids[earliest_bus_idx] * (
#         time_earliest_dep[earliest_bus_idx] - arrival_time
#     )


file = open("inputs/13.txt")
lines = file.readlines()
file.close()

print("Solution for part 1: ", solution(lines, True))
# print("Solution for part 2: ", solution(lines, False))
