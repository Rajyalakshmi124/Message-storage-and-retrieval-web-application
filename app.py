from flask import Flask, request, render_template, jsonify
from pymongo import MongoClient

app = Flask(__name__)

client = MongoClient('mongodb://mongodb:27017/', serverSelectionTimeoutMS=5000)
# client = MongoClient('mongodb://localhost:27017/', serverSelectionTimeoutMS=5000)
db = client.message_db
collection = db.messages

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/send', methods=['POST'])
def send():
    message_text = request.form.get('message')
    # Get the timestamp that was sent from the frontend
    timestamp_str = request.form.get('timestamp')

    if message_text and timestamp_str:
        message_document = {
            'message': message_text,
            # Save the exact timestamp from the browser
            'timestamp': timestamp_str
        }
        collection.insert_one(message_document)
    return '', 204

@app.route('/retrieve')
def retrieve():
    # Get the 10 most recent messages, excluding the MongoDB '_id' field
    messages = list(collection.find({}, {'_id': 0}).sort('_id', -1).limit(10))
    return jsonify(messages)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
