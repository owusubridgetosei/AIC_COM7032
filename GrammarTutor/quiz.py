from ontology import onto 
import csv
import os
from datetime import datetime
score = 0
total = 0 
print("Welcome to the Intelligent English Grammar Tutor")
print("Answer the following grammar questions.")
student_id = input("Enter your student ID: ")
for exercise in onto.Exercise.instances():
    if not exercise.questionText or not exercise.correctAnswer:
        continue
    question = exercise.questionText[0]
    correct_answer = exercise.correctAnswer[0]
    print("\nQuestion:", question)
    student_answer = input("Your answer: ")
    if student_answer.strip().lower() == correct_answer.strip().lower():
        print("Correct! Well done.")
        score += 1
    else:
        print("Incorrect")
        print("The correct answer is:", correct_answer)
    total +=1
print("\nQuiz completed!")
print("Your score:", score, "out of", total)
if total > 0:
    percentage = (score / total) * 100
    print("percentage:", round(percentage, 2), "%")
print("\nLearning Recommendation:")
if percentage >= 80:
    print("Knowledge Level: Advanced")
    print("Recommendation: Practise more grammar exercises.")
elif percentage >= 50:
    print("Knowledge Level: Intermediate")
    print("Recommendation: Practise more grammar exercises.")
else:
    print("Knowledge Level: Beginner")
    print("Recommendation: Review basic grammar rules and examples.")
file_exists = os.path.isfile("student_performance.csv")
with open("student_performaance.csv", "a", newline="") as file:
    writer = csv.writer(file    )
    if not file_exists:
        writer.writerow([
            "StudentID", "Score", "Total",
            "percentage", "Date"
        ])
    writer.writerow([
        student_id, score, total,
        round(percentage, 2),
        datetime.now().isoformat()
    ])
print("Student performance saved successfully!")
