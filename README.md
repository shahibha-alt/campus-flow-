# CampusFlow – AI-Powered Traffic and Parking Analytics System

## 1. Problem Statement

Educational institutions, hospitals, residential communities and commercial establishments frequently experience vehicle congestion near entrance gates, internal roads and parking areas, particularly during peak arrival and departure hours.
Traffic managers and security personnel often depend on manual observation to monitor vehicle movement, count incoming and outgoing vehicles, identify congestion and manage parking spaces.
This approach makes it difficult to understand traffic patterns, measure vehicle movement, identify congestion-prone areas and determine parking availability efficiently.
Additionally, many establishments lack structured historical data to understand recurring traffic problems and parking utilisation during different times of the day.

---

## 2. Project Objectives

- Automate vehicle detection and classification using YOLO.
- Track vehicle movement using object tracking algorithms.
- Count incoming and outgoing vehicles.
- Estimate vehicle speed using camera calibration.
- Calculate traffic density in predefined road regions.
- Identify congestion patterns during peak hours.
- Detect occupied and available parking spaces.
- Calculate parking occupancy percentages.
- Maintain historical traffic and parking analytics.
- Provide an interactive dashboard for administrators.
- Support data-driven traffic and parking management decisions.
  
## 3. Main Project Modules

### Module 1: Campus Traffic Monitoring

This module analyses vehicle movement within campus roads, entrance areas and other monitored locations.

*Features:*

*1. Vehicle Detection*
- Detect cars, motorcycles, buses and trucks.
- Use a pretrained YOLO model for object detection.

*2. Vehicle Classification*
- Identify vehicle categories.
- Maintain category-wise vehicle counts.

*3. Vehicle Tracking*
- Track detected vehicles across video frames.
- Assign unique tracking IDs using ByteTrack.

*4. Vehicle Counting*
- Count incoming and outgoing vehicles.
- Use virtual line-crossing detection.
- Prevent repeated counting of the same vehicle during a crossing event.

*5. Speed Estimation*
- Estimate vehicle speed using camera calibration.
- Convert pixel movement into real-world distance using known reference measurements.
- Display estimated speed in km/h when calibration is available.

*6. Traffic Density Analysis*
- Define a Region of Interest (ROI).
- Calculate the number of vehicles inside the selected region.
- Classify traffic density as Low, Moderate or High.

*7. Congestion Detection*
- Analyse traffic density, estimated speed and vehicle movement over a time window.
- Classify traffic conditions as Normal, Moderate or Heavy.

*8. Historical Traffic Analysis*
- Store time-based traffic analytics.
- Identify peak traffic periods.
- Analyse recurring congestion patterns.

### Module 2: Smart Parking Analytics

This module monitors parking-space utilisation using camera footage.

*Features:*

*1. Parking-Space Configuration*
- Define individual parking spaces using polygon coordinates.
- Assign a unique number to each parking space.

*2. Vehicle Detection in Parking Areas*
- Detect vehicles using YOLO.
- Identify vehicles overlapping configured parking-space polygons.

*3. Parking Occupancy Detection*
- Classify each configured space as Occupied or Available.

*4. Parking Availability*
- Calculate total, occupied and available parking spaces.

*5. Occupancy Percentage*

Formula:

Occupancy Percentage = (Occupied Spaces / Total Spaces) × 100

*6. Historical Parking Analytics*
- Store parking utilisation records.
- Analyse parking demand over time.
- Identify periods of high parking occupancy.

---

## 4. Endpoint Tracker

**Status:** ✅ Done · 🟡 In progress · ⬜ Not started

