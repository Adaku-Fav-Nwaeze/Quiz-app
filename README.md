# Multiple Choice Quiz

A Python-based quiz program that loads questions from a JSON file. The quiz presents multiple-choice questions, collects user answers, calculates scores, and displays the final result.

## Features
- Loads questions from a `.json` file
- Multiple-choice format
- Tracks correct answers and calculates score
- Supports adding custom questions in the JSON file

## How to Run
1. Clone this repository.
2. Ensure you have a JSON file (e.g., `questions.json`) with quiz questions in the format:
   ```json
   [
     {
       "question": "What is 2+2?",
       "options": ["3", "4", "5"],
       "answer": "4"
     }
   ]
   
Run:

python quiz_app.py
Answer the questions as they appear.

Example Usage
Question: What is 2+2?
1. 3
2. 4
3. 5
Enter your choice: 2

Requirements
Python 3.x
JSON file with quiz data
