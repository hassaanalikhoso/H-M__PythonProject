import random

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

def musa_number_guesser():
 while True:
    print("Guess a number between 1 and 50!")
    #using randrange function to choose a randome number in the range of 50
    number=random.randrange(1,51)#starts from 1 but ends at 50

    count=1 #this will count the number of tries

    while True:
        guessed_num=int(input("Enter your guess: "))
        if guessed_num==number:
            print("You guessed it right!")
            print(f"it took you {count} tries.")
            break


        elif guessed_num<number:
                print("Guess higher!")

        elif guessed_num>number:
                print("Guess lower!")

        count=count+1 #count increased

    #asking user if they want to play again or not
    play_again = input("Type Y to play again or N to stop: ").lower()
    if play_again != "y":
         print("Game finished.")
         break
    
hassaan_calculator()
musa_number_guesser()
