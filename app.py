from flask import Flask, request, jsonify, render_template
from models import collection
from datetime import datetime

app = Flask(__name__)

@app.route("/webhook", methods=["POST"])
def webhook():
    data = request.json
    event = request.headers.get("X-GitHub-Event")

    if event == "push":
        payload = {
            "type": "push",
            "author": data["pusher"]["name"],
            "from_branch": None,
            "to_branch": data["ref"].split("/")[-1],
            "timestamp": data["head_commit"]["timestamp"]
        }
        collection.insert_one(payload)

    elif event == "pull_request":
        action = data["action"]
        pr = data["pull_request"]

        if action in ["opened", "reopened"]:
            payload = {
                "type": "pull_request",
                "author": pr["user"]["login"],
                "from_branch": pr["head"]["ref"],
                "to_branch": pr["base"]["ref"],
                "timestamp": pr["created_at"]
            }
            collection.insert_one(payload)

        elif action == "closed" and pr["merged"]:
            payload = {
                "type": "merge",
                "author": pr["merged_by"]["login"],
                "from_branch": pr["head"]["ref"],
                "to_branch": pr["base"]["ref"],
                "timestamp": pr["merged_at"]
            }
            collection.insert_one(payload)

    return jsonify({"status": "success"})

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/events")
def events():
    data = list(collection.find({}, {"_id": 0}).sort("timestamp", -1).limit(10))
    return jsonify(data)

if __name__ == "__main__":
    app.run(debug=True)
