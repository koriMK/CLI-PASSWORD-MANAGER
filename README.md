# SecureKey CLI - Password Manager

A secure, command-line password manager built with Python, SQLAlchemy, and encryption. This application allows users to safely store, retrieve, update, and manage their credentials for various services.

## Features

- 🔐 **Secure Authentication**: User registration and login with hashed passwords
- 🔒 **Password Encryption**: All stored passwords are encrypted using Fernet encryption
- 📊 **Database Management**: SQLAlchemy ORM
- 🎯 **Full CRUD Operations**: Create, Read, Update, and Delete credentials
- 🎨 **User-Friendly CLI**: Clean, intuitive command-line interface
- 📝 **Notes Support**: Add optional notes to your credentials

## Project Structure

```
securekey-cli-project/
├── Pipfile                    # Dependency management
├── Pipfile.lock              # Locked dependencies
├── README.md                 # This file
├── password_manager.db      # SQLite database (created after first run)
├── lib/                    # Main application code
│   ├── __init__.py
│   ├── cli.py             # Main entry point
│   └── models/            # Database models
│       ├── __init__.py    # Database configuration
│       ├── user.py        # User model
│       ├── service.py     # Service model
│       └── credential.py  # Credential model
└── cli/                   # CLI interface
    ├── __init__.py
    └── interface.py       # Main CLI logic and menus
```

## Installation

1. **Clone the repository**:
   ```bash
   git clone <repository-url>
   cd CLI-password-manager
   ```

2. **Install dependencies**:
   ```bash
   pipenv install
   ```

3. **Activate the virtual environment**:
   ```bash
   pipenv shell
   ```



## Usage

### Starting the Application

Run the password manager with:
```bash
python lib/cli.py
```

Or alternatively, from the project root:
```bash
pipenv run python -c "from cli.interface import main; main()"
```

### First Time Setup

1. **Sign Up**: Create a new account with a username and password
2. **Login**: Use your credentials to access your password vault

### Main Features

#### 1. Add a New Password
- Select option `1` from the main menu
- Enter the service name (e.g., "GitHub", "Gmail")
- Provide your username for that service
- Enter the password (hidden input)
- Optionally add notes

#### 2. View All Saved Credentials
- Select option `2` from the main menu
- View all your stored credentials with decrypted passwords
- See service names, usernames, passwords, and notes

#### 3. Update a Credential
- Select option `3` from the main menu
- Choose which credential to update from the numbered list
- Update password and/or notes
- Press Enter to keep existing values unchanged

#### 4. Delete a Credential
- Select option `4` from the main menu
- Choose which credential to delete from the numbered list
- Confirm deletion with 'y' or cancel with 'n'

#### 5. Logout
- Select option `5` to logout and return to the authentication menu

### Example Workflow

```
🔐 Welcome to SecureKey CLI Password Manager!
==================================================

Please choose an option:
1. Sign up
2. Login
3. Exit

> 1

📝 Create a new account
-------------------------
Enter username: john_doe
Enter password: [hidden]
Confirm password: [hidden]
✅ Account created successfully! Welcome, john_doe!

👤 Logged in as: john_doe
========================================
Please select an option:
1. Add a new password
2. View all my saved credentials
3. Update a credential
4. Delete a credential
5. Logout

> 1

➕ Add New Password
--------------------
Service name (e.g., GitHub, Gmail): GitHub
Username for this service: john_doe
Password: [hidden]
Notes (optional): Work account
✅ Password for 'GitHub' saved successfully!
```

## Technical Implementation

### Database Models

#### User Model (`lib/models/user.py`)
- Handles user authentication with password hashing
- Uses SQLAlchemy's `hybrid_property` for secure password storage
- Implements `werkzeug.security` for password hashing and verification

#### Service Model (`lib/models/service.py`)
- Represents different services/websites
- Maintains unique service names
- Related to credentials through foreign key relationships

#### Credential Model (`lib/models/credential.py`)
- Stores encrypted passwords and user credentials
- Uses Fernet encryption from the `cryptography` library
- Includes methods for password encryption and decryption
- Supports optional notes for additional information

### CLI Interface (`cli/interface.py`)

The CLI interface demonstrates the use of various Python data structures:

- **Lists**: Used to display menu options and store credentials for processing
- **Dictionaries**: Map user menu choices to corresponding functions
- **Tuples**: Store immutable menu option text

Key features:
- Input validation for all user inputs
- Clear error messages and success confirmations
- Secure password input using `getpass` module
- Separation of concerns between UI and database logic

### Database Schema

The database tables are automatically created when the application first runs using SQLAlchemy's `create_all()` method.

### Security Features

- **Password Hashing**: User passwords are hashed using Werkzeug's security functions
- **Password Encryption**: Stored service passwords are encrypted using Fernet symmetric encryption
- **Input Validation**: All user inputs are validated and sanitized
- **Secure Input**: Passwords are entered using hidden input (getpass)

## Dependencies

The project uses the following external libraries (meeting the 2+ requirement):

- **SQLAlchemy**: ORM for database operations
- **Cryptography**: Password encryption and decryption
- **Werkzeug**: Password hashing utilities

## Development

### Adding New Features

1. **Model Updates**: Modify models in `lib/models/`
2. **CLI Features**: Add new menu options and functions in `cli/interface.py`

### Testing

Test the application by:
1. Creating multiple user accounts
2. Adding various credentials
3. Testing all CRUD operations
4. Verifying data persistence across sessions

## Security Considerations

**Note**: This is an educational project. For production use, consider:
- User-specific encryption keys
- Key derivation from user passwords
- Secure key storage mechanisms
- Additional authentication factors
- Regular security audits

## License

This project is created for educational purposes as part of a Phase 3 programming assignment.