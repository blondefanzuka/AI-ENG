cart_total = 40.0
is_vip = True
is_guest = False
promo_code = "SAVE10"

if cart_total >= 50 or is_vip:
    print("You get Free Shipping!")
else:
    print("You have to pay for shipping.")

if promo_code and not is_guest:
    discount = cart_total * 0.10
    final_total = cart_total - discount
    print("10% discount applied.")
else:
    final_total = cart_total
    print("No discount applied.")

print(f"Final total: {final_total}")
