"""
Mini Smart Data Analyzer
Assignment 3 - 15 Marks
Uses NumPy for statistics and Groq AI for data insight.
"""

import os
import sys
import numpy as np
from dotenv import load_dotenv
from groq import Groq

# Ensure UTF-8 output on Windows so special characters print correctly
if sys.stdout.encoding and sys.stdout.encoding.lower() != "utf-8":
    sys.stdout.reconfigure(encoding="utf-8")

# Load API key from .env file
load_dotenv()


# ─────────────────────────────────────────────
#  FUNCTION 1: Get and validate user input
# ─────────────────────────────────────────────
def get_user_data() -> np.ndarray:
    """
    Ask the user to enter at least 10 numerical values,
    validate each entry, and return them as a NumPy array.
    """
    print("=" * 55)
    print("       MINI SMART DATA ANALYZER")
    print("=" * 55)
    print("Enter at least 10 numerical values (one per line).")
    print("Type 'done' when finished.\n")

    values = []
    while True:
        raw = input(f"  Value {len(values) + 1}: ").strip()

        if raw.lower() == "done":
            if len(values) < 10:
                remaining = 10 - len(values)
                print(f"  [!] You have only entered {len(values)} value(s). "
                      f"Please enter at least {remaining} more.\n")
                continue
            break

        # Validate: must be a real number
        try:
            num = float(raw)
            values.append(num)
        except ValueError:
            print(f"  [X] '{raw}' is not a valid number. Please try again.\n")

    return np.array(values, dtype=float)


# ─────────────────────────────────────────────
#  FUNCTION 2: Calculate and display statistics
# ─────────────────────────────────────────────
def calculate_statistics(data: np.ndarray) -> dict:
    """
    Compute mean, median, max, min, and sum using NumPy.
    Print a formatted summary and return the results as a dict.
    """
    stats = {
        "mean":   float(np.mean(data)),
        "median": float(np.median(data)),
        "max":    float(np.max(data)),
        "min":    float(np.min(data)),
        "sum":    float(np.sum(data)),
    }

    print("\n" + "=" * 55)
    print("  [STATISTICS]")
    print("=" * 55)
    print(f"  {'Mean':<10}: {stats['mean']:.4f}")
    print(f"  {'Median':<10}: {stats['median']:.4f}")
    print(f"  {'Maximum':<10}: {stats['max']:.4f}")
    print(f"  {'Minimum':<10}: {stats['min']:.4f}")
    print(f"  {'Sum':<10}: {stats['sum']:.4f}")
    print("=" * 55)

    # Sorted array
    sorted_data = np.sort(data)
    print("\n  [>] Data in Ascending Order:")
    print("     ", sorted_data)

    # Values above the mean
    above_mean = data[data > stats["mean"]]
    print(f"\n  [^] Values Greater Than Mean ({stats['mean']:.4f}):")
    if above_mean.size > 0:
        print("     ", above_mean)
    else:
        print("      None — all values are at or below the mean.")

    return stats


# ─────────────────────────────────────────────
#  FUNCTION 3: Get AI insight via Groq API
# ─────────────────────────────────────────────
def get_ai_insight(stats: dict) -> str:
    """
    Send the calculated statistics to the Groq API and
    return a short, plain-English explanation.
    """
    api_key = os.getenv("GROQ_API_KEY")
    if not api_key or api_key == "placeholder_replace_me":
        return ("  [!] GROQ_API_KEY not found or not set in .env file.\n"
                "      Add your key to .env to enable AI insight.")

    client = Groq(api_key=api_key)

    prompt = (
        "I ran a data analysis on a set of numbers and got these results:\n"
        f"  - Mean   : {stats['mean']:.4f}\n"
        f"  - Median : {stats['median']:.4f}\n"
        f"  - Maximum: {stats['max']:.4f}\n"
        f"  - Minimum: {stats['min']:.4f}\n"
        f"  - Sum    : {stats['sum']:.4f}\n\n"
        "Please give me a short, simple explanation (3-5 sentences) of what "
        "these numbers tell us about the dataset. Use plain English that a "
        "beginner can understand. Focus on what the mean vs median gap "
        "suggests, the spread of the data, and anything notable."
    )

    try:
        response = client.chat.completions.create(
            model="qwen/qwen3.8-27b",
            messages=[
                {
                    "role": "system",
                    "content": (
                        "You are a helpful data analysis assistant. "
                        "Explain statistics clearly and simply."
                    ),
                },
                {"role": "user", "content": prompt},
            ],
            max_tokens=300,
            temperature=0.7,
        )
        return response.choices[0].message.content.strip()
    except Exception as e:
        return f"  [!] Could not reach Groq API: {e}"


# ─────────────────────────────────────────────
#  MAIN
# ─────────────────────────────────────────────
def main():
    # Step 1 — collect data
    data = get_user_data()

    print(f"\n  [OK] You entered {len(data)} values:")
    print("      ", data)

    # Step 2 — statistics + array operations
    stats = calculate_statistics(data)

    # Step 3 — AI insight
    print("\n" + "=" * 55)
    print("  [AI INSIGHT]  powered by Groq")
    print("=" * 55)
    insight = get_ai_insight(stats)
    print(insight)
    print("=" * 55)
    print("\n  Analysis complete. Thank you!\n")


if __name__ == "__main__":
    main()
