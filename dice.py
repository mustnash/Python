import random
import time

def roll_dice():
    """Rolls two dice and returns their individual values and sum."""
    die1 = random.randint(1, 6)
    die2 = random.randint(1, 6)
    total = die1 + die2
    return die1, die2, total

def main():
    """Main function to run the dice game."""
    print("--- Welcome to the Low Rollers Dice Game! ---")
    print("The rules are simple: Two sets of dice are rolled.")
    print("The set with the HIGHER score LOSES!")
    print("-" * 55)

    while True:
        # User places bet if desired
        bet = input("Place your bet (or just press Enter to play): ")
        print("\nRolling the dice...")
        time.sleep(2)

        # Loop to handle rolls and potential re-rolls
        while True:
            # Roll for the player and the house
            player_die1, player_die2, player_total = roll_dice()
            house_die1, house_die2, house_total = roll_dice()

            # Display the results for the current roll
            print(f"\n--- Your Roll ---")
            print(f"You rolled a {player_die1} and a {player_die2} for a total of: {player_total}")

            print(f"\n--- House Roll ---")
            print(f"The House rolled a {house_die1} and a {house_die2} for a total of: {house_total}")
            print("-" * 20)
            time.sleep(1)

            # Check for a winner or a tie
            if player_total > house_total:
                print(f"\nYour roll ({player_total}) is higher than the House ({house_total}).")
                print("🎉 You lose! 🎉")
                break # Exit the rolling loop
            elif house_total > player_total:
                print(f"\nYour roll ({player_total}) is lower than the House ({house_total}).")
                print("🏆 You win! 🏆")
                break # Exit the rolling loop
            else:
                # If a tie occurs, the user can chose to reroll or push to claim their bet back
                print(f"\nIt's a tie at {player_total}!")
                reroll_choice = input("Do you want to re-roll? (y/n): ").lower()

                if reroll_choice in ['yes', 'y']:
                    print("\nOkay, re-rolling...")
                    time.sleep(1.5)
                    continue # Continue to the next iteration of the rolling loop
                else:
                    print("\n--- The round is a PUSH. ---")
                    break # Exit the rolling loop

        # Ask to play a new game
        play_again = input("\nPlay another round? (y/n): ").lower()
        if play_again not in ['yes', 'y']:
            print("\nThanks for playing!")
            break
        print("\n" + "="*55 + "\n")


if __name__ == "__main__":
    main()
