# William Jou, wcjou@usc.edu
# ITP 216, Fall 2024
# Section: 20243
# Final Project
# Description: Creating a Flask webapp that uses a data set of 30,000
# spotify songs. Shows the historical average popularity of a genre
# chosen by the user, and then lets the user enter certain audio
# characteristics for the app to guess which genre the song is


import os
import sqlite3 as sl
import numpy as np
import pandas as pd
import io
from flask import Flask, render_template, request, redirect, url_for, session, send_file
from sklearn.metrics import confusion_matrix
from sklearn.model_selection import train_test_split
from sklearn.neural_network import MLPClassifier
import matplotlib.pyplot as plt
from sklearn.preprocessing import StandardScaler

app = Flask(__name__) # creating app
app.config['SEND_FILE_MAX_AGE_DEFAULT'] = 0
app.secret_key = os.urandom(12)
db = "spotify_songs.db"


# Route for the homepage
@app.route("/")
def home():
    # options for the radio buttons
    options = {
        "edm": "EDM",
        "pop": "Pop",
        "rock": "Rock",
        "r&b": "R&B",
        "rap": "Rap",
        "latin": "Latin"
    }
    # creating a genre list
    genres = db_get_genres()

    # rendering the home page if no genre has been selected, otherwise renders the genre poularity page for that genre
    if not session.get('genre'):
        return render_template("home.html", options=options, genres = genres)
    else:
        return redirect(url_for('genre_popularity', genre = session['genre']))

# route for genre popularity page
'''
if the request method is POST, it will get the selected genre and store it as the session genre. Then it will
render the page for the html page for the genre.
'''
@app.route("/genre_popularity", methods= ["GET", "POST"])
def genre_popularity():
    if request.method == "POST":
        genre = request.form['selected_genre'] # getting the user selected genre
        session['genre'] = genre # storing the selected genre in the session
        return redirect(url_for('genre_popularity'))
    return render_template('genre.html', genre = session['genre'])

# route for the prediction page
'''
calls the predict_genre function and stores the values in the session
then renders the prediction.html with the necessary variables
'''
@app.route("/prediction", methods=["GET", "POST"])
def prediction():
    if request.method == "POST":
        print('Loading prediction page...')
        user_prediction, predictions, y_test, cm, accuracy = predict_genre()
        session['predicted_genre'] = user_prediction.tolist() # need to convert the ndarray to a list or else get JSON not serializable error
        session['cm'] = cm.tolist() # need to convert the ndarray to a list or else get JSON not serializable error
        session['accuracy'] = accuracy
        return redirect(url_for('prediction'))
    return render_template('prediction.html',
                           accuracy=session['accuracy'],
                           genre_prediction=session['predicted_genre'][0])

# route to plot the historical average popularity graph

'''
This gets the session genre and then creates a graph based on the selected genre.
It saves the image as a png and sends it returns the image to the client
'''
@app.route("/plot_image", methods=["GET", "POST"])
def plot_image():
    genre = session.get('genre')
    fig = graph_popularity(genre)  # Your function to generate the matplotlib figure

    img = io.BytesIO()
    fig.savefig(img, format='png')
    img.seek(0)  # Move to the start of the BytesIO object

    return send_file(img, mimetype="image/png")

# route to plot the confusion matrix graph
'''
This sends the client the confusion matrix as a png.
'''
@app.route("/plot_cm", methods=["GET", "POST"])
def plot_cm():
    genre_list = db_get_genres() # creating genre list
    cm = np.array(session.get('cm')) # getting the session confusion matrix
    fig = graph_confusion_matrix(cm, genre_list) # graphing the given confusion matrix
    img = io.BytesIO()
    fig.savefig(img, format='png')
    img.seek(0)  # Move to the start of the BytesIO object
    return send_file(img, mimetype="image/png")
'''
This function generates the MLP model. Returns the mlp model, the x_test values and the 
y_test values loads, the data of the needed audio characteristics and the genres
splits the data, scales the data, then trains the model using the data
'''
def mlp():
    df = db_create_dataframe() # creating dataframe

    # load
    df_audio_characteristics = df[['danceability', 'energy', 'key', 'loudness', 'speechiness',
                                'instrumentalness', 'valence', 'tempo', 'duration_ms']]

    df_genre = df['playlist_genre']

    # split
    X_train, X_test, y_train, y_test = \
        train_test_split(df_audio_characteristics, df_genre,
                         test_size=0.2, random_state=0)

    # scale
    scaler = StandardScaler()
    scaler.fit(X_train)
    X_train = scaler.transform(X_train)  # returns a modified copy
    X_test = scaler.transform(X_test)  # applying same transformation to test data

    # train
    mlp = MLPClassifier(hidden_layer_sizes=(10, 10, 10), max_iter=100)

    mlp.fit(X_train, y_train)

    return mlp, X_test, y_test

'''
This function uses the mlp model to generate the prediction of the user entered song, the test data predictions,
the actual output genres of the test data, and a confusion matrix that is made from the test predictions and actual
test output. Returns the predicted genre for the user's song, the a list of the predictions made from the test data,
the actual genre's of the test data, the confusion matrix, and the model accuracy
'''
def predict_genre():
    mlp_model, X_test, y_test = mlp()
    # Collecting the audio characteristics
    energy = float(request.form.get('energy'))
    key = int(request.form.get('key'))
    loudness = float(request.form.get('loudness'))
    speechiness = float(request.form.get('speechiness'))
    instrumentalness = float(request.form.get('instrumentalness'))
    valence = float(request.form.get('valence'))
    tempo = float(request.form.get('tempo'))
    duration_ms = int(request.form.get('duration_ms'))
    danceability = float(request.form.get('danceability'))
    # creating a numpy array of the song characteristics the user entered
    user_song = np.array([[danceability, energy, key, loudness,
                           speechiness, instrumentalness,
                           valence, tempo, duration_ms]])
    # test
    user_prediction = mlp_model.predict(user_song)
    predictions = mlp_model.predict(X_test)

    model_accuracy = mlp_model.score(X_test, y_test)

    cm = confusion_matrix(y_test, predictions)

    return user_prediction, predictions, y_test, cm, model_accuracy

