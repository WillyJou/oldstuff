# William Jou, wcjou@usc.edu
# ITP 216, Fall 2024
# Section: 20243
# HW 11
# Description: Create a website using flask that allows users to log in/out, set their
# favorite foods, and allows the admin to add users and remove users. This time utilizing sqlite3 for the
# database features

from flask import Flask, redirect, render_template, request, session, url_for
import os
import sqlite3 as sl

app = Flask(__name__)
db = "favouriteFoods.db"


# root end point
# routes to login unless client has already logged in
@app.route("/")
def home():
    """
    Checks whether the user is logged in and returns appropriately.

    :return: renders login.html if not logged in,
                redirects to client otherwise.
    """
    # TODO: your code goes here and replaces 'pass' below
    if not session.get('logged_in', False): # if session is not logged in, returns to login page, else returns to the client
        return render_template('login.html',
                               message= 'Please login to continue')
    else:
        return redirect(url_for('client'))


# client endpoint
# renders appropriate template (admin or user)
@app.route("/client")
def client():
    """
    Renders appropriate template (admin or user)
    NOTE: Should only come to /client if /login'ed successfully, i.e. (db_check_creds() returned True)

    :return: redirects home if not logged in,
                renders admin.html if logged in as admin,
                user.html otherwise
    """
    # TODO: your code goes here and replaces 'pass' below

    # Here is an example render template call for admin.html
    # TODO: Uncomment below when you're ready
    # return render_template('admin.html',
    #                        username=session['username'],
    #                        message='Welcome back!',
    #                        result=fdb.db_get_user_list(db_file="./util/creds_db_file.json"))

    if not session.get('logged_in', False): # if session is not logged in, return home
        return redirect(url_for('home'))
    elif session.get('logged_in', False) and session.get('admin', False): # if user is admin, renders admin page
        return render_template('admin.html',
                               username=session['username'],  # set in login() after db_check_creds()
                               message='Welcome back!',
                               result=db_get_user_list()
                               )
    else: # if user is logged in but not admin, returns user page
        return render_template('user.html',
                               username=session['username'],  # set in login() after db_check_creds()
                               fav_food=db_get_food(session['username']),
                               message='Welcome back!')


# create user endpoint (admin only)
# adds new user to db, then re-renders admin template
@app.route("/action/createuser", methods=["POST", "GET"])
def create_user():
    """
    Callable from admin.html only
    Adds a new user to db by calling db_create_user, then re-renders admin template

    :return: redirects to home if user not logged in,
                re-renders admin.html otherwise
    """
    # TODO: your code goes here and replaces 'pass' below
    db_create_user(un=request.form['username'], # creating a new user using the entered credentials
                   pw=request.form['password'])

    if not session.get('logged_in', False): # if the session is not logged in, returns home
        return redirect(url_for('home'))
    else: # else re renders the admin page, as only the admin is able to create users
        return render_template('admin.html',
                               username=session['username'],  # set in login() after db_check_creds()
                               message='Welcome back!',
                               result=db_get_user_list()
                               )

# remove user endpoint (admin only)
# removes user from db, then re-renders admin template
@app.route("/action/removeuser", methods=["POST", "GET"])
def remove_user():
    """
    Callable from admin.html only
    Removes user from the db by calling db_remove_user, then re-renders admin template.

    :return: redirects to home if user not logged in,
                re-renders admin.html otherwise
    """
    # TODO: your code goes here and replaces 'pass' below
    db_remove_user(un=request.form['username']) # removes user with the selected username

    if not session.get('logged_in', False): # if session is not logged in, returns home
        return redirect(url_for('home'))
    else: # else retuns the admin page as only the admin is able to remove users
        return render_template('admin.html',
                               username=session['username'],  # set in login() after db_check_creds()
                               message='Welcome back!',
                               result=db_get_user_list()
                               )



# set food endpoint (user only)
# updates user food, then re-renders user template
@app.route("/action/setfood", methods=["POST", "GET"])
def set_food():
    """
    Callable from user.html only,
    Updates user food by calling db_set_food, then re-renders user template

    :return: redirects to home if user not logged in,
                re-renders user.html otherwise
    """
    # TODO: your code goes here and replaces 'pass' below
    db_set_food(un=session.get('username'), # setting the new favorite food for the logged in user as the food entered by the user
                ff=request.form['set_fav_food'])
    if not session.get('logged_in', False): # if session is not logged in returns home
        return redirect(url_for('home'))
    else: # if session is still logged in, re renders the user page
        return render_template('user.html',
                               username=session['username'],  # set in login() after db_check_creds()
                               fav_food=db_get_food(un=session['username']),
                               message='Welcome back!')


# login endpoint
# allows client to log in (checks creds)
@app.route("/login", methods=["POST", "GET"])
def login():
    """
    Allows client to log in
    Calls db_check_creds to see if supplied username and password are correct

    :return: redirects to client if login correct,
                redirects back to home otherwise
    """
    # TODO: your code goes here and replaces 'pass' below
    if request.method == "POST":
        if db_check_creds(un=request.form['username'],
                          pw=request.form['password']): # checking if the entered credentials with the database
            session['logged_in'] = True # user is logged in
            session['username'] = request.form['username'] # setting the session username to the user's username
            if request.form['username'] == 'admin': # if user's name is admin then sets the session['admin'] to true since the user is an admin
                session['admin'] = True
            return redirect(url_for('client'))
        else:
            session['logged_in'] = False # wrong credentials means the user is not logged in
            return redirect(url_for('home'))



# logout endpoint
@app.route("/logout", methods=["POST", "GET"])
def logout():
    """
    Logs client out, then routes to login
    Remove the user from the session
    :return: redirects back to home
    """
    # TODO: your code goes here and replaces 'pass' below
    if request.method == "POST":
        session['logged_in'] = False # logging out the session
        session['admin'] = False # setting the session admin variable to false since they are not admin anymore
        session.pop('username', None) # removing the username from the session

    return redirect(url_for('home'))


