
decimal_num = int(input("Enter a decimal number: "))


binary_num = bin(decimal_num).replace("0b", "")

print(f"Binary representation of {decimal_num} is: {binary_num}")