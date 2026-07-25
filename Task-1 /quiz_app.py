"""
Python Quiz Game
================
A fun and interactive multiple-choice quiz game about Python programming.
Tests your knowledge with 10 questions, tracks your score, and gives
personalized feedback at the end with colorful console output!

Features:
- 10 multiple-choice questions about Python
- 4 options (A, B, C, D) for each question
- One question at a time with clear screen transition
- Score tracking throughout the game
- Shows the correct answer after each question
- 30-second timer per question (auto-submits if time runs out)
- High score saved to highscore.txt (persists between sessions)
- Displays current high score when game starts
- Play again loop (no recursion, cleaner flow)
- Colorful terminal output using ANSI escape codes
- Final score percentage with grade and motivational message
- Well-commented code for easy understanding
"""

import os
import sys
import time
import threading

# ─── ANSI Color Codes for Colorful Output ────────────────────────────────────
# These escape codes add color and styling to terminal text
# Format: \033[STYLE;TEXT_COLOR;BACKGROUND_COLORm
RESET = "\033[0m"          # Reset all formatting
BOLD = "\033[1m"           # Bold/Bright text
UNDERLINE = "\033[4m"      # Underlined text

# Text Colors
GREEN = "\033[92m"         # Correct answer / success
RED = "\033[91m"           # Wrong answer / error
YELLOW = "\033[93m"        # Warnings / highlights
BLUE = "\033[94m"          # Questions / info
CYAN = "\033[96m"          # Prompts / titles
MAGENTA = "\033[95m"       # Decorative elements
WHITE = "\033[97m"         # General text
ORANGE = "\033[38;5;214m"  # Timer / warnings


# ─── Configuration ───────────────────────────────────────────────────────────
TIME_PER_QUESTION = 30      # Seconds allowed per question
HIGH_SCORE_FILE = "highscore.txt"


# ─── Question Bank ────────────────────────────────────────────────────────────
# Each question is a dictionary containing:
#   - "question": The question text
#   - "options": A dict mapping 'A', 'B', 'C', 'D' to answer choices
#   - "answer": The correct option letter ('A', 'B', 'C', or 'D')
#
# To add more questions, simply append new dictionaries following this format.

QUESTIONS = [
    {
        "question": "What is the correct file extension for Python files?",
        "options": {
            "A": ".pyt",
            "B": ".py",
            "C": ".pyth",
            "D": ".pt"
        },
        "answer": "B"
    },
    {
        "question": "Which of the following is used to create a comment in Python?",
        "options": {
            "A": "// This is a comment",
            "B": "# This is a comment",
            "C": "/* This is a comment */",
            "D": "<!-- This is a comment -->"
        },
        "answer": "B"
    },
    {
        "question": "What will the following code output: print(type(10))?",
        "options": {
            "A": "<class 'int'>",
            "B": "<class 'float'>",
            "C": "<class 'str'>",
            "D": "<class 'list'>"
        },
        "answer": "A"
    },
    {
        "question": "Which keyword is used to define a function in Python?",
        "options": {
            "A": "function",
            "B": "define",
            "C": "func",
            "D": "def"
        },
        "answer": "D"
    },
    {
        "question": "How do you append the number 5 to the end of a list called 'my_list'?",
        "options": {
            "A": "my_list.add(5)",
            "B": "my_list.push(5)",
            "C": "my_list.append(5)",
            "D": "my_list.insert(5)"
        },
        "answer": "C"
    },
    {
        "question": "What is the correct way to create a variable named 'x' with value 10?",
        "options": {
            "A": "int x = 10",
            "B": "var x = 10",
            "C": "x = 10",
            "D": "x := 10"
        },
        "answer": "C"
    },
    {
        "question": "Which of the following is NOT a valid Python data type?",
        "options": {
            "A": "Tuple",
            "B": "Array",
            "C": "Dictionary",
            "D": "List"
        },
        "answer": "B"
    },
    {
        "question": "What does the built-in 'len()' function do?",
        "options": {
            "A": "Returns the length of an object",
            "B": "Converts a number to a string",
            "C": "Rounds a number to the nearest integer",
            "D": "Opens a file for reading"
        },
        "answer": "A"
    },
    {
        "question": "Which statement is used to exit a loop prematurely in Python?",
        "options": {
            "A": "stop",
            "B": "exit",
            "C": "break",
            "D": "return"
        },
        "answer": "C"
    },
    {
        "question": "What will be the output of: print('Hello' + ' ' + 'World')?",
        "options": {
            "A": "Hello + World",
            "B": "HelloWorld",
            "C": "Hello World",
            "D": "Hello  World"
        },
        "answer": "C"
    }
]


