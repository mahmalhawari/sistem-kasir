DISCOUNT_THRESHOLD = 500000
DISCOUNT_RATE = 0.10


def calculate_subtotal(price, quantity):
    return price * quantity


def calculate_discount(subtotal):
    if subtotal > DISCOUNT_THRESHOLD:
        return subtotal * DISCOUNT_RATE
    return 0


def main():
    print("=== SISTEM KASIR SEDERHANA ===")

    item_name = input("Nama barang: ")
    price = int(input("Harga barang: Rp"))
    quantity = int(input("Jumlah barang: "))

    subtotal = calculate_subtotal(price, quantity)
    discount = calculate_discount(subtotal)
    total = subtotal - discount

    print("\n=== STRUK PEMBELIAN ===")
    print(f"Nama barang: {item_name}")
    print(f"Harga barang: Rp{price}")
    print(f"Jumlah barang: {quantity}")
    print(f"Subtotal: Rp{subtotal}")
    print(f"Diskon: Rp{discount:.0f}")
    print(f"Total bayar: Rp{total:.0f}")


if __name__ == "__main__":
    main()