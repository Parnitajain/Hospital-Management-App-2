from flask import Flask, render_template, request, jsonify, session, redirect, url_for

app = Flask(__name__)
app.secret_key = 'your_secret_key'

patients = []

@app.route('/')
def index():
    return "Welcome! Try /patient/signup or /patient/login"

# ===== PATIENT SIGNUP & LOGIN =====

# GET: Show the patient signup form
@app.route('/patient/signup', methods=['GET'])
def show_patient_signup():
    return render_template('patient_signup.html')

# POST: Handle patient signup form submission (AJAX)
@app.route('/patient/signup', methods=['POST'])
def patient_signup():
    data = request.get_json()
    email = data['email']
    password = data['password']
    name = data['name']
    if any(p['email'] == email for p in patients):
        return jsonify({'message': 'Patient already exists'}), 400
    patients.append({'name': name, 'email': email, 'password': password})
    return jsonify({'message': 'Patient registered successfully'}), 201

# GET: Show the patient login form
@app.route('/patient/login', methods=['GET'])
def show_patient_login():
    return render_template('patient_login.html')

# POST: Handle patient login form submission (AJAX)
@app.route('/patient/login', methods=['POST'])
def patient_login():
    data = request.get_json()
    email = data['email']
    password = data['password']
    patient = next((p for p in patients if p['email'] == email and p['password'] == password), None)
    if patient:
        session['user'] = patient['email']
        session['role'] = 'patient'
        return jsonify({'message': 'Login successful'}), 200
    return jsonify({'message': 'Invalid credentials'}), 401

# ===== DASHBOARD PAGE =====
@app.route('/dashboard', methods=['GET'])
def dashboard():
    if 'user' in session:
        return render_template('dashboard.html', user=session['user'], role=session['role'])
    return redirect(url_for('index'))

if __name__ == "__main__":
    app.run(debug=True)