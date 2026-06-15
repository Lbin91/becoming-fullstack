from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

class User(BaseModel):
    username: str
    display_name: str

app = FastAPI()
fake_users = {
        "jaylee": User(username="jaylee", display_name="Jay Lee"),
        "elon": User(username="elon", display_name="Elon Musk"),
        "neo": User(username="neo", display_name="Neo Pichai"),
  }

@app.get("/health")
def health_check():
    return {"status": "ok"}

@app.get("/")
def read_root():
    return {"message": "30min-backend API"}

@app.get("/version")
def read_version():
    return {"version": "0.1.0"}

@app.get("/users/{username}")
def read_user(username: str):
    user = fake_users.get(username)
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    return user

@app.get("/users")
def list_users(q: str | None = None):
    # q가 없으면 전체 유저리스트 반환하고 있으면 USERNAME에 q가 포함된 유저리스트 반환
    if q:
        return [user for user in fake_users.values() if q in user.username]
    else:
        return list(fake_users.values())
    
@app.post("/users")
def create_user(user: User):
    if user.username in fake_users:
        raise HTTPException(status_code=400, detail="Username already exists")
    fake_users[user.username] = user
    return user
