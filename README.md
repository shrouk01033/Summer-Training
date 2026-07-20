# 🐍 Python Quiz Game

A fun and interactive **multiple-choice quiz game** about Python programming, built entirely in Python with a colorful terminal interface.

## What It Does

Test your Python knowledge with 10 multiple-choice questions. The game presents one question at a time, tracks your score, shows the correct answer after each attempt, and gives you a final grade with a motivational message at the end.

## How to Run

```bash
# Make sure you have Python 3 installed
cd /mnt/c/Users/MGmagic/Desktop/Summer-Training
python3 quiz_app.py
```

No additional dependencies required — it uses only Python's standard library.

## Features

| Feature | Description |
|---------|-------------|
| **10 Questions** | Covers Python basics: syntax, data types, functions, loops, and more |
| **Multiple Choice** | Each question has 4 options (A, B, C, D) |
| **30-Second Timer** | A countdown timer per question adds pressure and fun |
| **Score Tracking** | Live score display after every question |
| **Instant Feedback** | Shows the correct answer immediately after each response |
| **High Score Persistence** | Best score is saved to `highscore.txt` between sessions |
| **Play Again** | Option to replay at the end — loops cleanly without recursion |
| **Colorful Output** | ANSI color-coded terminal output (green for correct, red for wrong, etc.) |
| **Final Grade** | Letter grade (A–F) with percentage and progress bar |
| **Error Handling** | Gracefully handles Ctrl+C, invalid input, and unexpected errors |

## How It Works

1. **Start** — The game shows a welcome screen and the current high score
2. **Play** — 10 questions appear one-by-one with a 30-second timer each
3. **Feedback** — After each answer, the correct answer is revealed with visual feedback (⭐ for correct, 💡 for wrong)
4. **Results** — Final score, percentage, letter grade, progress bar, and a personalized message are displayed
5. **Replay** — Option to play again or exit (shows all-time high score on exit)

## File Structure

```
quiz_app.py       # The main game script
highscore.txt     # Auto-generated — stores the highest score
README.md         # This file
```

## Customization

- **Add Questions** — Edit the `QUESTIONS` list in `quiz_app.py` (each entry is a dict with `question`, `options`, and `answer`)
- **Change Timer** — Modify `TIME_PER_QUESTION` at the top of `quiz_app.py` (default: 30 seconds)
- **Change High Score File** — Update `HIGH_SCORE_FILE` variable

## Requirements

- Python 3.6+ (uses `threading`, `os`, `sys`, `time` — all standard library)
- A terminal that supports ANSI escape codes (Linux, macOS, Windows Terminal, PowerShell)
