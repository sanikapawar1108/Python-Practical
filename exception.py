try:
    a = int(input("Enter a number: "))
    b = int(input("Enter another number: "))
    
    c = a / b
    print("Result:", c)

except ZeroDivisionError:
    print("Cannot divide by zero!")

except ValueError:
    print("Invalid input! Enter numbers only.")

finally:
    print("Program ended")
