from fastapi import FastAPI, UploadFile, File
from parser import extract_matches
from sheets import write_rows
import json
import shutil

app = FastAPI()

@app.post("/upload")
async def upload_image(file: UploadFile = File(...)):

    path = f"temp_{file.filename}"

    with open(path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    raw = extract_matches(path)
    data = json.loads(raw)

    write_rows(data)

    return {"status": "success", "rows_added": len(data)}
