from flask import Blueprint, render_template, request, redirect, url_for, flash
from flask_login import login_user, logout_user, login_required, current_user
from .models import User
from .extensions import db

main = Blueprint("main", __name__)


# Dashboard
@main.route("/")
@login_required
def dashboard():
    users = User.query.all()
    return render_template("dashboard.html", users=users)


# REGISTER
@main.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        username = request.form["username"]
        password = request.form["password"]

        # duplicate check
        if User.query.filter_by(username=username).first():
            flash("Username already exists!", "danger")
            return redirect(url_for("main.register"))

        user = User(username=username)
        user.set_password(password)

        db.session.add(user)
        db.session.commit()

        flash("Registration Successful! Please Login.", "success")
        return redirect(url_for("main.login"))

    return render_template("register.html")


# LOGIN
@main.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        username = request.form["username"]
        password = request.form["password"]

        user = User.query.filter_by(username=username).first()

        if user and user.check_password(password):
            login_user(user)
            flash("Login Successful!", "success")
            return redirect(url_for("main.dashboard"))
        else:
            flash("Invalid Credentials!", "danger")

    return render_template("login.html")


# UPDATE
@main.route("/update/<int:id>", methods=["GET", "POST"])
@login_required
def update(id):
    user = User.query.get_or_404(id)

    if request.method == "POST":
        user.username = request.form["username"]
        db.session.commit()
        flash("User Updated Successfully!", "info")
        return redirect(url_for("main.dashboard"))

    return render_template("update.html", user=user)


# DELETE
@main.route("/delete/<int:id>")
@login_required
def delete(id):
    user = User.query.get_or_404(id)
    db.session.delete(user)
    db.session.commit()
    flash("User Deleted!", "warning")
    return redirect(url_for("main.dashboard"))


# LOGOUT
@main.route("/logout")
@login_required
def logout():
    logout_user()
    flash("Logged Out!", "info")
    return redirect(url_for("main.login"))
