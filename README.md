## Helpdesk AI Agent

Modern helpdesk assistant with document ingestion, summarization, and chat. Frontend is Next.js; backend is FastAPI with ChromaDB for retrieval and OpenAI/GitHub Models for generation.

### Features
- **Upload**: Ingest `.txt`, `.pdf`, `.html` files into a Chroma vector store
- **Summarize**: Generate concise summaries for an uploaded document by `doc_id`
- **Chat**: Ask questions; answers prefer grounded context and fall back to general knowledge when needed

### Requirements
- Node.js 18+
- Python 3.10+
- For embeddings: `sentence-transformers` model downloads on first run
- LLM access via one of:
  - OpenAI API key: `OPENAI_API_KEY=sk-...`
  - GitHub Models token: `OPENAI_API_KEY=github_...` or `GITHUB_TOKEN=github_...` with `models:read` scope

### Backend (FastAPI)
```bash
cd backend
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt

# Choose one of the providers:
export OPENAI_API_KEY=sk-your-openai-key          # OpenAI
# or
export OPENAI_API_KEY=github_pat_...              # GitHub Models (or set GITHUB_TOKEN)

uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

Endpoints:
- `POST /ingest` multipart: `file`, `source_name` → `{ doc_id }`
- `POST /summarize` json: `{ doc_id }` → `{ summary }`
- `POST /chat` json: `{ question, chat_history }` → `{ answer, sources? }`
- `GET /health` → `{ status: ok }`

Notes:
- CORS is enabled for `http://localhost:3000` and `http://127.0.0.1:3000`.
- Chunk IDs are unique per `doc_id`.
- PDF parsing uses `PyPDF2` with `BytesIO`.

### Frontend (Next.js)
```bash
cd frontend
echo 'NEXT_PUBLIC_API_BASE_URL=http://127.0.0.1:8000' > .env.local
npm install
npm run dev
```

Open `http://localhost:3000`:
- Upload a file → copy the returned `doc_id`
- Summarize with that `doc_id`
- Chat and ask questions (answers prefer indexed context)

### Docker Compose (optional)
An example setup exists in `infra/docker-compose.yml`. You may need to add environment variables for the backend service:
```yaml
environment:
  - OPENAI_API_KEY=${OPENAI_API_KEY}
  # or
  - GITHUB_TOKEN=${GITHUB_TOKEN}
```

### Troubleshooting
- **401 invalid_api_key**: Ensure you set the correct env var.
  - OpenAI: `export OPENAI_API_KEY=sk-...`
  - GitHub Models: `export OPENAI_API_KEY=github_...` or `export GITHUB_TOKEN=github_...`
- **Client not initialized**: Verify the env var is exported in the same shell running `uvicorn`.
- **“I don’t know.” answers**: Ingest files first and use related queries. The model now falls back to general knowledge with a brief note if context is missing.
- **CORS errors**: Use `http://localhost:3000` for the frontend and keep backend at `http://127.0.0.1:8000` (or update `NEXT_PUBLIC_API_BASE_URL`).

### Project Structure
```
backend/
  app/
    main.py            # FastAPI app + CORS + routes
    langgraph_agent.py # LLM calls (OpenAI or GitHub Models)
    ingest.py          # Text/PDF/HTML ingestion + chunking
    embeddings.py      # SentenceTransformer embeddings
    db.py              # ChromaDB client/helpers
frontend/
  pages/               # Next.js pages app
  components/          # UI components (Chat, Upload, Summary)
  lib/api.js           # Axios clients
  styles/globals.css   # Global styling
```

### Security
- Do not commit API keys. Use environment variables or secret managers.

### License
MIT


