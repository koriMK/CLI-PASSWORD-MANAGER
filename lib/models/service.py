from sqlalchemy import Column, Integer, String
from sqlalchemy.orm import relationship
from . import Base

class Service(Base):
    __tablename__ = 'services'
    
    id = Column(Integer, primary_key=True)
    name = Column(String(100), unique=True, nullable=False)
    
    credentials = relationship("Credential", back_populates="service", cascade="all, delete-orphan")
    
    def __repr__(self):
        return f'<Service {self.name}>'