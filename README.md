# 🤖AI Career Mentor System 

AI Career Mentor is a full-stack career guidance platform with a React frontend and FastAPI backend. It supports candidate and administrator accounts, resume analysis, career roadmaps, interview practice questions, profile management, and AI-assisted Mock Interview.

## Features ✨

- Candidate registration and JWT login.
- Admin registration and JWT login.
- Resume upload and profile picture management.
- AI-powered resume analysis.
- Personalized career roadmap generation.
- Frequently asked interview questions and expected answers.
- AI career chat (Mock Interview)
- Admin dashboard with candidate search and system statistics.
- Protected candidate and administrator routes.

## Technology Stack ⚙ 

### Frontend

- React
- Vite
- React Router
- Axios
- Tailwind CSS
- Lucide React

### Backend

- Python
- FastAPI
- SQLAlchemy
- PostgreSQL / psycopg2
- Pydantic
- JWT authentication
- Supabase storage
- Google GenAI, Groq, and OpenRouter integrations

## Project Structure 📁

```text
.
|-- backend/
|   |-- core/                 # Authentication and Supabase configuration
|   |-- database/             # Database engine and Pydantic schemas
|   |-- routes/               # User, profile, and admin endpoints
|   |-- service/              # Business logic and AI integrations
|   |-- main.py               # FastAPI application entry point
|   `-- requirements.txt      # Backend Python dependencies
|-- frontend/
|   |-- src/
|   |   |-- api/              # Axios API modules
|   |   |-- components/       # Reusable UI components
|   |   |-- context/          # Authentication state
|   |   |-- layouts/         # User and admin layouts
|   |   |-- pages/            # Application pages
|   |   `-- routes/           # Protected route guards
|   |-- package.json
|   `-- vite.config.js
|-- MockInterviewBot/
|   `-- main.py               # Standalone mock interview WebSocket service
`-- RAG/                      # Retrieval-augmented generation resources
```

## Prerequisites

- Python 3.10 or newer
- Node.js 18 or newer
- npm
- PostgreSQL database
- API credentials for the AI and storage providers used by the project

## Environment Configuration

Create a `.env` file in `backend/` with the required values:

```env
postgresql_url_DATABASE_URL=postgresql://USER:PASSWORD@HOST:5432/DATABASE
SECRET_KEY=replace-with-a-long-random-secret
ALGORITHM=HS256

GOOGLE_API_KEY=your-google-api-key
GROQ_API_KEY=your-groq-api-key
openrouter_api=your-openrouter-api-key

Project_URL=your-supabase-project-url
Service_key=your-supabase-service-key
```

Do not commit `.env` files or real credentials.

Create `frontend/.env`:

```env
VITE_API_URL=http://localhost:8000
```

The frontend uses `VITE_API_URL` and falls back to `http://localhost:8000` when it is unset.

## Backend Setup

From the repository root:

```powershell
cd backend
python -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
python main.py
```

The backend runs on `http://localhost:8000`.

API documentation is available at:

- Swagger UI: `http://localhost:8000/docs`
- ReDoc: `http://localhost:8000/redoc`

If the database contains no tables yet, SQLAlchemy creates them from the declared models when the application starts.

## Frontend Setup

Open a second terminal in the repository root:

```powershell
cd frontend
npm install
npm run dev
```

The Vite application runs on `http://localhost:3000`.

For a production frontend build:

```powershell
npm run build
npm run preview
```

## Optional Mock Interview WebSocket Service

The standalone interview bot is in `MockInterviewBot/main.py`. It expects the Groq API key and exposes a `/MockInterview` WebSocket endpoint.

```powershell
cd MockInterviewBot
uvicorn main:app --reload --port 8001
```

Make sure `GROQ_API_KEY` is available in the process environment or in the project `.env`.

## Main API Areas

| Area | Example endpoints |
|---|---|
| Health | `GET /health`, `GET /` |
| Authentication | `POST /registration`, `POST /login` |
| Career AI | `POST /resume_analyzer`, `POST /Roadmap_Generator`, `POST /Practice_questions`, `POST /Chat_with_AI` |
| Mock interview | `WS /MockInterview` (standalone service), `POST /mock_interview` (frontend API integration) |
| Candidate profile | `GET /getUserProfile`, `PATCH /EditProfile`, `PUT /UploadAnother_Resume`, `PUT /EditprofilePic` |
| Resume files | `GET /resumeDownload/{resume_id}`, `DELETE /deleteResume` |
| Administrator | `POST /admin-pannel/adminLogin`, `GET /admin-pannel/stats`, `GET /admin-pannel/all_users_data` |
| Database check | `GET /debug-db` |

Authentication-protected endpoints require:

```text
Authorization: Bearer <access_token>
```

## Frontend Routes

| Route | Access |
|---|---|
| `/` | Public landing page |
| `/login`, `/register` | Public candidate pages |
| `/admin/login`, `/admin/register` | Public administrator pages |
| `/dashboard` | Candidate |
| `/resume-analysis` | Candidate |
| `/roadmap` | Candidate |
| `/interview-prep` | Candidate |
| `/mock-interview` | Candidate |
| `/profile` | Candidate |
| `/admin/dashboard` | Administrator |


## Deployment Notes

- Update FastAPI CORS origins in `backend/main.py` for every deployed frontend domain.
- Set all environment variables in the backend hosting provider.
- Use a managed PostgreSQL database and a persistent Supabase project.
- Set `VITE_API_URL` to the deployed backend URL before building the frontend.
- Deploy `frontend/dist` to a static host or the platform of your choice.

## License

No license file is currently included in this repository. Add one before redistributing or publishing the project.

---

<div align="center">
  <strong>AI Career Mentor System</strong><br>
  Built with React, FastAPI, PostgreSQL, and AI integrations.<br>
  Star ⭐ This repository if you liked it.
</div>
