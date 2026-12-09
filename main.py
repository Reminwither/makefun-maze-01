"""Solve every maze in the contest input file."""
import os


# Translate the padded grid to walls (0) and unvisited open cells (1).
CELL_STATES = bytes(int(cell in b".SE") for cell in range(256))


def shortest_path(cells, start, end, stride):
    """Expand one complete layer at a time from the smaller frontier."""
    frontier = [start]
    opposite = [end]
    side, other_side = 2, 3
    cells[start] = side
    cells[end] = other_side
    distance = 0
    offsets = (-1, 1, -stride, stride)

    while frontier:
        # Before this layer the two visited regions are disjoint. A meeting
        # extends their combined depth by one, the shortest possible distance.
        distance += 1
        next_frontier = []
        for cell in frontier:
            for offset in offsets:
                neighbor = cell + offset
                state = cells[neighbor]
                if state == 1:
                    cells[neighbor] = side
                    next_frontier.append(neighbor)
                elif state == other_side:
                    return distance

        if not next_frontier:
            return -1
        frontier = next_frontier
        if len(frontier) >= len(opposite):
            frontier, opposite = opposite, frontier
            side, other_side = other_side, side


def main():
    input_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    filename = next(name for name in os.listdir(input_dir) if name.endswith(".in"))
    with open(os.path.join(input_dir, filename), "rb") as source:
        lines = source.read().splitlines()

    answers = []
    index = 1
    for _ in range(int(lines[0])):
        rows, columns = map(int, lines[index].split())
        stride = columns + 2
        first_row = index + 1
        index = first_row + rows

        # Each separator supplies the right wall of one row and the left
        # wall of the next. The caps also supply the first and last side walls.
        cap = b"#" * (stride + 1)
        padded = cap + b"##".join(lines[first_row:index]) + cap
        start = padded.index(b"S")
        end = padded.index(b"E")
        cells = bytearray(padded.translate(CELL_STATES))
        answers.append(str(shortest_path(cells, start, end, stride)))

    output_name = filename[:-3] + ".out"
    with open(os.path.join(output_dir, output_name), "w", encoding="ascii", newline="\n") as destination:
        destination.write("\n".join(answers) + "\n")


if __name__ == "__main__":
    main()
