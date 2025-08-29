#!/usr/bin/env python3

import sys
import os

project_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(project_root)
sys.path.insert(0, project_root)

from lib.models import SessionLocal, User, Service, Credential, Base, engine
from cryptography.fernet import Fernet

def seed_database():
    # Create tables first
    Base.metadata.create_all(bind=engine)
    
    session = SessionLocal()
    
    # Check if data already exists
    try:
        if session.query(User).filter_by(username="admin").first():
            print("Sample data already exists!")
            session.close()
            return
    except:
        pass
    
    # Create sample users
    user1 = User(username="admin")
    user1.password_hash = "admin123"
    
    user2 = User(username="demo")
    user2.password_hash = "demo123"
    
    session.add_all([user1, user2])
    session.flush()
    
    # Create sample services
    github = Service(name="GitHub")
    gmail = Service(name="Gmail")
    aws = Service(name="AWS")
    netflix = Service(name="Netflix")
    slack = Service(name="Slack")
    
    session.add_all([github, gmail, aws, netflix, slack])
    session.flush()
    
    # Create sample credentials
    key = b'ZmDfcTF7_60GrrY167zsiPd67pEvs0aGOv2oasOM1Pg='
    
    cred1 = Credential(
        service_username="admin_user",
        user_id=user1.id,
        service_id=github.id,
        notes="Work account"
    )
    cred1.encrypt_password("github_password123", key)
    
    cred2 = Credential(
        service_username="admin@company.com",
        user_id=user1.id,
        service_id=gmail.id,
        notes="Primary email"
    )
    cred2.encrypt_password("email_password456", key)
    
    cred3 = Credential(
        service_username="demo_user",
        user_id=user2.id,
        service_id=aws.id,
        notes="Development environment"
    )
    cred3.encrypt_password("aws_password789", key)
    
    cred4 = Credential(
        service_username="admin@company.com",
        user_id=user1.id,
        service_id=netflix.id,
        notes="Personal streaming"
    )
    cred4.encrypt_password("netflix_pass456", key)
    
    cred5 = Credential(
        service_username="demo.user",
        user_id=user2.id,
        service_id=slack.id,
        notes="Team communication"
    )
    cred5.encrypt_password("slack_secure789", key)
    
    session.add_all([cred1, cred2, cred3, cred4, cred5])
    session.commit()
    session.close()
    
    print("Database seeded with sample data!")
    print("Users: admin/admin123, demo/demo123")

if __name__ == "__main__":
    seed_database()