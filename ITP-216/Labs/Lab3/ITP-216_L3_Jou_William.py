# William Jou, wcjou@usc.edu
# ITP 216, Fall 2024
# Section: 32080
# Lab 2
# Description:
# Reading a csv file and returning the file to the user separated into header and data

# defining a function to read the header, given a filename str as a parameter
def file_read_header(filename):
    # opening the inputted file in read mode
    file_open = open(filename, 'r')
    # storing the first line (the header) into a variable
    file_header = file_open.readline()
    # closing the file
    file_open.close()
    # returning the file header variable
    return file_header

# defining a function to read the rest of the data, given a filename str as a parameter
def file_read_data(filename):
    # opening the inputted file in read mode
    file_open = open(filename, 'r')
    # reading the first line to skip it
    file_open.readline()
    # storing the rest of the data into a data variable
    data = file_open.read()
    # closing the file
    file_open.close()
    # returning the data variable
    return data

# defining main function to print the header and data
def main():
    # calling the file_read_header function and storing the return as file_header
    file_header = file_read_header('oscar_age_female.csv')
    # calling the file_read_data function and storing the return as data
    data = file_read_data('oscar_age_female.csv')

    # print statements to print the file header and data to the user
    print('Header: \n', file_header)
    print('Data: \n', data)

# running main function
if __name__ == "__main__":
    main()
