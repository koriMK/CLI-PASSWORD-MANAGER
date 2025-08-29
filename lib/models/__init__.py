from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker

SQLITE_URL = "sqlite:///password_manager.db"

engine = create_engine(SQLITE_URL)
SessionLocal = sessionmaker(bind=engine)
Base = declarative_base()

# Import all models to ensure relationships are properly configured
from .user import User
from .service import Service
from .credential import Credential