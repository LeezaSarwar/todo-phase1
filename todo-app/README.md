# Todo Console App

A simple console-based todo application implemented in Python. This app allows users to manage their tasks with basic CRUD operations right from the command line.

## Features

- Add new tasks with titles and optional descriptions
- View all tasks with status indicators
- Update existing tasks
- Delete tasks with confirmation
- Mark tasks as complete/incomplete

## Requirements

- Python 3.13 or higher
- No external dependencies

## Usage

To run the application:

```bash
python src/main.py
```

Follow the on-screen menu options to interact with your tasks.

## License

This project is licensed under the terms specified in the constitution.


# Hackathon II - Todo App Evolution

## 🎯 Project Overview
Evolution of a Todo application from console to cloud-native AI chatbot.

---

## 📊 Current Progress

### ✅ Phase 1: Console App (Completed - Dec 7, 2025)
**Points:** 100/100

**Features Implemented:**
- ✅ Add Task
- ✅ Delete Task
- ✅ Update Task
- ✅ View Task List
- ✅ Mark as Complete

**Technology:** Python 3.13, UV
**Location:** [`/phase1-console`](./phase1-console)

---

### 🚧 Phase 2: Web Application (In Progress - Due: Dec 14, 2025)
**Points:** 150

**Features:**
- [ ] Multi-user authentication (Better Auth)
- [ ] REST API (FastAPI)
- [ ] Database persistence (Neon PostgreSQL)
- [ ] Responsive web interface (Next.js)

**Technology:** 
- Frontend: Next.js 16, TypeScript, Tailwind CSS
- Backend: FastAPI, SQLModel, Neon DB

**Location:** 
- Frontend: [`/frontend`](./frontend)
- Backend: [`/backend`](./backend)

---

## 🚀 Quick Start

### Phase 1 (Console App)
```bash
cd phase1-console
uv sync
uv run python src/main.py
```

### Phase 2 (Web App)
```bash
# Terminal 1 - Backend
cd backend
uv sync
uv run uvicorn main:app --reload

# Terminal 2 - Frontend
cd frontend
npm install
npm run dev
```

---

## 📁 Project Structure
```
todo-app/
├── phase1-console/      # ✅ Phase 1 Complete
├── frontend/            # 🚧 Phase 2 Frontend
├── backend/             # 🚧 Phase 2 Backend
├── specs/               # Specifications
└── history/             # Development history
```

---

## 🔗 Links

- **GitHub:** https://github.com/LeezaSarwar/todo-phase1
- **Phase 1 Demo:** [Link to video]
- **Phase 2 Live:** [Coming soon]

---

## 📝 Development Approach

This project follows **Spec-Driven Development (SDD)**:
1. Write specifications first
2. Use Claude Code to generate implementation
3. No manual coding (except specs)

---

## 👨‍💻 Author
[Leeza Sarwar]

- GitHub: [https://github.com/LeezaSarwar](https://github.com/LeezaSarwar)
- Linkedin: [https://www.linkedin.com/in/leeza-sarwar/]