| ID | Method + Path | Built | Rules Checked in `/docs` | Connected to React | Who |
|:--:|---|:--:|:--:|:--:|---|
| E1 | `POST /videos/upload` | ⬜ | ⬜ | ⬜ |  |
| E2 | `GET /videos` | ⬜ | ⬜ | ⬜ |  |
| E3 | `GET /videos/{id}` | ⬜ | ⬜ | ⬜ |  |
| E4 | `POST /traffic/process/{id}` | ⬜ | ⬜ | ⬜ |  |
| E5 | `GET /traffic/summary/{id}` | ⬜ | ⬜ | ⬜ |  |
| E6 | `GET /traffic/history` | ⬜ | ⬜ | ⬜ |  |
| E7 | `POST /parking/configure/{id}` | ⬜ | ⬜ | ⬜ |  |
| E8 | `POST /parking/process/{id}` | ⬜ | ⬜ | ⬜ |  |
| E9 | `GET /parking/summary/{id}` | ⬜ | ⬜ | ⬜ |  |
| E10 | `GET /parking/history` | ⬜ | ⬜ | ⬜ |  |
| E11 | `GET /dashboard/summary` | ⬜ | ⬜ | ⬜ |  |

---

## 5. Frontend Tracker

| Part | Shows | Does | Uses | Who |
|---|---|---|---|---|
| Dashboard | Traffic and parking metric cards, congestion status and summary charts | Displays combined analytics | E11 |  |
| Traffic | Traffic video results, vehicle counts, speed, density and congestion | Displays traffic analytics and annotated-video output | E4, E5, E6 |  |
| Parking | Configured spaces, occupied/available spaces and occupancy percentage | Displays parking-space status and parking analytics | E7, E8, E9, E10 |  |
| History | Historical traffic and parking records | Shows analytics across processing sessions and trend charts | E6, E10 |  |
| Video Upload | Selected video name, module type and processing status | Uploads traffic or parking videos | E1, E2, E3 |  |

---

## 6. Computer Vision and Analytics Tracker

| Feature | Purpose | Planned Implementation | Responsible Member |
|---|---|---|---|
| Vehicle Detection | Detect vehicles in video frames | YOLO + OpenCV |  |
| Vehicle Classification | Categorise detected vehicles | YOLO detection classes |  |
| Vehicle Tracking | Track vehicles across frames | ByteTrack |  |
| Vehicle Counting | Count incoming and outgoing vehicles | Virtual line crossing |  |
| Speed Estimation | Estimate vehicle speed | Camera calibration and pixel-to-distance conversion |  |
| Density Analysis | Estimate traffic density in a selected region | Region of Interest (ROI) |  |
| Congestion Classification | Classify traffic conditions | Density, speed and movement |  |
| Parking Configuration | Define parking spaces | Polygon coordinates |  |
| Parking Occupancy | Identify occupied and available spaces | Vehicle detection and polygon overlap |  |

---

## 7. Location Study and Evidence And Potential Implementation Areas

CampusFlow can be adapted to different environments where traffic and parking analytics may be useful.

The working classifications below are based on the current study plan. A "potential problem site" means the location should be investigated; it does not mean congestion has already been verified.

| Location | Working Classification | Traffic/Parking Situation to Study | CampusFlow Use Case |
|---|---|---|---|
| Atria University, Hebbal | Potential problem site | The narrow approach road and limited main access point observed by the team may cause vehicles to queue during student arrival and departure. | Count incoming/outgoing vehicles, estimate speed and identify congestion periods. |
| Bangalore Baptist Hospital, Hebbal | Comparison site -- internal flow | Use the hospital to compare organised vehicle entry and movement within the premises. Congestion on surrounding Hebbal approach roads is a separate issue and should be supported by evidence. | Compare internal vehicle flow with congestion on the approach road. |
| Pari Restaurant, Rajajinagar | Potential problem site | Study peak-time rush, vehicle stopping, pickup/drop-off activity and parking availability. Verify the actual conditions through observation. | Count vehicles, monitor parking occupancy and identify peak dining periods. |
| ISKCON Temple, Rajajinagar | Comparison site -- visitor flow | Study visitor movement, queues and parking arrangements during busy periods. | Observe vehicle entry/exit and compare peak visitor periods with vehicle movement. |
| RES School, Prakash Nagar, Rajajinagar | Potential problem site | Investigate whether school arrival and dispersal create queues around the access road when parent vehicles and school transport arrive together. | Count vehicles during school timings and analyse entry/exit congestion. |
| BGS World School, Mahalakshmipuram | Potential problem site | Investigate whether access space, roadside stopping and parking constraints affect school drop-off and pickup. | Measure traffic build-up and parking/vehicle stopping patterns. |

