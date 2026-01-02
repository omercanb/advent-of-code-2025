cardinal_directions = [
    (-1, -1), (-1, 0), (-1, 1),
    ( 0, -1),          ( 0, 1),
    ( 1, -1), ( 1, 0), ( 1, 1),
]

def part1():
    lines = open('input.txt').read().splitlines()
    grid = [[True if col == '@' else False for col in row] for row in lines]

    max_adjacent_elements = 4
    count = 0

    x_max = len(grid)
    y_max = len(grid[0])

    for y, row in enumerate(grid):
        for x, item in enumerate(row):
            if not item:
                print(" ", end=" ")
                continue
            num_adjacent = 0
            for d_x, d_y in cardinal_directions:
                x_cur = x + d_x
                y_cur = y + d_y
                x_in_range = 0 <= x_cur < x_max
                y_in_range = 0 <= y_cur < y_max
                if x_in_range and y_in_range and grid[y_cur][x_cur]:
                    num_adjacent += 1
            print(num_adjacent, end=" ")
            if num_adjacent < max_adjacent_elements:
                count += 1
        print()
    print(count)


def part2():
    lines = open('input.txt').read().splitlines()
    grid = [[True if col == '@' else False for col in row] for row in lines]

    max_adjacent_elements = 4
    count = 0

    x_max = len(grid)
    y_max = len(grid[0])

    while True:
        any_item_selected = False
        for y, row in enumerate(grid):
            for x, item in enumerate(row):
                if not item:
                    continue
                num_adjacent = 0
                for d_x, d_y in cardinal_directions:
                    x_cur = x + d_x
                    y_cur = y + d_y
                    x_in_range = 0 <= x_cur < x_max
                    y_in_range = 0 <= y_cur < y_max
                    if x_in_range and y_in_range and grid[y_cur][x_cur]:
                        num_adjacent += 1
                if num_adjacent < max_adjacent_elements:
                    count += 1
                    grid[y][x] = False
                    any_item_selected = True
        if not any_item_selected:
            break
    print(count)


part2()
