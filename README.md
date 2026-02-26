## 🌱 EcoStream AI – Real-Time Environmental Monitoring Dashboard

EcoStream AI is a real-time environmental monitoring system that simulates live sensor data and visualizes it through an interactive dashboard.  
The project demonstrates how data streaming pipelines and APIs can be used to monitor environmental conditions like temperature, humidity, and air quality.

This project was built for the *Hack for Green Bharat Hackathon*.

---

## 🚀 Features

- Real-time environmental monitoring
- Live dashboard with auto-updating data
- Modern UI using Tailwind CSS
- API-based backend system
- Simulated sensor data streaming
- Scalable architecture
- Docker-ready project structure

---

## 🧠 Problem Statement

Environmental monitoring systems often lack real-time insights and centralized monitoring platforms.  
EcoStream AI solves this by providing a system that streams environmental data and displays it instantly on a dashboard.

This helps in:
- Monitoring pollution levels
- Tracking environmental changes
- Supporting sustainable decision making

---

## 🏗 System Architecture

Frontend Dashboard → Backend API → Data Pipeline → Sensor Data Simulation

How it works:

1. Sensor data is generated using a simulated data pipeline.
2. Backend API processes and serves the data.
3. Dashboard fetches data from the API.
4. The interface updates automatically in real time.

---

## 📂 Project Structure

ecostream-ai
│
├── app
│   ├── api.py
│   ├── pipeline.py
│   └── data_stream.py
│
├── frontend
│   └── index.html
│
├── data
│
├── screenshots
│   ├── dashboard1.png
│   ├── dashboard2.png
│   
│
├── main.py
├── requirements.txt
└── README.md


## 🛠 Tech Stack

Frontend
- HTML
- Tailwind CSS
- JavaScript

Backend
- Python
- FastAPI

Data Processing
- Pandas
- Data Streaming Simulation

Deployment
- Docker Ready

---


## 📸 Project Screenshots

### Dashboard
![Dashboard](screenshots/dashboard1.png)

![Dashboard](screenshots/dashboard2.png)

---


## ⚙️ How to Run the Project

Copy and run these commands:

```bash
git clone https://github.com/Muskankr/ecostream-ai.git
cd ecostream-ai
pip install -r requirements.txt
python main.py
Backend will run at: http://localhost:8000⁠�
API Documentation: http://localhost:8000/docs⁠�
Then open the frontend folder and start Live Server.

