# 🔐 JWT Auth Playground (Flask Backend) 

This project is a **playground for learning JWT-based authentication and authorization** in Python using the Flask framework.  

It demonstrates:
- User login with **JSON Web Tokens (JWT)**
- Role-based access control (`user`, `admin`, etc.)
- Secure password handling with **bcrypt**
- Protected vs. public API routes
- A modular project structure for scalability

Currently, only the **backend (Python + Flask)** is implemented. The frontend folder is reserved for future work.

---

## 🚀 Features
- **Login system** with hashed passwords
- **JWT Authentication** with expiration
- **Role-based Authorization** for users and admins
- **Modular codebase** for scalability
- **CORS support** for frontend integration
- **Environment variables** for secrets/config

---

## 📂 Project Structure

jwt-auth-playground/
├── backend/
│ ├── python-flask/
│ │ ├── app.py # Main entry point, initializes Flask app
│ │ ├── config.py # Loads environment variables & app config
│ │ ├── routes/ # Route modules
│ │ │ ├── auth.py # Authentication (login/signup)
│ │ │ ├── user.py # User-only routes
│ │ │ ├── admin.py # Admin-only routes
│ │ │ └── public.py # Publicly accessible routes
│ │ ├── models/
│ │ │ └── users.py # In-memory "user database" (extendable to DB)
│ │ ├── utils/ # Helper functions
│ │ │ ├── jwt_helper.py # JWT generation & validation
│ │ │ └── password_helper.py # Password hashing/checking with bcrypt
│ │ ├── requirements.txt # Python dependencies
│ │ └── .env # Environment variables (JWT secret, etc.)
└── frontend/ # (Planned) React or other frontend

## ⚙️ Setup & Installation

### 1. Clone the repository
git clone https://github.com/your-username/jwt-auth-playground.git
cd jwt-auth-playground/backend/python-flask

### 2.Create a virtual environment

python -m venv venv
## Activate it:

Windows (PowerShell): .\venv\Scripts\activate
Mac/Linux: source venv/bin/activate

### 3. Install dependencies
pip install -r requirements.txt

### 4. Configure environment
Create a .env file in python-flask/:

JWT_SECRET=your_secret_key_here
PORT=5000

### 5. Run the app
python app.py
The server will start at:
👉 http://127.0.0.1:5000/


## 🔑 API Endpoints
Public
GET / → Welcome message

POST /login → Login and receive JWT

Protected (JWT required)
GET /profile → User profile (any logged-in user)

GET /common → Accessible by both user and admin

Role-based
GET /admin → Only for admin role

GET /user-dashboard → Only for user role

## 🛠 Tech Stack
Flask – Python web framework

Flask-CORS – Cross-Origin Resource Sharing

PyJWT – JSON Web Token handling

bcrypt – Password hashing

dotenv – Environment variable management