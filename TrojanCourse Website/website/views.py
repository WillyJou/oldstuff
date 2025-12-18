from flask import Blueprint, render_template
from flask_login import login_required, current_user


views = Blueprint('views',__name__)

@views.route('/')
# can put @login_required here if you want the home page to only be accessed
# if user is logged in 
def home():
    return render_template('home.html', user=current_user)


