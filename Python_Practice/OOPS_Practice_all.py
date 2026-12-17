# Student Performance Management System
# OOP practice using classes and objects


class Student:

    school_name = "Green Valley School"  # class property
    student_count = 0

    # Inner class to store a subject and its marks
    class Subject:
        def __init__(self, name, marks):
            self.name = name
            self.marks = marks

        def __str__(self):#method that controls how an object is displayed as a string.
            return self.name + ": " + str(self.marks)

    # Constructor
    def __init__(self, name, roll_no):
        self.name = name
        self.roll_no = roll_no
        self.subjects = []#empty list for storing the subjects of the particular student.
        self.__total = 0  # private variable
        Student.student_count += 1

    # Add subject marks
    def add_subject(self, subject_name, marks):
        if 0 <= marks <= 100:
            subject = Student.Subject(subject_name, marks)
            self.subjects.append(subject)
            self.__total += marks
        else:
            print("Marks should be between 0 and 100.")

    # Calculate average
    def calculate_average(self):
        if len(self.subjects) == 0:
            return 0
        return self.__total / len(self.subjects)

    # Calculate grade
    def calculate_grade(self):
        average = self.calculate_average()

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

    # Encapsulation: to retreive the value
    def get_total(self):
        return self.__total

    # Encapsulation: to update a value
    def set_total(self, total):
        if total >= 0:
            self.__total = total

    # Display student details
    def show_details(self):
        print("\nStudent Name:", self.name)
        print("Roll Number:", self.roll_no)
        print("School:", Student.school_name)

        print("Subject Marks:")
        for subject in self.subjects:
            print(subject)

        print("Total Marks:", self.get_total())
        print("Average:", round(self.calculate_average(), 2))
        print("Grade:", self.calculate_grade())

    # Class method
    @classmethod
    def change_school(cls, new_name):
        cls.school_name = new_name

    # Magic method
    def __str__(self):
        return self.name + " (" + str(self.roll_no) + ")"

    # Magic method
    def __len__(self):
        return len(self.subjects)


# Inheritance: SportsStudent gets features from Student
class SportsStudent(Student):

    def __init__(self, name, roll_no, sport):
        super().__init__(name, roll_no)#used to access functionality from the parent class.
        self.sport = sport

    # Method overriding and polymorphism
    def show_details(self):
        super().show_details()
        print("Sport:", self.sport)


# Create student objects
student1 = Student("Rasika", 101)
student1.add_subject("English", 85)
student1.add_subject("Maths", 92)
student1.add_subject("Science", 78)

student2 = SportsStudent("Riya", 102, "Badminton")
student2.add_subject("English", 90)
student2.add_subject("Maths", 88)
student2.add_subject("Science", 95)


# Display details
student1.show_details()
student2.show_details()


# Accessing object properties using self-created objects
print("\nStudent object:", student1)
print("Number of subjects for", student1.name, ":", len(student1))


# Class property and class method
print("\nTotal students:", Student.student_count)
Student.change_school("Sunrise Public School")
print("Updated school name:", Student.school_name)


# Polymorphism: same method call works for different student objects
print("\nStudent details using polymorphism:")
student_list = [student1, student2]

for student in student_list:
    student.show_details()
