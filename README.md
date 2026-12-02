# campus-flow-
# CampusFlow -- Activity Submission

## 1. PRD

Build a web-based AI traffic and parking analytics application that
processes uploaded videos to detect, classify and track vehicles,
analyse traffic conditions, and monitor parking-space occupancy. The
application uses a FastAPI + SQLite backend and a React + Vite frontend,
with YOLO, OpenCV and ByteTrack for Computer Vision.

The project is planned for a team of 3 members over 11 days.

## 2. Endpoint Tracker

Fill in the implementation status as work progresses. Status: ✅ done ·
🟡 in progress · ⬜ not started

  |---------------------------------------------------------------------------------------
  \#          Method + path               Built       Rules       Connected   Who
                                                      checked in  to React    
                                                      `/docs`                 
  ----------- --------------------------- ----------- ----------- ----------- -----------
  E1          POST `/videos/upload`       ⬜          ⬜          ⬜          Member 2

  E2          GET `/videos`               ⬜          ⬜          ⬜          Member 2

  E3          GET `/videos/{id}`          ⬜          ⬜          ⬜          Member 2

  E4          POST                        ⬜          ⬜          ⬜          Member 2 +
              `/traffic/process/{id}`                                         Member 3

  E5          GET `/traffic/summary/{id}` ⬜          ⬜          ⬜          Member 2

  E6          GET `/traffic/history`      ⬜          ⬜          ⬜          Member 2

  E7          POST                        ⬜          ⬜          ⬜          Member 2 +
              `/parking/configure/{id}`                                       Member 3

  E8          POST                        ⬜          ⬜          ⬜          Member 2 +
              `/parking/process/{id}`                                         Member 3

  E9          GET `/parking/summary/{id}` ⬜          ⬜          ⬜          Member 2

  E10         GET `/parking/history`      ⬜          ⬜          ⬜          Member 2

  E11         GET `/dashboard/summary`    ⬜          ⬜          ⬜          Member 2
  ---------------------------------------------------------------------------------------

*The endpoint list and ownership are based on the development plan.
Update the status and team member names according to the actual work
completed.*

## 3. Frontend Tracker

  -----------------------------------------------------------------------------------
  Part           Shows                Does              Uses           Who
  -------------- -------------------- ----------------- -------------- --------------
  Dashboard      Traffic and parking  Displays combined E11            Member 1
                 metric cards,        analytics                        
                 congestion status                                     
                 and summary charts                                    

  Traffic        Traffic video        Displays traffic  E4, E5, E6     Member 1
                 results, vehicle     analytics and                    
                 counts, speed,       annotated-video                  
                 density and          output                           
                 congestion                                            

  Parking        Configured spaces,   Displays          E7, E8, E9,    Member 1
                 occupied/available   parking-space     E10            
                 spaces and occupancy status and                       
                 percentage           parking analytics                

  History        Historical traffic   Shows analytics   E6, E10        Member 1
                 and parking records  across processing                
                 and trend charts     sessions                         

  Video upload   Selected video name, Uploads traffic   E1, E2, E3     Member 1
                 module type and      or parking videos                
                 processing status                                     
  -----------------------------------------------------------------------------------

## 4. Computer Vision and Analytics Tracker

  -------------------------------------------------------------------------
  Feature           Purpose           Planned             Responsible
                                      implementation      member
  ----------------- ----------------- ------------------- -----------------
  Vehicle detection Detect vehicles   YOLO + OpenCV       Member 3
                    in video frames                       

  Vehicle           Categorise        YOLO detection      Member 3
  classification    detected vehicles classes             

  Vehicle tracking  Track vehicles    ByteTrack           Member 3
                    across frames                         

  Vehicle counting  Count incoming    Virtual line        Member 3
                    and outgoing      crossing            
                    vehicles                              

  Speed estimation  Estimate vehicle  Camera calibration  Member 3
                    speed             and                 
                                      pixel-to-distance   
                                      conversion          

  Density analysis  Estimate traffic  Region of Interest  Member 3
                    density in a      (ROI)               
                    selected region                       

  Congestion        Classify traffic  Density, speed and  Member 3
  classification    conditions        movement            

  Parking           Define parking    Polygon coordinates Member 3
  configuration     spaces                                

  Parking occupancy Identify occupied Vehicle detection   Member 3
                    and available     and polygon overlap 
                    spaces                                
  -------------------------------------------------------------------------

## 5. Location Study and Evidence