---

## 8. Technology Stack

| Technology | Purpose | Status about the Topic | 
|---|---|---|
| Python | Main programming language | We are familiar with the topic and can be done |
| Ultralytics YOLO | Vehicle detection and classification | New to this topic and need to learn |
| OpenCV | Video processing and image operations | New to this topic and need to learn |
| ByteTrack | Multi-object tracking | New to this topic and need to learn |
| NumPy | Numerical operations and coordinate calculations | We are familiar with the topic and can be done |
| Pandas | Data analysis and historical analytics | We are familiar with the topic and can be done |
| FastAPI | Backend API development | We are familiar with the topic and can be done |
| SQLite | Database management | We are familiar with the topic and can be done |
| SQLAlchemy | Database interaction | We are familiar with the topic and can be done |
| React.js | Frontend development | We are familiar with the topic and can be done |
| Vite | Frontend development environment | We are familiar with the topic and can be done |
| Recharts | Dashboard charts and visualisations | We are familiar with the topic and can be done |
| CSS / Tailwind CSS | Dashboard styling | We are familiar with the topic and can be done |
| Git | Version control | We are familiar with the topic and can be done |
| GitHub | Team collaboration and repository management | We are familiar with the topic and can be done |


### Traffic Monitoring Workflow

Video Input → YOLO Detection → Vehicle Classification → ByteTrack → Vehicle Counting → Speed Estimation → Density Analysis → Congestion Detection → Dashboard

### Parking Analytics Workflow

Parking Video → YOLO Detection → Parking-Space Polygon Configuration → Vehicle-Space Overlap Analysis → Occupancy Detection → Availability Calculation → Dashboard

---

## 9. Complete Project File Structure


## 9. Complete Project File Structure

```text
CampusFlow/
│
├── backend/
│   ├── main.py
│   ├── functions.py
│   ├── requirements.txt
│   ├── campusflow.db
│   │
│   ├── uploads/
│   │   ├── traffic/
│   │   └── parking/
│   │
│   ├── ai_engine/
│   │   ├── detection.py
│   │   ├── tracking.py
│   │   ├── traffic.py
│   │   └── parking.py
│   │
│   └── video_processor.py
│
├── frontend/
│   ├── public/
│   │
│   ├── src/
│   │   ├── components/
│   │   │   ├── Navbar.jsx
│   │   │   ├── Sidebar.jsx
│   │   │   └── MetricCard.jsx
│   │   │
│   │   ├── pages/
│   │   │   ├── Dashboard.jsx
│   │   │   ├── Traffic.jsx
│   │   │   ├── Parking.jsx
│   │   │   └── History.jsx
│   │   │
│   │   ├── App.jsx
│   │   ├── main.jsx
│   │   └── api.js
│   │
│   ├── index.css
│   ├── package.json
│   └── vite.config.js
│
├── sample_videos/
│   ├── traffic/
│   └── parking/
│
├── output/
│   ├── annotated_videos/
│   └── reports/
│
├── README.md
└── .gitignore
```

CampusFlow/
│
├── backend/
│   │
│   ├── main.py
│   ├── functions.py
│   ├── requirements.txt
│   │
│   ├── campusflow.db
│   │ 
│   │
│   └── uploads/
│       ├── traffic/
│       └── parking/
│
├── ai_engine/
│   │
│   ├── detection.py
│   ├── tracking.py
│   ├── traffic.py
│   ├── parking.py
│   └── video_processor.py
│
├── frontend/
│   │
│   ├── public/
│   │
│   ├── src/
│   │   │
│   │   ├── components/
│   │   │   ├── Navbar.jsx
│   │   │   ├── Sidebar.jsx
│   │   │   └── MetricCard.jsx
│   │   │
│   │   ├── pages/
│   │   │   ├── Dashboard.jsx
│   │   │   ├── Traffic.jsx
│   │   │   ├── Parking.jsx
│   │   │   └── History.jsx
│   │   │
│   │   ├── App.jsx
│   │   ├── main.jsx
│   │   ├── api.js
│   │   └── index.css
│   │
│   ├── package.json
│   └── vite.config.js
│
├── sample_videos/
│   ├── traffic/
│   └── parking/
│
├── output/
│   ├── annotated_videos/
│   └── reports/
│
├── README.md
└── .gitignore


