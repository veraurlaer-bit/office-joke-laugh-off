# Entry program for a make.fun one-line contest.
LINE = "I set my Teams status to Do Not Disturb, and my manager took it as a personal challenge."


def main():
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
