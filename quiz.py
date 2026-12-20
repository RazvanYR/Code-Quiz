"""Core quiz logic for CodeQuiz."""

QUESTIONS = [
    {
        "question": "Which keyword defines a function in Python?",
        "choices": ["A) func", "B) def", "C) function", "D) define"],
        "answer": "B",
        "explanation": "Python uses the def keyword to define a function.",
    },
    {
        "question": "Which data type stores True or False?",
        "choices": ["A) str", "B) int", "C) bool", "D) list"],
        "answer": "C",
        "explanation": "bool is Python's Boolean data type.",
    },
    {
        "question": "Which symbol starts a comment in Python?",
        "choices": ["A) //", "B) <!--", "C) #", "D) **"],
        "answer": "C",
        "explanation": "A hash symbol (#) starts a single-line comment.",
    },
    {
        "question": "What does len([1, 2, 3]) return?",
        "choices": ["A) 2", "B) 3", "C) 4", "D) [1, 2, 3]"],
        "answer": "B",
        "explanation": "The list contains three items, so len returns 3.",
    },
    {
        "question": "Which collection uses key-value pairs?",
        "choices": ["A) tuple", "B) set", "C) list", "D) dict"],
        "answer": "D",
        "explanation": "A dictionary (dict) stores key-value pairs.",
    },
]


def grade_answer(user_answer: str, correct_answer: str) -> bool:
    """Compare a multiple-choice answer without case sensitivity."""
    return user_answer.strip().upper() == correct_answer.upper()


def calculate_score(answers: list[str], questions: list[dict] | None = None) -> int:
    """Return the number of correct answers."""
    quiz_questions = QUESTIONS if questions is None else questions
    return sum(
        grade_answer(answer, question["answer"])
        for answer, question in zip(answers, quiz_questions)
    )


def run_quiz(input_fn=input, output_fn=print) -> tuple[int, int]:
    """Run the interactive quiz and return (score, total)."""
    score = 0
    total = len(QUESTIONS)
    output_fn("\nWelcome to CodeQuiz! Answer with A, B, C, or D.\n")

    for number, question in enumerate(QUESTIONS, start=1):
        output_fn(f"{number}. {question['question']}")
        for choice in question["choices"]:
            output_fn(f"   {choice}")

        while True:
            answer = input_fn("Your answer: ").strip().upper()
            if answer in {"A", "B", "C", "D"}:
                break
            output_fn("Please enter A, B, C, or D.")

        if grade_answer(answer, question["answer"]):
            score += 1
            output_fn("Correct! " + question["explanation"] + "\n")
        else:
            output_fn(
                f"Not quite. Correct answer: {question['answer']}. "
                f"{question['explanation']}\n"
            )

    output_fn(f"Final score: {score}/{total}")
    if score == total:
        output_fn("Perfect score! Excellent work.")
    elif score >= total // 2:
        output_fn("Good effort. Keep practicing!")
    else:
        output_fn("Keep learning. You will improve with practice!")

    return score, total
