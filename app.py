import os
from flask import Flask, request, jsonify, render_template
from flask_cors import CORS
from supabase import create_client
from dotenv import load_dotenv

load_dotenv()

app = Flask(__name__)
CORS(app)

SUPABASE_URL = os.getenv("SUPABASE_URL")
SUPABASE_KEY = os.getenv("SUPABASE_KEY")
supabase = create_client(SUPABASE_URL, SUPABASE_KEY)

REQUIRED_FIELDS = ['class_name', 'subject', 'day_of_week', 'start_time', 'end_time']

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/add', methods=['POST'])
def add_schedule():
    data = request.json
    try:
        missing = [f for f in REQUIRED_FIELDS if not data.get(f)]
        if missing:
            return jsonify({"error": f"Missing required fields: {', '.join(missing)}"}), 400

        # Validate time order
        if data.get('start_time') >= data.get('end_time'):
            return jsonify({"error": "End time must be after start time"}), 400

        result = supabase.table('timetable').insert({
            "class_name": data['class_name'],
            "subject": data['subject'],
            "day_of_week": data['day_of_week'],
            "start_time": data['start_time'],
            "end_time": data['end_time'],
            "room": data.get('room', ''),
            "teacher": data.get('teacher', ''),
            "color": data.get('color', '#6366f1'),
        }).execute()

        return jsonify({"message": "Class added successfully", "data": result.data}), 201
    except Exception as e:
        return jsonify({"error": str(e)}), 400

@app.route('/get', methods=['GET'])
def get_schedule():
    try:
        response = supabase.table('timetable').select("*").order('day_of_week').order('start_time').execute()
        return jsonify(response.data)
    except Exception as e:
        return jsonify({"error": str(e)}), 400

@app.route('/update/<int:item_id>', methods=['PUT'])
def update_schedule(item_id):
    data = request.json
    try:
        missing = [f for f in REQUIRED_FIELDS if not data.get(f)]
        if missing:
            return jsonify({"error": f"Missing required fields: {', '.join(missing)}"}), 400

        if data.get('start_time') >= data.get('end_time'):
            return jsonify({"error": "End time must be after start time"}), 400

        result = supabase.table('timetable').update({
            "class_name": data['class_name'],
            "subject": data['subject'],
            "day_of_week": data['day_of_week'],
            "start_time": data['start_time'],
            "end_time": data['end_time'],
            "room": data.get('room', ''),
            "teacher": data.get('teacher', ''),
            "color": data.get('color', '#6366f1'),
        }).eq('id', item_id).execute()

        return jsonify({"message": "Class updated successfully", "data": result.data}), 200
    except Exception as e:
        return jsonify({"error": str(e)}), 400

@app.route('/delete/<int:item_id>', methods=['DELETE'])
def delete_schedule(item_id):
    try:
        supabase.table('timetable').delete().eq('id', item_id).execute()
        return jsonify({"message": "Class deleted successfully"}), 200
    except Exception as e:
        return jsonify({"error": str(e)}), 400

if __name__ == '__main__':
    app.run(debug=True)