'''
This function graphs the confusion matrix using a given confusion matrix and a genre list
returns the figure of the confusion matrix
'''
def graph_confusion_matrix(cm, genre_list):

    # showing confusion matrix on matplotlib
    fig, ax = plt.subplots(1, 1)
    m = ax.matshow(cm)
    fig.colorbar(m)
    ax.xaxis.set_label_position('top')
    labels = genre_list
    ax.set(title='Confusion Matrix',
           xlabel='OUTPUT', ylabel='INPUT',
           xticks=np.arange(len(labels)),
           yticks=np.arange(len(labels)),
           xticklabels=labels, yticklabels=labels
           )

    plt.tight_layout()
    return fig

'''
This graphs the figure of the historical popularity of a certain genre. 
Has a parameter of the session genere. Returns the figure of the historical 
popularity of a certain genre
'''
def graph_popularity(genre):
    df = db_create_dataframe()
    fig, ax = plt.subplots(1, 1, figsize=(6,6))
    df["year"] = df["track_album_release_date"].str[0:4]   # making a column for year

    df_grouped = df.groupby(['year', 'playlist_genre'])['track_popularity'].mean().reset_index() # grouping the mean track popularity by year and genre
    # resetting index to prevent errors that come from multiindex
    df_genre = df_grouped[df_grouped['playlist_genre'] == genre] # grouping all of the data where the genre equals the selected genre
    ax.plot(df_genre['year'], df_genre['track_popularity'], label=genre) # plotting the year and the mean track popularity of that genre

    ax.set_xticks(np.arange(0, 65, 5),
                  labels=np.arange(1960, 2021, 5),
                  rotation=45)
    ax.set_yticks(np.arange(0, 99, 10))
    ax.set(title=f'Average Popularity of {genre} Music Over the Years',
           xlabel='Year',
           ylabel='Average Popularity Score',
           alpha=0.5)

    ax.grid(True, alpha=0.4)
    plt.legend(loc='upper right')

    return fig

'''
This functions gets a list of unique genres from the database
returns a list of unique genres
'''
# Getting a list of unique genres
def db_get_genres():
    conn = sl.connect(db)
    curs = conn.cursor()

    table = "spotify_songs"
    stmt = "SELECT DISTINCT `playlist_genre` FROM " + table
    data = curs.execute(stmt)
    genres_list = sorted([result[0] for result in data])
    conn.close()
    return genres_list


'''
This function creates a dataframe from the database, it drops all the rows where
the value of popularity is null. Returns the dataframe.

'''
def db_create_dataframe():
    # Create/Connect database
    conn = sl.connect('spotify_songs.db')
    curs = conn.cursor()

    # Create our table if it doesn't already exist
    # Manually specify table name, column names, and columns types
    curs.execute('DROP TABLE IF EXISTS spotify_songs')
    curs.execute('CREATE TABLE IF NOT EXISTS '
                 'spotify_songs (`track_name` text, `track_artist` text, `track_popularity` number, '
                 '`track_album_release_date` text, `playlist_genre` text, `danceability` number, `energy` number,'
                 '`key` number, `loudness` number, `mode` number, `speechiness` number,'
                 '`acousticness` number, `instrumentalness` number, `liveness` number, `valence` number,'
                 '`tempo` number, `duration_ms` number)')
    conn.commit()  # don't forget to commit changes before continuing

    # Use pandas which you already to know to read the csv to df
    # Select just the columns you want using optional use columns param
    df = pd.read_csv('csv/spotify_songs.csv', usecols=['track_name', 'track_artist', 'track_popularity',
                                                      'track_album_release_date', 'playlist_genre', 'danceability',
                                                      'energy', 'key', 'loudness', 'mode', 'speechiness', 'acousticness',
                                                      'instrumentalness', 'liveness', 'valence', 'tempo',
                                                      'duration_ms'])
    # drop nulls just like pandas hw
    df = df[df["track_popularity"].notnull()]

    # Let pandas do the heavy lifting of converting a df to a db
    # name=your existing empty db table name, con=your db connection object
    # just overwrite if the values already there, and don't index any columns
    df.to_sql(name='spotify_songs', con=conn, if_exists='replace', index=False)

    # The rest is from the DB lecture and HW
    query = 'SELECT * FROM spotify_songs'

    # Now go back to a Pandas dataframe from SQL query
    # e.g. db_create_dataframe()
    df_sql_query = pd.read_sql_query(query, conn)
    # Down selecting the columns we want to grab from db to df
    df = pd.DataFrame(df_sql_query, columns=['track_name', 'track_artist', 'track_popularity',
                                             'track_album_release_date', 'playlist_genre', 'danceability', 'energy',
                                             'key', 'loudness', 'mode', 'speechiness', 'acousticness',
                                             'instrumentalness', 'liveness', 'valence', 'tempo', 'duration_ms'])
    return df


# running app
if __name__ == "__main__":
    app.run(debug=True)
