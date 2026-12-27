class dog:
    def speak(self):
        return 'woof!'
class cat:
    def speak(self):
        return 'Meow!'
class duck:
    def speak(self):
        return 'Quack'
animals = [dog(), cat(), duck()]
for animal in animals:
    print(animal.speak())