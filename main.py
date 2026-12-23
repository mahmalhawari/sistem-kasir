def calculate_subtotal(price, quantity):
    return price * quantity


def main():
    print("=== SISTEM KASIR SEDERHANA ===")

    item_name = input("Nama barang: ")
    price = int(input("Harga barang: Rp"))
    quantity = int(input("Jumlah barang: "))

    subtotal = calculate_subtotal(price, quantity)

    print(f"Nama barang: {item_name}")
    print(f"Subtotal: Rp{subtotal}")


if __name__ == "__main__":
    main()