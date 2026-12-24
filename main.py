# @Author: Ibrahim Bashir
# @Date: 24 December 2026
# @Version: 1.0.0
# Print the table: how often each step is flagged for different n.

from experiment import exact_rates, flag_rates

# How many random continuations to try at each point.
SIZES = [10, 20, 50, 100, 200]
# How many recorded runs to study for each size.
EPISODES = 3000
# Change this to roll different dice.
SEED = 0


# Show one row of four shares as percentages.
def row(label, rates):
    cells = "".join(f"{rate:>9.1%}" for rate in rates)
    print(f"{label:<14}{cells}")


# Print the whole report.
def report():
    print("Share of episodes in which each step was flagged (value moved 0.2 or more).")
    print("Only step 2 affects success, so a flag anywhere else is a false alarm.")
    print(f"{EPISODES} episodes per row. 'exact' is the known answer.\n")
    print(f"{'':<14}{'step 1':>9}{'step 2':>9}{'step 3':>9}{'step 4':>9}")
    for n in SIZES:
        row(f"n={n} measured", flag_rates(n, EPISODES, SEED))
        row(f"n={n} exact", exact_rates(n))
        print()


# This part runs when you start the file.
if __name__ == "__main__":
    try:
        report()
    except KeyboardInterrupt:
        print("\nStopped early.")
    except Exception as problem:
        print(f"Something went wrong: {problem}")
    finally:
        # Keeps a double-clicked window open until you have read it.
        input("Press Enter to close")
