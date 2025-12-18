# William Jou, wcjou@usc.edu
# ITP 216, Fall 2024
# Section: 20243
# Homework 4
# Description:
# Creating a Wizard class for a video game that inherits from the Player class but extends
# on its attributes and methods
'''
importing player class
'''
from Player import Player

'''
Creating a Wizard class that inherits from the Player class
Has a class attribute of wizard_count that represents the number of wizards
created
Inherits all of the instance attributes from the Player class but also adds a
magic_points attribute

Has a str method that returns all of the details of a created Wizard
Has a get_magic_points method that returns the number of magic points a Wizard has
Has a get_power function that returns the power of a Wizard which is number of 
health points + number of magic points
Has a lose_fight method that inherits from the Player class lose_fight method

'''
class Wizard(Player):
    wizard_count = 0
    def __init__(self, name_param, health_points_param, color_param, magic_points_param):
        super().__init__(name_param, health_points_param, color_param)
        self.magic_points = magic_points_param
        Wizard.wizard_count += 1

    # str method
    def __str__(self):
        return ("The " + self.color +
                " Wizard " + self.name +
                " has " + str(self.health_points) +
                " health and " + str(self.magic_points) + " magic points.")

    # get_magic_points method
    def get_magic_points(self):
        return self.magic_points

    # get_power method
    def get_power(self):
        return self.health_points + self.magic_points
    # lose_fight method
    def lose_fight(self):
        super().lose_fight()
