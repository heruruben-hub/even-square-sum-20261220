"""Sum of squares of the even integers on the input line.

Reads the single file in MAKEFUN_INPUT_DIR (fallback /input) and writes
the answer to the same-named .out file in MAKEFUN_OUTPUT_DIR
(fallback /output).
"""

import os
import sys

# Inputs may hold 1,000-digit integers; the answer stays under ~2,006
# digits, but raise the conversion cap well past both to be safe.
sys.set_int_max_str_digits(100000)

# ASCII codes of the even final digits: '0', '2', '4', '6', '8'.
EVEN_LAST = frozenset((48, 50, 52, 54, 56))


def solve(data):
    total = 0
    even_last = EVEN_LAST
    # Squares of long even tokens are cached: a repeated huge value then
    # costs one dict lookup instead of a fresh parse and multiply.
    # Short tokens skip the cache, where parsing is already cheaper.
    cache = {}
    # Splitting bytes avoids decoding; parity comes from the last byte,
    # so odd integers (however large) never go through int() at all.
    for token in data.split():
        if token[-1] in even_last:
            if len(token) > 18:
                square = cache.get(token)
                if square is None:
                    value = int(token)
                    square = value * value
                    cache[token] = square
                total += square
            else:
                value = int(token)
                total += value * value
    return total


def main():
    input_dir = os.environ.get("MAKEFUN_INPUT_DIR") or "/input"
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"

    names = sorted(os.listdir(input_dir))
    if not names:
        raise SystemExit("no input file found")
    name = names[0]

    with open(os.path.join(input_dir, name), "rb") as handle:
        data = handle.read()

    answer = solve(data)

    stem = name[:-3] if name.endswith(".in") else os.path.splitext(name)[0]
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, stem + ".out"), "w") as handle:
        handle.write(str(answer))
        handle.write("\n")


if __name__ == "__main__":
    main()