# ─── High Score Management ────────────────────────────────────────────────────

def load_high_score():
    """
    Load the high score from the highscore.txt file.

    The file simply contains the numeric high score as plain text.
    If the file doesn't exist or is corrupted, return 0.

    Returns:
        int: The saved high score, or 0 if no high score exists
    """
    try:
        with open(HIGH_SCORE_FILE, "r") as file:
            content = file.read().strip()
            return int(content) if content else 0
    except (FileNotFoundError, ValueError):
        # File doesn't exist or content is not a valid number
        return 0


def save_high_score(score):
    """
    Write a new high score to the highscore.txt file.

    Parameters:
        score (int): The new high score to save
    """
    try:
        with open(HIGH_SCORE_FILE, "w") as file:
            file.write(str(score))
    except IOError as e:
        # Non-critical error — just inform the user
        print_colored(f"\n  ⚠️  Could not save high score: {e}", RED)


def check_and_update_high_score(score):
    """
    Check if the given score beats the current high score.
    If it does, save it and return True.

    Parameters:
        score (int): The player's final score

    Returns:
        bool: True if a new high score was set, False otherwise
    """
    current_high = load_high_score()
    if score > current_high:
        save_high_score(score)
        return True
    return False


def display_high_score():
    """Display the current high score at the start of the game."""
    high_score = load_high_score()
    if high_score > 0:
        print_colored(f"  🏆 Current High Score: {high_score}/10", YELLOW, BOLD)
    else:
        print_colored("  🏆 No high score yet! Be the first to set one!", CYAN)
    print()


# ─── Display Helper Functions ─────────────────────────────────────────────────

def print_colored(text, color=WHITE, style="", end="\n"):
    """
    Print text with the specified ANSI color and style.

    Parameters:
        text (str): The text to display
        color (str): ANSI color code for the text
        style (str): ANSI style code (e.g., BOLD, UNDERLINE)
        end (str): End character (default newline)
    """
    print(f"{style}{color}{text}{RESET}", end=end)


def clear_screen():
    """
    Clear the terminal screen using ANSI escape codes.
    Works on most terminals (Linux, macOS, Windows Terminal / PowerShell).
    """
    print("\033[2J\033[H", end="")


def display_header():
    """Display the game title banner with decorative styling."""
    print_colored("=" * 60, CYAN, BOLD)
    print_colored("🐍  PYTHON QUIZ GAME  🐍", YELLOW, BOLD)
    print_colored("=" * 60, CYAN, BOLD)
    print()


# ─── Question Display ─────────────────────────────────────────────────────────

def display_question(question_data, question_number, total_questions):
    """
    Display a single question with its options and timer info.

    Parameters:
        question_data (dict): The question dictionary
        question_number (int): Current question number (1-based)
        total_questions (int): Total number of questions
    """
    # Show progress and timer info
    print_colored(f"Question {question_number}/{total_questions}", MAGENTA, BOLD)
    print_colored(f"⏱️  Time limit: {TIME_PER_QUESTION} seconds", ORANGE)
    print_colored("-" * 50, CYAN)

    # Display the question text
    print_colored(f"\n{question_data['question']}\n", WHITE, BOLD)

    # Display the four options (A, B, C, D)
    options = question_data["options"]
    for letter in ["A", "B", "C", "D"]:
        print_colored(f"  {letter}. {options[letter]}", BLUE)

    print()


# ─── Timed Input ──────────────────────────────────────────────────────────────
# We use threading + a shared flag to implement the timer.
# A background thread waits for TIME_PER_QUESTION seconds, then sets a flag.
# After getting input, we check if the flag is set (meaning time ran out).

