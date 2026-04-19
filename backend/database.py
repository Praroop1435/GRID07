from sqlalchemy import create_engine, Column, Integer, String, Text, DateTime
from sqlalchemy.orm import declarative_base, sessionmaker
from datetime import datetime
import json

Base = declarative_base()

class ExecutionLog(Base):
    __tablename__ = "execution_logs"
    id = Column(Integer, primary_key=True, index=True)
    phase = Column(String, index=True)
    input_data = Column(Text)
    output_data = Column(Text)
    timestamp = Column(DateTime, default=datetime.utcnow)

engine = create_engine("sqlite:///./executions.db", connect_args={"check_same_thread": False})
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base.metadata.create_all(bind=engine)

def log_execution(phase: str, input_data: dict | str, output_data: dict | str):
    db = SessionLocal()
    try:
        if isinstance(input_data, dict):
            input_data = json.dumps(input_data)
        if isinstance(output_data, dict):
            output_data = json.dumps(output_data)
            
        log = ExecutionLog(phase=phase, input_data=input_data, output_data=output_data)
        db.add(log)
        db.commit()
    finally:
        db.close()

def get_logs():
    db = SessionLocal()
    try:
        logs = db.query(ExecutionLog).order_by(ExecutionLog.timestamp.desc()).limit(50).all()
        return [{"id": l.id, "phase": l.phase, "input_data": l.input_data, "output_data": l.output_data, "timestamp": l.timestamp.isoformat()} for l in logs]
    finally:
        db.close()