## 6. Day 1--11 Development Summary

| Day | Main Focus | Expected Output |
|:--:|---|---|
| Day 1 | Backend work with all end points including database completion  | proper work of swagger |
| Day 2 | Frontend work by connecting it to the backend API endpoints | proper working of react, vite with the developed dashboard |
| Day 3 | YOLO/OpenCV detection and backend AI integration | First working vehicle detection |
| Day 4 | Classification, ByteTrack and saving results | Detection and tracking results |
| Day 5 | Vehicle counting and traffic visualisation | Vehicle counting module |
| Day 6 | Density and calibrated speed estimation | Traffic analytics |
| Day 7 | Congestion classification and history | Complete traffic module |
| Day 8 | Parking polygons and vehicle detection | Parking detection |
| Day 9 | Parking occupancy and history | Smart parking module |
| Day 10 | Integration and testing | Fully integrated application |
| Day 11 | Documentation and final demonstration | Final project demonstration |

---

## 16. Initial Setup Instructions

### Backend Setup

Navigate to the backend folder:
powershell
cd backend

Create a virtual environment:
powershell
python -m venv venv

Activate the virtual environment:
powershell
.\venv\Scripts\Activate.ps1

Install the initial dependencies:
bash
pip install fastapi uvicorn opencv-python ultralytics numpy pandas sqlalchemy python-multipart

Save the installed dependencies:
bash
pip freeze > requirements.txt

Start the backend server:
bash
uvicorn main:app --reload --port 8001

Open Swagger documentation:
text
http://127.0.0.1:8001/docs


### Frontend Setup

Navigate to the frontend folder:
powershell
cd frontend

Create a Vite React project if it has not already been created:
bash
npm create vite@latest . -- --template react

Install dependencies:
bash
npm install

Install chart library:
bash
npm install recharts

Start the frontend:
bash
npm run dev

The frontend development address will be displayed in the terminal.

---


## 17. Expected Final Demonstration

The final demonstration will cover the following workflow:

### Traffic Monitoring

1. Upload a campus traffic video.
2. Detect and classify vehicles.
3. Track vehicle movement.
4. Display incoming and outgoing vehicle counts.
5. Estimate vehicle speed using calibration.
6. Display traffic density.
7. Identify congestion levels.
8. View historical traffic analytics.

### Smart Parking

1. Upload a parking-area video.
2. Configure parking-space polygons.
3. Detect vehicles in the parking area.
4. Identify occupied parking spaces.
5. Calculate available parking spaces.
6. Display parking occupancy percentage.
7. View historical parking utilisation.

### Dashboard

1. Display combined traffic and parking metrics.
2. Show analytics charts.
3. Compare historical records.
4. Identify peak-hour traffic and parking patterns.

---

### Limitations

- Detection accuracy depends on video quality, lighting and camera angle.
- Vehicle overlap and occlusion may affect tracking.
- Accurate real-world speed estimation requires camera calibration.
- Parking occupancy depends on correctly configured parking-space regions.
- A camera can only monitor the area within its field of view.
- The system provides analytics and decision support; it does - not automatically control campus traffic.

## 19. Expected Outcomes

After successful implementation, CampusFlow is expected to provide:

- Automated vehicle detection and classification.
- Vehicle movement tracking.
- Incoming and outgoing vehicle counts.
- Estimated vehicle speeds for calibrated camera setups.
- Traffic density and congestion analysis.
- Parking-space occupancy monitoring.
- Available parking-space information.
- Historical traffic and parking reports.
- An interactive analytics dashboard.

## 20. Project Conclusion

CampusFlow aims to make traffic and parking management more data-driven through Computer Vision and AI-based analytics.

By combining vehicle detection, tracking, traffic analysis and parking occupancy monitoring into one application, the system will help administrators understand peak-hour traffic patterns, identify congestion-prone areas and improve the utilisation of available parking spaces.

The project focuses on developing a practical, scalable and manageable solution that can be adapted for educational institutions, hospitals, residential communities and commercial establishments.

---
