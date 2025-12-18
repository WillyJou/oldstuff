# William Jou, wcjou@usc.edu
# ITP 216, Fall 2024
# Section: 20243
# Homework 5
# Description: Creating a Boxer class to inherit from the Athlete class

'''
relative import for the Athlete class
'''
from .Athlete import Athlete
'''
Creating a Boxer class that inherits from the Athlete class
Keeps the number of boxers created, has all the inherited attributes of the athlete class
adds a weight class attribute and a record attribute to keep track of wins/losses

Has a __str__ method that returns a string of the attributes of the boxer

Has the inherited getters and setter methods and also adds a getter method for weight class
and record. Also adds a setter method for the weight class

'''
class Boxer(Athlete):
    boxer_count = 0
    def __init__(self, name_param, dob_param, origin_param, medals_param, weight_class_param):
        super().__init__(name_param, dob_param, origin_param, medals_param)
        self.weight_class = weight_class_param
        self.record = [0, 0]
        Boxer.boxer_count += 1
    '''
    __str__ method that returns a string of the attributes of the boxer
    '''
    def __str__(self):
        return ((self.name + " is a " +
                self.weight_class + " boxer from " +
                self.origin + " born on " +
                self.dob + ". " +
                self.name + " has a " +
                str(self.record) + " record, and has won " +
                str(len(self.medals))) + " medals: " +
                str(self.medals))
    '''
    get_weight_class method that returns the weight class of the boxer
    '''
    def get_weight_class(self):
        return self.weight_class
    '''
    get_record method that returns the record of the boxer
    '''
    def get_record(self):
        return self.record
    '''
    set_weight_class method that sets the weight class of the boxer
    '''
    def set_weight_class(self, weight_class_param):
        self.weight_class = weight_class_param

    '''
    win_fight method that increments the wins index in the record attribute
    '''
    def win_fight(self):
         self.record[0] += 1

    '''
    lose_fight method, increments the record attribute in the losses index, 
    checks to see if the boxer has loss 10 or more fights, if so, returns a 
    message saying they retired. Otherwise, it returns the number of losses 
    the boxer has left before retiring
    '''
    def lose_fight(self):
        self.record[1] += 1
        if self.record[1] >= 10:
            return "This boxer has retired"
        else:
            return "This boxer has " + str(10-self.record[1]) + " losses left until retirement"
