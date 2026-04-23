"""
Project 3 - Quiz Game Application
SoftGrowTech Internship Task 2
A multiple-choice quiz game with scoring and result display.
"""

import random


# ─────────────────────────────────────────────
#  Question Bank
# ─────────────────────────────────────────────
QUESTIONS = [
    {
        "question": "What does CPU stand for?",
        "options": ["A) Central Process Unit",
                    "B) Central Processing Unit",
                    "C) Computer Personal Unit",
                    "D) Core Processing Unit"],
        "answer": "B"
    },
    {
        "question": "Which programming language is known as the 'language of the web'?",
        "options": ["A) Python",
                    "B) Java",
                    "C) JavaScript",
                    "D) C++"],
        "answer": "C"
    },
    {
        "question": "What is the output of: print(2 ** 8) in Python?",
        "options": ["A) 16",
                    "B) 64",
                    "C) 128",
                    "D) 256"],
        "answer": "D"
    },
    {
        "question": "Which data structure works on a LIFO (Last In, First Out) principle?",
        "options": ["A) Queue",
                    "B) Stack",
                    "C) Array",
                    "D) Linked List"],
        "answer": "B"
    },
    {
        "question": "What does 'git clone' do?",
        "options": ["A) Creates a new branch",
                    "B) Deletes a repository",
                    "C) Copies a remote repository locally",
                    "D) Commits staged changes"],
        "answer": "C"
    },
    {
        "question": "Which module in Python is used to generate random numbers?",
        "options": ["A) math",
                    "B) random",
                    "C) os",
                    "D) sys"],
        "answer": "B"
    },
    {
        "question": "What is the time complexity of binary search?",
        "options": ["A) O(n)",
                    "B) O(n²)",
                    "C) O(log n)",
                    "D) O(1)"],
        "answer": "C"
    },
    {
        "question": "HTML stands for?",
        "options": ["A) Hyper Text Markup Language",
                    "B) High Transfer Markup Language",
                    "C) Hyper Transfer Machine Language",
                    "D) Home Tool Markup Language"],
        "answer": "A"
    },
    {
        "question": "Which keyword is used to define a function in Python?",
        "options": ["A) function",
                    "B) func",
                    "C) define",
                    "D) def"],
        "answer": "D"
    },
    {
        "question": "What does OOP stand for?",
        "options": ["A) Object Oriented Programming",
                    "B) Online Operating Protocol",
                    "C) Open Object Processing",
                    "D) Operational Output Program"],
        "answer": "A"
    },
]


# ─────────────────────────────────────────────
#  Helpers
# ─────────────────────────────────────────────
def get_valid_answer(valid_choices):
    """Prompt until the user enters a valid option letter."""
    while True:
        user_input = input("  Your answer (A/B/C/D): ").strip().upper()
        if user_input in valid_choices:
            return user_input
        print("  ⚠️  Invalid choice. Please enter A, B, C, or D.")


def get_result_message(score, total):
    """Return an emoji + message based on the score percentage."""
    percentage = (score / total) * 100
    if percentage == 100:
        return "🏆 Perfect Score! Outstanding!"
    elif percentage >= 80:
        return "🌟 Excellent! You did great!"
    elif percentage >= 60:
        return "✅ Good job! Keep learning!"
    elif percentage >= 40:
        return "📚 Fair attempt. Study more!"
    else:
        return "💪 Don't give up! Practice makes perfect!"


# ─────────────────────────────────────────────
#  Main Game
# ─────────────────────────────────────────────
def run_quiz(num_questions=5, shuffle=True):
    """Run the quiz and return the final score."""

    questions = QUESTIONS.copy()
    if shuffle:
        random.shuffle(questions)
    questions = questions[:num_questions]

    score = 0
    wrong_answers = []

    print("\n" + "=" * 52)
    print("  📝 Quiz started! Answer each question carefully.")
    print("=" * 52)

    for index, q in enumerate(questions, start=1):
        print(f"\n  Question {index}/{num_questions}:")
        print(f"  {q['question']}\n")
        for option in q["options"]:
            print(f"    {option}")

        user_answer = get_valid_answer(["A", "B", "C", "D"])

        if user_answer == q["answer"]:
            print("  ✅ Correct!\n")
            score += 1
        else:
            correct_text = next(
                opt for opt in q["options"] if opt.startswith(q["answer"])
            )
            print(f"  ❌ Wrong! Correct answer: {correct_text}\n")
            wrong_answers.append({
                "question": q["question"],
                "your_answer": user_answer,
                "correct_answer": correct_text
            })

        print(f"  Score so far: {score}/{index}")
        print("  " + "-" * 48)

    return score, num_questions, wrong_answers


def display_results(score, total, wrong_answers):
    """Display the final results and review."""
    percentage = (score / total) * 100
    message = get_result_message(score, total)

    print("\n" + "=" * 52)
    print("               🎯 QUIZ RESULTS")
    print("=" * 52)
    print(f"  Final Score : {score} / {total}")
    print(f"  Percentage  : {percentage:.1f}%")
    print(f"  Result      : {message}")
    print("=" * 52)

    if wrong_answers:
        print("\n  📋 Review – Questions you got wrong:\n")
        for i, item in enumerate(wrong_answers, start=1):
            print(f"  {i}. {item['question']}")
            print(f"     Your answer   : {item['your_answer']}")
            print(f"     Correct answer: {item['correct_answer']}\n")


def main():
    print("=" * 52)
    print("       🧠 Python Quiz Game Application")
    print("            SoftGrowTech – Task 2")
    print("=" * 52)

    print(f"\n  Welcome! There are {len(QUESTIONS)} questions in the bank.")

    while True:
        try:
            num = int(input(f"  How many questions do you want? (1–{len(QUESTIONS)}): ").strip())
            if 1 <= num <= len(QUESTIONS):
                break
            print(f"  ⚠️  Please enter a number between 1 and {len(QUESTIONS)}.")
        except ValueError:
            print("  ⚠️  Invalid input. Please enter a whole number.")

    score, total, wrong = run_quiz(num_questions=num, shuffle=True)
    display_results(score, total, wrong)

    # Play again loop
    while True:
        again = input("\n🔄 Play again? [y/n]: ").strip().lower()
        if again in ("y", "yes"):
            score, total, wrong = run_quiz(num_questions=num, shuffle=True)
            display_results(score, total, wrong)
        elif again in ("n", "no"):
            print("\n👋 Thanks for playing! Goodbye!\n")
            break
        else:
            print("  ⚠️  Please enter 'y' or 'n'.")


if __name__ == "__main__":
    main()
