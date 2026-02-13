print("App started")
from flask import Flask, render_template, request
from flask_mail import Mail, Message
from email_validator import validate_email, EmailNotValidError
import subprocess
import os
import zipfile

app = Flask(__name__)

# ---------------- EMAIL CONFIG ----------------

app.config['MAIL_SERVER'] = 'smtp.gmail.com'
app.config['MAIL_PORT'] = 587
app.config['MAIL_USE_TLS'] = True
app.config['MAIL_USERNAME'] = 'yourgmail@gmail.com'   # ← CHANGE THIS
app.config['MAIL_PASSWORD'] = 'your_app_password'     # ← CHANGE THIS

mail = Mail(app)

# ----------------------------------------------


@app.route('/')
def home():
    return render_template('index.html')


@app.route('/generate', methods=['POST'])
def generate():

    singer = request.form['singer']
    number = request.form['number']
    duration = request.form['duration']
    email = request.form['email']

    # -------- EMAIL VALIDATION --------
    try:
        validate_email(email)
    except EmailNotValidError:
        return "Invalid Email Address"

    # -------- RUN PROGRAM 1 --------
    output_file = "final_mashup.mp3"

    subprocess.run([
        "py", "-3.11",
        "102303161.py",
        singer,
        number,
        duration,
        output_file
    ])

    # -------- ZIP FILE --------
    zip_path = "output/mashup.zip"

    with zipfile.ZipFile(zip_path, 'w') as zipf:
        zipf.write(f"output/{output_file}", output_file)

    # -------- SEND EMAIL --------
    msg = Message("Your Mashup is Ready!",
                  sender=app.config['MAIL_USERNAME'],
                  recipients=[email])

    msg.body = "Your mashup is attached."

    with app.open_resource(zip_path) as fp:
        msg.attach("mashup.zip", "application/zip", fp.read())

    mail.send(msg)

    return "Mashup sent to your email successfully!"


if __name__ == "__main__":
    app.run(debug=True)

