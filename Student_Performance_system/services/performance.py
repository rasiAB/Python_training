
def calculate_total(marks):
    return sum(marks)


def calculate_average(marks):

    if len(marks) == 0:
        return 0

    total = calculate_total(marks)

    return round(total / len(marks), 2)


def calculate_grade(average):

    if average >= 90:
        return "A"

    elif average >= 75:
        return "B"

    elif average >= 60:
        return "C"

    elif average >= 40:
        return "D"

    else:
        return "F"
