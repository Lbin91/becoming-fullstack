from fastapi import FastAPI

app = FastAPI()


@app.get("/health")
def health_check():
    return {"status": "ok"}\
    

@app.get("/")
def read_root():
    return {"message": "30min-backend API"}

@app.get("/version")
def read_version():
    return {"version": "0.1.0"}


