# Full-Stack Inventory Management App 

A modern, responsive **Inventory Management System** built using  
**FastAPI + PostgreSQL** (backend) and **React + Tailwind CSS** (frontend).  
It allows users to **add, edit, delete, view, and manage products** efficiently — providing a simple yet scalable full-stack architecture.

## 🚀 Features
- ⚙️ **FastAPI backend** with PostgreSQL database  
- 🔐 **Secure CRUD APIs** using SQLAlchemy  
- 🧩 Search, filter, and live total counter  

## Backend
cd backend
python3 -m venv venv
source venv/bin/activate    # On Windows: venv\Scripts\activate
pip install -r requirements.txt
uvicorn main:app --reload

## Frontend
cd frontend
npm install
npm start

🧑‍💻 Author
## Godwin Prince

## Disclaimer

This project was developed as a learning and portfolio project.
The frontend UI design and visual layout are inspired by Telusko’s Full Stack series (React module).
The backend (FastAPI + PostgreSQL) has been fully implemented and customized by Godwin Prince, integrating API routes, database models, and CRUD operations

## 🚧 Future Enhancements

🔐 JWT Authentication and User Login

📈 Analytics Dashboard with Charts and Graphs

☁️ Cloud Deployment on Render / Vercel / Railway

🧠 AI-based sales forecasting module

🧾 CSV export and import support