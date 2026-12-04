"""The End Is Nigh: Funniest Doomsday Prediction — make.fun bounty entry.

One line naming the day the world ends and a short funny reason for it:
February 30th — a date that does not exist — is the day itself, and the
reason (the calendar invented the date, then repossessed the world) is the
same idea as the date, not a second half bolted on. The program writes the
single prediction to /output/entry.txt.
"""

import os

PREDICTION = "The world ends on February 30th, when the calendar admits it invented the date and takes the whole world down with it."


def main() -> None:
    assert 1 <= len(PREDICTION) <= 200, f"prediction is {len(PREDICTION)} chars, must be 1-200"
    assert PREDICTION == PREDICTION.strip(), "prediction must not start or end with whitespace"
    assert "\n" not in PREDICTION, "prediction must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(PREDICTION)
    # Read back and prove the file holds exactly the prediction, nothing else.
    with open("/output/entry.txt", encoding="utf-8") as f:
        written = f.read()
    assert written == PREDICTION, "entry.txt does not match the prediction"
    print(f"wrote {len(written)}-char doomsday prediction to /output/entry.txt")


if __name__ == "__main__":
    main()
