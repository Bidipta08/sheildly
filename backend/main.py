from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def read_root():
    return {"message": "Welcome to Shieldly Backend 🚀"}

@app.get("/health")
def health_check():
    return {"status": "ok"}
