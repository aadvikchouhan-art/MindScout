# MindScout — GitHub-ready Repo

MindScout is a simple, clean search web app (static frontend + FastAPI backend) that performs live web searches using the **Bing Web Search API** and returns concise summaries + source links.

## What you get
- `frontend/` — static clean UI (HTML/CSS/JS) ready for Netlify/Vercel/GitHub Pages.
- `backend/` — FastAPI server that calls Bing Web Search API and (optionally) OpenAI to summarize results.
- `render.yaml` — Render deployment config for the backend.
- `.env.example` — example env variables.
- `LICENSE`, `README.md`.

## How it works (simple)
1. User types a query in the frontend.
2. Frontend sends the query to the backend `/search` endpoint.
3. Backend calls Bing Web Search API and returns the top results (title, snippet, url).
4. If `OPENAI_API_KEY` is provided, the backend will also ask OpenAI to summarize the top snippets into 3 bullet points.
5. Frontend displays the summary and source links.

## Required API keys (you must provide)
- `BING_API_KEY` — your Bing Web Search (Azure) subscription key or SerpAPI key.
- `BING_ENDPOINT` — the Bing endpoint (for Azure Bing it's like https://api.bing.microsoft.com).
- Optional: `OPENAI_API_KEY` — to produce better summaries using OpenAI.

## Quick start (local)
1. Copy repo and create a `.env` file in the `backend/` folder using `.env.example`.
2. Backend:
   - python -m venv venv
   - source venv/bin/activate   (Windows: venv\Scripts\activate)
   - pip install -r backend/requirements.txt
   - uvicorn backend.server:app --host 0.0.0.0 --port 8000
3. Frontend:
   - Serve `frontend/` statically (open `frontend/index.html` in a browser or deploy to Netlify).
   - Make sure `FRONTEND_API_URL` in `frontend/config.js` points to your backend (default http://localhost:8000).

## Deploy to Render (backend)
1. Create a GitHub repo with these files and push.
2. On Render: New -> Web Service -> Connect to repo -> select `render.yaml` (it will pick up the `mindscout` service).
3. Set environment variables in Render (BING_API_KEY, BING_ENDPOINT, OPENAI_API_KEY).
4. Deploy.

## License
MIT
