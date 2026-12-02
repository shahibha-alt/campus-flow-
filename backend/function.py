
from sqlalchemy import Integer, String, Column, create_engine, DateTime, ForeignKey, Text
from sqlalchemy.orm import Session, declarative_base
from datetime import datetime
from fastapi import HTTPException
import json

DB_PATH = "campusflow.db"

engine = create_engine(f"sqlite:///{DB_PATH}")
Base = declarative_base()


# DATABASE MODELS 

class Videos(Base):
    __tablename__ = "videos"

    id = Column(Integer, primary_key=True)
    filename = Column(String)
    file_path = Column(String)
    module_type = Column(String)
    uploaded_at = Column(DateTime, default=datetime.now)


class TrafficAnalytics(Base):
    __tablename__ = "traffic_analytics"

    id = Column(Integer, primary_key=True)
    video_id = Column(Integer, ForeignKey("videos.id"))
    incoming = Column(Integer, default=0)
    outgoing = Column(Integer, default=0)
    cars = Column(Integer, default=0)
    motorcycles = Column(Integer, default=0)
    buses = Column(Integer, default=0)
    trucks = Column(Integer, default=0)
    average_speed = Column(Integer, nullable=True)
    density = Column(String, nullable=True)
    congestion = Column(String, nullable=True)
    processed_at = Column(DateTime, default=datetime.now)


class ParkingConfig(Base):
    __tablename__ = "parking_config"

    id = Column(Integer, primary_key=True)
    video_id = Column(Integer, ForeignKey("videos.id"))
    spaces = Column(Text)
    configured_at = Column(DateTime, default=datetime.now)


class ParkingAnalytics(Base):
    __tablename__ = "parking_analytics"

    id = Column(Integer, primary_key=True)
    video_id = Column(Integer, ForeignKey("videos.id"))
    total_spaces = Column(Integer, default=0)
    occupied_spaces = Column(Integer, default=0)
    available_spaces = Column(Integer, default=0)
    occupancy_percentage = Column(Integer, default=0)
    processed_at = Column(DateTime, default=datetime.now)


Base.metadata.create_all(engine)


# EC-1
def save_video(filename: str, file_path: str, module_type: str):
    session = Session(engine)
    new_video = Videos(filename=filename, file_path=file_path, module_type=module_type)
    session.add(new_video)
    session.commit()
    session.refresh(new_video)
    video_id = new_video.id
    session.close()
    return {"message": "Video uploaded successfully", "video_id": video_id}


# EC-2
def get_videos():
    session = Session(engine)
    videos = session.query(Videos).all()
    result = []
    for video in videos:
        result.append({
            "id": video.id,
            "filename": video.filename,
            "file_path": video.file_path,
            "module_type": video.module_type,
            "uploaded_at": video.uploaded_at
        })

    session.close()
    return result


# EC-3
def get_video_by_id(video_id: int):
    session = Session(engine)
    video = session.query(Videos).filter(Videos.id == video_id).first()
    if video is None:
        session.close()
        raise HTTPException(status_code=404, detail="Video not found")
    result = {
        "id": video.id,
        "filename": video.filename,
        "file_path": video.file_path,
        "module_type": video.module_type,
        "uploaded_at": video.uploaded_at
    }

    session.close()
    return result


# EC-4

def process_traffic_video(video_id: int):
    session = Session(engine)
    video = session.query(Videos).filter(Videos.id == video_id).first()
    if video is None:
        session.close()
        raise HTTPException(status_code=404, detail="Video not found")
    if video.module_type != "traffic":
        session.close()
        raise HTTPException(status_code=400, detail="This is not a traffic video")

    session.close()
    return {
        "message": "Traffic video is ready for AI processing",
        "video_id": video_id,
        "status": "AI processing not connected yet"
    }


#EC-5

