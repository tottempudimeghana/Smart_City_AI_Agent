from flask import Flask, render_template, request, jsonify

import threading
import webbrowser
import time
import uuid

from database import (
    create_database,
    save_complaint,
    get_all_complaints
)

from ai_agent import analyze_complaint

from report_generator import generate_report


app = Flask(__name__)


# ---------------- DATABASE INITIALIZATION ---------------- #

create_database()


# ---------------- HOME PAGE ---------------- #

@app.route("/")
def home():

    return render_template("index.html")


# ---------------- ANALYZE COMPLAINT ---------------- #

@app.route("/analyze", methods=["POST"])
def analyze():

    data = request.json

    citizen_name = data.get("citizen_name")

    complaint = data.get("complaint")

    if not complaint:

        return jsonify({
            "error": "Complaint is required"
        }), 400


    # AI ANALYSIS

    result = analyze_complaint(complaint)


    # UNIQUE COMPLAINT ID

    complaint_id = "SC-" + str(uuid.uuid4())[:8].upper()


    result["complaint_id"] = complaint_id

    result["citizen_name"] = citizen_name

    result["complaint"] = complaint


    # SAVE TO DATABASE

    save_complaint(result)


    return jsonify(result)


# ---------------- GET COMPLAINTS ---------------- #

@app.route("/complaints")
def complaints():

    data = get_all_complaints()

    complaints_list = [dict(row) for row in data]

    return jsonify(complaints_list)


# ---------------- DASHBOARD STATISTICS ---------------- #

@app.route("/stats")
def stats():

    complaints = get_all_complaints()


    total = len(complaints)


    critical = 0

    active = 0

    resolved = 0


    for complaint in complaints:

        if complaint["priority"] == "CRITICAL":

            critical += 1


        if complaint["status"] in [

            "Assigned",

            "In Progress"

        ]:

            active += 1


        if complaint["status"] == "Resolved":

            resolved += 1


    return jsonify({

        "total": total,

        "critical": critical,

        "active": active,

        "resolved": resolved

    })


# ---------------- CITY REPORT ---------------- #

@app.route("/report")
def report():

    data = get_all_complaints()

    result = generate_report(data)

    return jsonify(result)


# ---------------- AUTO OPEN BROWSER ---------------- #

def open_browser():

    time.sleep(1)

    webbrowser.open(

        "http://127.0.0.1:5000"

    )


# ---------------- RUN APPLICATION ---------------- #

if __name__ == "__main__":

    print("\n===================================")

    print("🏙️ SMART CITY AI AGENT")

    print("===================================")

    print("🤖 AI Agent initialized successfully")

    print("🗄️ Database connected successfully")

    print("🌐 Opening browser automatically...")


    threading.Thread(

        target=open_browser

    ).start()


    app.run(

        debug=True,

        use_reloader=False

    )