# William Jou, wcjou@usc.edu
# ITP 216, Fall 2024
# Section: 20243
# Homework 4
# Description:
# Creating a Barbarian class for a video game that inherits from a player class, but extends
# on its attributes and methods

'''
importing the necessary Player class and random module
'''
from Player import Player
import random

'''
Creates a class Barbarian that inherits from the Player class.
Includes class attribute Barbarian_count that represents the number of barbarians.
Has all of the inherited instance attributes of Player class but also adds a rage_points
attribute

Has a str method that returns all of the info of a created barbarian
Has a get_rage_points method that returns the rage points of a barbarian
Has a get_power method that returns the power of a barbarian which is the number of
rage points + the number of health points
Has a lose_fight method that inherits from the Player class method but also includes
a simple algorithm to lose rage points
'''
class Barbarian(Player):
    Barbarian_count = 0
    def __init__(self, name_param, health_points_param, color_param, rage_points_param):
        '''
        inheriting the instance attributes from the Player class
        '''
        super().__init__(name_param, health_points_param, color_param)
        self.rage_points = rage_points_param
        Barbarian.Barbarian_count += 1

    def __str__(self):
        return ("The " + self.color +
                " Barbarian " + self.name +
                " has " + str(self.health_points) +
                " health and " + str(self.rage_points) + " rage points.")

    def get_rage_points(self):
        return self.rage_points

    def get_power(self):
        return self.health_points + self.rage_points

    '''
    lose_fight method that inherits from the player class method but also
    adds losing a random number of rage points whenever a barbarian loses 
    a fight. Checks to see if > 1 so you don't get value error when doing 
    randint
    '''
    def lose_fight(self):
        super().lose_fight()
        if self.rage_points >= 1:
            rage_point_loss = random.randint(0, self.rage_points)
        else:
            rage_point_loss = 0
        self.rage_points -= rage_point_loss

