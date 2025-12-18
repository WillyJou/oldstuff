# William Jou, wcjou@usc.edu
# ITP 216, Fall 2024
# Section: 20243
# Homework 5
# Description: Creating a Swimmer class to inherit from the Athlete class

'''
relative import for the Athlete class
'''
from .Athlete import Athlete

'''
Creates a Swimmer class that inherits from the Athlete class
Keeps track of the number of swimmers created
Inherits all of the attributes of athlete and adds a strokes attribute
containing a list of all the strokes the swimmer knows

Has a __str__ method that returns a string with the attributes of the swimmer

Has all of the inherited getter/setter methods from Athlete but also adds get_stroke
that returns the list of strokes a swimmer knows, and an add_stroke method that 
appends to the list of strokes a swimmer knows, if they don't already know it.
'''
class Swimmer(Athlete):
    swimmer_count = 0
    def __init__(self, name_param, dob_param, origin_param, medals_param, strokes_param):
        super().__init__(name_param, dob_param, origin_param, medals_param)
        self.strokes = strokes_param
        Swimmer.swimmer_count += 1
    '''
    __str__ method that returns a string with the attributes of the swimmer
    '''
    def __str__(self):
        return ((self.name + " is a swimmer from " +
                self.origin + " born on " +
                self.dob + ". " +
                self.name + " knows " +
                str(self.strokes) + ", and has won " +
                str(len(self.medals))) + " medals: " +
                str(self.medals))

    '''
    get_strokes method, returns a list of strokes the swimmer knows
    '''
    def get_strokes(self):
        return self.strokes
    '''
    add_stroke method, appends to the list of strokes a swimmer knows if they don't already
    know it, otherwise returns a message saying they already know the stroke.
    '''
    def add_stroke(self, stroke_param):
        if stroke_param not in self.strokes:
            self.strokes.append(stroke_param)
        else:
            return "This swimmer already knows this stroke"


