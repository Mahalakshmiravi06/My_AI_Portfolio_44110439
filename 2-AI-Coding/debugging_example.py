
correct_answer = "Python"

user_answer = input("Enter your answer: ")

if user_answer.strip().lower() == correct_answer.lower():
    print("Correct answer!")
else:
    print("Wrong answer!")
