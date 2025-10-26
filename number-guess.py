import random

def human_guess():
    number = random.randint(1, 100)
    print("I have chosen a number between 1 and 100. Try to guess it!")
    attempts = 0
    while True:
        guess = int(input("Your guess: "))
        attempts += 1
        if guess < number:
            print("Too low!")
        elif guess > number:
            print("Too high!")
        else:
            print(f"🎉 Correct! You guessed it in {attempts} attempts.")
            break

def ai_guess():
    print("Think of a number between 1 and 100. I will guess it!")
    low, high = 1, 100
    attempts = 0
    feedback = ""
    while feedback != "c":
        if low > high:
            print("Hmm, seems like something went wrong!")
            break
        guess = (low + high) // 2
        feedback = input(f"Is {guess} too high (h), too low (l), or correct (c)? ").lower()
        attempts += 1
        if feedback == "h":
            high = guess - 1
        elif feedback == "l":
            low = guess + 1
    print(f"✅ I guessed your number in {attempts} attempts!")

def main():
    while True:
        print("\n=== Number Guessing Game ===")
        print("1) You guess")
        print("2) AI guesses")
        print("3) Exit")
        choice = input("Choose option: ")
        if choice == "1":
            human_guess()
        elif choice == "2":
            ai_guess()
        elif choice == "3":
            break
        else:
            print("Invalid choice!")

if __name__ == "__main__":
    main()
