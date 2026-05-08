from sqlalchemy import create_engine, Column, Integer, String, DateTime, Text
from sqlalchemy.orm import declarative_base, sessionmaker
from datetime import datetime

engine = create_engine("sqlite:///./medical.db")
SessionLocal = sessionmaker(bind=engine)
Base = declarative_base()

class Consultation(Base):
    __tablename__ = "consultations"
    id = Column(Integer, primary_key=True)
    symptoms = Column(Text)
    age = Column(Integer)
    gender = Column(String)
    bp = Column(String)
    pulse = Column(String)
    temp = Column(String)
    ai_response = Column(Text)
    severity = Column(String)
    timestamp = Column(DateTime, default=datetime.now)

Base.metadata.create_all(engine)