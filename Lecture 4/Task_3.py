correct_pin = 727
balance = 250.0
requested_amount = 150.0
entered_pin = int(input("Enter your PIN: "))

if entered_pin == correct_pin:
    if requested_amount <= balance:
        balance -= requested_amount
        print(f"Withdrawal successful! Remaining balance: {balance}")
    else:
        print("Your balance isn't enough.")
else:
    print("Incorrect PIN.")
