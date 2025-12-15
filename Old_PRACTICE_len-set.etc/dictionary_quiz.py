# Define the quiz questions and answers
quiz = {
    "What is the capital of France?": "Paris",
    "What is 2 + 2?": "4",
    "What is the color of the sky?": "blue",
    "Who wrote 'Romeo and Juliet'?": "Shakespeare"
}

# Variable to keep track of the score
score = 0

# Loop through the quiz dictionary
for question, correct_answer in quiz.items():
    # Ask the user the question
    user_answer = input(question + " ")

    # Check if the answer is correct
    if user_answer.lower() == correct_answer.lower():
        print("Correct!")
        score += 1
    else:
        print("Wrong! The correct answer is:", correct_answer)

# Display the final score
print(f"Your final score is {score} out of {len(quiz)}.")
