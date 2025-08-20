def get_base_price(size: str) -> int:
    """Return the base price in dollars for a given size.
    Accepted sizes: 'small' or 'large' (case-insensitive).
    Raises ValueError for invalid sizes.
    """
    size = size.strip().lower()
    if size == "small":
        return 8
    if size == "large":
        return 12
    raise ValueError("Size must be 'small' or 'large'.")

def get_toppings_cost(toppings_count: int) -> int:
    """$1 for each additional topping (integer, >= 0)."""
    if toppings_count < 0:
        raise ValueError("Number of toppings cannot be negative.")
    return toppings_count * 1

def get_delivery_fee(miles: int) -> int:
    """$2 for the first 5 miles (if miles > 0), then $1 for each extra mile.
    If miles == 0, it's a pickup: $0 delivery fee.
    """
    if miles < 0:
        raise ValueError("Delivery distance cannot be negative.")
    if miles == 0:
        return 0

    extra = max(0, miles - 5)
    return 2 + extra

def calculate_total(size: str, toppings_count: int, miles: int) -> dict:
    """Calculate all cost components and return a breakdown dictionary."""
    base = get_base_price(size)
    toppings_cost = get_toppings_cost(toppings_count)
    delivery = get_delivery_fee(miles)
    total = base + toppings_cost + delivery
    return {
        "size": size.strip().lower(),
        "base": base,
        "toppings_count": toppings_count,
        "toppings_cost": toppings_cost,
        "miles": miles,
        "delivery_fee": delivery,
        "total": total,
    }

# ---------- User interaction ----------

def prompt_int(prompt_text: str) -> int:
    """Prompt the user until they provide a valid integer (>= 0)."""
    while True:
        raw = input(prompt_text).strip()
        try:
            value = int(raw)
            if value < 0:
                print("Please enter a non-negative integer.")
                continue
            return value
        except ValueError:
            print("Please enter a whole number (e.g., 0, 1, 2...).")

def main():
    print("=== Python Pizza Order Cost Calculator ===")
    print("Sizes: small ($8) or large ($12)")
    size = input("Enter pizza size (small/large): ").strip().lower()

    try:
        _ = get_base_price(size)
    except ValueError as e:
        print(f"Input error: {e}")
        return

    toppings_count = prompt_int("Enter number of additional toppings ($1 each): ")
    miles = prompt_int("Enter delivery distance in miles (0 for pickup): ")

    try:
        breakdown = calculate_total(size, toppings_count, miles)
    except ValueError as e:
        print(f"Input error: {e}")
        return

    # ---------- Output ----------
    print("\n--- Order Summary ---")
    print(f"Size: {breakdown['size'].capitalize()}  -  Base: ${breakdown['base']}")
    print(f"Toppings: {breakdown['toppings_count']}  x $1 = ${breakdown['toppings_cost']}")
    if miles == 0:
        print("Delivery: Pickup (no delivery fee)")
    else:
        extra_miles = max(0, miles - 5)
        if extra_miles == 0:
            miles_note = "first 5 miles"
            detail = "$2 flat"
        else:
            miles_note = f"{miles} miles (first 5 miles = $2, +${extra_miles} for {extra_miles} extra mile(s))"
            detail = f"${breakdown['delivery_fee']} total"
        print(f"Delivery: {miles_note}  -  Fee: {detail}")

    print("----------------------")
    print(f"TOTAL: ${breakdown['total']}")
    print("----------------------")
    print("Thank you for your order!")

if __name__ == "__main__":
    main()