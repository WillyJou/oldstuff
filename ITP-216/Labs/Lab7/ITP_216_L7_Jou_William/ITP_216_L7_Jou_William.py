# William Jou, wcjou@usc.edu
# ITP 216, Fall 2024
# Section: 20243
# Lab 7
# Description: using decorators to extend the functionality of a function to validate args and kwargs

import functools


'''
validator decorator that takes in the function as a parameter and wraps it with a validation check
to see if all the args are strings and all the kwargs are k:v pairs with 2 values
'''
def validator_decorator(func):
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        args_all_strs = True
        for arg in args:
            if type(arg) is not str:
                args_all_strs = False
        all_kwargs_valid = True
        for val in kwargs.values():
            if type(val) is not dict or len(val) != 2:
                all_kwargs_valid = False
        if args_all_strs and all_kwargs_valid:
            print('\tArguments accepted: all args are Strings, and all kwargs are dictionaries with two k:v pairs.')
        else:
            if not args_all_strs:
                print('\tArguments rejected not all args are strings.')
            if not all_kwargs_valid:
                print('\tArguments rejected not all kwargs are dictionaries with two k:v pairs.')
        ret_val = func(*args, **kwargs)
        return ret_val
    return wrapper
'''
the function that will be wrapped by the validator_decorator function
it prints all of the arguments
'''
@validator_decorator
def print_all_the_things(*args, **kwargs):
    print('Printing args:')
    for arg in args:
        print('\t' + str(arg))
    print('Printing kwargs: ')
    for k, v in kwargs.items():
        print('\t' + str(k) + ": " + str(v))

'''
main function that uses the wrapped function to test if the validator function works
'''
def main():
    print_all_the_things('Another', 'lab', 'involving', 'animals',
                         animal = {'cat': True, 'dog': False})
    print_all_the_things(1, 'lab', 'involving', 'animals',
                         animal = {'cat': True, 'dog': False})
    print_all_the_things(2, 'lab', 'involving', 'animals',
                         animal = {'cat': True, 'dog': False, 'hamster': False})


if __name__ == "__main__":
    main()
