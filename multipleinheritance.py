class Father:
    def show(self):
        print("This is father class")

class Mother:
    def display(self):
        print("This is mother class")

class Child(Father, Mother):
    def result(self):
        print("This is child class")

obj = Child()

obj.show()
obj.display()
obj.result()