from website import create_app
from flask import Flask, render_template, request, jsonify, send_file
import json
import matplotlib.pyplot as plt
import io
from flask import Response
from matplotlib.backends.backend_agg import FigureCanvasAgg as FigureCanvas
from matplotlib.figure import Figure


app = create_app()

with open("website/data/usc_courses.json", "r") as file:
    courses = json.load(file)


def filter_courses(courses, filters):
    filtered_courses = courses

    if 'course_id' in filters and filters['course_id']:
        filtered_courses = [course for course in filtered_courses if filters['course_id'].lower().strip() in course['course_id'].lower().strip()]
    
    if 'course_name' in filters and filters['course_name']:
        filtered_courses = [course for course in filtered_courses if filters['course_name'].lower().strip() in course['course_name'].lower().strip()]
    
    if 'professor_name' in filters and filters['professor_name']:
        filtered_courses = [course for course in filtered_courses if filters['professor_name'].lower().strip() in course['professor_name'].lower().strip]
    
    if 'min_spots_available' in filters and filters['min_spots_available']:
        filtered_courses = [course for course in filtered_courses if course['spots_available'] - course['enrolled_students'] >= int(filters['min_spots_available'])]

    if 'units' in filters and filters['units']:
        filtered_courses = [course for course in filtered_courses if course['units'] == int(filters['units'])]
    
    if 'department' in filters and filters['department']:
        filtered_courses = [course for course in filtered_courses if filters['department'].lower() in course['department'].lower()]
    
    if 'prerequisites' in filters and filters['prerequisites']:
        prerequisites = [prereq.strip().lower() for prereq in filters['prerequisites'].split(',')]
        filtered_courses = [course for course in filtered_courses if all(prereq in [p.lower() for p in course['prerequisites']] for prereq in prerequisites)]
    
    if 'course_level' in filters and filters['course_level']:
        filtered_courses = [course for course in filtered_courses if filters['course_level'].lower() in course['course_level'].lower()]

    return filtered_courses



@app.route('/')
def index():
    # Render your index.html template here
    return render_template('home.html')

@app.route('/search', methods=['POST'])
def search():
    # Get search parameters from the form
    filters = {
        'course_id': request.form.get('course_id'),
        'course_name': request.form.get('course_name'),
        'professor_name': request.form.get('professor_name'),
        'min_spots_available': request.form.get('min_spots_available'),
        'units': request.form.get('units'),
        'department': request.form.get('department'),
        'prerequisites': request.form.get('prerequisites'),
        'course_level': request.form.get('course_level')
    }

    # Filter mock data based on the search parameters
    filtered_courses = filter_courses(courses, filters)

    # Pass filtered data to template
    return render_template('home.html', courses=filtered_courses)

# Assume `courses` is loaded as before

def get_course(course_id):
    return next((course for course in courses if course['course_id'] == course_id), None)

@app.route('/course_details/<course_id>')
def course_details(course_id):
    course = get_course(course_id)
    if course:
        return jsonify(course)
    else:
        return jsonify({'error': 'Course not found'}), 404

@app.route('/plot/<course_id>.png')
def plot_png(course_id):
    fig = create_figure(course_id)
    output = io.BytesIO()
    FigureCanvas(fig).print_png(output)
    return Response(output.getvalue(), mimetype='image/png')

def create_figure(course_id):
    course = get_course(course_id)
    course_grades = course['grades']
    fig = Figure()
    axis = fig.add_subplot(1, 1, 1)
    xs = [key for key in course_grades]
    ys = [course_grades[key] for key in course_grades]
    axis.bar(xs, ys)
    return fig



if __name__ == '__main__':
    app.run(debug=True)
