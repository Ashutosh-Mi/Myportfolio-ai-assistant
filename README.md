# AI Portfolio Assistant

Small Flask app that turns one or more local profile documents (PDF / TXT) into a question-answer assistant using retrieval + LLM.

## Features
- Read text from `*.pdf` and `*.txt` files in the project root
- Split text into chunks, embed chunks, and perform semantic search
- Send retrieved context to a chat model (Groq) to answer user questions
- Small web UI at `/` for asking questions

## Files
- `app.py` — main Flask app and orchestration
- `rag.py` — PDF/TXT reading and text chunking
- `vectorstore.py` — embeddings and search (can use local model or remote HF Inference API)
- `templates/index.html`, `static/script.js` — minimal frontend
- `requirements.txt` — Python dependencies for deployment
- `Procfile` — for Gunicorn deployments

## Prerequisites
- Python 3.10+ installed
- Git and a GitHub account (for deployment)

## Local setup (recommended)
1. Open a terminal and change to the project folder:
   ```bash
   cd "d:\Frameworks\AIML\AshutoshMishra PA"
   ```
2. (Optional) Create and activate a virtual environment:
   ```powershell
   python -m venv .venv
   .venv\Scripts\activate
   ```
3. Install dependencies:
   ```bash
   python -m pip install -r requirements.txt
   ```
4. Create a `.env` file in the project root with your keys:
   ```text
   GROQ_API_KEY=your_groq_api_key_here
   HF_TOKEN=your_hf_token_here    # required only if using HF Inference embeddings
   FLASK_DEBUG=False
   ```

## Run locally
```bash
python app.py
```
Open http://127.0.0.1:5000/ in your browser.

Notes:
- If `vectorstore.py` is configured to use local `sentence-transformers` + `faiss`, you need >=1GB RAM. If you run into out-of-memory errors, either use the HF/Groq remote embedding option or host on a larger instance.
- If `vectorstore.py` uses HF Inference API, make sure `HF_TOKEN` is set and your machine has outbound network access.

## Deployment (Railway)
1. Push project to GitHub (see example commands below).
2. Sign in to https://railway.app and create a new project → Deploy from GitHub.
3. Select your repository and branch.
4. Set Project Variables (Railway Dashboard → Variables):
   - `GROQ_API_KEY` — your Groq API key
   - `HF_TOKEN` — (if using HF Inference embeddings)
   - `FLASK_DEBUG=false`
5. Ensure `Procfile` exists with:
   ```text
   web: gunicorn app:app
   ```
6. Deploy and open the generated URL.

Git push example:
```bash
git init
git add .
git commit -m "initial"
git branch -M main
git remote add origin https://github.com/<your-username>/<repo>.git
git push -u origin main
```

## Switching embeddings
- Remote (low-memory, recommended for free hosting): use the HF Inference or Groq embeddings API. Add `HF_TOKEN` and use the API-based `vectorstore.py` variant.
- Local (higher memory): install `sentence-transformers` and `faiss-cpu` and use the local `vectorstore.py` implementation. This requires more RAM and will not run on tiny free containers.

## Troubleshooting
- DNS/network errors calling HF Inference: verify network, try `nslookup api-inference.huggingface.co`, or run without network by switching to local embeddings.
- Out of memory: switch to remote embeddings or choose a larger host (Render Hobby / Railway paid / DigitalOcean droplet).
- Missing env vars: confirm `.env` and Railway variables are set and that terminals were restarted if using `setx`.

## Adding more documents
Place additional `.pdf` or `.txt` files in the project root and restart the app. The app will ingest all `*.pdf` and `*.txt` files on startup.

## License
Use as you wish. Do not commit secrets.
