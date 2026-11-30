
from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return "yaatik esahha si sameh"

@app.route("/student")
def student():
    return "Cloud Computing - PaaS Practical Work"
