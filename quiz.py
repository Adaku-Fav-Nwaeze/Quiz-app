import json
import random
import time

# Load questions from the JSON file
with open('question.json') as file:
    questions = json.load(file)

score = 0
time_limit = 10 # seconds

# Loop through questions
for i, question in enumerate(questions):
    print(f"\nQuestion {i+1}: {question['question']}")

    # Shuffle a copy of the options to avoid changing the original list
    options = question['options'][:]
    random.shuffle(options)

    # Print the shuffled options
    for index, option in enumerate(options):
        print(f"{index + 1}. {option}")

    # Record the time before input
    start_time = time.time()
    user_input = input(f"Enter the number of your answer (you have {time_limit} seconds): ")
    elapsed_time = time.time() - start_time

    # If time is up
    if elapsed_time > time_limit:
        print("Time's up! Moving to the next")
        continue

    # Try to validate and check answer
    try:
        selected_option = options[int(user_input) - 1]
        if selected_option == question['answer']:
            print("Correct!")
            score += 1
        else:
            print(f"Wrong. Correct answer is: {question['answer']}")
    except:
        print(" Invalid input. Skipping question.")

# Final score
print(f"\n Your final score is {score}/{len(questions)}")

