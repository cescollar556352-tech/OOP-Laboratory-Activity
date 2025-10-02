def get_remarks(avg):
    if avg < 50:
        return "Dropped"
    elif avg < 75:
        return "Failed"
    elif 75 <= avg <= 79:
        return "Passed – Satisfactory"
    elif 80 <= avg <= 84:
        return "Passed – Good"
    elif 85 <= avg <= 89:
        return "Passed – Average"
    elif 90 <= avg <= 99:
        return "Passed – Very Good"
    elif avg == 100:
        return "Passed – Excellent"


def main():
    grades = []

    print("Problem 2: Student Grading System")
    print("Enter grades (0–100). Enter -1 to stop.\n")

    while True:
        grade = int(input("Enter grade: "))

        if grade == -1:   
            break
        elif 0 <= grade <= 100:
            grades.append(grade)
        else:
            print("Invalid grade! Must be between 0 and 100.")

    if not grades:
        print("\nNo valid grades entered!")
        return

    
    print("\nEntered Grades:", grades)

    
    avg = sum(grades) / len(grades)

    
    point = ((100 - avg) + 10) / 10

    
    remarks = get_remarks(avg)

    
    print(f"Average = {avg:.2f}")
    print(f"Point Grade = {point:.2f}")
    print(f"Remarks = {remarks}")



if __name__ == "__main__":
    main()
