from flask import Flask, request, jsonify
import pickle
import os
import hashlib
import time

modelPath = os.getenv("MODEL_PATH")
rules = pickle.load(open(modelPath, 'rb'))

last_mtime = os.path.getmtime(modelPath)

app = Flask(__name__)

@app.route("/")
def hello_world():
    # print ("Hello, World!")
    return "<p>Hello, World!</p>"


@app.route("/api/recommend", methods=["POST"])
def recommend():
    print("Bla")
    data = request.get_json(force=True)

    global last_mtime
    if os.path.getmtime(modelPath) != last_mtime:
        global rules
        rules = pickle.load(open(modelPath, 'rb'))
        last_mtime = os.path.getmtime(modelPath)

    current_songs = set(data["songs"])
    recommendations = set()
    for _, rule in rules.iterrows():
        if rule["antecedents"].issubset(current_songs):
            recommendations |= rule["consequents"]

    response = {
        "recommendations": list(recommendations),
        "model_last_updated": last_mtime,
        "response_time": time.time()
    }

    return jsonify(response)