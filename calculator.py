print("""
===================================================================
🧮 WELCOME TO THE PYTHON CLI CALCULATOR 🧮
===================================================================
This program performs simple arithmetic operations. 
You can use it to quickly add, subtract, multiply, or divide.

How to use it:
1.  Enter your first number.
2. Enter your second number.
3. Select an operation from the menu.
4. View your result instantly.

Note: Division by zero will trigger an error message.
===================================================================
""")

calculation = 1

while True:
    print(f"Let's get ready for calculation number: {calculation}\n\n")
    calculation+=1
    print("Make a choice of operation from below choices")
    print ("1. Add")
    print ("2. Subtract")
    print ("3. Multiply")
    print ("4. Divide")
    print ("5  close calculator")
    choice = input ("Please provide desired operation number ")

    

    if choice == "5":
        print("Thanks for using me and I'm shutting down me")
        break

    num1 = float(input("Enter first number: "))
    num2 = float (input("Enter second number:"))
    
    if choice == "1":
        print ("Result = ", num1 + num2)
    elif choice == "2":
        print ("Result =", num1 - num2)
    elif choice == "3":
        print ("Result=", num1 * num2)
    elif choice == "4":
        if num2 == float(0):
            print("Invalid division operation as disivision by zero is not supported")
        else :
            print ("Result = ", num1/num2)
    else :
        print ("Invalid Choice") 

    print("\n\n")   
    