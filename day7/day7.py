from dataclasses import dataclass

def part1():
    # Find the coordinates of the start and the splitters 
    # Note: There is always one space between the splitter and the border to the left or right
    lines = iter(open('input.txt').read().splitlines())
    start_line = next(lines)
    start = start_line.index('S')
    assert start != -1
    splitters = []
    for y, line in enumerate(lines):
        if y % 2 == 1:
            splitters.append([])
        for x, c in enumerate(line):
            if c == '^':
                splitters[-1].append(x)
            assert c == '^' or c == '.'

    total_splits = 0
    cur_beams = [start]
    for cur_splitters in splitters:
        beam_idx = 0
        splitter_idx = 0
        new_beams = []
        while beam_idx < len(cur_beams) and splitter_idx < len(cur_splitters):
            splitter = cur_splitters[splitter_idx]
            beam = cur_beams[beam_idx]
            if splitter == beam:
                # Create new beams from splitter
                total_splits += 1
                left_beam = cur_splitters[splitter_idx] - 1
                right_beam = cur_splitters[splitter_idx] + 1
                # Check the last added beam to see if beams will overlap
                if len(new_beams) == 0 or new_beams[-1] != left_beam:
                    new_beams.append(left_beam)
                new_beams.append(right_beam)
                beam_idx += 1
                splitter_idx += 1
            elif beam < splitter:
                # Check the last added beam to see if beams will overlap
                if len(new_beams) == 0 or new_beams[-1] != beam:
                    new_beams.append(beam)
                beam_idx += 1
            else:
                splitter_idx += 1
        cur_beams = new_beams
    print(total_splits)

@dataclass
class Beam:
    pos: int
    num_ways: int


def part2():
    # Find the coordinates of the start and the splitters 
    # Note: There is always one space between the splitter and the border to the left or right
    lines = iter(open('input.txt').read().splitlines())
    start_line = next(lines)
    start = start_line.index('S')
    assert start != -1
    splitters = []
    for y, line in enumerate(lines):
        if y % 2 == 1:
            splitters.append([])
        for x, c in enumerate(line):
            if c == '^':
                splitters[-1].append(x)
            assert c == '^' or c == '.'

    # Beams are a tuple of their x coordinates and the total ways in which a beam can end up at that coordinate
    cur_beams = [Beam(start, 1)]
    for cur_splitters in splitters:
        beam_idx = 0
        splitter_idx = 0
        new_beams = []
        while beam_idx < len(cur_beams) and splitter_idx < len(cur_splitters):
            splitter = cur_splitters[splitter_idx]
            beam = cur_beams[beam_idx]
            if splitter == beam.pos:
                # Create new beams from splitter
                left_beam_pos = cur_splitters[splitter_idx] - 1
                right_beam_pos = cur_splitters[splitter_idx] + 1
                # Check the last added beam to see if beams will overlap
                if len(new_beams) == 0 or new_beams[-1].pos != left_beam_pos:
                    # If the beams don't overlap we can just append
                    new_beams.append(Beam(left_beam_pos, beam.num_ways))
                else:
                    # If the beams overlap we need to add the possibilities together
                    new_beams[-1] = Beam(left_beam_pos, new_beams[-1].num_ways + beam.num_ways)
                new_beams.append(Beam(right_beam_pos, beam.num_ways))
                beam_idx += 1
                splitter_idx += 1
            elif beam.pos < splitter:
                # Check the last added beam to see if beams will overlap
                if len(new_beams) == 0 or new_beams[-1].pos != beam.pos:
                    new_beams.append(Beam(beam.pos, beam.num_ways))
                else:
                    new_beams[-1] = Beam(beam.pos, beam.num_ways + new_beams[-1].num_ways)
                beam_idx += 1
            else:
                splitter_idx += 1
        cur_beams = new_beams
    print(cur_beams)
    print(sum([beam.num_ways for beam in cur_beams]))

part2()
