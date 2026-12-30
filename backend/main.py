import json
import os
from pathlib import Path
import numpy as np
from fastapi.middleware.cors import CORSMiddleware
from fastapi import FastAPI, File, Form, HTTPException, UploadFile

from face import analyze

app = FastAPI(title="Face Login Demo", docs_url=None, redoc_url=None, openapi_url=None)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173",
                   os.getenv("FRONTEND_URL", "").rstrip("/")],
    allow_methods=["POST"],
    allow_headers=["*"],
)
USERS = Path(__file__).parent / "users.json"  # temporary, database comes later
MIN_SIMILARITY = 0.41  # higher = stricter


def load_users():
    return json.loads(USERS.read_text()) if USERS.exists() else {}


async def read_face(image: UploadFile):
    data = await image.read()
    if len(data) > 5_000_000:
        raise HTTPException(413, "Image is too large")
    try:
        return analyze(data)
    except ValueError as error:
        raise HTTPException(400, str(error))


@app.post("/register")
async def register(name: str = Form(...), image: UploadFile = File(...)):
    users = load_users()
    name = name.strip()
    if not name or name in users:
        raise HTTPException(400, "Name is empty or already taken")
    embedding, _ = await read_face(image)
    users[name] = embedding
    USERS.write_text(json.dumps(users))
    return {"message": f"Registered {name}"}


@app.post("/login")
async def login(image: UploadFile = File(...)):
    embedding, emotion = await read_face(image)
    scores = {name: float(np.dot(embedding, saved))
              for name, saved in load_users().items()}
    name = max(scores, key=scores.get, default=None)
    if name is None or scores[name] < MIN_SIMILARITY:
        raise HTTPException(401, "Face not recognized")
    return {"name": name, "emotion": emotion}