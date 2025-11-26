# MCQ-KBC-

A simple command-line Multiple Choice Question (MCQ) quiz game inspired by Kaun Banega Crorepati (KBC), where players answer questions to win increasing amounts of virtual rupees.

## Features

- **Progressive Difficulty**: Questions increase in difficulty and prize value.
- **Prize Accumulation**: Correct answers accumulate winnings; wrong answers end the game.
- **Two Implementations**:
  - `mcq.py`: Uses nested if-else statements for a linear quiz flow.
  - `mcq-function.py`: Uses separate functions for each question, with a main loop for better modularity.

## Files

- `mcq.py`: The original quiz implementation with nested logic.
- `mcq-function.py`: An enhanced version using functions for each question.
- `README.md`: This file.

## How to Run

1. Ensure you have Python installed (version 3.x recommended).
2. Navigate to the project directory: `cd /Users/akshat/Desktop/bs`
3. Run the desired quiz:
   - For the nested version: `python mcq.py`
   - For the function-based version: `python mcq-function.py`
4. Follow the on-screen prompts to answer questions by entering A, B, C, or D.

## Gameplay

- Each question has 4 options (A, B, C, D).
- Answer correctly to proceed and add to your total winnings.
- Answer incorrectly to end the game and display your final total.
- Complete all questions to win the maximum prize!

## Example Output

```text
Welcome to the MCQ Quiz!

Question 1: Which country has the highest life expectancy?
A. Hong Kong
B. Nepal
C. Brazil
D. Europe
Please enter your choice (A, B, C, or D): A

Correct! You won 100 rupees.
Total won so far: 100 rupees.
Next question:
...
```

## Requirements

- Python 3.x

## Contributing

Feel free to add more questions, improve the UI, or refactor the code. Pull requests are welcome!

## License

This project is open-source. Use it as you wish.

