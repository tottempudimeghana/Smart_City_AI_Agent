# 🏙️ Smart City AI Agent

An AI-powered Smart City Complaint and Resource Management web application built using Python and Flask.

## 📌 Project Overview

The **Smart City AI Agent** analyzes citizen complaints and automatically identifies the complaint category, priority, responsible department, location, and recommended action.

The system also generates a unique complaint ID and stores complaint details for tracking and reporting.

---

## 🚀 Features

- 📝 Submit citizen complaints
- 🤖 AI-based complaint analysis
- 🗂️ Category detection
- 🚨 Priority detection
- 🏢 Department assignment
- 📍 Location detection
- ⚡ Recommended action
- 🆔 Unique complaint ID
- 🗄️ SQLite database storage
- 📊 Complaint reports

---

## 🛠 Technologies Used

- Python
- Flask
- SQLite
- Pandas
- HTML
- CSS
- JavaScript

---

## 📂 Project Structure

```text
Smart_City_AI_Agent/
│
├── app.py
├── ai_agent.py
├── database.py
├── report_generator.py
├── requirements.txt
│
├── templates/
│   └── index.html
│
├── static/
│   ├── style.css
│   └── script.js
│
└── README.md
```

---

## ▶️ Installation

Clone the repository:

```bash
git clone https://github.com/tottempudimeghana/Smart_City_AI_Agent.git
```

Go to the project folder:

```bash
cd Smart_City_AI_Agent
```

Create virtual environment:

```bash
python -m venv venv
```

Activate:

```bash
venv\Scripts\activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Run the application:

```bash
python app.py
```

Open:

```text
http://127.0.0.1:5000
```

---

## 🤖 AI Agent Workflow

```text
Citizen Complaint
       ↓
Complaint Analysis
       ↓
Category & Priority Detection
       ↓
Department Assignment
       ↓
Location Detection
       ↓
Recommended Action
       ↓
Database Storage
       ↓
City Reports
```

---

## 📊 Output

The application provides:

- Complaint Category
- Priority Level
- Department
- Location
- Recommended Action
- Complaint ID
- Complaint Status

---

## 📷 Screenshots

Add screenshots of the application here.

---

## 👩‍💻 Author

**Meghana Tottempudi**

B.Tech – Computer Science and Engineering (Data Science)

GitHub: https://github.com/tottempudimeghana

---

## 🔮 Future Enhancements

- Multilingual complaint support
- Voice-based complaints
- GPS location detection
- Real-time complaint tracking
- Admin dashboard
- AI-powered city analytics