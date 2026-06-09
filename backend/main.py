from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def root():
    return {"message": "DocuFind API is running"}
