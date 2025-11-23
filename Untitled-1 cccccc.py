def convert_temp():
    temp = float(input("Enter temperature: "))
    choice = input("Type 'C' for Celsius or 'F' for Fahrenheit: ")
    if choice == 'C':
        print("Fahrenheit:", (temp * 9/5) + 32)
    else:
        print("Celsius:", (temp - 32) * 5/9)
convert_temp()
