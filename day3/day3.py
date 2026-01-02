def part1():
    lines = open('input.txt').read().splitlines()
    total_joltage = 0
    for line in lines:
        max_joltage = 0
        for i in range(len(line)):
            digit1 = int(line[i])
            for j in range(i + 1, len(line)):
                digit2 = int(line[j])
                current_joltage = 10*digit1 + digit2
                if current_joltage > max_joltage:
                    max_joltage = current_joltage
        print(line, max_joltage)
        total_joltage += max_joltage
    print(total_joltage)

def part2():
    lines = open('input.txt').read().splitlines()
    total_joltage = 0
    for line in lines:
        max_joltage = largest_12_digit_subsequence(int(line))
        print(line, max_joltage)
        total_joltage += max_joltage
    print(total_joltage)

def part2v2():
    lines = open('largeinput.txt').read().splitlines()
    total_joltage = 0
    for line in lines:
        max_joltage = better_largest_12_digit_subsequence(int(line))
        print(line, max_joltage)
        total_joltage += max_joltage
    print(total_joltage)

def even_better_largest_12_digit_subsequence(number):
    # We will return to this
    k = 12
    stack = []
    s = str(number)
    for i in range(len(s)):
        digit = s[i]
        remaining_length_of_number = len(s) - i
        remaining_solutions_to_complete_stack = k - len(stack)
        stack_idx_to_replace = 100000000000000000000000000000000000000000
        if remaining_length_of_number > remaining_solutions_to_complete_stack:
            # we can add
            pass
        else:
            # not
            pass
    pass

def better_largest_12_digit_subsequence(number):
    # We search for an optimal solution using the property that an optimal solution containts optimal solutions of smaller sizes
    # We search for the solution starting from a solution ending at the 12th digit, at each step we increase the end index
    # The optimal solution is composed of the max of optimal solutions of one smaller size with one digit removed and a new digit appended to the end
    # This solution is O(len(number) * k), where k is 12
    k = 12
    s = str(number)
    # Optimal always has size 12
    optimal = s[:k]
    for length in range(k + 1, len(s) + 1):
        new_optimal = optimal
        new_digit = s[length - 1]
        # Maybe we can select this greedily
        for digit_to_remove_idx in range(len(optimal)):
            solution = optimal[:digit_to_remove_idx] + optimal[digit_to_remove_idx + 1:] + new_digit
            if int(solution) > int(new_optimal):
                new_optimal = solution
        optimal = new_optimal
    return int(optimal)


def largest_12_digit_subsequence(number):
    # Find the optimal solutions in range 1 to n using a dp approach
    # Iterate over solutions of length starting from 12
    # As you grow the solutions the optimal solution becomes iterating over the digits and removing them, choosing the largest solution
    # This is actaully also a greedy approach
    s = str(number)
    optimal_solutions = {12: s[:12]}
    for length in range(12 + 1, len(s) + 1):
        # When the solution grows we use the new digit, 
        # Solutions are one digit of the existing solution removed and the new digit appended to the end
        # We choose the largest of these solutions
        optimal_solutions[length] = optimal_solutions[length - 1]
        new_digit = s[length - 1]
        for digit_to_remove_idx in range(len(optimal_solutions[length - 1])):
            prev_optimal = optimal_solutions[length - 1]
            solution = prev_optimal[:digit_to_remove_idx] + prev_optimal[digit_to_remove_idx + 1:] + new_digit
            if int(solution) > int(optimal_solutions[length]):
                optimal_solutions[length] = solution
    return int(optimal_solutions[len(s)])


n = 234234234234278
print(n, better_largest_12_digit_subsequence(n))

part2v2()
