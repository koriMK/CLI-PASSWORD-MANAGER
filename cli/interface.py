import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), '..', 'lib'))

from models import SessionLocal, engine, Base
from models.user import User
from models.service import Service
from models.credential import Credential
from cryptography.fernet import Fernet
import getpass

ENCRYPTION_KEY = b'ZmDfcTF7_60GrrY167zsiPd67pEvs0aGOv2oasOM1Pg='

class PasswordManager:
    def __init__(self):
        self.session = SessionLocal()
        self.current_user = None
        
        self.main_menu_options = (
            "Add a new password",
            "View all my saved credentials", 
            "Update a credential",
            "Delete a credential",
            "Logout"
        )
        
        self.menu_actions = {
            '1': self.add_password,
            '2': self.view_passwords,
            '3': self.update_credential,
            '4': self.delete_credential,
            '5': self.logout
        }

    def start(self):
        print("Welcome to SecureKey CLI Password Manager!")
        print("=" * 50)
        
        while True:
            if not self.current_user:
                self.auth_menu()
            else:
                self.main_menu()

    def auth_menu(self):
        print("\nPlease choose an option:")
        print("1. Sign up")
        print("2. Login") 
        print("3. Exit")
        
        choice = input("\n> ").strip()
        
        if choice == '1':
            self.signup()
        elif choice == '2':
            self.login()
        elif choice == '3':
            print("Goodbye!")
            sys.exit(0)
        else:
            print("Invalid choice. Please select 1-3.")

    def signup(self):
        print("\nCreate a new account")
        print("-" * 25)
        
        username = input("Enter username: ").strip()
        
        if not username:
            print("Username cannot be empty!")
            return
            
        existing_user = self.session.query(User).filter_by(username=username).first()
        if existing_user:
            print("Username already exists! Please choose a different one.")
            return
            
        password = getpass.getpass("Enter password: ")
        confirm_password = getpass.getpass("Confirm password: ")
        
        if password != confirm_password:
            print("Passwords don't match!")
            return
            
        if len(password) < 4:
            print("Password must be at least 4 characters long!")
            return
            
        new_user = User(username=username)
        new_user.password_hash = password
        
        try:
            self.session.add(new_user)
            self.session.commit()
            print(f"Account created successfully! Welcome, {username}!")
        except Exception as e:
            self.session.rollback()
            print(f"Error creating account: {e}")

    def login(self):
        print("\nLogin to your account")
        print("-" * 25)
        
        username = input("Username: ").strip()
        password = getpass.getpass("Password: ")
        
        user = self.session.query(User).filter_by(username=username).first()
        
        if user and user.check_password(password):
            self.current_user = user
            print(f"Login successful! Welcome back, {username}!")
        else:
            print("Invalid username or password!")

    def main_menu(self):
        print(f"\nLogged in as: {self.current_user.username}")
        print("=" * 40)
        print("Please select an option:")
        
        for i, option in enumerate(self.main_menu_options, 1):
            print(f"{i}. {option}")
            
        choice = input("\n> ").strip()
        
        if choice in self.menu_actions:
            self.menu_actions[choice]()
        else:
            print("Invalid choice. Please select 1-5.")

    def add_password(self):
        print("\nAdd New Password")
        print("-" * 20)
        
        service_name = input("Service name (e.g., GitHub, Gmail): ").strip()
        if not service_name:
            print("Service name cannot be empty!")
            return
            
        service_username = input("Username for this service: ").strip()
        if not service_username:
            print("Username cannot be empty!")
            return
            
        password = getpass.getpass("Password: ")
        if not password:
            print("Password cannot be empty!")
            return
            
        notes = input("Notes (optional): ").strip()
        
        service = self.session.query(Service).filter_by(name=service_name).first()
        if not service:
            service = Service(name=service_name)
            self.session.add(service)
            self.session.flush()
            
        credential = Credential(
            service_username=service_username,
            user_id=self.current_user.id,
            service_id=service.id,
            notes=notes
        )
        credential.encrypt_password(password, ENCRYPTION_KEY)
        
        try:
            self.session.add(credential)
            self.session.commit()
            print(f"Password for '{service_name}' saved successfully!")
        except Exception as e:
            self.session.rollback()
            print(f"Error saving password: {e}")

    def view_passwords(self):
        print(f"\nYour Saved Credentials")
        print("-" * 30)
        
        credentials = self.session.query(Credential).filter_by(user_id=self.current_user.id).all()
        
        if not credentials:
            print("No saved credentials found.")
            return
            
        credentials_list = []
        for cred in credentials:
            try:
                decrypted_password = cred.decrypt_password(ENCRYPTION_KEY)
                credential_dict = {
                    'id': cred.id,
                    'service': cred.service.name,
                    'username': cred.service_username,
                    'password': decrypted_password,
                    'notes': cred.notes or 'No notes'
                }
                credentials_list.append(credential_dict)
            except Exception as e:
                print(f"Error decrypting password for {cred.service.name}: {e}")
                
        for i, cred_dict in enumerate(credentials_list, 1):
            print(f"\n{i}. Service: {cred_dict['service']}")
            print(f"   Username: {cred_dict['username']}")
            print(f"   Password: {cred_dict['password']}")
            print(f"   Notes: {cred_dict['notes']}")

    def update_credential(self):
        print("\nUpdate Credential")
        print("-" * 20)
        
        credentials = self.session.query(Credential).filter_by(user_id=self.current_user.id).all()
        
        if not credentials:
            print("No saved credentials found.")
            return
            
        print("Select a credential to update:")
        credentials_list = []
        for i, cred in enumerate(credentials, 1):
            print(f"{i}. {cred.service.name} - {cred.service_username}")
            credentials_list.append(cred)
            
        try:
            choice = int(input("\nEnter number: ")) - 1
            if 0 <= choice < len(credentials_list):
                selected_cred = credentials_list[choice]
                
                print(f"\nUpdating {selected_cred.service.name} - {selected_cred.service_username}")
                new_password = getpass.getpass("New password (press Enter to keep current): ")
                
                if new_password:
                    selected_cred.encrypt_password(new_password, ENCRYPTION_KEY)
                    
                new_notes = input("New notes (press Enter to keep current): ").strip()
                if new_notes:
                    selected_cred.notes = new_notes
                    
                self.session.commit()
                print("Credential updated successfully!")
            else:
                print("Invalid selection!")
        except (ValueError, IndexError):
            print("Invalid input!")

    def delete_credential(self):
        print("\nDelete Credential")
        print("-" * 20)
        
        credentials = self.session.query(Credential).filter_by(user_id=self.current_user.id).all()
        
        if not credentials:
            print("No saved credentials found.")
            return
            
        print("Select a credential to delete:")
        credentials_list = []
        for i, cred in enumerate(credentials, 1):
            print(f"{i}. {cred.service.name} - {cred.service_username}")
            credentials_list.append(cred)
            
        try:
            choice = int(input("\nEnter number: ")) - 1
            if 0 <= choice < len(credentials_list):
                selected_cred = credentials_list[choice]
                
                confirm = input(f"Are you sure you want to delete {selected_cred.service.name} - {selected_cred.service_username}? (y/n): ").lower()
                
                if confirm == 'y':
                    self.session.delete(selected_cred)
                    self.session.commit()
                    print("Credential deleted successfully!")
                else:
                    print("Deletion cancelled.")
            else:
                print("Invalid selection!")
        except (ValueError, IndexError):
            print("Invalid input!")

    def logout(self):
        print(f"Goodbye, {self.current_user.username}!")
        self.current_user = None

    def __del__(self):
        if hasattr(self, 'session'):
            self.session.close()

def main():
    Base.metadata.create_all(bind=engine)
    
    pm = PasswordManager()
    try:
        pm.start()
    except KeyboardInterrupt:
        print("\n\nGoodbye!")
        sys.exit(0)
    except Exception as e:
        print(f"\nAn error occurred: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()