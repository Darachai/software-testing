def calculate_grade(score):
    if score < 0 or score > 100:
        return "Invalid Score"
    elif score >= 80:
        return "Grade A"
    elif score >= 70:
        return "Grade B"
    elif score >= 60:
        return "Grade C"
    elif score >= 50:
        return "Grade D"
    else:
        return "Grade F"


def main():
    try:
        score = float(input("Enter score (0-100): "))
        result = calculate_grade(score)
        print("Result:", result)
    except ValueError:
        print("Invalid input. Please enter a number.")


if __name__ == "__main__":
    main()