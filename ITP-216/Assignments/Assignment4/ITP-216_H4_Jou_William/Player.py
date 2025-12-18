# William Jou, wcjou@usc.edu
# ITP 216, Fall 2024
# Section: 20243
# Homework 4
# Description:
# Creating a class for a video game player with attributes of name, health points, and color
# it also has methods for losing health and setting a new color,

import random

# Defining the Player class
class Player:
    # Class Attribute player count
    Player_count = 0
    # Initializing the instance attributes, also adding to the player count whenever a player is created
    def __init__(self, name, health_points, color):
        self.name = name
        self.health_points = int(health_points)
        self.color = color
        Player.Player_count += 1

    # returns a string for the player displaying its attributes
    def __str__(self):
        return 'Player Name: ' + self.name + ', Player Health: ' + str(self.health_points) + ', Player Color: ' + self.color

    # returns the player's name
    def get_name(self):
        return self.name

    # returns the player's color
    def get_color(self):
        return self.color

    # returns the player's hp
    def get_health_points(self):
        return self.health_points

    # sets a new color for the player, new color param
    def set_color(self, new_color):
        allowed_colors = ['red', 'green', 'blue', 'yellow', 'white']
        if new_color.strip().lower() in allowed_colors:
            self.color = new_color
        else:
            print('Invalid color, please choose from', allowed_colors)

    # lose fight makes the player lose a random amount of hp
    def lose_fight(self):
        health_loss = random.randint(1,self.health_points)
        self.health_points -= health_loss

# main function to create an instance of a player and use all of the functions on it
def main():
    player1 = Player('Pikachu', 100, 'Yellow')
    print(player1)
    name = player1.get_name()
    color = player1.get_color()
    hp = player1.get_health_points()
    player1.set_color('green')
    player1.lose_fight()
    print(player1)

if __name__ == '__main__':
    main()