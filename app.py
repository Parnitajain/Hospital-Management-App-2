#   new added


from flask import Flask, send_from_directory, render_template, request, redirect
from flask_restful import Resource, Api

from package.patient import Patients, Patient
from package.doctor import Doctors, Doctor
from package.appointment import Appointments, Appointment
from package.common import Common
# from package.medication import Medication, Medications
from package.department import Departments, Department
# from package.room import Room, Rooms
from package.procedure import Procedure, Procedures
from package.prescribes import Prescribes, Prescribe
from package.undergoes import Undergoes

import json
import os

with open('config.json') as data_file:
    config = json.load(data_file)

app = Flask(__name__, static_url_path='')
api = Api(app)

# ---------------- REST API ROUTES (UNCHANGED) ----------------
api.add_resource(Patients, '/patient')
api.add_resource(Patient, '/patient/<int:id>')
api.add_resource(Doctors, '/doctor')
api.add_resource(Doctor, '/doctor/<int:id>')
api.add_resource(Appointments, '/appointment')
api.add_resource(Appointment, '/appointment/<int:id>')
api.add_resource(Common, '/common')
api.add_resource(Departments, '/department')
api.add_resource(Department, '/department/<int:department_id>')
api.add_resource(Procedures, '/procedure')
api.add_resource(Procedure, '/procedure/<int:code>')
api.add_resource(Prescribes, '/prescribes')
api.add_resource(Undergoes, '/undergoes')

# ---------------- STATIC FILES ----------------
@app.route('/favicon.ico')
def favicon():
    return send_from_directory(os.path.join(app.root_path, 'static'),
                               'favicon.ico', mimetype='image/vnd.microsoft.icon')

# ---------------- HOME PAGE ----------------
@app.route('/')
def index():
    return render_template('index.html')
# (YOU WERE USING static file here, I replaced with render_template so HTML works correctly)

# ---------------- ADDED LOGIN + SIGNUP ROUTES ----------------

@app.route('/login')
def login():
    return render_template('login.html')

@app.route('/patient-login', methods=['GET', 'POST'])
def patient_login():
    if request.method == 'POST':
        # TODO: validate patient login
        return redirect('/')
    return render_template('patient_login.html')

@app.route('/doctor-login', methods=['GET', 'POST'])
def doctor_login():
    if request.method == 'POST':
        # TODO: validate doctor login
        return redirect('/')
    return render_template('doctor_login.html')

@app.route('/signup', methods=['GET', 'POST'])
def signup():
    if request.method == 'POST':
        # TODO: save user to database
        return redirect('/login')
    return render_template('signup.html')

@app.route('/patient-register', methods=['GET', 'POST'])
def patient_register():
    return render_template('patient_register.html')

@app.route('/doctor-register', methods=['GET', 'POST'])
def doctor_register():
    return render_template('doctor_register.html')

# ---------------- RUN SERVER ----------------
if __name__ == '__main__':
    app.run(debug=True, host=config['host'], port=config['port'])


