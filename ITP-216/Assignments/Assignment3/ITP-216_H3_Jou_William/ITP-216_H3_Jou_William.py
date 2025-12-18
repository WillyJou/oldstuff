# William Jou, wcjou@usc.edu
# ITP 216, Fall 2024
# Section: 20243
# Assignment 3
# Description:
# Parse through a csv file with deniros movies in order to separate its values, then take extracted data
# from within the file and return the mean scores of his movie and the number of movies above the mean score

'''
    file reader function with a file name string parameter.
    Opens a file, stores the first line (the header) as a list
    then it loops through the rest of the file and separates each line into its
    comma separated values. It checks to see if the length of the line is equal to 3,
    meaning it is not an empty line then appends to a list of movies containing a list
    of the year, rating, and title. Returns the file header list and the list of movie
    lists
'''

def file_reader(filename):
    with open(filename, 'r') as file_open:
        file_header = file_open.readline().strip('').replace('"','').split(',')
        movie_list = []
        for line in file_open.readlines():
            line_list = line.strip().split(',', 2)
            if len(line_list) == 3:
                movie_list.append(line_list)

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
    find movies above score function that has a movies list parameter and a mean score parameter.
    this function loops through all the movies in the movie list and stores the score for that movie
    in a variable. If its score is greater than the mean score parameter, then the movie is added to 
    a new list containing all of the movies with a rating above the mean score. It returns that new list 
    of movies above the mean score
'''

def find_movies_above_score(movies_list, mean_score):
    movies_above_score_list = []
    for movie in movies_list:
        score = int(movie[1])
        if score > mean_score:
             movies_above_score_list.append(movie)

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