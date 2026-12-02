"""Unit 5 Prepare - Task 1: Meaningful commenting with Python's math and random modules."""

import math
import random
import sys


def get_positive_int(prompt: str) -> int:
    """Prompt until the user enters a positive whole number."""
    while True:
        raw_value = input(prompt).strip()
        try:
            value = int(raw_value)
        except ValueError:
            print("Invalid input. Please enter a whole number.")
            continue

        # Reject zero and negative numbers because counts and sides must be positive.
        if value <= 0:
            print("Please enter a number greater than zero.")
            continue

        return value


def simulate_dice_rolls(num_rolls: int) -> list[int]:
    """Simulate rolling a standard 6-sided die `num_rolls` times."""
    # List comprehension generates each independent roll in the inclusive range [1, 6].
    return [random.randint(1, 6) for _ in range(num_rolls)]


def analyze_dice_rolls(rolls: list[int]) -> None:
    """Calculate and display summary statistics for a sequence of dice rolls."""
    total = sum(rolls)
    average = total / len(rolls)

    # Use math.floor and math.ceil to show the bounding whole numbers around the mean.
    print(f"Rolls:         {rolls}")
    print(f"Total sum:     {total}")
    print(f"Average roll:  {average:.2f} (floor: {math.floor(average)}, ceil: {math.ceil(average)})")
    print(f"Highest roll:  {max(rolls)}, Lowest roll: {min(rolls)}")


def calculate_random_circle_metrics() -> None:
    """Pick a random radius and compute circle measurements using the math module."""
    # Choose from predefined radii so results stay easy to inspect during testing.
    sample_radii = [3, 5, 7, 10, 12]
    radius = random.choice(sample_radii)

    # math.pi provides double-precision pi instead of hardcoding an approximation like 3.14.
    circumference = 2 * math.pi * radius
    area = math.pi * math.pow(radius, 2)

    # Compute the diagonal of the enclosing square (side = 2 * radius) via Pythagorean theorem.
    enclosing_diagonal = math.sqrt(2 * math.pow(2 * radius, 2))

    print("\n=== Random Circle Geometry (math + random) ===")
    print(f"Selected radius:       {radius}")
    print(f"Circumference:         {circumference:.2f}")
    print(f"Area:                  {area:.2f}")
    print(f"Enclosing square diag: {enclosing_diagonal:.2f}")


def main() -> None:
    """Run the dice simulator and random geometry demonstration."""
    print("=== Unit 5 Prepare: Dice & Geometry Explorer ===")
    num_rolls = get_positive_int("How many times would you like to roll the die? ")
    rolls = simulate_dice_rolls(num_rolls)
    analyze_dice_rolls(rolls)

    calculate_random_circle_metrics()

    if sys.stdin.isatty():
        input("\nPress Enter to exit...")


if __name__ == "__main__":
    main()
