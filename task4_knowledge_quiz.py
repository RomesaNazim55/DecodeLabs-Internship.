def ask_question(question, correct_answer):
    """
    Ask a question and check whether the user's answer is correct.
    Returns 1 for a correct answer and 0 for an incorrect answer.
    """
    user_answer = input(f"\n{question}\nYour answer: ").strip()

    if user_answer.lower() == correct_answer.lower():
        print("Correct! +1 point.")
        return 1
    else:
        print(f"Incorrect. The correct answer is {correct_answer}.")
        return 0


def main():
    """Run the General Knowledge Quiz."""
    score = 0

    print("==========================================")
    print("       GENERAL KNOWLEDGE QUIZ")
    print("==========================================")
    print("Answer the following 3 questions.")
    print("You will receive 1 point for each")
    print("correct answer.")
    print("==========================================")

    # Question 1
    score += ask_question(
        "What is the capital of France?",
        "Paris"
    )

    # Question 2
    score += ask_question(
        "Which planet is known as the Red Planet?",
        "Mars"
    )

    # Question 3
    score += ask_question(
        "How many continents are there in the world?",
        "7"
    )

    # Display final result
    print("\n==========================================")
    print("              QUIZ RESULT")
    print("==========================================")
    print(f"Your final score is: {score}/3")

    if score == 3:
        print("Excellent! You got all questions correct!")
    elif score == 2:
        print("Great job! You performed very well.")
    elif score == 1:
        print("Good effort! Keep practicing.")
    else:
        print("Keep learning and try again!")

    print("==========================================")


if __name__ == "__main__":
    main()