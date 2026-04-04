from flask import Flask, render_template, request, jsonify

app = Flask(__name__)

# In-memory "database"
patients = []
next_id = 1


@app.route("/")
def home():
  return render_template("index.html")


@app.route("/api/patients")
def list_patients():
  return jsonify({"patients": patients, "count": len(patients)})
# TODO: Add a search/filter endpoint (e.g., GET /api/patients?department=cardiology)


@app.route("/api/patients", methods=["POST"])
def create_patient():
  global next_id
  data = request.get_json()
  # TODO: Add input validation -- what if age is negative or name is empty?
  record = {
    "id": next_id,
    "name": data["name"],
    "age": data["age"],
    "department": data["department"],
    "notes": data.get("notes", ""),
  }
  patients.append(record)
  next_id += 1
  return jsonify(record), 201


@app.route("/api/patients/<int:patient_id>")
def get_patient(patient_id):
  for p in patients:
    if p["id"] == patient_id:
      return jsonify(p)
  return jsonify({"error": "Patient not found"}), 404


@app.route("/api/patients/<int:patient_id>", methods=["DELETE"])
def delete_patient(patient_id):
  global patients
  before = len(patients)
  patients = [p for p in patients if p["id"] != patient_id]
  if len(patients) == before:
    return jsonify({"error": "Patient not found"}), 404
  return jsonify({"message": f"Patient {patient_id} deleted"})


# TODO: Add a PUT /api/patients/<id> route to update patient records
