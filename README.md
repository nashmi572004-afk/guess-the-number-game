# 🎮 Guess the Number Game

A professional command-line number guessing game with difficulty levels, hints system, and high score tracking.

## ✨ Features

- **🎯 Three Difficulty Levels:**
  - 🟢 **Easy**: Numbers 1-50, 10 hints available
  - 🟡 **Medium**: Numbers 1-100, 5 hints available
  - 🔴 **Hard**: Numbers 1-200, 3 hints available

- **💡 Smart Hint System:**
  - Get contextual hints about the secret number
  - Hints include: odd/even, digit sum, divisibility, and more
  - Limited hints based on difficulty

- **📊 Proximity Feedback:**
  - "Way too high/low" for guesses far from the target
  - "Close!" for guesses near the target
  - Helps you narrow down quickly

- **🏆 High Score Tracking:**
  - Saves top 10 scores per difficulty level
  - Persistent storage in JSON file
  - View leaderboard anytime

- **⭐ Performance Rating:**
  - Get rated based on number of attempts
  - Amazing (≤5), Great (≤10), Good (≤15)

## 🚀 How to Run

1. Make sure you have Python 3 installed
2. Clone this repository:
   ```bash
   git clone https://github.com/nashmi572004-afk/guess-the-number-game.git
   cd guess-the-number-game
   ```
3. Run the game:
   ```bash
   python guess_game.py
   ```

## 🎮 How to Play

1. Select a difficulty level (Easy, Medium, or Hard)
2. Guess the secret number
3. Use the feedback to narrow down your guesses
4. Type `hint` to get a helpful clue (limited per game)
5. Type `quit` to give up
6. Try to guess in as few attempts as possible!

## 📁 Files

- `guess_game.py` - Main game file
- `high_scores.json` - Saved high scores (auto-generated)
- `README.md` - This file

## 🛠️ Requirements

- Python 3.6 or higher
- No external dependencies required!

## 📝 License

Free to use and modify. Have fun!

---

Created with 🔥 by Nashmi
