"""Ask for a name and an age, then greet the user."""


def main() -> None:
    name = input("Your name: ").strip()
    age = int(input("Your age: "))  # input() always returns str
    years_to_100 = 100 - age
    print(f"Hi {name}! You will be 100 in {years_to_100} years.")


if __name__ == "__main__":
    main()