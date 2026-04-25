from flask import Blueprint, request, redirect
from controllers.intern_controller import add_intern

intern_bp = Blueprint("intern", __name__)

@intern_bp.route("/add", methods=["POST"])
def add():
    name = request.form["name"]
    task = request.form["task"]
    add_intern(name, task)
    return redirect("/")

