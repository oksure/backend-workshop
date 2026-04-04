# Backend Workshop

A hands-on workshop for building a full-stack web app in four stages: from a Flask monolith to a deployed FastAPI app on Vercel, finishing with AI-assisted development.

Both backend implementations use the same example: a patient records management system with four REST endpoints (list, create, get, delete).

## Prerequisites

- Python 3.11 or later
- pip (or [uv](https://docs.astral.sh/uv/))
- Git

Create a virtual environment before installing packages:

```bash
python -m venv .venv && source .venv/bin/activate
```

## Stage 1: Flask Monolith

A single Flask server that serves both the frontend HTML and the backend API.

```bash
cd flask-app
pip install -r requirements.txt
flask run --host 0.0.0.0 --port 5000 --debug
```

Open http://localhost:5000 in your browser. The page and API are served from the same origin.

## Stage 2: FastAPI (Local Development)

A separated architecture: FastAPI handles the API, and the frontend is served independently.

Install dependencies (from the repo root):

```bash
pip install -r requirements.txt
```

Start the FastAPI backend:

```bash
uvicorn api.index:app --reload --host 0.0.0.0 --port 8000
```

In a second terminal, serve the frontend:

```bash
cd public
python -m http.server 5500
```

Open http://localhost:5500. You need to update the API base URL in `public/app.js` so the frontend talks to your local backend. Change line 3 from `const API = "";` to:

```javascript
const API = "http://localhost:8000";
```

FastAPI generates interactive API documentation automatically. Visit http://localhost:8000/api/docs to explore and test all endpoints from your browser.

## Stage 3: Deploy to Vercel

If you changed `const API` in Stage 2, change it back to `const API = "";` before deploying -- the Vercel app uses same-origin requests.

1. Push this repo to GitHub.
2. Go to [vercel.com](https://vercel.com), click "Add New Project", and import the repo.
3. Click Deploy.

When deployed on Vercel, `const API = ""` is correct in `public/app.js` because the frontend and API share the same origin. The `vercel.json` file handles routing: requests to `/api/*` are forwarded to the serverless function in `api/index.py`, and everything else is served from `public/`.

Note: in-memory storage resets on each Vercel function invocation. For persistent data, you would add a database (e.g., MongoDB Atlas, Supabase).

## Stage 4: VibeCoding

With a working deployed app, the final stage is AI-assisted development. Use tools like Claude or ChatGPT to iterate on your app: add new features, fix bugs, improve the UI, or add a database. Describe what you want in plain language and let the AI generate the code.

This is not a code stage but a methodology stage. The goal is to experience the workflow of shipping real changes to a live app using conversational AI as your coding partner. Look at the TODO comments in the source files for ideas on what to build next. For example, try asking your AI assistant: "Add a PUT endpoint to update patient records, and add an edit button to each patient card in the frontend."

## Slides

[slides.hwpark.net/backend-workshop](https://slides.hwpark.net/backend-workshop/)
