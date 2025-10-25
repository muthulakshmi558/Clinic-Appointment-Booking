from flask_mail import Message, Mail
from flask import current_app

mail = Mail()

def send_reminder(app, patient_email, appointment_time, doctor_name):
    with app.app_context():
        msg = Message(
            subject="Appointment Reminder",
            sender=app.config['MAIL_USERNAME'],
            recipients=[patient_email],
            body=f"Dear Patient,\n\nThis is a reminder for your appointment with Dr. {doctor_name} on {appointment_time.strftime('%Y-%m-%d %H:%M')}.\n\nThank you."
        )
        mail.send(msg)
