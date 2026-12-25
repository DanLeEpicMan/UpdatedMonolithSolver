import argparse
from heapq import nsmallest
from pathlib import Path
import subprocess
import sys

import numpy as np


# Python versions before 3.10 lack int.bit_count.
bit_count = getattr(int, "bit_count", lambda mask: bin(mask).count("1"))


class Board:
    """Each color occupies one integer bit mask, with bits in row-major order."""

    def __init__(self, state):
        height, self.width = state.shape
        self.size = state.size
        left = sum(1 << i for i in range(0, self.size, self.width))
        self.left = left
        self.right = left << (self.width - 1)
        colors = [0] * 4
        for i, value in enumerate(state.flat):
            if value:
                colors[int(value) - 1] |= 1 << i
        self.start = tuple(colors)

    def neighbors(self, mask):
        # Vertical overflow is harmless because callers intersect with live tiles.
        return ((mask & ~self.left) >> 1 | (mask & ~self.right) << 1 |
                mask >> self.width | mask << self.width)

    def groups(self, colors):
        for color in colors:
            pending = color & self.neighbors(color)
            while pending:
                first = pending & -pending
                group = first
                while True:
                    border = self.neighbors(group) & ~group
                    more = border & color
                    if not more:
                        break
                    group |= more
                pending &= ~group
                yield divmod(first.bit_length() - 1, self.width), group, border

    @staticmethod
    def move(colors, group, border):
        keep = ~(group | border)
        return tuple((color & keep) | (colors[i - 1] & border)
                     for i, color in enumerate(colors))

    def score(self, colors):
        live = colors[0] | colors[1] | colors[2] | colors[3]
        remaining = bit_count(live)
        matched = 0
        for color in colors:
            matched |= color & self.neighbors(color)
        singles = live ^ matched
        isolated = singles & ~self.neighbors(live)
        # Reward connected boards where later clicks can still change colors.
        horizontal = (live >> 1) & live & ~self.right
        vertical = (live >> self.width) & live
        edges = bit_count(horizontal) + bit_count(vertical)
        score = 3 * remaining + 5 * bit_count(singles) + 15 * bit_count(isolated) - edges
        return score, remaining

    def decode(self, colors):
        state = np.zeros(self.size, dtype=np.uint8)
        for value, mask in enumerate(colors, 1):
            while mask:
                bit = mask & -mask
                state[bit.bit_length() - 1] = value
                mask ^= bit
        return state.reshape(-1, self.width)


def solve(state, target=100, max_states=50_000, verbose=False):
    """Beam search. Count each scored successor, deduplicating within each layer."""
    board = Board(state)
    start = board.start
    best = (start, None, None)
    remaining = board.score(start)[1]
    explored = 0

    def clearance():
        return 100 * (board.size - remaining) / board.size

    def finished():
        return explored >= max_states or clearance() >= target

    if verbose:
        print("Press Ctrl+C to stop early and use the best solution found.")
    try:
        # Finish a greedy pass first, then widen the beam while budget remains.
        width = 1
        while not finished():
            frontier = [(start, None, None)]
            pruned = False
            while frontier and not finished():
                candidates = {}
                for node in frontier:
                    for action, group, border in board.groups(node[0]):
                        child = board.move(node[0], group, border)
                        if child in candidates:
                            continue
                        explored += 1
                        priority, count = board.score(child)
                        successor = (child, node, action)
                        candidates[child] = (priority, explored, successor)
                        if count < remaining:
                            best, remaining = successor, count
                        if finished():
                            break
                    if finished():
                        break
                pruned |= len(candidates) > width
                frontier = [item[2] for item in nsmallest(width, candidates.values())]
            if not pruned:
                break
            width *= 4
    except KeyboardInterrupt:
        pass

    actions = []
    states = []
    while best is not None:
        colors, best, action = best
        states.append(board.decode(colors))
        if action is not None:
            actions.append(action)
    exceeded = explored >= max_states and clearance() < target
    return actions[::-1], states[::-1], explored, clearance(), int(exceeded)


def output_image(solution, states, height, width):
    from PIL import Image, ImageDraw

    folder = Path("solutions")
    folder.mkdir(exist_ok=True)
    for old in folder.glob("step*.png"):
        if old.stem[4:].isdigit():
            old.unlink()

    sprites = []
    for value in range(5):
        with Image.open(f"sprites/{value}.png") as sprite:
            sprites.append(sprite.convert("RGBA"))
    size = sprites[1].width
    image = Image.new("RGBA", (width * size, height * size))
    draw = ImageDraw.Draw(image)
    for step, state in enumerate(states):
        for (row, col), value in np.ndenumerate(state):
            image.paste(sprites[int(value)], (col * size, row * size))
        if step < len(solution):
            row, col = solution[step]
            box = (col * size, row * size, (col + 1) * size, (row + 1) * size)
            gold = (199, 138, 14)
            for thickness, color in [(4, gold), (3, (197, 190, 0)), (1, gold)]:
                draw.rectangle(box, outline=color, width=thickness)
        image.save(folder / f"step{step}.png")


def THM(filename="out", target=100, max_states=50_000, print_output=2):
    path = Path(filename)
    if path.suffix != ".csv":
        path = Path("boards") / (str(path) + ".csv")
    elif not path.exists() and path.parent == Path("."):
        path = Path("boards") / path
    state = np.loadtxt(path, delimiter=",", ndmin=2)
    if not state.size or not np.isin(state, range(5)).all():
        raise ValueError(f"{path} must contain integers between 0 and 4.")
    result = solve(state, target, max_states, bool(print_output))
    actions, states, explored, cleared, exceeded = result
    if print_output:
        print(f"The best solution cleared {cleared:.2f}% of the board after exploring "
              f"{explored} states, using {len(actions)} steps:\n {actions}")
    if print_output == 1:
        for state in states:
            print()
            print(state)
        if exceeded:
            print("Reached the search limit.")
    elif print_output == 2:
        print("Printing solution...")
        output_image(actions, states, *state.shape)
        print("The best determined solution can be found in the 'solutions' folder")
        if sys.platform == "win32":
            subprocess.Popen(f'explorer /select,"{Path("solutions/step0.png").resolve()}"')
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("filename", nargs="?", default="out")
    parser.add_argument("target", type=int, nargs="?", default=100)
    parser.add_argument("max_states", type=int, nargs="?", default=50_000)
    parser.add_argument("print_output", type=int, nargs="?", default=2, choices=range(3))
    args = parser.parse_args()
    if args.target < 0 or args.max_states < 0:
        parser.error("Target and maximum states must be nonnegative.")
    args.target = min(args.target, 100)
    try:
        THM(**vars(args))
    except (OSError, ValueError) as error:
        parser.error(str(error))
