# FastAPI: From CRUD to JWT Authentication
## 📖 About This Project
### This repository documents my backend learning journey using FastAPI.

**The project evolves step-by-step from:**

- Basic CRUD operations
- Structured project architecture
- Database integration using SQLAlchemy
- Secure password hashing with bcrypt
- JWT authentication
- OAuth2-based route protection

The goal is to understand how production-ready backend systems are built.

## 🏗️ Project Architecture

app/
├── main.py
├── database.py
├── models/
├── schemas/
├── routes/
└── core/

## 🔐 Authentication Flow

1. User registers (password hashed with bcrypt)
2. User logs in
3. Server generates JWT token
4. Client sends token in Authorization header
5. Protected routes verify token

## 🧠 Key Concepts Learned
- Dependency Injection
- OAuth2PasswordBearer
- JWT encoding & decoding
- Password hashing & salting
- SQLAlchemy ORM
- Transaction handling
- Session lifecycle management

## Common Issues Faced During Development

- bcrypt 72-byte password limitation
- bcrypt version compatibility issue
- OAuth2 tokenUrl mismatch
- Authorization header debugging

## Future Improvements

- Add product ownership
- Role-based access control
- Refresh tokens
- Dockerize the application
- Add unit tests