from flask import Flask, request, jsonify
from flask_cors import CORS
import json
import os
from datetime import datetime

app = Flask(__name__)
CORS(app)

DATA_FILE = os.path.join('data', 'courses.json')

VALID_STATUS = ["Not Started", "In Progress", "Completed"]


# Ensure file exists
def load_courses():
    if not os.path.exists(DATA_FILE):
        os.makedirs(os.path.dirname(DATA_FILE), exist_ok=True)
        with open(DATA_FILE, 'w') as f:
            json.dump([], f)

    try:
        with open(DATA_FILE, 'r') as f:
            return json.load(f)
    except Exception:
        return []


def save_courses(courses):
    try:
        with open(DATA_FILE, 'w') as f:
            json.dump(courses, f, indent=2)
    except Exception:
        raise Exception("Error saving data")


def get_next_id(courses):
    if not courses:
        return 1
    return max(course["id"] for course in courses) + 1


def validate_date(date_text):
    try:
        datetime.strptime(date_text, "%Y-%m-%d")
        return True
    except ValueError:
        return False


# GET all courses
@app.route("/api/courses", methods=["GET"])
def get_courses():
    return jsonify(load_courses()), 200


# POST new course
@app.route("/api/courses", methods=["POST"])
def create_course():
    data = request.get_json()

    if not data:
        return jsonify({"error": "Request body must be JSON"}), 400

    required_fields = ["name", "description", "target_date", "status"]
    for field in required_fields:
        if field not in data:
            return jsonify({"error": f"Missing {field}"}), 400

    if data["status"] not in VALID_STATUS:
        return jsonify({"error": "Invalid status"}), 400

    if not validate_date(data["target_date"]):
        return jsonify({"error": "Invalid date format (YYYY-MM-DD)"}), 400

    courses = load_courses()

    new_course = {
        "id": get_next_id(courses),
        "name": data["name"],
        "description": data["description"],
        "target_date": data["target_date"],
        "status": data["status"],
        "created_at": datetime.now().isoformat()
    }

    courses.append(new_course)
    save_courses(courses)

    return jsonify(new_course), 201


# GET single course
@app.route("/api/courses/<int:course_id>", methods=["GET"])
def get_course(course_id):
    courses = load_courses()

    for course in courses:
        if course["id"] == course_id:
            return jsonify(course), 200

    return jsonify({"error": "Course not found"}), 404


# PUT update course
@app.route("/api/courses/<int:course_id>", methods=["PUT"])
def update_course(course_id):
    data = request.get_json()

    if not data:
        return jsonify({"error": "Request body must be JSON"}), 400

    required_fields = ["name", "description", "target_date", "status"]
    for field in required_fields:
        if field not in data:
            return jsonify({"error": f"Missing {field}"}), 400

    if data["status"] not in VALID_STATUS:
        return jsonify({"error": "Invalid status"}), 400

    if not validate_date(data["target_date"]):
        return jsonify({"error": "Invalid date format"}), 400

    courses = load_courses()

    for i, course in enumerate(courses):
        if course["id"] == course_id:
            updated_course = {
                "id": course_id,
                "name": data["name"],
                "description": data["description"],
                "target_date": data["target_date"],
                "status": data["status"],
                "created_at": course["created_at"]
            }

            courses[i] = updated_course
            save_courses(courses)
            return jsonify(updated_course), 200

    return jsonify({"error": "Course not found"}), 404


# DELETE course
@app.route("/api/courses/<int:course_id>", methods=["DELETE"])
def delete_course(course_id):
    courses = load_courses()

    for course in courses:
        if course["id"] == course_id:
            courses.remove(course)
            save_courses(courses)
            return jsonify({"message": "Course deleted"}), 200

    return jsonify({"error": "Course not found"}), 404


if __name__ == "__main__":
    app.run(debug=True)