def get_user_choice_with_timer(timeout=TIME_PER_QUESTION):
    """
    Prompt the user for an answer (A/B/C/D) with a countdown timer.
    If time runs out, return None automatically.

    The timer runs in a daemon thread. The main thread waits for input.
    After input is received, the timer is flagged as done.

    Parameters:
        timeout (int): Timeout in seconds

    Returns:
        str or None: The user's choice ('A', 'B', 'C', 'D'), or None if timed out
    """
    timer_done = False       # Flag set to True when timer expires
    user_input = None        # Store the user's input
    input_received = False   # Flag set to True when user provides input

    def timer_thread():
        """Background thread that waits and marks expiry."""
        nonlocal timer_done
        time.sleep(timeout)
        if not input_received:   # Only mark expired if user hasn't answered
            timer_done = True
            # Print newline so the timeout message appears cleanly
            print()

    # Start the timer thread
    thread = threading.Thread(target=timer_thread, daemon=True)
    thread.start()

    # Wait for user input (loop to re-prompt on invalid input)
    while not timer_done:
        # Print the prompt with remaining time indication
        remaining = timeout
        # Show the prompt
        try:
            raw = input(f"{YELLOW}  Your answer (A/B/C/D) [{ORANGE}{timeout}s{YELLOW}]: {RESET}")
            input_received = True
            raw = raw.strip().upper()
            if raw in ["A", "B", "C", "D"]:
                user_input = raw
                break
            else:
                print_colored("  ❌ Invalid! Enter A, B, C, or D.", RED, BOLD)
                # Reset input_received so timer can still expire
                input_received = False
        except:  # noqa: E722 — catches EOFError, KeyboardInterrupt gracefully
            break

    # If timer expired while waiting, return None
    if timer_done and user_input is None:
        return None

    return user_input


# ─── Answer Checking & Feedback ──────────────────────────────────────────────

def check_answer(user_choice, correct_answer):
    """
    Check the user's answer against the correct answer and show feedback.

    Parameters:
        user_choice (str or None): The user's choice, or None if timed out
        correct_answer (str): The correct option letter

    Returns:
        bool: True if correct, False otherwise
    """
    # Handle timeout case first
    if user_choice is None:
        print_colored(f"\n  ⏱️  Time's up!", ORANGE, BOLD)
        print_colored(f"  The correct answer was: {correct_answer}", GREEN, BOLD)
        return False

    is_correct = (user_choice == correct_answer)

    if is_correct:
        print_colored("\n  ✅ Correct! Well done! 🎉", GREEN, BOLD)
    else:
        print_colored("\n  ❌ Incorrect!", RED, BOLD)
        print_colored(f"  The correct answer is: {correct_answer}", GREEN, BOLD)

    return is_correct


def display_question_result(is_correct):
    """Show star/bulb decoration based on correctness."""
    if is_correct:
        print_colored("  " + "⭐" * 10, YELLOW)
    else:
        print_colored("  " + "💡" * 10, CYAN)


def calculate_percentage(score, total):
    """Calculate percentage score (0–100)."""
    return (score / total) * 100


def get_final_message(percentage):
    """
    Return a motivational message and its color based on percentage.

    Returns:
        tuple: (message_text, color_code)
    """
    if percentage == 100:
        return "🏆 PERFECT SCORE! You're a Python Master! 🏆", GREEN
    elif percentage >= 80:
        return "🌟 Excellent! You really know your Python! 🌟", GREEN
    elif percentage >= 60:
        return "👍 Good job! Keep learning and improving! 👍", YELLOW
    elif percentage >= 40:
        return "📚 Not bad! Keep reviewing and you'll improve! 📚", BLUE
    else:
        return "💪 Keep practicing! Python mastery takes time! 💪", RED


def display_final_results(score, total, percentage, message, color, is_new_highscore):
    """
    Display the final results screen with score, grade, and a progress bar.

    Parameters:
        score (int): Correct answers count
        total (int): Total questions
        percentage (float): Score percentage
        message (str): Motivational message
        color (str): Color code for the message
        is_new_highscore (bool): Whether the player set a new high score
    """
    clear_screen()
    display_header()

    print_colored("=" * 60, CYAN, BOLD)
    print_colored("          🎯 QUIZ COMPLETE! 🎯", MAGENTA, BOLD)
    print_colored("=" * 60, CYAN, BOLD)
    print()

    # Celebrate new high score
    if is_new_highscore:
        print_colored("  🎉🎊  NEW HIGH SCORE!  🎊🎉", YELLOW, BOLD)
        print()

    # Score details
    print_colored(f"  Final Score: {score} / {total}", WHITE, BOLD)
    print_colored(f"  Percentage:  {percentage:.1f}%", WHITE, BOLD)
    print()

    # Visual progress bar
    bar_length = 40
    filled = int(bar_length * percentage / 100)
    bar = "█" * filled + "░" * (bar_length - filled)
    print_colored(f"  [{bar}]", CYAN)
    print()

    # Motivational message
    print_colored(f"  {message}", color, BOLD)
    print()
    print_colored("=" * 60, CYAN, BOLD)

    # Grade breakdown
    print()
    print_colored("  Grade Breakdown:", MAGENTA, BOLD)
    if percentage >= 90:
        print_colored("    A - Outstanding!", GREEN)
    elif percentage >= 80:
        print_colored("    B - Very Good!", GREEN)
    elif percentage >= 70:
        print_colored("    C - Good!", YELLOW)
    elif percentage >= 60:
        print_colored("    D - Fair", YELLOW)
    else:
        print_colored("    F - Needs Improvement", RED)
    print()


