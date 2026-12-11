def main() -> None:
    TAX_RATE: float = 0.2
    price: int = 120
    quantity: int = 3
    total: float = price * quantity
    total += total * TAX_RATE
    is_big_order: bool = total > 100 or quantity >= 3
    print(f"Total: {total}, big order: {is_big_order}")
    print(f"{int(total // 7)}")

if __name__ == "__main__":
    main()