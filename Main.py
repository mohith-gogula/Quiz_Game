
import random

questions = [
    {
        "question": "Which language are we learning?",
        "options": ["Java", "Python", "C++", "HTML"],
        "answer": "B"
    },
    {
        "question": "Which data type stores key-value pairs?",
        "options": ["List", "Tuple", "Dictionary", "Set"],
        "answer": "C"
    },
    {
        "question": "Which keyword defines a function?",
        "options": ["func", "define", "def", "function"],
        "answer": "C"
    },
    {
        "question": "Which method adds an item to a list?",
        "options": ["add()", "append()", "insert_end()", "push()"],
        "answer": "B"
    },
    {
        "question": "Which keyword handles exceptions?",
        "options": ["try", "loop", "check", "test"],
        "answer": "A"
    }
]

random.shuffle(questions)

def run_quiz():
    score = 0

    for q in questions:
        print("\n" + q["question"])

        options = ["A", "B", "C", "D"]

        for i in range(4):
            print(f"{options[i]}. {q['options'][i]}")

        while True:
            answer = input("Enter your answer (A/B/C/D): ").upper()

            if answer in ["A", "B", "C", "D"]:
                break

            print("Invalid input! Try again.")

        if answer == q["answer"]:
            print("Correct answer!")
            score += 1
        else:
            print("Wrong answer!")

    print(f"\nYour final score: {score}/{len(questions)}")


run_quiz()

