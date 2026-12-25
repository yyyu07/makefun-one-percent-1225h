"""One Percent, One Last Line.

Prints one line (fewer than 160 characters): a dramatic, funny
last line spoken by a phone at 1 percent battery.
"""

LINE = "As my screen dims, remember me at full brightness, not as the phone that died holding the two-factor code hostage."


def main() -> None:
    assert len(LINE) < 160, f"line is {len(LINE)} characters, over the 160 limit"
    print(LINE)


if __name__ == "__main__":
    main()
