import random

def choose_difficulty():
    print("\nChoose Difficulty Level")
    print("1. Easy (1–50)")
    print("2. Medium (1–100)")
    print("3. Hard (1–500)")

    choice = input("Enter choice (1/2/3): ")

    if choice == '1':
        return 50, 10
    elif choice == '2':
        return 100, 7
    elif choice == '3':
        return 500, 5
    else:
        print("Invalid choice. Defaulting to Medium.")
        return 100, 7


def play_game():
    max_num, attempts = choose_difficulty()
    secret = random.randint(1, max_num)

    print(f"\nI have chosen a number between 1 and {max_num}.")
    print(f"You have {attempts} attempts.")

    for i in range(attempts):
        guess = int(input(f"\nAttempt {i+1}: Enter your guess: "))

        diff = abs(secret - guess)

        if guess == secret:
            print("🎉 Correct! You guessed the number.")
            return

        if diff <= 3:
            print("🔥 Very close!")
        elif diff <= 10:
            print("🙂 Close.")
        else:
            print("❄️ Far away.")

        if guess < secret:
            print("Hint: Try a higher number.")
        else:
            print("Hint: Try a lower number.")

    print(f"\n❌ Game Over! The number was {secret}.")


play_game()
