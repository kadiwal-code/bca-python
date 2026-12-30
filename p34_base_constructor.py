class Person:
    def __init__(self, name):
        self.name = name


class StudentWithSuper(Person):
    def __init__(self, name, course):
        super().__init__(name)
        self.course = course


class StudentDirect(Person):
    def __init__(self, name, course):
        Person.__init__(self, name)
        self.course = course


first = StudentWithSuper("Asha", "BCA")
second = StudentDirect("Dev", "BCA")

print(f"Using super(): {first.name}, {first.course}")
print(f"Using direct call: {second.name}, {second.course}")
