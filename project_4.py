# Simple calculator

def show_menu ():
    print ("\n" + "=" * 40)
    print ("              CALCULATOR MENU              ")
    print ("=" * 40)
    print ("1. Add")
    print ("2. Subtraction")
    print ("3. Multiplication")
    print ("4. Division")
    print ("5. Exit the calculator")
    print ("=" * 40 + "\n")

while True:
    show_menu ()
    choice = input ("Select an operation")
    
    if choice == '5':
       print ("Allah Hafiz")
       break

    if choice in ('1', '2', '3', '4'):
        try:
            num_1 = float (input("Enter first number"))
            num_2 = float (input("Enter second number"))

            if choice == '1':
                print ( f"Result : { num_1 + num_2}")
            elif choice == '2':
                print ( f"Result : { num_1 - num_2}")
            elif choice == '3':
                print ( f"Result : { num_1 * num_2}")
            elif choice == '4':
                if num_2 == 0:
                   print ("Mathematical error")
                else: 
                    print ( f"Result : { num_1 / num_2}")
        except ValueError :
            print ("Invalid input. Try using numeric values.")
    else :
        print ("Invalid input. Please choose from 1-5.")
print ("\n Thank you for using my calculator")