# ─── Main Game Logic ──────────────────────────────────────────────────────────

def run_quiz():
    """
    Run a single round of the quiz game.
    Handles the question loop, scoring, and result display.

    Returns:
        int: The player's score for this round
    """
    total_questions = len(QUESTIONS)
    score = 0

    # ── Welcome Screen ──
    clear_screen()
    display_header()

    print_colored("  Welcome to the Python Quiz Game!", WHITE, BOLD)
    print_colored(f"  You'll be asked {total_questions} questions about Python.", WHITE)
    print_colored("  Choose the correct answer from A, B, C, or D.", WHITE)
    print_colored(f"  ⏱️  You have {TIME_PER_QUESTION} seconds for each question!", ORANGE, BOLD)
    print()

    # Show the current high score
    display_high_score()

    # Wait for user to start
    input(f"{CYAN}  Press Enter to start the quiz...{RESET}")

    # ── Question Loop ──
    for i, question_data in enumerate(QUESTIONS, start=1):
        clear_screen()
        display_header()
        display_question(question_data, i, total_questions)

        # Get answer with timer
        user_choice = get_user_choice_with_timer()

        # Check and show result
        is_correct = check_answer(user_choice, question_data["answer"])
        display_question_result(is_correct)

        if is_correct:
            score += 1

        # Show running score
        print()
        print_colored(f"  📊 Current Score: {score} / {i}", MAGENTA, BOLD)

        # Pause between questions (except after the last one)
        if i < total_questions:
            print()
            input(f"{CYAN}  Press Enter for next question...{RESET}")

    # ── Game Over — Show Final Results ──
    percentage = calculate_percentage(score, total_questions)
    message, color = get_final_message(percentage)
    is_new_highscore = check_and_update_high_score(score)
    display_final_results(score, total_questions, percentage, message, color, is_new_highscore)

    return score


def play_game():
    """
    Main game loop — handles multiple play sessions.
    Uses a while loop (no recursion) for cleaner control flow.
    """
    playing = True

    while playing:
        # Run one full quiz
        run_quiz()

        # Ask for replay
        print()
        print_colored("  " + "─" * 50, CYAN)
        play_again = input(f"{YELLOW}  Play again? (yes/no): {RESET}").strip().lower()

        if play_again in ["yes", "y", "ye", "yeah", "yep"]:
            continue  # Play another round
        else:
            playing = False

            # Farewell message with all-time high score
            print()
            print_colored("  " + "─" * 50, CYAN)
            print_colored("\n  Thanks for playing! Happy coding! 🐍👋\n", CYAN, BOLD)

            high_score = load_high_score()
            if high_score > 0:
                print_colored(f"  🏆 All-Time High Score: {high_score}/10 🏆", YELLOW, BOLD)
            print()


# ─── Entry Point ──────────────────────────────────────────────────────────────

if __name__ == "__main__":
    try:
        play_game()
    except KeyboardInterrupt:
        # Graceful Ctrl+C handling
        print_colored("\n\n  👋 Thanks for playing! Goodbye!\n", CYAN, BOLD)
    except EOFError:
        # Handle piped input ending
        print_colored("\n\n  👋 Input ended. Thanks for playing!\n", CYAN, BOLD)
    except Exception as e:
        # Catch-all for unexpected errors
        print_colored(f"\n  ❌ An unexpected error occurred: {e}", RED, BOLD)
        print_colored("  Please try again or report this issue.\n", YELLOW)
