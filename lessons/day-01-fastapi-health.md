# Day 1: FastAPI Health Check

## Goal
Create and understand the smallest useful backend API.

By the end of this sprint, the learner should be able to:
- Run a FastAPI server locally.
- Explain what an endpoint is.
- Explain what `app = FastAPI()` does.
- Explain what `@app.get("/health")` does.
- Return JSON from an API.
- Make one small Git commit.

## Timebox
- 5 minutes: concept briefing
- 10 minutes: minimum implementation
- 10 minutes: extension practice
- 5 minutes: commit and reflection

## Concept
A backend server waits for HTTP requests and returns HTTP responses.

An endpoint is one specific URL and method pair handled by the server. For example:

```text
GET /health
```

This means:
- `GET`: the client wants to read something.
- `/health`: the URL path.
- The handler function decides what response to return.

In FastAPI:

```python
app = FastAPI()
```

creates the application object.

```python
@app.get("/health")
```

connects a `GET /health` request to the function below it.

## Minimum Task
Create this file:

```text
app/main.py
```

With this code:

```python
from fastapi import FastAPI

app = FastAPI()


@app.get("/health")
def health_check():
    return {"status": "ok"}
```

Run:

```bash
uvicorn app.main:app --reload
```

Check:

```bash
curl http://127.0.0.1:8000/health
```

Expected result:

```json
{"status":"ok"}
```

## Extension Practice
Add two more endpoints:

```python
@app.get("/")
def read_root():
    return {"message": "30min-backend API"}


@app.get("/version")
def read_version():
    return {"version": "0.1.0"}
```

Then check:

```bash
curl http://127.0.0.1:8000/
curl http://127.0.0.1:8000/version
```

## FastAPI Docs Check
Open:

```text
http://127.0.0.1:8000/docs
```

Find the three endpoints:
- `GET /`
- `GET /health`
- `GET /version`

## Done When
- `GET /health` returns `{"status":"ok"}`.
- `GET /` returns a short API message.
- `GET /version` returns a version value.
- The three endpoints appear in `/docs`.
- The learner can explain what `app`, decorator, path, and return value mean.

## Check Questions
Answer without searching:

1. What is an endpoint?
2. In `@app.get("/health")`, what does `"/health"` mean?
3. Why is `return {"status": "ok"}` sent as JSON?
4. Why does the function body need indentation?
5. What is the difference between running Python code and running a server?

## Commit

```bash
git add .
git commit -m "add fastapi health endpoints"
```
