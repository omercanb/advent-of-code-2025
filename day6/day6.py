from itertools import groupby
# Operations
MULT = '*'
ADD = '+'

def part1():
    lines = open('input.txt').read().splitlines()
    problems = []
    operators = []
    on_first_line = True
    for line in lines:
        elements = list(filter(lambda x: x, line.split(' ')))
        print(elements)

        if on_first_line:
            for element in elements:
                problems.append([int(element)])
            on_first_line = False
            continue

        if not elements[0].isnumeric():
            for operator in elements:
                operators.append(operator)
            break

        for problem, element in zip(problems, elements):
            problem.append(int(element))
    print(problems)
    print(operators)

    total = 0
    for numbers, operator in zip(problems, operators):
        if operator == MULT:
            accumulator = 1
            for number in numbers:
                accumulator *= number
        elif operator == ADD:
            accumulator = 0
            for number in numbers:
                accumulator += number
        else:
            assert(False)
        total += accumulator

    print(total)
        
def part2():
    lines = open('input.txt').read().splitlines()
    num_lines = len(lines)
    grid = ["" for _ in range(len(lines[0]))]
    operators = []
    for i, line in enumerate(lines):
        # Each block is a list of strings
        # We append to strings to create the numbers
        # Each column is represented as a string in the grid
        # Empty columns end up being empty strings in the grid, they are filtered out later
        if i == num_lines - 1:
            operators = list(filter(lambda c: c, line.split(' ')))
            break

        for j, c in enumerate(line):
            if c != ' ':
                grid[j] += c
    problems = [[]]
    for column in grid:
        if column == '':
            problems.append([])
        else:
            problems[-1].append(int(column))

    total = 0
    for numbers, operator in zip(problems, operators):
        if operator == MULT:
            accumulator = 1
            for number in numbers:
                accumulator *= number
        elif operator == ADD:
            accumulator = 0
            for number in numbers:
                accumulator += number
        else:
            assert(False)
        total += accumulator

    print(total)



part2()



