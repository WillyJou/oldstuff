# William Jou, wcjou@usc.edu
# ITP 216, Fall 2024
# Section: 20243
# Assignment 6
# Description: Redo HW 3 using comprehensions or generator expressions

'''
    file reader function with a file name string parameter.
    Opens a file, then reads the first line (the header). Then using
    comprehension lists, a list for each line is made, and then those lines
    are made into a movie list
'''

def file_reader(filename):
    with open(filename, 'r') as file_open:
        file_header = file_open.readline().strip('').replace('"','').split(',')
        line_list = [line.strip().split(',', 2) for line in file_open.readlines()]
        movie_list = [line for line in line_list if len(line) == 3]


        return file_header, movie_list

''' 
    calculate mean function that loops through a parameter called scores_list
    which will be a list containing integers of all the movie scores. It loops
    through the scores list and adds each score to a sum then divides that sum
    by the length of the scores list to get the mean which the function returns
'''
def calculate_mean(scores_list):
    score_sum = 0
    for score in scores_list:
        score_sum += score
    mean_score = score_sum / len(scores_list)
    return mean_score

'''     
    creates a comprehension list of the movies above the mean score.
'''

def find_movies_above_score(movies_list, mean_score):
    movies_above_score_list = [movie for movie in movies_list if int(movie[1]) > mean_score]

    return movies_above_score_list

''' 
    The main function that executes the rest of the previous functions. Also, the scores list is created here by
    looping through the movies in the movie list and adding the scores from them into a list as an integer.
    It then displays all of the information to the user via print statements.
'''
def main():
    file_header, movie_list = file_reader('deniro.csv')
    scores_list = []
    for movie in movie_list:
        scores_list.append(int(movie[1]))
    mean_score = calculate_mean(scores_list)
    movies_above_score_list = find_movies_above_score(movie_list, mean_score)
    print('I love Robert Deniro!')
    print('The average Rotten Tomatoes score for his movies is', mean_score)
    print('Of', len(movie_list), 'movies,', len(movies_above_score_list), 'are above average.')
    print('Here they are: ')
    print('   '.join(file_header))
    for movie in movies_above_score_list:
        print('   '.join(movie))

'''
    Calling the main function
'''
if __name__ == '__main__':
    main()