def db_get_user_list() -> dict:
    """
    Queries the DB's userfoods table to get a list
    of all the user and their corresponding favorite food for display on admin.html.
    Called to render admin.html template.

    :return: a dictionary with username as key and their favorite food as value
                this is what populates the 'result' variable in the admin.html template
    """
    # TODO: your code goes here and replaces 'pass' below
    conn = sl.connect(db) # establishing connection to database
    curs = conn.cursor() # creating a cursor
    stmt = "SELECT username, food FROM userfoods" # statement for selecting the usernames and foods from user foods
    results = curs.execute(stmt) # executing the statement
    userlist = {row[0]: row[1] for row in results.fetchall()} # creating a dictionary of usernames and foods by indexing all of the tuples created by results.fetchall()

    conn.commit() # committing changes
    conn.close() # closing connection
    return userlist # returning the userlist



def db_create_user(un: str, pw: str) -> None:
    """
    Add provided user and password to the credentials table
    Add provided user to the userfoods table
    and sets their favorite food to "not set yet".
    Called from create_user() view function.

    :param un: username to create
    :param pw: password to create
    :return: None
    """
    # TODO: your code goes here and replaces 'pass' below
    conn = sl.connect(db)
    curs = conn.cursor()
    v1 = (un, pw) # variables to insert into statement 1, tuple of the username and password
    v2 = (un, 'none') # variable to insert into statement 2
    stmt1 = "INSERT INTO credentials VALUES (?, ?)" # statement to add a new username and password to the credentials table
    stmt2 = "INSERT INTO userfoods VALUES (?, ?)" # statement to add a new user to userfoods table with a default favorite food of 'none'
    # executing respective statements and then commiting changes and closing the connection
    curs.execute(stmt1, v1)
    curs.execute(stmt2, v2)
    conn.commit()
    conn.close()


def db_remove_user(un: str) -> None:
    """
    Removes provided user from all DB tables.
    Called from remove_user() view function.

    :param un: username to remove from DB
    :return: None
    """
    # TODO: your code goes here and replaces 'pass' below
    conn = sl.connect(db) # establising connection to the database
    curs = conn.cursor() # creating cursor
    v = (un, ) # variable to insert into statement (the username param)
    stmt1 = "DELETE FROM credentials WHERE username=?" # statement to delete a row from the credentials table where the username is equal to the un param
    stmt2 = "DELETE FROM userfoods WHERE username=?" # statement to delete a row from the userfoods table where the username is equal to the un param
   # executing the statements, commiting the changes, and closing the connection
    curs.execute(stmt1, v)
    curs.execute(stmt2, v)
    conn.commit()
    conn.close()


def db_get_food(un: str) -> str:
    """
    Gets the provided user's favorite food from the DB.
    Called to render user.html fav_food template variable.

    :param un: username to get favorite food of
    :return: the favorite food of the provided user as a string
    """
    # TODO: your code goes here and replaces 'pass' below
    conn = sl.connect(db) # establishing connection to the database
    curs = conn.cursor() # creating a cursor
    v = (un, ) # variable to insert into statement
    stmt = "SELECT food FROM userfoods WHERE username=?" # selecting all of the foods from userfoods tables where the username is equal to the un argument
    results = curs.execute(stmt, v).fetchone() # returns a tuple (food, ), and stores it in a variable called results
    # committing the changes and closing the connection
    conn.commit()
    conn.close()


    return results[0] # returns the 0th index of the results tuple, which is the user's favorite food

def db_set_food(un: str, ff: str) -> None:
    """
    Sets the favorite food of user, un param, to new incoming ff (favorite food) param.
    Called from set_food() view function.

    :param un: username to update favorite food of
    :param ff: user's new favorite food
    :return: None
    """
    # TODO: your code goes here and replaces 'pass' below
    conn = sl.connect(db) # establshing connection to database
    curs = conn.cursor() # creating a cursor
    v = (ff, un) # variable to insert into statement, tuple of favorite food and username
    stmt = "UPDATE userfoods SET food=? WHERE username=?" # updates the userfoods table by setting a new food where the username is equal to the un argument
    results = curs.execute(stmt, v) # executes the statement
    # commits changes and closes the connection
    conn.commit()
    conn.close()


# database function
# connects to db and checks cred param (all clients)
def db_check_creds(un, pw):
    """
    Checks to see if supplied username and password are in the DB's credentials table.
    Called from login() view function.

    :param un: username to check
    :param pw: password to check
    :return: True if both username and password are correct, False otherwise.
    """
    conn = sl.connect(db) # establishing the connection to the database
    curs = conn.cursor() # creating a cursor
    v = (un,) # variable to insert into statement
    stmt = "SELECT password FROM credentials WHERE username=?" # statement to select the password from the credential table where the username is equal to the un argument
    results = curs.execute(stmt, v)  # results is an iterable cursor of tuples (result set)
    correct_pw = '' # initializing the correct password
    for result in results:
        correct_pw = result[0]  # each result is a tuple of 1, so grab the first thing in it
    conn.close()
    if correct_pw == pw:
        return True
    return False


# main entrypoint
# runs app
if __name__ == "__main__":
    # DB function unit testing:
    assert db_check_creds('alice', 'alicesSecurePassWord') == True
    assert db_check_creds('wrongUser', 'alicesSecurePassWord') == False
    assert db_check_creds('alice', 'wrongPassword') == False

    # TODO: Unit test your other db_ functions here
    assert db_get_food('greg') == 'pizza'

    app.secret_key = os.urandom(12)
    app.run(debug=True)

