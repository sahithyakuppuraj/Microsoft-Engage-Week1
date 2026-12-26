
questions = [
    {
        "question": "1. What is the output of print(type(10.5))?",
        "options": ["A. int", "B. float", "C. str", "D. bool"],
        "answer": "B"
    },
    {
        "question": "2. Which data structure stores unique values?",
        "options": ["A. List", "B. Tuple", "C. Set", "D. String"],
        "answer": "C"
    },
    {
        "question": "3. What does len('Python') return?",
        "options": ["A. 5", "B. 6", "C. 7", "D. 8"],
        "answer": "B"
    },
    {
        "question": "4. Which keyword defines a function in Python?",
        "options": ["A. function", "B. define", "C. def", "D. fun"],
        "answer": "C"
    },
    {
        "question": "5. What is the output of 10 // 3?",
        "options": ["A. 3.33", "B. 3", "C. 1", "D. 4"],
        "answer": "B"
    },
    {
        "question": "6. Which loop is commonly used to iterate over a list?",
        "options": ["A. for", "B. switch", "C. case", "D. select"],
        "answer": "A"
    },
    {
        "question": "7. What does range(1, 5) generate?",
        "options": ["A. 1,2,3,4", "B. 1,2,3,4,5",
                    "C. 0,1,2,3,4", "D. 2,3,4,5"],
        "answer": "A"
    },
    {
        "question": "8. Which operator checks equality?",
        "options": ["A. =", "B. !=", "C. ==", "D. >="],
        "answer": "C"
    },
    {
        "question": "9. What is the result of bool([])?",
        "options": ["A. True", "B. False", "C. None", "D. Error"],
        "answer": "B"
    },
    {
        "question": "10. Which Git command records a snapshot?",
        "options": ["A. git push", "B. git commit",
                    "C. git pull", "D. git status"],
        "answer": "B"
    }
]

score = 0
results = []

print("MICROSOFT ENGAGE - WEEK 1")
print("PROGRAMMING BASELINE ASSESSMENT")
print("-" * 40)

for item in questions:
    print("\n" + item["question"])
    for option in item["options"]:
        print(option)

    answer = input("Your answer (A/B/C/D): ").strip().upper()

    if answer == item["answer"]:
        print("Correct!")
        score += 1
        results.append("PASS")
    else:
        print("Incorrect. Correct answer:", item["answer"])
        results.append("INCORRECT")

print("\n" + "=" * 40)
print("ASSESSMENT COMPLETED")
print("Score:", score, "/", len(questions))
print("Percentage:", round(score / len(questions) * 100, 2), "%")
print("This is a self-created baseline assessment.")
print("=" * 40)

with open("results/baseline_results.txt", "w") as file:
    file.write("MICROSOFT ENGAGE - WEEK 1\n")
    file.write("Programming Baseline Assessment\n\n")
    file.write(f"Score: {score}/{len(questions)}\n")
    file.write(
        f"Percentage: {round(score / len(questions) * 100, 2)}%\n"
    )
    file.write("\nQuestion Results:\n")

    for i, result in enumerate(results, start=1):
        file.write(f"Question {i}: {result}\n")

print("\nResults saved to results/baseline_results.txt")
