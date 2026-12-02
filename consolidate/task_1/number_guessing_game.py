"""Unit 5 Consolidate - Task 1: Collaborative Number Guessing Game using standard libraries."""

import math
import random
import statistics
import time

# Difficulty configuration: key -> (label, min_value, max_value).
# Keeping levels in one dictionary makes adding or tuning modes straightforward for collaborators.
DIFFICULTIES: dict[str, tuple[str, int, int]] = {
    "1": ("Easy", 1, 20),
    "2": ("Medium", 1, 50),
    "3": ("Hard", 1, 100),
}


def get_int_in_range(prompt: str, low: int, high: int) -> int:
    """Prompt until the user enters an integer within [low, high]."""
    while True:
        raw_value = input(prompt).strip()
        try:
            value = int(raw_value)
        except ValueError:
            print("Invalid input. Please enter a whole number.")
            continue

        # Enforce bounds here so callers always receive a validated guess.
        if not (low <= value <= high):
            print(f"Please enter a number between {low} and {high}.")
            continue

        return value


def select_difficulty() -> tuple[str, int, int]:
    """Display difficulty options and return the chosen (label, low, high) tuple."""
    print("\nSelect Difficulty:")
    for key, (label, low, high) in DIFFICULTIES.items():
        print(f"  {key}. {label} ({low}-{high})")

    choice = input("Enter choice (1-3): ").strip()
    while choice not in DIFFICULTIES:
        print("Invalid selection. Please choose 1, 2, or 3.")
        choice = input("Enter choice (1-3): ").strip()

    return DIFFICULTIES[choice]


def compute_max_attempts(low: int, high: int) -> int:
    """Calculate optimal attempt budget using binary-search logarithm bounds."""
    # A binary search needs at most ceil(log2(N)) guesses; adding 1 gives a fair margin.
    range_size = high - low + 1
    return math.ceil(math.log2(range_size)) + 1


def get_proximity_hint(guess: int, target: int, range_size: int) -> str:
    """Return a directional and distance-based hint for an incorrect guess."""
    direction = "Too low" if guess < target else "Too high"
    distance = abs(guess - target)

    # Scale "warm/close" threshold relative to the selected range size.
    if distance <= max(2, math.ceil(range_size * 0.05)):
        closeness = "very close!"
    elif distance <= max(5, math.ceil(range_size * 0.15)):
        closeness = "getting warm."
    else:
        closeness = "far off."

    return f"{direction} — you are {closeness}"


def play_round() -> tuple[bool, int, float]:
    """Play a single round and return (won, attempts_used, elapsed_seconds)."""
    label, low, high = select_difficulty()
    range_size = high - low + 1
    max_attempts = compute_max_attempts(low, high)
    target = random.randint(low, high)

    print(f"\n[{label} Mode] Guess the number between {low} and {high}. You have {max_attempts} attempts.")

    # perf_counter provides high-resolution monotonic timing unaffected by system clock jumps.
    start_time = time.perf_counter()

    for attempt in range(1, max_attempts + 1):
        guess = get_int_in_range(f"Attempt {attempt}/{max_attempts} - Your guess: ", low, high)
        if guess == target:
            elapsed = time.perf_counter() - start_time
            print(f"Correct! You found {target} in {attempt} attempt(s) ({elapsed:.2f}s).")
            return True, attempt, elapsed

        print(get_proximity_hint(guess, target, range_size))

    elapsed = time.perf_counter() - start_time
    print(f"Out of attempts! The secret number was {target} ({elapsed:.2f}s).")
    return False, max_attempts, elapsed


def display_session_summary(results: list[tuple[bool, int, float]]) -> None:
    """Print overall session statistics across all completed rounds."""
    if not results:
        return

    wins = sum(1 for won, _, _ in results if won)
    attempts_list = [attempts for _, attempts, _ in results]
    times_list = [elapsed for _, _, elapsed in results]

    # statistics.mean computes averages directly without manual sum/len division.
    print("\n=== Session Summary ===")
    print(f"Rounds played:   {len(results)}")
    print(f"Rounds won:      {wins}/{len(results)}")
    print(f"Avg attempts:    {statistics.mean(attempts_list):.2f}")
    print(f"Avg round time:  {statistics.mean(times_list):.2f}s")
    print(f"Fastest round:   {min(times_list):.2f}s")


def main() -> None:
    """Run the main game loop until the player chooses to quit."""
    print("=== Number Guessing Game ===")
    session_results: list[tuple[bool, int, float]] = []

    while True:
        session_results.append(play_round())
        again = input("\nPlay another round? (y/n): ").strip().lower()
        if again not in ("y", "yes"):
            break

    display_session_summary(session_results)
    print("Thanks for playing!")


if __name__ == "__main__":
    main()
