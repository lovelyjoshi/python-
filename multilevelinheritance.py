class Grandfather:
    def show(self):
        print("Grandfather class")

class Father(Grandfather):
    def display(self):
        print("Father class")

class Child(Father):
    def result(self):
        print("Child class")

obj = Child()

obj.show()
obj.display()
obj.result()