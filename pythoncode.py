num1 = float(input("Enter first number: "))
num2 = float(input("Enter second number: "))

print("Sum:", num1 + num2)
print("Difference:", num1 - num2)
print("Product:", num1 * num2)
print("Quotient:", num1 / num2)


name = input("Enter your name: ")
num = int(input("Pick a number between 1 and 10: "))
fortunes = ["Good luck is coming!", "You’ll meet someone new.", "A surprise awaits you.", 
            "Stay patient today.", "Adventure is near.", "You’ll find what you seek.", 
            "Happiness follows you.", "A big change is coming.", "Trust your heart.", "Success is close."]
print(name + ", your fortune is:", fortunes[num - 1])


celsius = float(input("Enter temperature in Celsius: "))
fahrenheit = (celsius * 9/5) + 32
print("Temperature in Fahrenheit:", fahrenheit)
