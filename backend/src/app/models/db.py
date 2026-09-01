"""Database models"""
from datetime import datetime
from sqlalchemy import Column, Integer, String, Text, DateTime, Boolean, Float, ForeignKey
from sqlalchemy.orm import relationship
from app.database import Base

class User(Base):
    """User model"""
    __tablename__ = "users"
    
    id = Column(Integer, primary_key=True, index=True)
    username = Column(String(100), unique=True, index=True)
    email = Column(String(255), unique=True, index=True)
    hashed_password = Column(String(255))
    full_name = Column(String(255))
    role = Column(String(20), default="user")  # user, doctor, admin
    is_active = Column(Boolean, default=True)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    conversations = relationship("Conversation", back_populates="user")
    medical_records = relationship("MedicalRecord", back_populates="user")

class Conversation(Base):
    """Chat conversation model"""
    __tablename__ = "conversations"
    
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"))
    title = Column(String(255))
    summary = Column(Text)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    user = relationship("User", back_populates="conversations")
    messages = relationship("Message", back_populates="conversation")

class Message(Base):
    """Chat message model"""
    __tablename__ = "messages"
    
    id = Column(Integer, primary_key=True, index=True)
    conversation_id = Column(Integer, ForeignKey("conversations.id"))
    role = Column(String(20))  # user, assistant
    content = Column(Text)
    confidence_score = Column(Float, nullable=True)
    sources = Column(Text)  # JSON string of sources
    created_at = Column(DateTime, default=datetime.utcnow)
    
    conversation = relationship("Conversation", back_populates="messages")

class MedicalRecord(Base):
    """Medical record model"""
    __tablename__ = "medical_records"
    
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"))
    record_type = Column(String(50))  # symptom, diagnosis, prescription, test
    data = Column(Text)  # JSON
    image_url = Column(String(500), nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow)
    
    user = relationship("User", back_populates="medical_records")

class DiseaseKnowledge(Base):
    """Disease knowledge base"""
    __tablename__ = "disease_knowledge"
    
    id = Column(Integer, primary_key=True, index=True)
    disease_name = Column(String(255), index=True)
    description = Column(Text)
    symptoms = Column(Text)  # JSON
    causes = Column(Text)
    treatment = Column(Text)
    prevention = Column(Text)
    risk_level = Column(String(20))  # low, medium, high
    created_at = Column(DateTime, default=datetime.utcnow)

class DrugDatabase(Base):
    """Drug interaction database"""
    __tablename__ = "drug_database"
    
    id = Column(Integer, primary_key=True, index=True)
    drug_name = Column(String(255), index=True)
    generic_name = Column(String(255))
    interactions = Column(Text)  # JSON
    side_effects = Column(Text)
    dosage = Column(String(255))
    category = Column(String(100))
    created_at = Column(DateTime, default=datetime.utcnow)
