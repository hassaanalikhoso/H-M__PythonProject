def hassaan_calculator():
    print("Welcome to Hassaan's Smart Calculator!")
    a = float(input("Enter the first number: "))
    b = float(input("Enter the second number: "))

    print(f"{a} + {b} = {a + b}")
    print(f"{a} - {b} = {a - b}")
    print(f"{a} * {b} = {a * b}")
    
    if b != 0:
        print(f"{a} / {b} = {a / b}")
    else:
        print("Cannot divide by zero!")
       
hassaan_calculator()