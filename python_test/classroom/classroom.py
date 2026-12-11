class Person:
    def __init__(self, name, address, age):
        self.name = name
        self.address = address
        self.age = age
    
    def describe(self):
        return "Person({},{})".format(self.name, self.age)

    def greet(self):
        print('Greetings form the perrson'+self.name)    

person1 = Person('Alice', '123 Main St', 30)
print(person1.describe())