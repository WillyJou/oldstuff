# William Jou, wcjou@usc.edu
# ITP 216, Fall 2024
# Section: 20243
# HW 9
# Description: Scrape music venue websites for schedules of shows

from bs4 import BeautifulSoup as bs
import urllib.request
import ssl
import os

def get_security_context():
    '''
    disables hostname checking and certificate verification
    returns the security context
    '''
    ctx = ssl.create_default_context()
    ctx.check_hostname = False
    ctx.verify_mode = ssl.CERT_NONE
    return ctx


def read_webpage_from_internet_to_file(url, ctx, fn):
    '''

    :param url: takes in a webpage url
    :param ctx: takes in the security context
    :param fn: takes in a filename
    :return: no return

    Sends in a request for the webpage with the security context.
    creates an instance of an object of class BeautifulSoup
    Opens a file and writes the contents of the webpage to it

    '''
    page = urllib.request.urlopen(url, context=ctx)
    soup = bs(page.read(), features="html.parser")
    with open(fn, 'w') as f:
        print(soup, file=f)

def read_webpage_from_file(url, ctx):
    '''

    :param url: takes in a webpage url
    :param ctx: takes in the security context
    :return: returns an instance of an object of class BeautifulSoup
    sends a request to open the contents of a webpage and returns an
    instance of an object of class BeautifulSoup of that webpage

    '''
    page = urllib.request.urlopen(url, context=ctx)
    return bs(page.read(), features="html.parser")

def main():
    '''
    gets the security context
    '''
    ctx = get_security_context()

    '''
    Storing the url for the belly up page and also storing a filename that is located in the subdirectory sites
    checks to see if a file of that name already exists, if not, it sends a request to read from the webpage and 
    stores the contents in a file with that name. Then it converts the filename into a fil url so it can be accessed
    in the local files. Creates an instance of an object of class BeautifulSoup called belly_up_soup and then finds 
    the artists names and dates of the performances. Then it prints out the information to the user. This process 
    is repeated for The Conrad venue as well. 
    '''
    belly_up_url = 'https://bellyup.bellyup.com/'
    belly_up_filename = 'sites/belly_up.html'
    if not os.path.exists(belly_up_filename) or os.path.getsize(belly_up_filename) == 0:
        read_webpage_from_internet_to_file(belly_up_url, ctx, belly_up_filename)
    belly_up_file_url = 'file:///' + os.path.abspath(belly_up_filename)
    belly_up_soup = read_webpage_from_file(belly_up_url, ctx)
    belly_up_events = belly_up_soup.find_all('div', class_= 'artistList')
    print('Concerts coming up at Belly Up: ')
    for event in belly_up_events:
        print('Artist: ' + event.find('div', class_= 'mainAct').text + ', Date: ' + event.find('span', class_='tw-event-date').text)

    conrad_url = 'https://theconrad.org/events/'
    conrad_filename = 'sites/conrad.html'
    if not os.path.exists(conrad_filename) or os.path.getsize(conrad_filename) == 0:
        read_webpage_from_internet_to_file(conrad_url, ctx, conrad_filename)
    conrad_file_url = 'file:///' + os.path.abspath(conrad_filename)
    conrad_soup = read_webpage_from_file(conrad_url, ctx)
    conrad_events = conrad_soup.find_all('div', class_= 'c-event-card__titles')
    print()
    print('Concerts coming up at The Conrad: ')
    for event in conrad_events:
        print('Artist: ' + event.find('h3', class_= 'c-col-title c-event-card__title').text.strip() + ', Date: ' + event.find('time', class_='c-event-card__date').text.strip())


if __name__ == '__main__':
    main()
