# @Author: Ibrahim Bashir
# @Date: 24 December 2026
# @Version: 1.0.0
# Flag the steps that seem to matter, many times over, and count the flags.

# "comb" counts the ways of choosing things. It is used for the exact answer.
from math import comb
import random

from values import KEY_INDEX, P_GOOD, STEPS, count_wins, take_step


# Is the change in value 0.2 or more? Whole numbers avoid a rounding trap:
# in Python, 0.7 - 0.5 is 0.19999999999999996, which is wrongly "below 0.2".
def moved(wins_before, wins_after, n):
    # A change of at least one fifth of n is the same as a change of 0.2.
    return 5 * abs(wins_after - wins_before) >= n


# Record one run, then flag every step whose estimated value moved a lot.
def flag_episode(n, rng):
    # The recorded run: four dice rolls.
    steps = [take_step(rng) for _ in range(STEPS)]
    # Estimate the value before any step, then after step 1, 2, 3 and 4.
    wins = [count_wins(steps[:k], n, rng) for k in range(STEPS + 1)]
    # Compare each estimate with the one just before it.
    return [moved(wins[k], wins[k + 1], n) for k in range(STEPS)]


# Repeat for many episodes and report how often each step was flagged.
def flag_rates(n, episodes, seed):
    # A seed makes the dice repeat, so you get the same numbers every time.
    rng = random.Random(seed)
    totals = [0] * STEPS
    for _ in range(episodes):
        for index, flagged in enumerate(flag_episode(n, rng)):
            totals[index] += flagged
    # Turn counts into shares between 0 and 1.
    return [total / episodes for total in totals]


# The chance of getting exactly "wins" passes out of n tries.
def chance_of(wins, n):
    return comb(n, wins) * P_GOOD**wins * (1 - P_GOOD) ** (n - wins)


# The known answer: the same rates worked out with arithmetic, with no dice.
def exact_rates(n):
    every = range(n + 1)
    # Step 1 changes nothing, but two separate estimates can still differ.
    step1 = sum(
        chance_of(a, n) * chance_of(b, n)
        for a in every
        for b in every
        if moved(a, b, n)
    )
    # After step 2 the result is settled: every try passes (n) or none does (0).
    step2 = sum(
        chance_of(b, n)
        * (P_GOOD * moved(b, n, n) + (1 - P_GOOD) * moved(b, 0, n))
        for b in every
    )
    # Steps 3 and 4 come after the result is settled, so nothing can move.
    rates = [step1, step2, 0.0, 0.0]
    # Keep the key step in the place the rest of the program expects.
    assert KEY_INDEX == 1
    return rates