def get_traffic_summary(video_id: int):
    session = Session(engine)
    result = session.query(TrafficAnalytics).filter( TrafficAnalytics.video_id == video_id).order_by(TrafficAnalytics.id.desc()).first()

    if result is None:
        session.close()
        raise HTTPException(status_code=404, detail="Traffic analytics not available")

    data = {
        "video_id": result.video_id,
        "incoming": result.incoming,
        "outgoing": result.outgoing,
        "cars": result.cars,
        "motorcycles": result.motorcycles,
        "buses": result.buses,
        "trucks": result.trucks,
        "average_speed": result.average_speed,
        "density": result.density,
        "congestion": result.congestion,
        "processed_at": result.processed_at
    }

    session.close()
    return data

#EC-6

def get_traffic_history():
    session = Session(engine)
    records = session.query(TrafficAnalytics).all()
    result = []

    for record in records:
        result.append({
            "video_id": record.video_id,
            "incoming": record.incoming,
            "outgoing": record.outgoing,
            "density": record.density,
            "congestion": record.congestion,
            "processed_at": record.processed_at
        })

    session.close()
    return result

#EC-7

def configure_parking(video_id: int, spaces: list):
    session = Session(engine)
    video = session.query(Videos).filter(Videos.id == video_id).first()

    if video is None:
        session.close()
        raise HTTPException(status_code=404, detail="Video not found")

    if video.module_type != "parking":
        session.close()
        raise HTTPException(status_code=400, detail="This is not a parking video")

    new_config = ParkingConfig(
        video_id=video_id,
        spaces=json.dumps(spaces)
    )

    session.add(new_config)
    session.commit()
    session.refresh(new_config)
    config_id = new_config.id
    session.close()
    return {
        "message": "Parking spaces configured successfully",
        "config_id": config_id,
        "video_id": video_id,
        "spaces": spaces
        }

def save_parking(video_id, occupied):
    session = Session()
    spaces = session.query(ParkingSpaces).filter(ParkingSpaces.video_id == video_id).all()
    total = len(spaces)
    if total == 0 or occupied > total:
        session.close()
        return None
    for i, space in enumerate(spaces):
        space.is_occupied = i < occupied
    available = total - occupied
    percentage = (occupied / total) * 100
    result = ParkingResults(
        video_id=video_id,
        total_spaces=total,
        occupied_spaces=occupied,
        available_spaces=available,
        occupancy_percentage=percentage)
    session.add(result)
    session.add(ParkingHistory(
        video_id=video_id,
        total_spaces=total,
        occupied_spaces=occupied,
        available_spaces=available,
        occupancy_percentage=percentage
    ))
    session.commit()
    session.close()
    return True
    
def get_parking_summary(video_id):
    session = Session()
    result = session.query(ParkingResults).filter(ParkingResults.video_id == video_id).first()
    if result is None:
        session.close()
        return None
    data = {
        "total_spaces": result.total_spaces,
        "occupied_spaces": result.occupied_spaces,
        "available_spaces": result.available_spaces,
        "occupancy_percentage": result.occupancy_percentage
    }
    session.close()
    return data

def get_parking_history():
    session = Session()
    records = session.query(ParkingHistory).all()
    result = []
    for record in records:
        result.append({
            "video_id": record.video_id,
            "total_spaces": record.total_spaces,
            "occupied_spaces": record.occupied_spaces,
            "available_spaces": record.available_spaces,
            "occupancy_percentage": record.occupancy_percentage,
            "recorded_at": record.recorded_at
        })
    session.close()
    return result
    
def get_dashboard_summary():
    session = Session()
    traffic = session.query(TrafficResults).all()
    parking = session.query(ParkingResults).all()
    result = {
        "total_traffic_records": len(traffic),
        "total_incoming": sum(x.incoming for x in traffic),
        "total_outgoing": sum(x.outgoing for x in traffic),
        "total_parking_spaces": sum(x.total_spaces for x in parking),
        "occupied_spaces": sum(x.occupied_spaces for x in parking),
        "available_spaces": sum(x.available_spaces for x in parking)
    }
    session.close()
    return result

