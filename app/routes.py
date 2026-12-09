from flask import Blueprint, render_template

main = Blueprint("main", __name__)

@main.get("/")
def home():
    return render_template("index.html")

@main.get("/projects")
def projects():
    return render_template("projects.html")

@main.get("/contact")
def contact():
    return render_template("contact.html")

@main.get("/health")
def health():
    return {"status": "ok"}, 200
