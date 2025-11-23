def is_valid_mobile(num):
    return len(num) == 10 and num.isdigit()

num = input("Enter mobile number: ")
print("Valid" if is_valid_mobile(num) else "Invalid")
