#!/usr/bin/env python3

PUZZLE_INPUT_FILE="input.txt"

def distance(current_pos, next_pos):
    waypoints = "roygbv"

    if current_pos == next_pos:
        d = len(waypoints)
    else:
        d = (waypoints.index(next_pos) - waypoints.index(current_pos) + len(waypoints) )% len(waypoints)

#    print(f"current: {current_pos} ({waypoints.index(current_pos)}), next: {next_pos} ({waypoints.index(next_pos)}), d: {d}")
    return d


def part1(robot_program):
    print(f"robot program: \"{robot_program}\"")
    travel_distance = 0
    current_pos = 'r'
    for next_pos in robot_program:
        travel_distance += distance(current_pos, next_pos)
        current_pos = next_pos
    return travel_distance

def part2(robot_program):
    waypoints = "rvbgyo"
    step_count = {}
    for step in robot_program:
        if not step in step_count:
            step_count[step] = 0
        step_count[step] += 1
#    print(step_count)

    rearranged = ""
    for step in waypoints:
        if step in step_count:
            rearranged += step * step_count[step]

    return part1(rearranged)


def test():
    testcases = [("obbvb", 16), ("roygbv", 11), ("vbgyor", 30), ("vvvvvv", 35)]

    for test_value, result_value in testcases:
        assert part1(test_value) == result_value


    testcases =[("rybryb", 32), ("vrvbvg", 33), ("groovyyoyo", 55), ("roygbvroygbvroygbv", 103)]
    for test_value, result_value in testcases:
        assert part2(test_value) == result_value

    print("All Tests passed.")

def main():
    with open("input.txt") as file:
        lines = [line.rstrip() for line in file]

    part1_result = part1(lines[0])
    print(f"part1 robot travel distance: {part1_result}")

    part2_result = part2(lines[0])
    print(f"part2 robot travel distance: {part2_result}")
    


if __name__ == "__main__":
    test()
    main()
