"""
Python Quiz Game
================
A fun and interactive multiple-choice quiz game about Python programming.
Tests your knowledge with 10 questions, tracks your score, and gives
personalized feedback at the end with colorful console output!

Features:
- 10 multiple-choice questions about Python
- 4 options (A, B, C, D) for each question
- One question at a time with clear screen simulation
- Score tracking throughout the game
- Shows the correct answer after each question
- Colorful terminal output using ANSI escape codes
- Final score percentage with motivational messages
- Well-commented code for easy understanding
"""

# ─── ANSI Color Codes for Colorful Output ────────────────────────────────────
# These escape codes add color and styling to terminal text
# Format: \033[STYLE;TEXT_COLOR;BACKGROUND_COLOR m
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

# Background Colors
BG_GREEN = "\033[42m"      # Green background
BG_RED = "\033[41m"        # Red background
BG_BLUE = "\033[44m"       # Blue background
BG_YELLOW = "\033[43m"     # Yellow background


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
        "question": "What will be the output of: print(type(10))?",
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
        "question": "How do you insert the number 5 into a list called 'my_list' at the end?",
        "options": {
            "A": "my_list.add(5)",
            "B": "my_list.push(5)",
            "C": "my_list.append(5)",
            "D": "my_list.insert(5)"
        },
        "answer": "C"
    },
    {
        "question": "What is the correct way to create a variable with the value 10 in Python?",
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
        "question": "What does the 'len()' function do?",
        "options": {
            "A": "Returns the length of an object",
            "B": "Converts a number to a string",
            "C": "Rounds a number",
            "D": "Opens a file"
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
        "question": "What will be the result of: print('Hello' + ' ' + 'World')?",
        "options": {
            "A": "Hello + World",
            "B": "HelloWorld",
            "C": "Hello World",
            "D": "Hello  World"
        },
        "answer": "C"
    }
]


