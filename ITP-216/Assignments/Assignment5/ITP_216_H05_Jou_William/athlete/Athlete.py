# William Jou, wcjou@usc.edu
# ITP 216, Fall 2024
# Section: 20243
# Homework 5
# Description: Creating an Athlete class to be inherited by other classes


'''
Creating an Athlete class
Keeps track of the number of athletes created
Has attributes of name, date of birth, origin, and medals (a list of medals they have won)
Has a get_name that returns the name of the athlete
has a get_dob that returns the date of birth of the athlete
has a get_origin that returns the origin of the athlete
has a get_medal that returns a list of medals the athlete has won
has an add_medal that appends to the list of medals the athlete has won
'''
class Athlete:
    athlete_count = 0
    def __init__(self, name_param, dob_param, origin_param, medals_param):
        self.name = name_param
        self.dob = dob_param
        self.origin = origin_param
        self.medals = medals_param

        Athlete.athlete_count += 1

    def get_name(self):
        return self.name

    def get_dob(self):
        return self.dob

    def get_origin(self):
        return self.origin

    def get_medals(self):
        return self.medals

    def add_medal(self, medal_param):
        self.medals.append(medal_param)


