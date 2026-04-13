from flask import Flask, render_template

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('courses.html')

@app.route('/login')
def login():
    return render_template('login.html')   # lowercase

@app.route('/register')
def register():
    return render_template('register.html')   # lowercase

@app.route('/course')
def course_details():
    return render_template('course_details.html')

@app.route('/recommendations')
def recommendations():
    return render_template('recommendations.html')   # lowercase

@app.route('/profile')
def profile():
    return render_template('profile.html')   # lowercase

if __name__ == '__main__':
    app.run(debug=True)

    from db import engine
from models import metadata

metadata.create_all(engine)

from db import engine
from models import students
from sqlalchemy import insert, select
from sqlalchemy.exc import SQLAlchemyError


def insert_student():
   with engine.connect() as conn:
       try:
           stmt = insert(students).values(student_name="Haya")
           result = conn.execute(stmt)
           conn.commit()
           return result.inserted_primary_key[0]

       except SQLAlchemyError:
           conn.rollback()
           raise


def get_all_students():
   with engine.connect() as conn:
       try:
           query = select(students)
           result = conn.execute(query)

           data = [dict(row._mapping) for row in result]
           return data

       except SQLAlchemyError:
           conn.rollback()
           raise




    