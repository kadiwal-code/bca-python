class Person:
    def __init__(self, name):
        self.name = name
class Address:
    def __init__(self, city):
        self.city = city
class Student(Person, Address):
    def __init__(self, name, city, course):
        Person.__init__(self, name)
        Address.__init__(self, city)
        self.course = course
    def show(self):
        print(self.name, "from", self.city, "studies", self.course)
student = Student("Asha", "Ahmedabad", "BCA")
student.show()
