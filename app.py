from flask import Flask, render_template, request, redirect, url_for, flash
from config import Config
from models import db, Patient, Doctor, Appointment
from utils.notifications import mail, send_reminder
from datetime import datetime

app = Flask(__name__)
app.config.from_object(Config)
db.init_app(app)
mail.init_app(app)

# Create tables and preload doctors (Flask 3.x compatible)
with app.app_context():
    db.create_all()

    # Preload some doctors if DB is empty
    if Doctor.query.count() == 0:
        doctors = [
            Doctor(name="Dr. Smith", specialization="Cardiologist"),
            Doctor(name="Dr. Anita", specialization="Dermatologist"),
            Doctor(name="Dr. Ravi", specialization="Pediatrician"),
            Doctor(name="Dr. Meena", specialization="Gynecologist"),
        ]
        db.session.add_all(doctors)
        db.session.commit()

# Home Page: List of doctors
@app.route('/')
def home():
    doctors = Doctor.query.all()
    return render_template('home.html', doctors=doctors)

# Book Appointment
@app.route('/book/<int:doctor_id>', methods=['GET', 'POST'])
def book(doctor_id):
    doctor = Doctor.query.get(doctor_id)
    if request.method == 'POST':
        name = request.form['name']
        email = request.form['email']
        phone = request.form['phone']
        slot_time = datetime.strptime(request.form['slot_time'], '%Y-%m-%dT%H:%M')

        patient = Patient(name=name, email=email, phone=phone)
        db.session.add(patient)
        db.session.commit()

        appointment = Appointment(patient_id=patient.id, doctor_id=doctor.id, slot_time=slot_time)
        db.session.add(appointment)
        db.session.commit()

        # Send reminder (optional)
        # send_reminder(app, patient.email, slot_time, doctor.name)

        flash("Appointment booked successfully!", "success")
        return redirect(url_for('home'))
    return render_template('book.html', doctor=doctor)

# Doctor Dashboard
@app.route('/doctor-dashboard')
def doctor_dashboard():
    appointments = Appointment.query.order_by(Appointment.slot_time).all()
    return render_template('doctor_dashboard.html', appointments=appointments)

if __name__ == '__main__':
    app.run(debug=True)
