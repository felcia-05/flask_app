from flask import Flask, request, jsonify
app = Flask(name)
students = {} next_id = 1
def home(): return "App is working"
def get_students(): return jsonify(list(students.values()))
def add_student(): global next_id data = request.get_json() student = { 'id': next_id, 'name': data['name'], 'roll': data['roll'] } students[next_id] = student next_id += 1 return jsonify(student), 201
if name == 'main': app.run(debug=True)