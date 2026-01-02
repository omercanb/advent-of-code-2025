def num_digits(n):
    return len(str(n))

def get_digits_in_range(n, i, j):
    return (n // 10**i) % 10**(j - i)


def part1():
    range_strs = open('input.txt').readline().split(',')
    ranges = []
    for r in range_strs:
        sep = r.find('-')
        start = int(r[:sep])
        finish = int(r[sep + 1:])
        ranges.append((start, finish))
    print(ranges)
    invalid_ids = []
    for r in ranges:
        for test_num in range(r[0], r[1] + 1):
            digits = num_digits(test_num)
            if digits % 2 != 0: continue
            if test_num // 10**(digits//2) == test_num % 10**(digits//2):
                invalid_ids.append(test_num)

    for id in invalid_ids:
        print(id)

    print(f'Results: {sum(invalid_ids)}')


def part2():
    range_strs = open('input.txt').readline().split(',')
    ranges = []
    for r in range_strs:
        sep = r.find('-')
        start = int(r[:sep])
        finish = int(r[sep + 1:])
        ranges.append((start, finish))
    print(ranges)
    invalid_ids = set()
    for r in ranges:
        for test_num in range(r[0], r[1] + 1):
            digits = num_digits(test_num) 
            for digits_to_repeat in range(1, digits // 2 + 1):
                # Check that number can fully repeat without being cut off
                if digits % digits_to_repeat != 0: continue
                repeating_digits = True
                for chunk_idx in range(0, digits // digits_to_repeat - 1):
                    digit_range_1 = (chunk_idx * digits_to_repeat, (chunk_idx + 1) * digits_to_repeat)
                    digit_range_2 = ((chunk_idx + 1) * digits_to_repeat, (chunk_idx + 2) * digits_to_repeat)
                    digits1 = get_digits_in_range(test_num, *digit_range_1)
                    digits2 = get_digits_in_range(test_num, *digit_range_2)
                    if digits1 != digits2:
                        repeating_digits = False
                        break
                if repeating_digits:
                    invalid_ids.add(test_num)

    for id in invalid_ids:
        print(id)

    print(f'Results: {sum(invalid_ids)}')

def part2v2():
    range_strs = open('input.txt').readline().split(',')
    ranges = []
    for r in range_strs:
        sep = r.find('-')
        start = int(r[:sep])
        finish = int(r[sep + 1:])
        ranges.append((start, finish))
    print(ranges)
    invalid_ids = []
    for r in ranges:
        for test_num in range(r[0], r[1] + 1):
            number_added = False
            if number_added: continue
            num_str = str(test_num)
            for digits_to_repeat in range(1, len(num_str) // 2 + 1):
                # Check that number can fully repeat without being cut off
                if len(num_str) % digits_to_repeat != 0: continue
                repeating_digits = True
                for i in range(0, len(num_str) // digits_to_repeat - 1):
                    chunk1 =  num_str[i * digits_to_repeat: (i + 1) * digits_to_repeat] 
                    chunk2 =  num_str[(i + 1) * digits_to_repeat: (i + 2) * digits_to_repeat]
                    if chunk1 != chunk2:
                        repeating_digits = False
                        break
                if repeating_digits:
                    invalid_ids.append(test_num)
                    number_added = True
                    break

    for id in invalid_ids: print(id)

    print(f'Results: {sum(invalid_ids)}')
#soln1: 1227775554
#soln2: 70187097315

part2v2()
