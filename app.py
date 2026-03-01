import os
from flask import Flask, request, jsonify, render_template
from flask_cors import CORS
from supabase import create_client
from dotenv import load_dotenv

load_dotenv()

app = Flask(__name__)
CORS(app)

# Credentials from your .env file
SUPABASE_URL = os.getenv("SUPABASE_URL")
SUPABASE_KEY = os.getenv("SUPABASE_KEY")
supabase = create_client(SUPABASE_URL, SUPABASE_KEY)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/add', methods=['POST'])
def add_schedule():
    data = request.json
    try:
        # Professional Backend Validation
        if not data.get('class_name') or not data.get('subject'):
            return jsonify({"error": "Missing data"}), 400
            
        supabase.table('timetable').insert(data).execute()
        return jsonify({"message": "Success"}), 201
    except Exception as e:
        return jsonify({"error": str(e)}), 400

@app.route('/get', methods=['GET'])
def get_schedule():
    # Returns data sorted by start_time automatically
    response = supabase.table('timetable').select("*").order('start_time').execute()
    return jsonify(response.data)

@app.route('/delete/<int:item_id>', methods=['DELETE'])
def delete_schedule(item_id):
    try:
        supabase.table('timetable').delete().eq('id', item_id).execute()
        return jsonify({"message": "Deleted"}), 200
    except Exception as e:
        return jsonify({"error": str(e)}), 400

if __name__ == '__main__':
    app.run(debug=True)