from flask import Flask, render_template, request, redirect, url_for, flash, session
import os
from flask_sqlalchemy import SQLAlchemy
from dotenv import load_dotenv
from datetime import datetime

# ------------------ CONFIG ------------------
load_dotenv()
app = Flask(__name__)
app.secret_key = os.getenv('SECRET_KEY', 'devkey-change-me')

# ------------------ DATABASE CONFIG ------------------
DB_ENGINE = os.getenv('DB_ENGINE', '').lower()
DB_USER = os.getenv('DB_USER')
DB_PASSWORD = os.getenv('DB_PASSWORD')
DB_HOST = os.getenv('DB_HOST', 'localhost')
DB_PORT = os.getenv('DB_PORT', '3306')
DB_NAME = os.getenv('DB_NAME', 'artbyanchal')

if DB_ENGINE == 'mysql' and DB_USER:
    app.config['SQLALCHEMY_DATABASE_URI'] = (
        f"mysql+pymysql://{DB_USER}:{DB_PASSWORD}@{DB_HOST}:{DB_PORT}/{DB_NAME}"
    )
else:
    sqlite_path = os.path.join(os.path.dirname(__file__), 'data', 'messages.db')
    os.makedirs(os.path.dirname(sqlite_path), exist_ok=True)
    app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///' + sqlite_path

app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
db = SQLAlchemy(app)

# ------------------ MODELS ------------------
class Message(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(128))
    email = db.Column(db.String(128))
    message = db.Column(db.Text)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

class LoginEntry(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(128), nullable=False)
    mobile = db.Column(db.String(20), nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

# ------------------ ROUTES ------------------
@app.route("/")
def index():
    user = session.get("user")
    is_admin = session.get("is_admin", False)

    if not user:
        return redirect(url_for("login"))

    # Only admin sees all messages and logins
    messages_data = Message.query.order_by(Message.created_at.desc()).all() if is_admin else []
    logins_data = LoginEntry.query.order_by(LoginEntry.created_at.desc()).all() if is_admin else []

    return render_template(
        "index.html",
        user=user,
        is_admin=is_admin,
        messages=messages_data,
        logins=logins_data
    )

@app.route("/contact", methods=["POST"])
def contact():
    name = request.form.get("name", "").strip()
    email = request.form.get("email", "").strip()
    message_text = request.form.get("message", "").strip()

    if not name or not email or not message_text:
        flash("Please fill all fields.", "error")
        return redirect(url_for("index") + "#contact")

    msg = Message(name=name, email=email, message=message_text)
    db.session.add(msg)
    db.session.commit()
    flash("Message sent successfully!", "success")
    return redirect(url_for("index") + "#contact")

@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        name = request.form.get("name", "").strip()
        mobile = request.form.get("mobile", "").strip()

        if not name or not mobile:
            flash("Please enter both name and mobile.", "error")
            return redirect(url_for("login"))

        # Save login entry
        entry = LoginEntry(name=name, mobile=mobile)
        db.session.add(entry)
        db.session.commit()

        # Admin check (only you)
        is_admin = True if name.lower() == "nikhil" and mobile == "9321559713" else False

        session["user"] = name
        session["is_admin"] = is_admin
        flash(f"Welcome, {name}!", "success")
        return redirect(url_for("index"))

    return render_template("login.html")

@app.route("/logout")
def logout():
    session.clear()
    flash("Logged out successfully.", "info")
    return redirect(url_for("login"))

# ------------------ MAIN ------------------
if __name__ == "__main__":
    with app.app_context():
        db.create_all()
    app.run(debug=True)
