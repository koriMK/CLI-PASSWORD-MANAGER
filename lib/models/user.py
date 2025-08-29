from sqlalchemy import Column, Integer, String
from sqlalchemy.orm import relationship
from sqlalchemy.ext.hybrid import hybrid_property
from werkzeug.security import generate_password_hash, check_password_hash
from . import Base

class User(Base):
    __tablename__ = 'users'
    
    id = Column(Integer, primary_key=True)
    username = Column(String(80), unique=True, nullable=False)
    _password_hash = Column(String(120), nullable=False)
    
    credentials = relationship("Credential", back_populates="user", cascade="all, delete-orphan")
    
    @hybrid_property
    def password_hash(self):
        return self._password_hash
    
    @password_hash.setter
    def password_hash(self, password):
        self._password_hash = generate_password_hash(password)
    
    def check_password(self, password):
        return check_password_hash(self._password_hash, password)
    
    def __repr__(self):
        return f'<User {self.username}>'