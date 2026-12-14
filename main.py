import json
from pathlib import Path
from typing import Literal

from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse, JSONResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from pydantic import BaseModel, Field

BASE_DIR = Path(__file__).resolve().parent
SCORES_FILE = BASE_DIR / "scores.json"
MEMORY_SCORES: list[dict] = []

app = FastAPI(title="Jozef: Cesta z jamy na trón")
app.mount("/static", StaticFiles(directory=BASE_DIR / "static"), name="static")
templates = Jinja2Templates(directory=BASE_DIR / "templates")


def load_persisted_scores() -> list[dict]:
    if not SCORES_FILE.exists():
        return list(MEMORY_SCORES)
    try:
        data = json.loads(SCORES_FILE.read_text(encoding="utf-8"))
        if isinstance(data, list):
            return data
    except Exception:
        pass
    return list(MEMORY_SCORES)


def save_persisted_score(record: dict) -> list[dict]:
    records = load_persisted_scores()
    records.append(record)
    records = records[-100:]
    try:
        SCORES_FILE.write_text(json.dumps(records, ensure_ascii=False, indent=2), encoding="utf-8")
    except Exception:
        MEMORY_SCORES.clear()
        MEMORY_SCORES.extend(records)
    return records


class ScoreSubmission(BaseModel):
    player_name: str = Field(default="", max_length=32)
    mode: str
    ending_code: str
    ending_title: str
    wisdom: int
    faith: int
    rule: int
    total_score: int
    language: Literal["sk", "en"] = "sk"


@app.get("/", response_class=HTMLResponse)
async def serve_game(request: Request):
  return templates.TemplateResponse(
    request=request,
    name="index.html",
    context={"request": request},
)

@app.get("/api/game-data")
async def get_game_data():
    records = load_persisted_scores()
    return {
        "chapters": ["Genesis 37", "Genesis 39-40", "Genesis 41", "Genesis 42-44", "Genesis 45-50"],
        "story_timed_limit_seconds": 15,
        "exam_time_limit_seconds": 60,
        "submitted_runs_count": len(records),
    }


@app.get("/api/scores")
async def list_scores():
    records = load_persisted_scores()
    return {
        "total_runs": len(records),
        "recent_runs": records[-10:],
    }


@app.post("/api/scores")
async def submit_score(submission: ScoreSubmission):
    clean_name = submission.player_name.strip()
    if not clean_name:
        clean_name = "Anonym" if submission.language == "sk" else "Anonymous"

    record = submission.model_dump()
    record["player_name"] = clean_name
    records = save_persisted_score(record)
    return JSONResponse(
        status_code=201,
        content={
            "status": "saved",
            "total_runs": len(records),
            "recent_runs": records[-10:],
        },
    )
