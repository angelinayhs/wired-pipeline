from fastapi import FastAPI, HTTPException
import json
import os

app = FastAPI()

@app.get("/")
def root():
    return {"message": "API is running"}

@app.get("/articles")
def get_articles():
    file_path = "data/wired_articles.json"

    if not os.path.exists(file_path):
        raise HTTPException(status_code=500, detail=f"File not found: {file_path}")

    try:
        with open(file_path, "r", encoding="utf-8") as f:
            data = json.load(f)

        if isinstance(data, list) and len(data) > 0 and "articles" in data[0]:
            return data[0]["articles"]

        return data

    except json.JSONDecodeError:
        raise HTTPException(status_code=500, detail="Invalid JSON format")
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))