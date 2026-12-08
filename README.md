# Quiz Game

An interactive multiple-choice quiz game built with Python. Questions appear in random order, you answer with A, B, C or D, and the program tells you right away whether you were correct. At the end it shows your final score.

## Features

- Multiple-choice questions with four options (A, B, C, D)
- Questions are shuffled every time you play
- Instant feedback after each answer
- Score tracking with a final score at the end
- Input validation: invalid entries are rejected and you are asked again
- Answers are not case-sensitive (`a` and `A` both work)

## Built With

- Python 3
- Lists and dictionaries to store questions, options and answers
- Conditionals and loops for the quiz logic
- The `random` module to shuffle questions
- Input validation using a `while` loop

## Requirements

- Python 3.x ([download here](https://www.python.org/downloads/))

No external libraries are needed.

## How to Run

1. Clone this repository:
   ```
   git clone https://github.com/mohith-gogula/quiz-game.git
   ```
2. Go into the project folder:
   ```
   cd quiz-game
   ```
3. Run the program:
   ```
   python quiz_game.py
   ```

## Example Usage

```
Which keyword defines a function?
A. func
B. define
C. def
D. function
Enter your answer (A/B/C/D): c
Correct answer!

Which method adds an item to a list?
A. add()
B. append()
C. insert_end()
D. push()
Enter your answer (A/B/C/D): x
Invalid input! Try again.
Enter your answer (A/B/C/D): a
Wrong answer!

Your final score: 1/2
```

## How to Add Your Own Questions

Open the file and add a new dictionary to the `questions` list:

```python
{
    "question": "Your question here?",
    "options": ["Option 1", "Option 2", "Option 3", "Option 4"],
    "answer": "A"
}
```

Set `answer` to the letter of the correct option (A, B, C or D). Each question needs exactly four options.

## What I Learned

- Storing structured data with lists of dictionaries
- Shuffling data using the `random` module
- Validating user input with loops
- Tracking and displaying a score

## Author

**Gogula Mohith Sri Manikanta**
- GitHub: [mohith-gogula](https://github.com/mohith-gogula)
- LinkedIn: [mohith-gogula](https://linkedin.com/in/mohith-gogula)
- Email: gogulamohith7@gmail.com
