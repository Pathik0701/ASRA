# ASRA – A Digital Household Support System

**ASRA** is a digital household support system designed to empower women from migration-affected families by providing easy access to household expense management, government schemes, banking guidance, and essential information through a voice-enabled assistant.

## 🌟 Key Features

- **Expense Management:** Add, view, and manage household expenses.
- **AI Voice Assistant:** Provides assistance through voice-based interactions.
- **Hindi Language Support:** Designed to make technology accessible through Hindi voice interactions.
- **Government Scheme Information:** Helps users discover relevant government schemes.
- **Banking Guidance:** Provides basic information about banking services and processes.
- **User Authentication:** Secure login and user management.

## 🛠️ Tech Stack

**Frontend:** Next.js, React.js, CSS  
**Backend:** Python, FastAPI  
**Database:** PostgreSQL  
**Authentication:** JWT, Bcrypt  
**Hardware (Planned):** Raspberry Pi with voice-enabled assistant integration.

## 📁 Project Structure

```text
ASRA/
├── frontend/       # Next.js frontend
├── backend/        # FastAPI backend
│   ├── routers/    # API routes
│   ├── models/     # Database models
│   └── main.py     # Application entry point
└── README.md
```

## 🚀 Getting Started

### 1. Clone the Repository

```bash
git clone <repository-url>
cd ASRA
```

### 2. Start the Backend

```bash
cd backend
pip install -r requirements.txt
uvicorn main:app --reload
```

### 3. Start the Frontend

Open another terminal:

```bash
cd frontend
npm install
npm run dev
```

Open **http://localhost:3000** in your browser.

## 🎯 Project Vision

ASRA aims to bridge the digital accessibility gap and support women in managing their households independently, especially when family members migrate for employment.

**Support · Guide · Empower**

