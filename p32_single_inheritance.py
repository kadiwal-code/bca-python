class Person:
    def greet(self):
        print("Hello from Person.")


class Student(Person):
    def study(self):
        print("Student is studying Python.")


student = Student()
student.greet()
student.study()
