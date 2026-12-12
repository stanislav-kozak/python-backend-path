def main() -> None:
    scores = [90, 85]
    backup = scores
    scores.append(70)
    level = 1
    old_level = level
    level += 1
    copy = list(scores)
    print(backup)
    print(old_level, level)
    print(copy == scores, copy is scores)
    print(5 // 2, -5 // 2, 5 / 5)
    print("" or None or 0 or "last")

if __name__ == "__main__":
    main()