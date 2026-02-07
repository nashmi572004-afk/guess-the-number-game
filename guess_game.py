"""
Guess the Number Game
A professional CLI game with difficulty levels, hints, and high scores.
"""

import random
import json
import os
from datetime import datetime

# High scores file path
HIGH_SCORES_FILE = "high_scores.json"

def load_high_scores():
    """Load high scores from file."""
    if os.path.exists(HIGH_SCORES_FILE):
        try:
            with open(HIGH_SCORES_FILE, 'r') as f:
                return json.load(f)
        except (json.JSONDecodeError, IOError):
            return {}
    return {}

def save_high_scores(scores):
    """Save high scores to file."""
    with open(HIGH_SCORES_FILE, 'w') as f:
        json.dump(scores, f, indent=2)

def display_high_scores():
    """Display the high scores leaderboard."""
    scores = load_high_scores()
    if not scores:
        print("\n🏆 No high scores yet! Be the first to set a record!\n")
        return
    
    print("\n" + "=" * 50)
    print("🏆 HIGH SCORES LEADERBOARD 🏆")
    print("=" * 50)
    
    for difficulty in ['easy', 'medium', 'hard']:
        if difficulty in scores:
            print(f"\n📊 {difficulty.upper()} Mode:")
            sorted_scores = sorted(scores[difficulty], key=lambda x: x['attempts'])[:5]
            for i, entry in enumerate(sorted_scores, 1):
                print(f"   {i}. {entry['name']} - {entry['attempts']} attempts ({entry['date']})")
    print("=" * 50 + "\n")

def add_high_score(difficulty, name, attempts):
    """Add a new high score entry."""
    scores = load_high_scores()
    if difficulty not in scores:
        scores[difficulty] = []
    
    scores[difficulty].append({
        'name': name,
        'attempts': attempts,
        'date': datetime.now().strftime('%Y-%m-%d')
    })
    
    # Keep only top 10 scores per difficulty
    scores[difficulty] = sorted(scores[difficulty], key=lambda x: x['attempts'])[:10]
    save_high_scores(scores)

def get_difficulty():
    """Get difficulty level from user."""
    print("\n🎮 SELECT DIFFICULTY LEVEL 🎮")
    print("-" * 30)
    print("1. 🟢 Easy   (1-50,   10 hints)")
    print("2. 🟡 Medium (1-100,  5 hints)")
    print("3. 🔴 Hard   (1-200,  3 hints)")
    print("-" * 30)
    
    while True:
        choice = input("Enter your choice (1-3): ").strip()
        if choice == '1':
            return 'easy', 50, 10
        elif choice == '2':
            return 'medium', 100, 5
        elif choice == '3':
            return 'hard', 200, 3
        else:
            print("❌ Invalid choice. Please enter 1, 2, or 3.")

def get_hint(secret_number, max_number, hints_left):
    """Generate a helpful hint."""
    hints = [
        f"The number is {'even' if secret_number % 2 == 0 else 'odd'}.",
        f"The number is {'greater' if secret_number > max_number // 2 else 'less'} than {max_number // 2}.",
        f"The sum of digits is {sum(int(d) for d in str(secret_number))}.",
        f"The number is {'divisible' if secret_number % 5 == 0 else 'not divisible'} by 5.",
        f"The first digit is {str(secret_number)[0]}." if secret_number >= 10 else f"It's a single digit number.",
    ]
    return random.choice(hints)

def play_game():
    """Main game loop."""
    difficulty, max_number, max_hints = get_difficulty()
    secret_number = random.randint(1, max_number)
    attempts = 0
    hints_used = 0
    
    print(f"\n🎯 I'm thinking of a number between 1 and {max_number}.")
    print(f"💡 You have {max_hints} hints available.")
    print("Type 'hint' for a hint, 'quit' to give up.\n")
    
    while True:
        user_input = input("🔢 Enter your guess: ").strip().lower()
        
        if user_input == 'quit':
            print(f"\n😔 Game over! The number was {secret_number}.")
            return None
        
        if user_input == 'hint':
            if hints_used < max_hints:
                hints_used += 1
                hint = get_hint(secret_number, max_number, max_hints - hints_used)
                print(f"💡 Hint ({max_hints - hints_used} left): {hint}")
            else:
                print("❌ No hints remaining!")
            continue
        
        try:
            guess = int(user_input)
            if guess < 1 or guess > max_number:
                print(f"⚠️ Please enter a number between 1 and {max_number}.")
                continue
            
            attempts += 1
            
            if guess < secret_number:
                diff = secret_number - guess
                if diff > max_number * 0.3:
                    print("📈 Way too low! Try a much higher number.")
                elif diff > max_number * 0.1:
                    print("📈 Too low! Try a higher number.")
                else:
                    print("📈 Close, but still a bit low!")
            elif guess > secret_number:
                diff = guess - secret_number
                if diff > max_number * 0.3:
                    print("📉 Way too high! Try a much lower number.")
                elif diff > max_number * 0.1:
                    print("📉 Too high! Try a lower number.")
                else:
                    print("📉 Close, but still a bit high!")
            else:
                print(f"\n🎉 CONGRATULATIONS! 🎉")
                print(f"You guessed the number {secret_number} in {attempts} attempt{'s' if attempts != 1 else ''}!")
                
                # Performance rating
                if attempts <= 5:
                    print("⭐⭐⭐ AMAZING! You're a mind reader!")
                elif attempts <= 10:
                    print("⭐⭐ Great job! Very impressive!")
                elif attempts <= 15:
                    print("⭐ Good work! Keep practicing!")
                else:
                    print("Nice try! You'll do better next time!")
                
                return {'difficulty': difficulty, 'attempts': attempts}
                
        except ValueError:
            print("❌ Invalid input. Please enter a number, 'hint', or 'quit'.")

def main():
    """Main function to run the game."""
    print("\n" + "=" * 50)
    print("🎮 WELCOME TO GUESS THE NUMBER! 🎮")
    print("=" * 50)
    
    while True:
        print("\n📋 MAIN MENU")
        print("-" * 20)
        print("1. 🎯 Play Game")
        print("2. 🏆 View High Scores")
        print("3. 🚪 Exit")
        print("-" * 20)
        
        choice = input("Enter your choice (1-3): ").strip()
        
        if choice == '1':
            result = play_game()
            if result:
                save_score = input("\n💾 Save your score? (yes/no): ").strip().lower()
                if save_score in ['yes', 'y']:
                    name = input("Enter your name: ").strip()[:20] or "Anonymous"
                    add_high_score(result['difficulty'], name, result['attempts'])
                    print(f"✅ Score saved for {name}!")
            
            play_again = input("\n🔄 Play again? (yes/no): ").strip().lower()
            if play_again not in ['yes', 'y']:
                print("\n👋 Thanks for playing! See you next time!\n")
                break
                
        elif choice == '2':
            display_high_scores()
            
        elif choice == '3':
            print("\n👋 Thanks for playing! See you next time!\n")
            break
        else:
            print("❌ Invalid choice. Please enter 1, 2, or 3.")

if __name__ == "__main__":
    main()
