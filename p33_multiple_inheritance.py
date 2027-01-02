class Father:
    def show_father(self):
        print("Father: Ramesh")
class Mother:
    def show_mother(self):
        print("Mother: Sita")
class Child(Father, Mother):
    def show_child(self):
        print("Child: Asha")
child = Child()
child.show_father()
child.show_mother()
child.show_child()
