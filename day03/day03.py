#!/usr/bin/env python3

def hamming_squares(x, y, size):
    for d in range(size):
        corners = [(x, y), (x+size-d, y+d), (x+size-d-d, y+size+d-d), (x-d, y+size-d)]
        yield corners

def is_tree_by_corners(forrest, corners):
    return all([forrest[cy][cx] == '#' for cx, cy in corners])


def is_tree_square(forrest, x, y, size):
    corners = [(x, y), (x+size, y), (x+size, y+size), (x, y+size)]
    if x+size >= len(forrest):
        return False
    if y+size >= len(forrest):
        return False
#    print(f"SQ: ({x},{y},{size}): {[forrest[cy][cx]  for cx, cy in corners]}")
    return all([forrest[cy][cx] == '#' for cx, cy in corners])


def part1(forrest):
    max_square_size = len(forrest)
    square_count = 0
    for row in range(len(forrest)):
        for col in range(len(forrest[row])):
            for square_size in range(1, max_square_size):
                if is_tree_square(forrest, col, row, square_size):
                    square_count += 1

    print(f"Forrest: {forrest}, Count: {square_count}")
    return square_count

def part2(forrest):
    max_square_size = len(forrest)
    square_count = 0
    for square_size in range(1, max_square_size):
       for row in range(len(forrest)):
           if row + square_size >= len(forrest):
               continue
           for col in range(len(forrest[row])):

               for corners in hamming_squares(col, row, square_size):
                   if any([cx < 0 or cy < 0 for cx, cy in corners]):
                       continue
                   if any([cy >= len(forrest) for _, cy in corners]):
                       continue
                   if any([cx >= len(forrest[cy]) for cx, cy in corners]):
                       continue

                   if is_tree_by_corners(forrest, corners):
                       square_count += 1

    print(f"Forrest: {forrest}, Count: {square_count}")
    return square_count


def test():
    print("TESTCASES PART 1")
    cases = [
            (["#...#",".....",".....",".....","#...#"],1),
            ([".#..#",".....",".....",".#..#","....."],1),
            ([".....",".....",".##..",".##..","....."],1),
            (["#.###",".##.#","##.##",".#.#.",".##.#"],1),
            (["#..#",".##.",".##.","#..#"],2),
            (["#...#",".....","..#.#",".....","#.#.#"],2),
            (["#...#..",".......","..#...#",".......","#...#..",".......","..#...#"],2),
            ([".##..",".##.#",".....","#.##.","..##."],2),
            (["#.#.#",".....","#.#.#",".....","#.#.#"],5),
            (["#####","#####","#####","#####","#####"],30),
            ]

    for testinput, testresult in cases:
        assert part1(testinput) == testresult

    print("\nTESTCASES PART 2")
    cases = [
            (["#...#",".....",".....",".....","#...#"],1),
            ([".#...","....#",".....","#....","...#."],1),
            (["..#..",".....","#...#",".....","..#.."],1),
            (["....#..",".......","#......",".......","......#",".......","..#...."],1),
            (["#..#..#",".......",".......","#..#..#",".......",".......","#..#..#"],6),
            (["..#....","....#..",".#....#","...#...","#....#.","..#....","....#.."],6),
            (["#.###",".##.#","##.##",".#.#.",".##.#"],5),
            (["#######","#######","#######","#######","#######","#######","#######"],196),
            ]

    for testinput, testresult in cases:
        print(f"===========================\nstart test input: {testinput}")
        assert part2(testinput) == testresult

def main(forrest):
    square_count = part1(forrest)
    print(f"The map contains {square_count} squares.")

    square_count = part2(forrest)
    print(f"The map contains {square_count} rotated squares.")

if __name__ == "__main__":

    test()

    with open("input.txt") as file:
        lines = [line.rstrip() for line in file]

 
    main(lines)
