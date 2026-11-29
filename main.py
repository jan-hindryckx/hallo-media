from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def hallo():
    return {"bericht": "Hallo van de homeserver"}