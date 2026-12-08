class Student:
    def __init__(self, name, grade):
        self.name = name
        self.grade = grade

    def get_name(self):
        return self.name

    def get_grade(self):
        return self.grade

    def set_name(self, name):
        self.name = name

    def set_grade(self, grade):
        self.grade = grade


def main():
    student1 = Student("Alice", 95)
    student2 = Student("Bob", 82)

    print("Name:", student1.get_name(), "Grade:", student1.get_grade())
    print("Name:", student2.get_name(), "Grade:", student2.get_grade())

    student1.set_grade(95)

    print()
    print("After the change:")
    print("Name:", student1.get_name(), "Grade:", student1.get_grade())


main()
