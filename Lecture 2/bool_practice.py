num = int(input("Enter a number: "))

is_positive = num > 0
is_negative = num < 0
is_zero = num == 0
is_even = num % 2 == 0

if is_positive:
    print("The number is positive.")
elif is_negative:
    print("The number is negative.")
else:
    print("The number is zero.")

if is_even:
    print("The number is even.")
else:
    print("The number is odd.")
