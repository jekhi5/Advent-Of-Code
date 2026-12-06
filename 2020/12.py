class Posn:
    def __init__(self, east=0, north=0, dir=None):
        self.east = east
        self.north = north

        # An integer representing the ships position in degrees
        # East is 0 degrees; North: 90 degrees; West: 180; South: 270
        self.dir = dir

    def __str__(self):
        if self.dir is None:
            return f"East: {self.east} North: {self.north}"
        else:
            return f"East: {self.east} North: {self.north} Direction Angle: {self.dir}"

    def move(self, dist, move_dir=None, waypoint_pos=None):
        if waypoint_pos is not None:
            assert move_dir is None
            self.east += waypoint_pos.east * dist
            self.north += waypoint_pos.north * dist
            return

        if move_dir == None:  # The "F"(orward) case
            match self.dir:
                case 0:
                    self.east += dist
                case 90:
                    self.north += dist
                case 180:
                    self.east -= dist
                case 270:
                    self.north -= dist
                case _:
                    raise ValueError

            return

        match move_dir:
            case "N":
                self.north += dist
            case "S":
                self.north -= dist
            case "E":
                self.east += dist
            case "W":
                self.east -= dist
            case _:
                raise ValueError

    def turn(self, angle, dir):
        match dir:
            case "L":
                new_dir = (self.dir + angle) % 360
            case "R":
                new_dir = abs((self.dir - angle) % 360)
            case _:
                raise ValueError

        self.dir = new_dir


class WaypointPosn(Posn):
    def __init__(self, east=0, north=0):
        super().__init__(east, north)

    def __str__(self):
        return super().__str__()

    def shift(self, dist, dir):
        super().move(dist, dir)

    def rotate(self, angle_diff, is_clockwise_turn):
        angle_diff %= 360
        if angle_diff == 270:
            is_clockwise_turn = not is_clockwise_turn

        # 180 deg turn means just flip the sign of both
        if angle_diff == 180:
            self.east = -(self.east)
            self.north = -(self.north)
            return

        temp_east = self.east

        if is_clockwise_turn:
            self.east = self.north
            self.north = -(temp_east)
        else:
            self.east = -(self.north)
            self.north = temp_east


def solution(lines, is_part_one=True):
    cur_pos = Posn(0, 0, 0)
    cur_waypoint_pos = WaypointPosn(10, 1)

    for instr in lines:
        cmd = instr[0:1]
        dist = int(instr[1:])

        match cmd:
            case "N" | "E" | "S" | "W":
                if is_part_one:
                    cur_pos.move(dist, cmd)
                else:
                    cur_waypoint_pos.shift(dist, cmd)
            case "L" | "R":
                if is_part_one:
                    cur_pos.turn(dist, cmd)
                else:
                    cur_waypoint_pos.rotate(dist, cmd == "R")
            case "F":
                if is_part_one:
                    cur_pos.move(dist)
                else:
                    cur_pos.move(dist, waypoint_pos=cur_waypoint_pos)
            case _:
                raise ValueError

    return abs(cur_pos.east) + abs(cur_pos.north)


file = open("inputs/12.txt")
lines = file.readlines()
file.close()

print("Solution for part 1: ", solution(lines, True))
print("Solution for part 2: ", solution(lines, False))
