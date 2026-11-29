"""Find the exact least period and onset for a fixed heap in three-heap Nim with a pass."""

import argparse


class Frontier:
    """Move all rows 0 through a forward together, one column per step."""

    def __init__(self, a):
        if a < 0:
            raise ValueError("the fixed heap must be nonnegative")
        self.a = a
        self.radius = a + 1
        self.phase_mask = (1 << a.bit_length()) - 1
        # Negative candidate values are already forbidden at the initial column.
        # Phase -1 marks the unique column where the terminal exception applies.
        self.start = (-1, ((1 << self.radius) - 1,) * self.radius)

    def step(self, state):
        """Return the next state and this column's displacement in the final row."""
        phase, histories = state
        first = phase == -1
        if first:
            phase = 0
        lower = 0
        next_histories = []
        for row, used in enumerate(histories):
            blocked = used | lower
            if row or not first:
                blocked |= 1 << (self.radius + (row ^ phase) - phase)
            partner_bit = (~blocked) & (blocked + 1)
            lower |= partner_bit
            next_histories.append((used | partner_bit) >> 1)
        phase = (phase + 1) & self.phase_mask
        return (phase, tuple(next_histories)), partner_bit.bit_length() - 1 - self.radius

    def advance(self, state, distance):
        for _ in range(distance):
            state, _ = self.step(state)
        return state

    def cycle(self):
        """Brent's cycle finder, followed by a scan to locate the first cyclic state."""
        power = period = 1
        slow = self.start
        fast, _ = self.step(slow)
        while slow != fast:
            if power == period:
                slow = fast
                power *= 2
                period = 0
            fast, _ = self.step(fast)
            period += 1

        slow = self.start
        fast = self.advance(slow, period)
        onset = 0
        while slow != fast:
            slow, _ = self.step(slow)
            fast, _ = self.step(fast)
            onset += 1
        return onset, period, slow

    def same_outputs(self, state, shift, length):
        other = self.advance(state, shift)
        for _ in range(length):
            state, left = self.step(state)
            other, right = self.step(other)
            if left != right:
                return False
        return True

    def solve(self):
        common_start, common_period, cycle_state = self.cycle()
        # The least cyclic output period divides the period of the state sequence.
        period = common_period
        for prime in prime_factors(common_period):
            candidate = period // prime
            if period % prime == 0 and self.same_outputs(cycle_state, candidate, period):
                period = candidate
        current = self.start
        shifted = self.advance(current, period)
        onset = 0
        for b in range(common_start):
            current, left = self.step(current)
            shifted, right = self.step(shifted)
            if left != right:
                onset = b + 1
        return onset, period


def prime_factors(value):
    """Yield prime factors with multiplicity."""
    divisor = 2
    while divisor * divisor <= value:
        while value % divisor == 0:
            yield divisor
            value //= divisor
        divisor = 3 if divisor == 2 else divisor + 2
    if value > 1:
        yield value


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("fixed_heap", type=int)
    parser.add_argument("--partner", type=int, metavar="B",
                        help="also compute the losing third heap for this second heap")
    args = parser.parse_args()
    if args.fixed_heap < 0 or (args.partner is not None and args.partner < 0):
        parser.error("heap sizes must be nonnegative")
    frontier = Frontier(args.fixed_heap)
    onset, period = frontier.solve()
    print(f"fixed heap {args.fixed_heap}: onset {onset}, least period {period}")
    if args.partner is not None:
        b = args.partner
        index = b if b < onset else onset + (b - onset) % period
        _, offset = frontier.step(frontier.advance(frontier.start, index))
        print(f"losing third heap: {b + offset}")


if __name__ == "__main__":
    main()