# ─── Helper Functions ─────────────────────────────────────────────────────────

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
    Clear the terminal screen.
    Uses ANSI escape codes to clear the screen and move cursor to top-left.
    Works on most terminals (Linux, macOS, Windows).
    """
    print("\033[2J\033[H", end="")


def display_header():
    """
    Display the game title/header with decorative styling.
    This creates a visually appealing banner at the top of the screen.
    """
    print_colored("=" * 60, CYAN, BOLD)
    print_colored("🐍  PYTHON QUIZ GAME  🐍", YELLOW, BOLD)
    print_colored("=" * 60, CYAN, BOLD)
    print()  # Blank line for spacing


def display_question(question_data, question_number, total_questions):
    """
    Display a single question with its options.

    Parameters:
        question_data (dict): The question dictionary containing question text and options
        question_number (int): Current question number (1-based)
        total_questions (int): Total number of questions in the quiz
    """
    # Show progress indicator (e.g., "Question 3/10")
    print_colored(f"Question {question_number}/{total_questions}", MAGENTA, BOLD)
    print_colored("-" * 50, CYAN)

    # Display the question text
    print_colored(f"\n{question_data['question']}\n", WHITE, BOLD)

    # Display the four options (A, B, C, D)
    options = question_data["options"]
    for letter in ["A", "B", "C", "D"]:
        print_colored(f"  {letter}. {options[letter]}", BLUE)

    print()  # Blank line before input prompt


def get_user_choice():
    """
    Prompt the user to select an answer and validate the input.

    Returns:
        str: The user's valid choice ('A', 'B', 'C', or 'D')
    """
    while True:
        # Get user input, strip whitespace, and convert to uppercase
        choice = input(f"{YELLOW}  Your answer (A/B/C/D): {RESET}").strip().upper()

        # Validate that the input is one of the allowed options
        if choice in ["A", "B", "C", "D"]:
            return choice
        else:
            # Show error message for invalid input
            print_colored("  ❌ Invalid choice! Please enter A, B, C, or D.", RED, BOLD)
            print()  # Extra spacing


def check_answer(user_choice, correct_answer):
    """
    Check if the user's answer is correct and display appropriate feedback.

    Parameters:
        user_choice (str): The user's selected option
        correct_answer (str): The correct option letter

    Returns:
        bool: True if the answer is correct, False otherwise
    """
    is_correct = user_choice == correct_answer

    if is_correct:
        # Display success message
        print_colored("\n  ✅ Correct! Well done! 🎉", GREEN, BOLD)
        return True
    else:
        # Display failure message with the correct answer
        print_colored(f"\n  ❌ Incorrect!", RED, BOLD)
        print_colored(f"  The correct answer is: {correct_answer}", GREEN, BOLD)
        return False


def display_question_result(is_correct):
    """
    Show a brief animation-like feedback for the result.
    Adds some visual flair to indicate correctness.

    Parameters:
        is_correct (bool): Whether the answer was correct
    """
    if is_correct:
        print_colored("  " + "⭐" * 10, YELLOW)
    else:
        print_colored("  " + "💡" * 10, CYAN)


def calculate_percentage(score, total):
    """
    Calculate the percentage score.

    Parameters:
        score (int): Number of correct answers
        total (int): Total number of questions

    Returns:
        float: Percentage score (0-100)
    """
    return (score / total) * 100


def get_final_message(percentage):
    """
    Generate a motivational message based on the final score percentage.

    Parameters:
        percentage (float): The user's final score percentage

    Returns:
        tuple: (message_text, color_code) for displaying the message
    """
    if percentage == 100:
        return "🏆 PERFECT SCORE! You're a Python Master! 🏆", GREEN
    elif percentage >= 80:
        return "🌟 Excellent! You really know your Python! 🌟", GREEN
    elif percentage >= 60:
        return "👍 Good job! Keep learning and improving! 👍", YELLOW
    elif percentage >= 40:
        return "📚 Not bad! Review some Python basics and try again! 📚", BLUE
    else:
        return "💪 Keep practicing! Python mastery takes time! 💪", RED


def display_final_results(score, total, percentage, message, color):
    """
    Display the final score screen with all results and statistics.

    Parameters:
        score (int): Number of correct answers
        total (int): Total number of questions
        percentage (float): Final score percentage
        message (str): Motivational message to display
        color (str): ANSI color code for the message
    """
    clear_screen()
    display_header()

    print_colored("=" * 60, CYAN, BOLD)
    print_colored("          🎯 QUIZ COMPLETE! 🎯", MAGENTA, BOLD)
    print_colored("=" * 60, CYAN, BOLD)
    print()

    # Display score details
    print_colored(f"  Final Score: {score} / {total}", WHITE, BOLD)
    print_colored(f"  Percentage:  {percentage:.1f}%", WHITE, BOLD)
    print()

    # Create a visual progress bar
    bar_length = 40
    filled_length = int(bar_length * percentage / 100)
    bar = "█" * filled_length + "░" * (bar_length - filled_length)
    print_colored(f"  [{bar}]", CYAN)
    print()

    # Display the motivational message
    print_colored(f"  {message}", color, BOLD)
    print()
    print_colored("=" * 60, CYAN, BOLD)

    # Show grade breakdown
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


# ─── Main Game Function ───────────────────────────────────────────────────────

def run_quiz():
    """
    Main function to run the entire Python Quiz Game.
    Handles the game loop, scoring, and final results display.
    """
    # Game setup
    total_questions = len(QUESTIONS)
    score = 0

    # Clear screen and show welcome header
    clear_screen()
    display_header()

    # Welcome message
    print_colored("  Welcome to the Python Quiz Game!", WHITE, BOLD)
    print_colored(f"  You'll be asked {total_questions} questions about Python.", WHITE)
    print_colored("  Choose the correct answer from A, B, C, or D.", WHITE)
    print_colored("  Let's see how well you know Python! 🚀\n", WHITE, BOLD)

    # Prompt the user to start the game
    input(f"{CYAN}  Press Enter to start the quiz...{RESET}")

    # ─── Main Game Loop ───────────────────────────────────────────────────────
    # Iterate through each question in the QUESTIONS list
    for i, question_data in enumerate(QUESTIONS, start=1):
        clear_screen()           # Clear screen for each new question
        display_header()         # Show the game header
        display_question(question_data, i, total_questions)  # Display current question

        # Get user's answer
        user_choice = get_user_choice()

        # Check if the answer is correct and display feedback
        is_correct = check_answer(user_choice, question_data["answer"])
        display_question_result(is_correct)

        # Update score if correct
        if is_correct:
            score += 1

        # Show current score after each question
        print()
        print_colored(f"  📊 Current Score: {score} / {i}", MAGENTA, BOLD)

        # Wait for user to press Enter before moving to next question
        # (except after the last question)
        if i < total_questions:
            print()
            input(f"{CYAN}  Press Enter for next question...{RESET}")

    # ─── Game Over - Display Final Results ────────────────────────────────────
    percentage = calculate_percentage(score, total_questions)
    message, color = get_final_message(percentage)
    display_final_results(score, total_questions, percentage, message, color)

    # Ask if the user wants to play again
    print()
    play_again = input(f"{YELLOW}  Play again? (yes/no): {RESET}").strip().lower()
    if play_again in ["yes", "y"]:
        run_quiz()  # Restart the game recursively
    else:
        print_colored("\n  Thanks for playing! Happy coding! 🐍👋\n", CYAN, BOLD)


# ─── Entry Point ──────────────────────────────────────────────────────────────
# This ensures the game only runs when the script is executed directly
# (not when imported as a module)

if __name__ == "__main__":
    try:
        run_quiz()
    except KeyboardInterrupt:
        # Handle Ctrl+C gracefully - show exit message
        print_colored("\n\n  👋 Thanks for playing! Goodbye!\n", CYAN, BOLD)
    except Exception as e:
        # Handle any unexpected errors
        print_colored(f"\n  ❌ An error occurred: {e}", RED, BOLD)
        print_colored("  Please try again or report this issue.", YELLOW)

