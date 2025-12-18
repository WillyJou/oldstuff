# William Jou, wcjou@usc.edu
# ITP 216, Fall 2024
# Section: 20243
# Lab 9
# Description: Scrape a website for headlines and links

from bs4 import BeautifulSoup as bs
import urllib.request
import ssl
import os

def get_security_context():
    # Ignore certificate errors
    ctx = ssl.create_default_context()
    ctx.check_hostname = False
    ctx.verify_mode = ssl.CERT_NONE
    return ctx

def read_webpage_from_internet_to_file(url, ctx, fn):
    """
    Read a webpage from the internet and store to a local file
    :param url: the url to read from
    :param ctx: a security context obtained from get_security_context()
    :param fn: filename to write/store to as a string
    :return: None
    """
    page = urllib.request.urlopen(url, context=ctx)
    soup = bs(page.read(), 'html.parser')
    f = open(fn, 'w', encoding='utf-8')
    # store the webpage soup object to a local file
    print(soup, file=f)
    f.close()

def read_webpage_from_file(url, ctx):
    """
    Loads a webpage from a URL where the URL could be a local file path
    :param url: the url to read from where the URL could be a local file path
    :param ctx: a security context obtained from get_security_context()
    :return:
    """

    page = urllib.request.urlopen(url, context=ctx)
    return bs(page.read(), 'html.parser')


def main():
    ctx = get_security_context()
    web_url = 'https://www.foxnews.com/'
    file_name = 'fox_news.html'
    if not os.path.exists(file_name) or os.path.getsize(file_name) == 0:
        print('Reading from internet...')
        read_webpage_from_internet_to_file(web_url, ctx, file_name)
    file_url = 'file:///' + os.path.abspath(file_name)
    soup = read_webpage_from_file(file_url, ctx)

    headlines = soup.find_all('header', class_= 'info-header')
    for headline in headlines:
    # grabs the headlines as they are stored in tag <a> and grabbing the text and links
        print(headline.a.text + ': \n' + str(headline.a['href']))
        print()

if __name__ == '__main__':
    main()

