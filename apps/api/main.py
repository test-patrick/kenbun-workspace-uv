from fastapi import FastAPI
from fixture_shared import greeting

app = FastAPI()

@app.get("/")
def root() -> dict[str, str]:
    return {"message": greeting()}
