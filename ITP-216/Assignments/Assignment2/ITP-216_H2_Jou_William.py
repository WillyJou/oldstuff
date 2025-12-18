# William Jou, wcjou@usc.edu
# ITP 216, Fall 2024
# Section: 20243
# Assignment 2
# Description:
# Organizing pet names and types into a dictionary and allowing the user to add, remove,
# or see all of their pets

# defining main function
def main():
    # copy and pasted pet name data
    cats_names = ('Cassandra', 'Sir Whiskington', 'Truck')
    dogs_names = {'Barkey McBarkface', 'Leeloo Dallas', 'Taro'}
    parrots_names = ['Squawk', 'Squawk 2: the Squawkquel', 'Larry']

    # copy and pasted names and animal types
    names = ['peter', 'paul', 'mary']
    animal_types = ('cat', 'cat', 'hamster')

    # starting dictionary with all the animal names organized by type
    animal_dict = {
        'cat': list(cats_names),
        'dog': list(dogs_names),
        'parrot': parrots_names
    }
    # initializing an index at 0 to pair the names with animal types
    index = 0
    # looping through the animal types and names to add them to the dictionary
    for type in animal_types:
        if type in animal_dict:
            animal_dict[type].append(names[index])
        else:
            animal_dict[type] = [names[index]]
        index += 1

    # initializing the number of animals as 0
    num_animals = 0
    # looping through each animal type in the dictionary
    for key in animal_dict:
        # adding the list length of each animal type to the number of animals
        num_animals += len(animal_dict[key])

    # printing the user's options
    print("Please choose from the following options: ")
    print("1. See all your pets' names.")
    print("2. Add a pet.")
    print("3. Exit")
    # asking user for their input and storing it in user_input variable
    user_input = ''
    # while loop that asks user for input unless user asks to exit
    while user_input != '3':
        user_input = input("What would you like to do? (1, 2, 3): ")
        print()
        # checking for a valid input of 1,2, or 3
        if user_input != '1' and user_input != '2' and user_input != '3':
            print('Invalid option. Please choose again...')
            print()
        # if user chooses 1, it prints the number of animals and all the animal names organized by type
        elif user_input == '1':
            print('You have', num_animals, 'animals.')
            for type, name in animal_dict.items():
                print(type + ': ' + ', '.join(name))

            print()

        # if user chooses 2, user gets asked to input an animal type and name and it's added to the dictionary
        elif user_input == '2':
            animal_type = input('What kind of animal is this?: ')
            animal_name = input('What is the name of the ' + animal_type + '?: ')
            # if the animal type is already in the dictionary, it just adds the name to the existing list in the dictionary
            if animal_type in animal_dict:
                animal_dict[animal_type].append(animal_name)
            # if the animal type isn't already in the dictionary, it adds a new key value pair, with the new name as the first value in the new key
            else:
                animal_dict[animal_type] = [animal_name]
            # incrementing the number of animals by 1 once the new animal is added
            num_animals += 1
            print('Great! ' + animal_name + ' the ' + animal_type + ' is now added to your pets.')
            print()
        # if the user chooses 3, a message is printed to the user and the loop ends
        elif user_input == '3':
            print('Goodbye!')
            print()

# calling the main function
if __name__ == '__main__':
    main()