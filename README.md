# Peblo AI Quiz Engine (Prototype)

## 1) Install dependencies

```bash
pip install -r requirements.txt
```

---

## 2) Configure environment variables

Copy the example env file and update as needed:

```bash
cp .env.example .env
```

Then edit `.env`:

- `DATABASE_URL` (default: `sqlite:///./peblo.db`)
- `LLM_PROVIDER` (default: `groq` — uses a free/mock engine)
- `LLM_API_KEY` (only required if `LLM_PROVIDER=openai`)
- `OPENAI_MODEL` (only used when `LLM_PROVIDER=openai`)

---

## 3) Run the backend

```bash
uvicorn app.main:app --reload
```

Then visit:

- **API docs**: http://localhost:8000/docs
- **Test UI**: http://localhost:8000/

---

## 4) Test the endpoints

### 4.1) Ingest a PDF

```bash
curl -X POST "http://localhost:8000/ingest" \
  -F "file=@./path/to/book.pdf" \
  -F "title=My Book" \
  -F "grade=3" \
  -F "subject=Math"
```

Response contains `source_id` (use this in the next step).

### 4.2) Generate quiz questions

```bash
curl -X POST "http://localhost:8000/generate-quiz" \
  -H "Content-Type: application/json" \
  -d '{"source_id": "SRC_..."}'
```

### 4.3) Get quiz questions

```bash
curl "http://localhost:8000/quiz?topic=shapes&difficulty=easy&limit=10"
```

### 4.4) Submit an answer

```bash
curl -X POST "http://localhost:8000/submit-answer" \
  -H "Content-Type: application/json" \
  -d '{"student_id":"S001","question_id":1,"selected_answer":"B"}'
```

### 4.5) Get student progress

```bash
curl "http://localhost:8000/student-progress?student_id=S001"
```

---

## 5) Notes

- The API is documented automatically via FastAPI at `/docs`.
- A simple frontend is included at `/` for rapid manual testing.
- Default storage is SQLite; set `DATABASE_URL` to a Postgres URL to switch.
