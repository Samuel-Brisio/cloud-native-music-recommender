from flask import Flask, request, jsonify
import pickle
import os

modelPath = os.getenv("MODEL_PATH")
rules = pickle.load(open(modelPath, 'rb'))

app = Flask(__name__)

@app.route("/")
def hello_world():
    # print ("Hello, World!")
    return "<p>Hello, World!</p>"


@app.route("/api/recommend", methods=["POST"])
def recommend():
    print("Bla")
    data = request.get_json(force=True)

    current_songs = set(data["current_songs"])
    recommendations = set()
    for _, rule in rules.iterrows():
        if rule["antecedents"].issubset(current_songs):
            recommendations |= rule["consequents"]

    return jsonify(recommendations)
