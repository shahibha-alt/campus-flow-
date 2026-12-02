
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
