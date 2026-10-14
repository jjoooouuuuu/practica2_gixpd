import os

from flask import Flask, request
import numpy as np

MODEL_PATH = os.environ["MODEL_PATH"]

app = Flask(__name__)


@app.route("/")
def model_documentation():
    return """
<h1>Welcome to the exam grade prediction model</h1>

<p>Please use our api to use the model:</p>
<p>curl localhost:8000/model?hours=5</p>
"""


@app.route("/model")
def model():
    hours = request.args.get('hours', type=float)
    if hours is None:
        return {"ERROR": "Missing or invalid 'hours' parameter (number)"}, 400
    model = np.poly1d(np.load(MODEL_PATH))
    return {"grade": float(model(hours))}
