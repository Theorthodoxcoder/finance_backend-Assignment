# Finance Backend API

## 🚀 Tech Stack
- FastAPI
- SQLite
- SQLAlchemy
- Pydantic

## 📌 Features
- User management with roles (Admin, Analyst, Viewer)
- Financial records (CRUD operations)
- Filtering records
- Dashboard analytics (summary, category, recent)
- Role-based access control (RBAC)

## 🔐 Roles
- Admin: Full access
- Analyst: View + dashboard
- Viewer: Read-only

## ⚙️ Setup Instructions

1. Clone repo
2. Create virtual environment:
   python -m venv venv
   venv\Scripts\activate

3. Install dependencies:
   pip install fastapi uvicorn sqlalchemy pydantic

4. Run server:
   uvicorn main:app --reload

5. Open:
   http://127.0.0.1:8000/docs

## ⚠️ Notes
- Authentication is mocked (first user in DB is treated as logged-in user)
- SQLite used for simplicity

## 📊 API Endpoints

### Users
- POST /users
- GET /users

### Records
- POST /records
- GET /records
- PUT /records/{id}
- DELETE /records/{id}

### Dashboard
- GET /dashboard/summary
- GET /dashboard/category
- GET /dashboard/recent