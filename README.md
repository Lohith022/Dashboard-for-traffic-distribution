# 🌩️ Simulated Cloud Traffic Distribution Dashboard

## 📘 Overview
This project simulates how traffic is distributed among multiple cloud servers.  
It models how visitor requests are assigned to servers sequentially until each reaches its maximum capacity.  
The simulation is visualized in real time through an interactive dashboard built with **Streamlit** and **Altair**.

This project demonstrates **core cloud computing concepts** such as:
- Load distribution and capacity limits  
- Resource monitoring and visualization  
- Cloud deployment using Streamlit Cloud / AWS  

---

## 🎯 Objectives
- Simulate cloud-like traffic flow between multiple servers.  
- Visualize traffic distribution dynamically using charts.  
- Demonstrate the concept of scalability (servers filling up).  
- Prepare for cloud deployment as a hosted dashboard.

---

## ☁️ Cloud Concepts Used
| Concept | Description |
|----------|--------------|
| **Load Distribution** | Assigning visitors sequentially to available servers. |
| **Scalability** | Showing when to add new servers after reaching full capacity. |
| **Monitoring** | Real-time dashboard for traffic visualization. |
| **Cloud Deployment** | App can be deployed on Streamlit Cloud or AWS EC2. |

---

## 🧰 Tech Stack
| Component | Technology |
|------------|-------------|
| Frontend / Dashboard | Streamlit + Altair |
| Backend Simulation | Python (traffic generator and server logic) |
| Version Control | Git + GitHub |
| Cloud Hosting | Streamlit Cloud / AWS / Render |

---

## 🏗️ System Architecture
Visitors Simulation → Server Distribution Logic → Streamlit Dashboard

shell
Copy code

### Diagram:
+-----------------------+
| Visitor Generator |
+----------+------------+
↓
+-----------------------+
| Server Allocation |
| (4 Servers, 20 slots) |
+----------+------------+
↓
+-----------------------+
| Streamlit Dashboard |
| (Bar + Pie Charts) |
+-----------------------+

yaml
Copy code

---

## 🚀 Setup and Run Locally

### Prerequisites
Make sure you have Python 3.8+ installed. Then install dependencies:
```bash
pip install streamlit pandas altair
Run the Dashboard
bash
Copy code
streamlit run traffic_dashboard.py
Your app will open automatically in the browser at:
👉 http://localhost:8501

📊 Features
✅ Sequential visitor assignment across servers
✅ Visual display of server load (bar + pie charts)
✅ Auto-updating simulation
✅ Demonstrates scaling need when servers reach capacity

📂 Project Structure
bash
Copy code
traffic_dashboard.py      # Main Streamlit app
README.md                 # Project overview
