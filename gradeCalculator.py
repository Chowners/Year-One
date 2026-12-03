def grader():
    score = int(input("Enter your score: "))
    if score < 20:
        grade = "U"
    elif score < 30 and score > 19:
        grade = "E"
    elif score < 46 and score > 30:
        grade = "D"
    elif score < 60 and score > 45:
        grade = "C"
    elif score < 76 and score > 60:
        grade = "B"
    elif score < 90 and score > 75:
        grade = "A"
    elif score >= 90:
        grade = "A*"
    else:
        print("Error!")
    return grade
print(grader())