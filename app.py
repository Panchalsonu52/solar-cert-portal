from flask import Flask, render_template, request, redirect, url_for, session
from flask_sqlalchemy import SQLAlchemy
import os

app = Flask(__name__, template_folder='.', static_folder='.')
app.secret_key = "super-secret-key"
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///database/certportal.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
db = SQLAlchemy(app)

# ---------- MODELS ----------
class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100))
    company = db.Column(db.String(100))
    email = db.Column(db.String(100), unique=True)
    mobile = db.Column(db.String(20))
    password = db.Column(db.String(100))
    approved = db.Column(db.Boolean, default=False)

class Certificate(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    wp = db.Column(db.String(50))
    module_type = db.Column(db.String(100))
    cert_name = db.Column(db.String(200))
    drive_link = db.Column(db.String(500))

# ---------- ROUTES ----------
@app.route("/")
def index():
    return render_template("index.html")

@app.route("/portal")
def portal():
    return render_template("portal.html")

@app.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        user = User(
            name=request.form["name"],
            company=request.form["company"],
            email=request.form["email"],
            mobile=request.form["mobile"],
            password=request.form["password"]
        )
        db.session.add(user)
        db.session.commit()
        return "Registration submitted. Wait for admin approval."
    return render_template("register.html")

@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        email = request.form["email"]
        pwd = request.form["password"]
        user = User.query.filter_by(email=email, password=pwd, approved=True).first()
        if user:
            session["user_id"] = user.id
            return redirect(url_for("dashboard"))
        return "Invalid credentials or not yet approved."
    return render_template("login.html")

@app.route("/dashboard")
def dashboard():
    if "user_id" not in session:
        return redirect(url_for("login"))
    certs = Certificate.query.all()
    return render_template("dashboard.html", certs=certs)

# ---------- ADMIN ----------
@app.route("/admin", methods=["GET", "POST"])
def admin_login():
    if request.method == "POST":
        if request.form["email"] == "gautamsolarpvtltd@gmail.com" and request.form["password"] == "Skpanchaladmin123":
            session["admin"] = True
            return redirect(url_for("admin_panel"))
        return "Invalid admin credentials."
    return render_template("admin_login.html")

@app.route("/admin/panel")
def admin_panel():
    if "admin" not in session:
        return redirect(url_for("admin_login"))
    users = User.query.all()
    return render_template("admin_panel.html", users=users)

@app.route("/admin/approve/<int:user_id>")
def approve_user(user_id):
    if "admin" not in session:
        return redirect(url_for("admin_login"))
    user = User.query.get(user_id)
    user.approved = True
    db.session.commit()
    return redirect(url_for("admin_panel"))

# ---------- INIT ----------
if __name__ == "__main__":
    if not os.path.exists("database"):
        os.makedirs("database")
    with app.app_context():
        db.create_all()
    app.run(debug=True)
