# William Jou, wcjou@usc.edu
# ITP 216, Fall 2024
# Section: 20243
# Lab 2
# Description:
# This converts a user's input into multiple different data types
# and iterates through them to display them

# defining main function
def main():
    # asking for user input
    user_input = input('Please enter an input to be converted: ')

    # converting user input into a list
    input_list = list(user_input)

    # converting user input into a tuple
    input_tuple = tuple(user_input)

    # converting user input into a set
    input_set = set(user_input)

    # converting user input into a dictionary
    # initializing an empty dictionary
    input_dict = {}
    # looping through the items in the input set
    for key in input_set:
        # initializing those items as keys with values of 0 in the dictionary
        input_dict[key] = 0
        # looping through the user input list
        for char in input_list:
            # checking to see if the character in the list is equal to one of the keys
            if char == key:
                # if the key is already in the dictionary, the value of that key is incremented by 1
                input_dict[key] += 1

    # printing each character in the user input string
    print('string: ', end='')
    for char in user_input:
        print(char, end= ', ')
    print()
    # printing each character in the user input list
    print('list: ', end='')
    for char in input_list:
        print(char, end= ', ')
    print()
    # printing each character in the user input tuple
    print('tuple: ', end='')
    for char in input_tuple:
        print(char, end= ', ')
    print()
    # printing each character in the input set
    print('set: ', end='')
    for char in input_set:
        print(char, end= ', ')
    print()
    # printing each key value in the dictionary
    print('dictionary: ')
    for key in input_dict:
        print(key + ':', input_dict[key])

if __name__ == "__main__":
    main()