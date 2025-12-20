import random
import sys
print("🎯 Welcome to the ultimate number guessing game")

total_score = 0 
unlocked_levels = [True, False, False]

while True:
    print("\n select difficulty level:")
    print("1. Easy(1-10, 4 attempts)")
    print("2. medium(1-50, 7attempts)")
    print("3. hard(1-100, 10 attempts)")
      # get user choice
    choice = input("enter your choice(1/2/3):").strip()

    if choice == "1" and unlocked_levels[0]:
        limits = 10
        attempts_allowed = 4
        level_score = 10
    elif choice == "2" and unlocked_levels[1]:
        limits = 50
        attempts_allowed = 7
        level_score = 20
    elif choice == "3" and unlocked_levels[2]:
        limits = 100
        attempts_allowed = 10
        level_score = 30
    else:
        print("invalid choice or level locked!!! try again!!")
        continue

    secret_number = random.randint(1,limits)
    prev_diff = None
    print(f"\n i have selected a number between 1 and {limits}. you have {attempts_allowed} attempts to guess it. can u guess it?")    
    attempts = 0
    while attempts < attempts_allowed:
            guess = int(input("enter your guess:"))
            attempts += 1
            diff = abs(secret_number - guess)
            if guess == secret_number:
                print(f"congratulations!! you assigned a correct guess in {attempts} attempts.")
                total_score += level_score
                print(f"your total score is: {total_score}")
                # unlock next level if not already unlocked
                if choice == "1" and not unlocked_levels[1]:
                    unlocked_levels[1]= True
                elif choice == "2" and not unlocked_levels[2]:
                    unlocked_levels[2] = True
                    break
            else: 
                if prev_diff is not None:
                    if diff < prev_diff:
                     print("🔥 Warmer! You're getting closer.")
                    else:
                     print("❄️ Colder! You're getting farther.")

                else:
                    if guess < secret_number:
                     print("too low! try again!!")
                    else:
                     print("too high! try again!!")
            prev_diff = diff
            remaining = attempts_allowed - attempts
            if remaining > 0:
                print(f"you have {remaining} attempts left.")
            else:
                print(f"Game over!! you'hv used all attempts. the secret number was {secret_number}")
                print(f"your total score is: {total_score}")
                play_again = input("do you want to play again?(yes/no):").lower()
                if play_again == "yes":
                    continue
                else:
                        print("thank you for playing the number guessing game . see you next time!!")
                        sys.exit()
                        



