class parrot:
    # class variable 
    species = "bird"

    def __init__(self, name , age ):
        self.name = name
        self.age = age 

    # instance method to sing
    def sing(self):
        print(f"{self.name} is singing a beautiful song")

    # instance method to dance
    def dance(self):
        print(f"{self.name} is dancing happily")

# create instances of parrot 
parrot1 = parrot("polly", 2)
parrot2 = parrot("kiwi", 1)

print("parrot species", parrot1.species)

print(f"parrot1 name  {parrot1.name} age {parrot1.age}")
print(f"parrot1 name  {parrot1.name} age {parrot2.age}")


# call instance method 
parrot1.sing()
parrot1.dance()
parrot2.sing()
parrot2.dance()


        