**Important evidence distinction:** The working classifications below
are based on the current study plan. A "potential problem site" means
the location should be investigated; it does not mean congestion has
already been verified. Record observations and stakeholder feedback
before presenting a situation as an established problem.

  --------------------------------------------------------------------------
  Location           Working           Traffic/parking   CampusFlow use case
                     classification    situation to      
                                       study             
  ------------------ ----------------- ----------------- -------------------
  Atria University,  Potential problem The narrow        Count
  Hebbal             site              approach road and incoming/outgoing
                                       limited main      vehicles, estimate
                                       access point      speed and identify
                                       observed by the   congestion periods.
                                       team may cause    
                                       vehicles to queue 
                                       during student    
                                       arrival and       
                                       departure.        

  Bangalore Baptist  Comparison site   Use the hospital  Compare internal
  Hospital, Hebbal   -- internal flow  to compare        vehicle flow with
                                       organised vehicle congestion on the
                                       entry and         approach road.
                                       movement within   
                                       the premises.     
                                       Congestion on     
                                       surrounding       
                                       Hebbal approach   
                                       roads is a        
                                       separate issue    
                                       and should be     
                                       supported by      
                                       evidence.         

  Pari Restaurant,   Potential problem Study peak-time   Count vehicles,
  Rajajinagar        site              rush, vehicle     monitor parking
                                       stopping,         occupancy and
                                       pickup/drop-off   identify peak
                                       activity and      dining periods.
                                       parking           
                                       availability.     
                                       Verify the actual 
                                       conditions        
                                       through           
                                       observation.      

  ISKCON Temple,     Comparison site   Study visitor     Observe vehicle
  Rajajinagar        -- visitor flow   movement, queues  entry/exit and
                                       and parking       compare peak
                                       arrangements      visitor periods
                                       during busy       with vehicle
                                       periods.          movement.

  RES School,        Potential problem Investigate       Count vehicles
  Prakash Nagar,     site              whether school    during school
  Rajajinagar                          arrival and       timings and analyse
                                       dispersal create  entry/exit
                                       queues around the congestion.
                                       access road when  
                                       parent vehicles   
                                       and school        
                                       transport arrive  
                                       together.         

  BGS World School,  Potential problem Investigate       Measure traffic
  Mahalakshmipuram   site              whether access    build-up and
                                       space, roadside   parking/vehicle
                                       stopping and      stopping patterns.
                                       parking           
                                       constraints       
                                       affect school     
                                       drop-off and      
                                       pickup.           
  --------------------------------------------------------------------------

### Evidence to Collect

-   Date and time of observation.
-   Exact location or road segment observed.
-   Approximate vehicle movement during the observation period.
-   Whether vehicles queue, stop roadside or block entry/exit.
-   Parking occupancy observed, where relevant.
-   Feedback from a traffic manager, security staff member or site
    representative, if available.

Do not describe assumptions as confirmed findings. Add actual
observations or stakeholder statements after the study.



## 6. Presentation Milestone

The presentation-ready application is expected to include:

-   React dashboard with navigation.
-   Traffic monitoring, Parking and History pages.
-   FastAPI backend running.
-   SQLite database with four planned tables.
-   11 planned API endpoints tested.
-   Frontend connected to backend.
-   Video upload demonstrated.

Use clearly labelled sample analytics if AI processing is not ready.
Explain that actual detection and analytics integration will follow.

## 7. Day 3--11 Development Summary

  -----------------------------------------------------------------------
  Day                     Main focus              Expected output
  ----------------------- ----------------------- -----------------------
  Day 3                   YOLO/OpenCV detection   First working vehicle
                          and backend AI          detection
                          integration             

  Day 4                   Classification,         Detection and tracking
                          ByteTrack and saving    
                          results                 

  Day 5                   Vehicle counting and    Vehicle counting module
                          traffic visualisation   

  Day 6                   Density and calibrated  Traffic analytics
                          speed estimation        

  Day 7                   Congestion              Complete traffic module
                          classification and      
                          history                 

  Day 8                   Parking polygons and    Parking detection
                          vehicle detection       

  Day 9                   Parking occupancy and   Smart parking module
                          history                 

  Day 10                  Integration and testing Fully integrated
                                                  application

  Day 11                  Documentation and final Final project
                          demonstration           demonstration
  -----------------------------------------------------------------------

## 8. Proof of Work

Add screenshots or recordings showing the actual progress of the
project.

-   Dashboard:
-   Traffic page:
-   Parking page:
-   History page:
-   Swagger/API testing:
-   Video upload:
-   Vehicle detection or annotated video:
-   Parking occupancy result:

Example:

``` markdown
![Dashboard screenshot](images/dashboard.png)
```

Replace the example image path with the actual screenshot path in the
repository.

## 9. Expected Outcome

CampusFlow is expected to provide a web-based dashboard for uploaded
traffic and parking videos, including vehicle detection and tracking,
vehicle counts, traffic density and congestion analytics, parking
occupancy and historical records.

The final capabilities should be reported according to what has actually
been implemented and tested.
