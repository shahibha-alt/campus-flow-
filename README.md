# CampusFlow -- Activity Submission

## 1. Problem Statement

Build a web-based AI traffic and parking analytics application that processes uploaded videos to detect, classify and track vehicles, analyse traffic conditions, and monitor parking-space occupancy.

The application uses a **FastAPI + SQLite backend** and a **React + Vite frontend**, with YOLO, OpenCV and ByteTrack for Computer Vision.

The project is planned for a team of **3 members over 11 days**.

---

## 2. Endpoint Tracker

Fill in the implementation status as work progresses.

**Status:** ✅ Done · 🟡 In progress · ⬜ Not started

| ID | Method + Path | Built | Rules Checked in `/docs` | Connected to React | Who |
|:--:|---|:--:|:--:|:--:|---|
| E1 | `POST /videos/upload` | ⬜ | ⬜ | ⬜ | Member 2 |
| E2 | `GET /videos` | ⬜ | ⬜ | ⬜ | Member 2 |
| E3 | `GET /videos/{id}` | ⬜ | ⬜ | ⬜ | Member 2 |
| E4 | `POST /traffic/process/{id}` | ⬜ | ⬜ | ⬜ | Member 2 + Member 3 |
| E5 | `GET /traffic/summary/{id}` | ⬜ | ⬜ | ⬜ | Member 2 |
| E6 | `GET /traffic/history` | ⬜ | ⬜ | ⬜ | Member 2 |
| E7 | `POST /parking/configure/{id}` | ⬜ | ⬜ | ⬜ | Member 2 + Member 3 |
| E8 | `POST /parking/process/{id}` | ⬜ | ⬜ | ⬜ | Member 2 + Member 3 |
| E9 | `GET /parking/summary/{id}` | ⬜ | ⬜ | ⬜ | Member 2 |
| E10 | `GET /parking/history` | ⬜ | ⬜ | ⬜ | Member 2 |
| E11 | `GET /dashboard/summary` | ⬜ | ⬜ | ⬜ | Member 2 |

---

## 3. Frontend Tracker

| Part | Shows | Does | Uses | Who |
|---|---|---|---|---|
| Dashboard | Traffic and parking metric cards, congestion status and summary charts | Displays combined analytics | E11 | Member 1 |
| Traffic | Traffic video results, vehicle counts, speed, density and congestion | Displays traffic analytics and annotated-video output | E4, E5, E6 | Member 1 |
| Parking | Configured spaces, occupied/available spaces and occupancy percentage | Displays parking-space status and parking analytics | E7, E8, E9, E10 | Member 1 |
| History | Historical traffic and parking records | Shows analytics across processing sessions and trend charts | E6, E10 | Member 1 |
| Video Upload | Selected video name, module type and processing status | Uploads traffic or parking videos | E1, E2, E3 | Member 1 |

---

## 4. Computer Vision and Analytics Tracker

| Feature | Purpose | Planned Implementation | Responsible Member |
|---|---|---|---|
| Vehicle Detection | Detect vehicles in video frames | YOLO + OpenCV | Member 3 |
| Vehicle Classification | Categorise detected vehicles | YOLO detection classes | Member 3 |
| Vehicle Tracking | Track vehicles across frames | ByteTrack | Member 3 |
| Vehicle Counting | Count incoming and outgoing vehicles | Virtual line crossing | Member 3 |
| Speed Estimation | Estimate vehicle speed | Camera calibration and pixel-to-distance conversion | Member 3 |
| Density Analysis | Estimate traffic density in a selected region | Region of Interest (ROI) | Member 3 |
| Congestion Classification | Classify traffic conditions | Density, speed and movement | Member 3 |
| Parking Configuration | Define parking spaces | Polygon coordinates | Member 3 |
| Parking Occupancy | Identify occupied and available spaces | Vehicle detection and polygon overlap | Member 3 |

---

## 5. Location Study and Evidence

**Important evidence distinction:** The working classifications below are based on the current study plan. A "potential problem site" means the location should be investigated; it does not mean congestion has already been verified.

Record observations and stakeholder feedback before presenting a situation as an established problem.

| Location | Working Classification | Traffic/Parking Situation to Study | CampusFlow Use Case |
|---|---|---|---|
| Atria University, Hebbal | Potential problem site | The narrow approach road and limited main access point observed by the team may cause vehicles to queue during student arrival and departure. | Count incoming/outgoing vehicles, estimate speed and identify congestion periods. |
| Bangalore Baptist Hospital, Hebbal | Comparison site -- internal flow | Use the hospital to compare organised vehicle entry and movement within the premises. Congestion on surrounding Hebbal approach roads is a separate issue and should be supported by evidence. | Compare internal vehicle flow with congestion on the approach road. |
| Pari Restaurant, Rajajinagar | Potential problem site | Study peak-time rush, vehicle stopping, pickup/drop-off activity and parking availability. Verify the actual conditions through observation. | Count vehicles, monitor parking occupancy and identify peak dining periods. |
| ISKCON Temple, Rajajinagar | Comparison site -- visitor flow | Study visitor movement, queues and parking arrangements during busy periods. | Observe vehicle entry/exit and compare peak visitor periods with vehicle movement. |
| RES School, Prakash Nagar, Rajajinagar | Potential problem site | Investigate whether school arrival and dispersal create queues around the access road when parent vehicles and school transport arrive together. | Count vehicles during school timings and analyse entry/exit congestion. |
| BGS World School, Mahalakshmipuram | Potential problem site | Investigate whether access space, roadside stopping and parking constraints affect school drop-off and pickup. | Measure traffic build-up and parking/vehicle stopping patterns. |

### Evidence to Collect

- Date and time of observation.
- Exact location or road segment observed.
- Approximate vehicle movement during the observation period.
- Whether vehicles queue, stop roadside or block entry/exit.
- Parking occupancy observed, where relevant.
- Feedback from a traffic manager, security staff member or site representative, if available.

Do not describe assumptions as confirmed findings. Add actual observations or stakeholder statements after the study.

**Sample Analytics:** Use clearly labelled sample analytics if AI processing is not ready. Explain that actual detection and analytics integration will follow.

---

## 6. Day 3--11 Development Summary

| Day | Main Focus | Expected Output |
|:--:|---|---|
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

## Project Team

| Member | Responsibility |
|---|---|
| Member 1 | React frontend and dashboard |
| Member 2 | FastAPI backend and API integration |
| Member 3 | Computer Vision and analytics |

