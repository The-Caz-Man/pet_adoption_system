#Classes
class AdoptionCenter():
    def __init__(self, center_name, city, available_pets = {}):
        self.center_name = center_name
        self.city = city
        #The dictionary below keeps track of the store's inventory.
        self.available_pets = available_pets
    
    def add_to_available_pets(self, pet_type, quantity, fee = -1):
        '''
        If the store owner were to add more pets to pets, this 
        method would be used to add to the inventory.
        '''
        if pet_type not in self.available_pets:
            self.available_pets[pet_type] = [quantity, fee]
        else:
            self.available_pets[pet_type][0] += quantity
    
    def remove_from_available_pets(self, pet_type, quantity):
        '''
        If pets were to be removed from the inventory, this
        method would be used.
        '''
        self.available_pets[pet_type][0] -= quantity

    def set_center_name(self, new_name):
        self.center_name = new_name

    def set_city(self, new_city):
        self.city = new_city

    def display_available_pets(self):
        '''
        Displays all pets currently available in the store's
        inventory. Pets with inventory 0 are skipped.
        '''
        print("Available Pets")
        for k,v in self.available_pets.items():
            if v[0] > 0:
                print(f"{k} - ${v[1]:.2f}")
        print()

    def display(self):
        '''
        Displays store name, city, and pets available.
        '''
        print(f"{self.center_name}, {self.city}")
        print()
        self.display_available_pets()
        
    def __str__(self):
        return f"{self.center_name}, {self.city}"


class PetSystem(AdoptionCenter):
    def __init__(self, center_name, city, available_pets = {}, adoptions = {}):
        super().__init__(center_name, city, available_pets)
        self.adoptions = adoptions
        self.total = 0
        
    def adopt_pet(self):
        '''
        Asks user for a pet they'd like to adopt and how many.
        Asks user for new input if the store does not have the
        animal, if they enter an amount less than one, or if
        the amount exceeds what is in the inventory.
        '''
        while True:
            try:
                pet_type = input("Enter pet you want to adopt:\n")
                if (pet_type not in self.available_pets) or (self.available_pets[pet_type][0] < 1):
                    raise ValueError("Invalid pet. Please choose from the available list.")
                break
            except ValueError as e:
                print(e)
        while True:
            try:
                quantity = int(input("How many do you want to adopt?\n"))
                if (quantity > self.available_pets[pet_type][0]) or (quantity <= 0):
                    raise ValueError("Not a valid amount.")
                break
            except ValueError:
                print("Invalid input. Please enter a valid number.")
        print()
        if pet_type not in self.adoptions:
            self.adoptions[pet_type] = quantity
        else:
            self.adoptions[pet_type] += quantity
        price = self.available_pets[pet_type][1] * quantity
        self.total += price
        self.remove_from_available_pets(pet_type, quantity)
        print(f"Adoption confirmed for {quantity} {pet_type}(s) at {self}.")
        print(f"Total so far: ${self.total:.2f}")
        print()

    def return_pet(self):
        '''
        Asks user how many of which pet (they have currently adopted)
        they'd like to return.
        '''
        while True:
            try:
                pet_type = input("Enter pet you want to return:\n")
                if (pet_type not in self.adoptions):
                    raise ValueError("Invalid pet. Please choose from the available list.")
                break
            except ValueError as e:
                print(e)
        while True:
            try:
                quantity = int(input("How many do you want to return?\n"))
                if (quantity <= 0) or (quantity > self.adoptions[pet_type]):
                    raise ValueError("Not a valid amount.")
                break
            except ValueError:
                print("Invalid input. Please enter a valid number.")
        print()
        self.adoptions[pet_type] -= quantity
        if self.adoptions[pet_type] == 0:
            del self.adoptions[pet_type]
        self.total -= (self.available_pets[pet_type][1] * quantity)
        print("Return processed.")
        if pet_type not in self.adoptions:
            print(f"Remaining {pet_type} adoptions: 0")
        else: 
            print(f"Remaining {pet_type} adoptions: {self.adoptions[pet_type]}")
        print(f"Updated total fee: ${self.total:.2f}")
        print()
        self.add_to_available_pets(pet_type, quantity)

    def display(self):
        '''
        Displays a final adoption summary.
        '''
        print("===== Final Adoption Summary =====")
        print(f"Center Name: {self.center_name}")
        print(f"City: {self.city}")
        print()
        print("----- Adopted Pets -----")
        if self.adoptions == {}:
            print("None")
        else:
            for k,v in self.adoptions.items():
                print(f"{k} - {v}")
        print()
        print("----- Final Fee -----")
        print(f"Total Amount: ${self.total:.2f}")
        print()

#Main program
if __name__ == "__main__":

    '''
    This is the pet store's inventory and prices.
    Inventory is at index 0 and price is at index 1.
    '''
    available_pets = {
        "Dog": [50, 120],
        "Cat": [50, 90],
        "Rabit": [50, 60],
        "Parrot": [10, 120],
        "Hamster": [100, 40]
    }

    pet_store = PetSystem("The Pet Store", "Kansas City", available_pets)

    
    print("Welcome to the Pet Adoption Center System!")
    print()

    while True:
        try:
            store_name = input("Enter adoption center name:\n")
            if store_name != "The Pet Store":
                raise ValueError("Unkown store.")
            break
        except ValueError:
            print("This store isn't in our system.")
    print()

    while True:
        try:
            city_name = input("Enter city:\n")
            if city_name != "Kansas City":
                raise ValueError("Unkown city.")
            break
        except ValueError:
            print("This store isn't in your entered city.")
    print()

    while True:
        pet_store.display_available_pets()
        while True:
            try:
                adopt_or_return = input("Would you like to adopt a pet, return a pet, or quit? (a/r/q)\n")
                if (adopt_or_return != "a") and (adopt_or_return != "r") and (adopt_or_return != "q"):
                    raise ValueError("Invalid input.")
                break
            except ValueError as e:
                print(e)
        print()

        if adopt_or_return == "a":
            pet_store.adopt_pet()
        elif adopt_or_return == "r":
            if pet_store.adoptions != {}:
                pet_store.return_pet()
            else:
                print("You have no pets to return.")
                print()
        elif adopt_or_return == "q":
            break
    
    print("Thanks for using the Pet Adoption Center System!")
    print()
    pet_store.display()


