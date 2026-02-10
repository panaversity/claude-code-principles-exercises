from flask import Flask, request, jsonify
from app.dataHandler import getRecords, saveRecord
from app.configLoader import loadConfig

app = Flask(__name__)
config = loadConfig('config.json')


@app.route('/api/records', methods=['GET'])
def handleGetRecords():
    records = getRecords(db, request.args)
    return jsonify(records)


@app.route('/api/records', methods=['POST'])
def handleSaveRecord():
    data = request.get_json()
    result = saveRecord(db, data)
    return jsonify({'id': result}), 201
