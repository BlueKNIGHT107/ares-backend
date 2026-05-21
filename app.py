from flask import Flask, request, jsonify
import pymongo
from dotenv import load_dotenv
import os

load_dotenv()

MONGO_URI = os.getenv("MONGO_URI")
HOST = os.getenv("HOST", "0.0.0.0")
PORT = os.getenv("PORT", "8000")
client = pymongo.MongoClient(MONGO_URI)
db = client.test
collection = db["flask-tutorial"]

app = Flask(__name__)

@app.route("/api/register", methods=["POST"])
def register():
    try:
        data = dict(request.json)
        print(data)
        status = collection.insert_one(data)
        return jsonify({"status":"Data submitted successfully" if status.acknowledged==True else "Data could not be submitted"}), 200 if status.acknowledged==True else 400
    except:
        return jsonify({"status": "Data could not be submitted"}), 400

@app.route("/api/view-data", methods=["GET"])
def view_data():
    try:
        data = collection.find()
        data = [dict(item) for item in data]
        for item in data:
            del item["_id"]
        print(data)
        return jsonify({"data":data if data else "null", "status": "Data retrieved successfully" if data else "No data found"}), 200 if data else 400
    except:
        return jsonify({"data": "null", "status": "Error occurred while retrieving data"}), 400

if __name__=="__main__":
    app.run(host=HOST, port=PORT, debug=True)