# William Jou, wcjou@usc.edu
# ITP 216, Fall 2024
# Section: 20243
# Lab 6
# Description: Create comprehension and generator functions

# comprehension list that gets all the multiples of 7 from 1 to 1000
sevens = [i for i in range(1,1001) if i % 7 == 0]

# creates a comprehension dictionary using zip() function and the lists name and genus_and_species
name = ['Great potoo', 'Smew', 'Tundra bean goose', 'Southern pied babbler']
genus_and_species = ['Nyctibius grandis', 'Mergellus albellus', 'Anser serrirostris', 'Turdoides bicolor']

birdos = {name : genus_and_species for name, genus_and_species in zip(name, genus_and_species)}

# creating a generator expression that yields a number and its square
square_gen = ((num, num**2) for num in range(1,11))

#checking generator expression
for number, square in square_gen:
    print(number, 'squared:', square)


gen = (num**2 for num in range(1,4))

for num in gen:
    print(num)