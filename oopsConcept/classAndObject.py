class Dog:
    def __init__(self,name,age):
        self.name=name
        self.age=age
    def bark(self):
        print(f'{self.name} says woof!')
    def have_birthday(self):
        self.age +=1

my_dog= Dog('Mile',3)
my_dog1= Dog('Milet',5)
my_dog.bark()
print(my_dog.age)
my_dog.have_birthday()
print(my_dog.age)
my_dog1.bark()