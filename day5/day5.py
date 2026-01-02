def get_ranges_and_values(filename):
    ranges = []
    values = []
    lines = open(filename).read().splitlines()
    line_iter = iter(lines)
    # Create a line iterator so that we can continue from where the ranges end in the second loop
    for range_line in line_iter:
        if not range_line:
            # On empty line, move on to values
            break
        low_str, high_str = range_line.split('-')
        low, high = int(low_str), int(high_str)
        ranges.append((low, high))

    for value_line in line_iter:
        value = int(value_line)
        values.append(value)

    return ranges, values

def part1():
    ranges, values = get_ranges_and_values('input.txt')
    num_in_range = 0
    for value in values:
        for low, high in ranges:
            if low <= value <= high:
                num_in_range += 1
                break
    print(num_in_range)

def merge_ranges(ranges):
    if not ranges:
        return []
    ranges.sort()
    merged = []
    cur_low, cur_high = ranges[0]

    for i in range(1, len(ranges)):
        next_low, next_high = ranges[i]

        if next_low <= cur_high:
            cur_high = max(cur_high, next_high)
        else:
            merged.append((cur_low, cur_high))
            cur_low, cur_high = next_low, next_high
    merged.append((cur_low, cur_high))
    return merged

def part2():
    ranges, _ = get_ranges_and_values('input.txt')
    merged_ranges = merge_ranges(ranges)
    total = 0
    for low, high in merged_ranges:
        # Ranges are inclusive
        total += high - low + 1
    print(merged_ranges)
    print(total)

def part2exploration():
    ranges, _ = get_ranges_and_values('test.txt')
    total = 0
    for low, high in ranges:
        print(high - low)
        total += high - low
    print("Total")
    print(total)
    merges = merge_ranges(ranges)
    print(merges)
    
part2()

