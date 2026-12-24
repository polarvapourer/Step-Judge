# @Author: Ibrahim Bashir
# @Date: 24 December 2026
# @Version: 1.0.0
# One episode of the toy agent, and how good things look after each step.

# The "random" module makes pretend dice rolls.
import random

# The episode has four steps.
STEPS = 4
# Each step turns out good 7 times in 10.
P_GOOD = 0.7
# Success depends only on step 2. Python counts from 0, so step 2 is number 1.
KEY_INDEX = 1


# Roll the dice once for a single step: True means good, False means bad.
def take_step(rng):
    return rng.random() < P_GOOD


# Finish an unfinished run by taking the missing steps, then report pass or fail.
def finish(done_steps, rng):
    # Copy the list so the original recording is never changed.
    steps = list(done_steps)
    # Keep taking steps until there are four.
    while len(steps) < STEPS:
        steps.append(take_step(rng))
    # The run passes only if step 2 was good.
    return steps[KEY_INDEX]


# Restart from the same point n times and count how many of those tries pass.
def count_wins(done_steps, n, rng):
    wins = 0
    for _ in range(n):
        # True counts as 1 and False as 0, so this adds up the passes.
        wins += finish(done_steps, rng)
    return wins
