"""Find a winning move in three-heap Nim with the shared pass still available."""

import argparse

from verify import partner


def winning_move(heaps):
    """Return (action, resulting heaps) for an N-position, or None for a P-position."""
    a, b, c = sorted(heaps)
    if a < 0 or a > 38:
        raise ValueError("all heaps must be nonnegative and the smallest must be at most 38")
    target_c = partner(a, b)
    if c == target_c:
        return None
    if a ^ b ^ c == 0:
        return "pass", (a, b, c)
    if target_c < c:
        return f"reduce {c} to {target_c}", (a, b, target_c)
    target_b = partner(a, c)
    if target_b < b:
        return f"reduce {b} to {target_b}", (a, target_b, c)
    for target_a in range(a):
        if partner(target_a, b) == c:
            return f"reduce {a} to {target_a}", (target_a, b, c)
    raise RuntimeError("no move to a losing position found for a winning position")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("heaps", type=int, nargs=3, metavar="HEAP")
    args = parser.parse_args()
    try:
        move = winning_move(args.heaps)
    except ValueError as error:
        parser.error(str(error))
    if move is None:
        print("P: the player to move loses under optimal play.")
    else:
        action, result = move
        pass_status = "spent" if action == "pass" else "available"
        print(f"N: {action}. Leave {result} with the pass {pass_status}.")


if __name__ == "__main__":
    main()
