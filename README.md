# CodeCraftHub API

## 1. Project Overview

CodeCraftHub is a simple REST API built with Python and Flask that allows developers to manage learning courses.

This project is designed for beginners to understand:

* REST API fundamentals
* CRUD operations (Create, Read, Update, Delete)
* JSON-based data storage (no database required)

---

## 2. Features

* Create new courses
* View all courses
* View a specific course by ID
* Update existing courses
* Delete courses
* Input validation (status, date, required fields)
* JSON file storage (no database)
* Beginner-friendly structure

---

## 3. Installation Instructions

### Step 1: Clone or download the project

Navigate to your project folder:

```bash
cd CodeCraftHub
```

### Step 2: Install dependencies

```bash
pip install flask
```

---

## 4. How to Run the Application

Run the Flask server:

```bash
python app.py
```

You should see:

```text
Running on http://127.0.0.1:5000
```

---

## 5. API Endpoints

### GET all courses

```bash
curl http://127.0.0.1:5000/api/courses
```

---

### GET a specific course

```bash
curl http://127.0.0.1:5000/api/courses/1
```

---

### POST create a course

```bash
curl -X POST http://127.0.0.1:5000/api/courses \
-H "Content-Type: application/json" \
-d '{"name":"Python Basics","description":"Learn Python","target_date":"2026-06-30","status":"Not Started"}'
```

---

### PUT update a course

```bash
curl -X PUT http://127.0.0.1:5000/api/courses/1 \
-H "Content-Type: application/json" \
-d '{"name":"Updated Course","description":"Updated desc","target_date":"2026-07-15","status":"In Progress"}'
```

---

### DELETE a course

```bash
curl -X DELETE http://127.0.0.1:5000/api/courses/1
```

---

## 6. Testing Instructions

1. Start the Flask server
2. Open a second terminal
3. Run the curl commands above
4. Verify responses match expected results

Test scenarios include:

* Creating valid courses
* Retrieving courses
* Updating courses
* Deleting courses
* Testing invalid inputs (missing fields, bad status, bad date)

---

## 7. Troubleshooting

### Issue: curl command hangs

* Use single-line curl commands
* Check for missing quotes

### Issue: Server not starting

* Ensure Flask is installed
* Run `python app.py`

### Issue: Data not saving

* Check `data/courses.json` exists
* Ensure file permissions are correct

### Issue: Invalid JSON errors

* Make sure request body is properly formatted JSON

---

## 8. Project Structure

```text
CodeCraftHub/
├── app.py              # Main Flask application
├── data/
│   └── courses.json   # JSON data storage
├── requirements.txt   # Dependencies
└── README.md          # Project documentation
```

---

## Course Data Format

Each course contains:

* id (auto-generated)
* name
* description
* target_date (YYYY-MM-DD)
* status (Not Started, In Progress, Completed)
* created_at (timestamp)

---

## Notes

* This project is for learning purposes only
* No database or authentication is used
* Not suitable for production environments
