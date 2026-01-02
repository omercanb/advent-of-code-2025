from math import copysign, fmod
def part1():
    lines = open('input.txt').readlines()
    rotation = 50
    base = 100
    num_zeros = 0
    for line in lines:
        direction, amount = line[0], int(line[1:])
        if direction == 'L':
            rotation -= amount
        elif direction == 'R':
            rotation += amount
        else:
            raise Exception("nuh uh")
        rotation = rotation % base
        if rotation == 0:
            num_zeros += 1
        print(rotation, num_zeros)
    print(f'Result: {num_zeros}')

def part2():
    lines = open('input.txt').readlines()
    rotation = 50
    base = 100
    num_zero_passes = 0
    for line in lines:
        direction, change = line[0], int(line[1:])
        num_zero_passes += change // base
        if direction == 'L':
            if rotation - change <= 0 and rotation != 0:
                num_zero_passes += 1
            rotation -= change
        elif direction == 'R':
            if rotation + change >= base:
                num_zero_passes += 1
            rotation += change
        else:
            raise Exception("nuh uh")
        rotation = rotation % base
        print(rotation, num_zero_passes)
    print(f'Result: {num_zero_passes}')


def part2v2():
    lines = open('input.txt').readlines()
    rotation = 50
    base = 100
    num_zero_passes = 0
    for line in lines:
        direction = line[0]
        change = int(line[1:]) if direction == 'R' else -int(line[1:])
        num_zero_passes += abs(change) // base
        change = fmod(change, base)
        if rotation != 0 and (rotation + change <= 0 or rotation + change >= base):
            num_zero_passes += 1
        rotation += change
        rotation = rotation % base
        print(rotation, num_zero_passes)
    print(f'Result: {num_zero_passes}')



part2()
part2v2()
#soln1: 984
#soln2: 5657
