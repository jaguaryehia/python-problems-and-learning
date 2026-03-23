    # Basic Percentage Calculator
    def calculate_percentage(obtained, total):
        percentage = (obtained / total) * 100
        return percentage
     
    # Input from user
    obtained_marks = float(input("Enter obtained marks: "))
    total_marks = float(input("Enter total marks: "))
     
    # Calculate percentage
    result = calculate_percentage(obtained_marks, total_marks)
    print(f"Your percentage is: {result}%")