from sqlalchemy import Column, Integer, String, ForeignKey, Text
from sqlalchemy.orm import relationship
from cryptography.fernet import Fernet

from . import Base

class Credential(Base):
    __tablename__ = 'credentials'
    
    id = Column(Integer, primary_key=True)
    service_username = Column(String(100), nullable=False)
    encrypted_password = Column(Text, nullable=False)

    user_id = Column(Integer, ForeignKey('users.id'), nullable=False)
    service_id = Column(Integer, ForeignKey('services.id'), nullable=False)
    notes = Column(Text)
    
    user = relationship("User", back_populates="credentials")
    service = relationship("Service", back_populates="credentials")
    
    @staticmethod
    def generate_key():
        return Fernet.generate_key()
    
    def encrypt_password(self, password, key):
        f = Fernet(key)
        self.encrypted_password = f.encrypt(password.encode()).decode()
    
    def decrypt_password(self, key):
        f = Fernet(key)
        return f.decrypt(self.encrypted_password.encode()).decode()
    
    def __repr__(self):
        return f'<Credential {self.service_username}@{self.service.name if self.service else "Unknown"}>'