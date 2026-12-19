#Name : NAVEEN KUMAR, ERP ID: RU-25-10872, UNIT 2, Q.No. 2.1

def calculate_discount(amount):
    if amount >= 500:
        return amount * 0.10
    elif amount >= 200:
        return amount * 0.05
    else:
        return 0


def calculate_gst(amount):
    return amount * 0.18


def generate_invoice(cart):
    total = 0

    for item in cart:
        total += item["price"] * item["qty"]

    discount = calculate_discount(total)
    taxable = total - discount
    gst = calculate_gst(taxable)
    grand_total = taxable + gst

    return total, discount, gst, grand_total


# Main Program
cart = []
n = int(input("Enter number of items: "))

for i in range(n):
    print("\nEnter Item", i + 1)
    name = input("Enter item name: ")
    price = float(input("Enter price: "))
    qty = int(input("Enter quantity: "))

    cart.append({
        "name": name,
        "price": price,
        "qty": qty
    })

total, discount, gst, grand_total = generate_invoice(cart)

print("\n===== BILLING INVOICE =====")

for item in cart:
    print(item["name"], ":", item["price"], "x",
          item["qty"], "=", item["price"] * item["qty"])

print("--------------------------")
print("Total Amount:", total)
print("Discount:", discount)
print("GST (18%):", gst)
print("Grand Total:", grand_total)
print("==========================")

