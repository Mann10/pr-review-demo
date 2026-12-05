def calculate_discount(price, discount):
    return price * (1 - discount)


def final_price(price, discount):
    if price < 0:
        raise ValueError("Price cannot be negative")

    if discount < 0 or discount > 1:
        raise ValueError("Invalid discount")

    return calculate_discount(price, discount)


if __name__ == "__main__":
    print(final_price(1000, 0.20))