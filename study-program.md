# 30min-backend Study Program

## Public Repository Note
This repository is intended to be public. Keep all study documents generic and skill-focused. Do not add personal identifiers, private schedules, account details, workplace information, or other private context.

## Goal
Build practical backend development skill from a beginner level by creating a Twitter/X-style backend clone with Python, FastAPI, PostgreSQL, and SQLAlchemy.

## Target Learner Profile
- Level: complete beginner
- Python: basic familiarity
- Daily time: 30 minutes
- Main project: Twitter/X-style backend clone

## Daily Routine
Each session should fit a meaningful 30-minute sprint and produce a commit. A day should include a minimum success task plus extension practice when the minimum task is finished early.

1. Concept: 5 minutes
2. Minimum implementation: 10-15 minutes
3. Extension practice: 5-10 minutes
4. Commit and reflection: 5 minutes

## Weekly Routine
At the start or end of each week:

1. Level test
2. Short diagnosis
3. Code review
4. Next weekly assignment
5. Daily sprint plan

## Phase 1: First 8 Weeks

### Week 1: FastAPI Basics
Outcome:
- Run a FastAPI app locally.
- Understand basic HTTP endpoints.
- Build small in-memory user and post APIs.

Topics:
- HTTP methods
- URL paths
- Query parameters
- Request body
- Response body
- Status codes
- Pydantic basics

### Week 2: Project Structure and API Design
Outcome:
- Organize routes and schemas.
- Build clearer API responses and error handling.

Topics:
- Router separation
- Pydantic schemas
- Validation
- API naming
- Error responses

### Week 3: PostgreSQL Basics
Outcome:
- Connect the project to PostgreSQL.
- Understand basic relational data modeling.

Topics:
- Table
- Row
- Primary key
- Foreign key
- Basic SQL
- Transactions

### Week 4: SQLAlchemy CRUD
Outcome:
- Replace in-memory storage with database-backed CRUD.

Topics:
- SQLAlchemy model
- Session
- Create/read/update/delete
- Commit and rollback

### Week 5: Authentication
Outcome:
- Add signup, login, password hashing, and JWT-based authentication.

Topics:
- Password hashing
- Login flow
- Access token
- Auth dependency
- Current user

### Week 6: Core Clone Features
Outcome:
- Implement posts, follows, and a simple timeline.

Topics:
- One-to-many relationships
- Many-to-many relationships
- Feed query basics
- Pagination basics

### Week 7: Testing and Reliability
Outcome:
- Add basic tests for key API behavior.

Topics:
- pytest
- Test client
- Fixtures
- Test database basics
- Error cases

### Week 8: Cleanup and Portfolio Readiness
Outcome:
- Prepare the project as a readable portfolio backend.

Topics:
- README
- API documentation
- Docker Compose
- Environment variables
- Basic logging

## Week 1 Plan

Weekly outcome:
- You can run a local FastAPI app and explain what a simple endpoint does.

### Day 1
Goal:
- Create the initial FastAPI app and understand the smallest useful backend API.

Concept:
- A backend server receives an HTTP request and returns an HTTP response.
- A health check endpoint is a tiny API used to confirm the server is running.
- In FastAPI, `app = FastAPI()` creates the application object.
- `@app.get("/health")` connects `GET /health` to the function below it.

Minimum task:
- Create a Python virtual environment.
- Install FastAPI and Uvicorn.
- Create `app/main.py`.
- Add `GET /health`.
- Run the server locally.
- Open the endpoint in a browser or call it with `curl`.

Extension practice:
- Add `GET /`.
- Add `GET /version`.
- Open `/docs` and confirm all endpoints appear.
- Explain `app`, decorator, URL path, function, and return value.

Done when:
- `GET /health` returns JSON like `{"status": "ok"}`.
- `GET /` returns a short API message.
- `GET /version` returns a version value.
- The endpoints appear in FastAPI docs.

Commit:
- `add fastapi health endpoints`

### Day 2
Goal:
- Add a simple endpoint with a path parameter.

Concept:
- A path parameter is a variable inside the URL.

Task:
- Add `GET /users/{username}`.
- Return a temporary in-memory user object.
- Return a clear error when the user is missing.

Done when:
- One username returns user data.
- An unknown username returns an error.

Commit:
- `add user lookup endpoint`

### Day 3
Goal:
- Add a signup-style endpoint using a request body.

Concept:
- A request body carries structured data from the client to the server.
- Pydantic validates that data.

Task:
- Create a Pydantic schema for signup input.
- Add `POST /users`.
- Store users in memory for now.

Done when:
- A request with username and display name creates a user.

Commit:
- `add in-memory signup endpoint`

### Day 4
Goal:
- Clean up response models and status codes.

Concept:
- APIs should return predictable shapes and meaningful HTTP status codes.

Task:
- Add response schemas.
- Return `201` when a user is created.
- Return `404` when a user is not found.

Done when:
- API responses are consistent and documented in FastAPI docs.

Commit:
- `add response schemas and status codes`

### Day 5
Goal:
- Add simple post creation and listing.

Concept:
- CRUD means create, read, update, and delete. Most backend work starts here.

Task:
- Add an in-memory post list.
- Add `POST /posts`.
- Add `GET /posts`.

Done when:
- You can create a post and then see it in the post list.

Commit:
- `add in-memory posts api`

### Day 6
Goal:
- Review and refactor the first APIs.

Concept:
- Refactoring improves structure without changing behavior.

Task:
- Rename unclear variables.
- Remove duplicated response shapes.
- Check endpoint names.
- Add a short README section for running the server.

Done when:
- The app still runs and the first APIs still work.

Commit:
- `refactor first api endpoints`

### Day 7
Goal:
- Take the weekly level test and review the code.

Concept:
- A weekly review checks whether the basics are usable, not just familiar.

Task:
- Answer a short quiz.
- Explain one endpoint in your own words.
- Fix one issue found during review.

Done when:
- Week 2 assignment can be chosen based on actual progress.

Commit:
- `complete week 1 review`
