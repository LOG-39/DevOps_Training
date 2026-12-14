class Dog:
    species = "Canine"  # Class attribute

    def __init__(self, name, age):
        self.name = name  # Instance attribute
        self.age = age  # Instance attribute
        self.__medicalHistory = 'Cavities'

    def get_medicalHistory(self):
        return self.__medicalHistory

# Creating an object of the Dog class
dog1 = Dog("Buddy", 3)
print(dog1.get_medicalHistory())
print("Dog 1's name : "+dog1.name) 
print("Species : "+dog1.species)
dog2 = Dog("Shero", 6)
print("*************************NEXT***********************************")
print(dog1.get_medicalHistory())
print("Dog 2's name : "+dog1.name) 
print("Species : "+dog1.species)