from flask import Flask, render_template
from routes.intern_routes import intern_bp
from scheduler.jobs import start_scheduler

app = Flask(__name__)

app.register_blueprint(intern_bp)

@app.route("/")
def home():
    return render_template("index.html")

if __name__ == "__main__":
    start_scheduler()
    app.run(host="0.0.0.0", port=5000)

