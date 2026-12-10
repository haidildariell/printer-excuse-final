"""The Printer Excuse — make.fun entry.

Prints the one-line entry exactly as submitted.
"""

OPENING = "Boss, the printer quit on deadline — "
PUNCHLINE = "it printed its own resignation letter first, 47 pages."
LINE = OPENING + PUNCHLINE


def main():
    print(LINE)


if __name__ == "__main__":
    main()
