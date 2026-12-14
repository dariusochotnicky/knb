import json
from pathlib import Path
from typing import Literal

from fastapi import FastAPI
from fastapi.responses import HTMLResponse, JSONResponse
from pydantic import BaseModel

app = FastAPI(title="Jozef: Cesta z jamy na trón")

SCORES_FILE = Path(__file__).resolve().parent / "scores.json"
MEMORY_SCORES: list[dict] = []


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
    mode: str
    ending_code: str
    ending_title: str
    wisdom: int
    faith: int
    rule: int
    total_score: int
    language: Literal["sk", "en"] = "sk"


HTML_CONTENT = """
<!DOCTYPE html>
<html lang="sk">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Jozef: Cesta z jamy na trón</title>
    <style>
        :root {
            --bg-dark: #0c0b09;
            --bg-card: #161410;
            --bg-elevated: #211d16;
            --gold: #e6b85c;
            --gold-bright: #ffd37a;
            --sand: #c9ad7c;
            --terracotta: #b85d3b;
            --danger: #d9534f;
            --positive: #74d680;
            --text: #f3ede2;
            --text-muted: #b3a792;
            --border: rgba(230, 184, 92, 0.24);
        }

        * {
            box-sizing: border-box;
        }

        body {
            margin: 0;
            min-height: 100vh;
            font-family: 'Segoe UI', system-ui, -apple-system, sans-serif;
            background:
                radial-gradient(circle at top, rgba(230, 184, 92, 0.16), transparent 48%),
                radial-gradient(circle at bottom right, rgba(184, 93, 59, 0.14), transparent 48%),
                var(--bg-dark);
            color: var(--text);
            display: flex;
            justify-content: center;
            align-items: center;
            padding: 28px 20px;
        }

        .container {
            width: 100%;
            max-width: 1080px;
            background: linear-gradient(180deg, rgba(28, 25, 19, 0.97), rgba(16, 14, 10, 0.99));
            border: 1px solid var(--border);
            border-radius: 22px;
            padding: 38px 40px;
            box-shadow: 0 28px 70px rgba(0, 0, 0, 0.8);
            animation: fadeIn 0.35s ease;
        }

        @media (max-width: 640px) {
            .container {
                padding: 24px 18px;
                border-radius: 16px;
            }
        }

        @keyframes fadeIn {
            from { opacity: 0; transform: translateY(8px); }
            to { opacity: 1; transform: translateY(0); }
        }

        .top-bar {
            display: flex;
            flex-wrap: wrap;
            justify-content: space-between;
            align-items: center;
            gap: 14px;
            margin-bottom: 14px;
        }

        .subtitle-top {
            text-transform: uppercase;
            letter-spacing: 3px;
            font-size: 0.82rem;
            color: var(--gold);
            font-weight: 700;
        }

        .top-controls {
            display: flex;
            align-items: center;
            gap: 10px;
        }

        .icon-btn {
            background: var(--bg-elevated);
            border: 1px solid var(--border);
            color: var(--text-muted);
            border-radius: 9px;
            padding: 7px 12px;
            font-size: 0.84rem;
            font-weight: 700;
            cursor: pointer;
            transition: all 0.2s ease;
        }

        .icon-btn:hover, .icon-btn.active {
            border-color: var(--gold);
            color: var(--gold-bright);
        }

        .lang-switch {
            display: inline-flex;
            background: var(--bg-elevated);
            border: 1px solid var(--border);
            border-radius: 9px;
            overflow: hidden;
        }

        .lang-btn {
            background: transparent;
            border: none;
            color: var(--text-muted);
            padding: 7px 13px;
            font-size: 0.84rem;
            font-weight: 700;
            cursor: pointer;
        }

        .lang-btn.active {
            background: var(--gold);
            color: #120e08;
        }

        .lobby-nav {
            display: flex;
            flex-wrap: wrap;
            justify-content: center;
            gap: 12px;
            margin-bottom: 26px;
        }

        .nav-tab-btn {
            background: var(--bg-elevated);
            border: 1px solid var(--border);
            color: var(--text-muted);
            border-radius: 999px;
            padding: 10px 22px;
            font-size: 0.95rem;
            font-weight: 700;
            cursor: pointer;
            transition: all 0.2s ease;
        }

        .nav-tab-btn:hover {
            border-color: var(--gold);
            color: var(--gold-bright);
        }

        .nav-tab-btn.active {
            background: linear-gradient(135deg, var(--gold), var(--terracotta));
            color: #120e08;
            border-color: transparent;
        }

        h1 {
            margin: 6px 0 12px;
            text-align: center;
            font-size: 2.35rem;
            color: var(--gold-bright);
            letter-spacing: 0.5px;
        }

        @media (max-width: 640px) {
            h1 {
                font-size: 1.75rem;
            }
        }

        .lead {
            text-align: center;
            color: var(--text-muted);
            line-height: 1.65;
            font-size: 1.03rem;
            margin: 0 auto 24px;
            max-width: 800px;
        }

        .save-banner {
            display: flex;
            flex-wrap: wrap;
            justify-content: space-between;
            align-items: center;
            gap: 12px;
            background: rgba(230, 184, 92, 0.09);
            border: 1px solid var(--border);
            border-radius: 12px;
            padding: 13px 18px;
            margin-bottom: 16px;
            font-size: 0.93rem;
            color: var(--sand);
        }

        .endings-guide-grid {
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(195px, 1fr));
            gap: 12px;
            margin-bottom: 24px;
        }

        .ending-guide-card {
            background: var(--bg-elevated);
            border: 1px solid var(--border);
            border-radius: 12px;
            padding: 13px 14px;
        }

        .ending-guide-card.unlocked {
            border-color: var(--gold);
            background: rgba(230, 184, 92, 0.13);
        }

        .ending-guide-top {
            display: flex;
            justify-content: space-between;
            align-items: center;
            gap: 6px;
            margin-bottom: 6px;
        }

        .ending-guide-name {
            font-weight: 700;
            font-size: 0.92rem;
            color: var(--gold-bright);
        }

        .ending-guide-status {
            font-size: 0.72rem;
            font-weight: 800;
            text-transform: uppercase;
            padding: 2px 7px;
            border-radius: 999px;
            background: rgba(255, 255, 255, 0.05);
            color: var(--text-muted);
        }

        .ending-guide-card.unlocked .ending-guide-status {
            background: rgba(116, 214, 128, 0.16);
            color: var(--positive);
        }

        .ending-guide-path {
            margin: 0;
            font-size: 0.81rem;
            line-height: 1.42;
            color: var(--text-muted);
        }

        .audio-panel {
            background: var(--bg-elevated);
            border: 1px solid var(--border);
            border-radius: 16px;
            padding: 22px 24px;
            margin-bottom: 24px;
        }

        .audio-header {
            display: flex;
            flex-wrap: wrap;
            justify-content: space-between;
            align-items: center;
            gap: 12px;
            margin-bottom: 12px;
        }

        .audio-title {
            font-weight: 700;
            color: var(--gold-bright);
            font-size: 1.06rem;
        }

        .audio-controls {
            display: flex;
            flex-wrap: wrap;
            gap: 10px;
        }

        .btn-audio {
            background: rgba(230, 184, 92, 0.16);
            color: var(--gold-bright);
            border: 1px solid var(--border);
            border-radius: 9px;
            padding: 8px 15px;
            font-size: 0.88rem;
            font-weight: 600;
            cursor: pointer;
            transition: all 0.2s ease;
        }

        .btn-audio:hover, .btn-audio.playing {
            background: var(--gold);
            color: #120e08;
            border-color: var(--gold-bright);
        }

        .brief-text {
            margin: 0;
            font-size: 0.99rem;
            line-height: 1.68;
            color: var(--sand);
        }

        .audio-status {
            margin-top: 10px;
            font-size: 0.84rem;
            color: var(--text-muted);
        }

        .stats-guide {
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(260px, 1fr));
            gap: 14px;
            margin-bottom: 24px;
        }

        .guide-pill {
            background: rgba(255, 255, 255, 0.025);
            border: 1px solid rgba(230, 184, 92, 0.18);
            border-radius: 12px;
            padding: 15px 16px;
            font-size: 0.9rem;
            color: var(--text-muted);
            line-height: 1.5;
        }

        .guide-pill strong {
            color: var(--gold-bright);
            display: block;
            margin-bottom: 4px;
            font-size: 0.98rem;
        }

        .mode-grid {
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(215px, 1fr));
            gap: 15px;
            margin-bottom: 24px;
        }

        .mode-card {
            background: var(--bg-elevated);
            border: 1px solid var(--border);
            border-radius: 14px;
            padding: 18px;
            cursor: pointer;
            transition: all 0.2s ease;
            min-height: 118px;
            display: flex;
            flex-direction: column;
            justify-content: space-between;
        }

        .mode-card:hover {
            border-color: var(--gold);
            transform: translateY(-2px);
        }

        .mode-card.active {
            border-color: var(--gold-bright);
            background: rgba(230, 184, 92, 0.15);
            box-shadow: 0 0 0 1px var(--gold-bright);
        }

        .mode-title {
            font-weight: 700;
            color: var(--gold-bright);
            margin-bottom: 8px;
            font-size: 1.05rem;
        }

        .mode-desc {
            font-size: 0.9rem;
            color: var(--text-muted);
            line-height: 1.48;
        }

        .server-board-box {
            background: rgba(255, 255, 255, 0.02);
            border: 1px solid rgba(230, 184, 92, 0.18);
            border-radius: 14px;
            padding: 16px 18px;
            margin-bottom: 24px;
        }

        .server-board-title {
            font-size: 0.9rem;
            font-weight: 700;
            color: var(--gold);
            text-transform: uppercase;
            letter-spacing: 0.7px;
            margin: 0 0 10px;
        }

        .server-runs-list {
            list-style: none;
            padding: 0;
            margin: 0;
            display: flex;
            flex-direction: column;
            gap: 6px;
            font-size: 0.87rem;
            color: var(--text-muted);
        }

        /* FREE PLAY CHARACTER PICKER & PIXEL MAP */
        .char-picker-grid {
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(250px, 1fr));
            gap: 14px;
            margin-bottom: 20px;
        }

        .char-card {
            background: var(--bg-elevated);
            border: 1px solid var(--border);
            border-radius: 14px;
            padding: 16px;
            cursor: pointer;
            transition: all 0.2s ease;
            text-align: left;
        }

        .char-card:hover {
            border-color: var(--gold);
            transform: translateY(-2px);
        }

        .char-card.active {
            border-color: var(--gold-bright);
            background: rgba(230, 184, 92, 0.15);
            box-shadow: 0 0 0 1px var(--gold-bright);
        }

        .char-name {
            font-size: 1.08rem;
            font-weight: 800;
            color: var(--gold-bright);
            margin-bottom: 6px;
        }

        .char-moment-label {
            font-size: 0.75rem;
            text-transform: uppercase;
            letter-spacing: 0.8px;
            color: var(--gold);
            font-weight: 700;
            margin-bottom: 4px;
        }

        .char-moment-text {
            font-size: 0.88rem;
            color: var(--sand);
            line-height: 1.48;
            margin: 0;
        }

        .freeplay-stage {
            background: var(--bg-elevated);
            border: 1px solid var(--border);
            border-radius: 16px;
            padding: 18px;
            margin-bottom: 18px;
        }

        .freeplay-hud {
            display: flex;
            flex-wrap: wrap;
            justify-content: space-between;
            align-items: center;
            gap: 10px;
            margin-bottom: 12px;
        }

        .pixel-canvas-wrap {
            width: 100%;
            overflow: hidden;
            border-radius: 12px;
            border: 2px solid var(--border);
            background: #1a150e;
        }

        canvas#pixel-map {
            display: block;
            width: 100%;
            height: auto;
            image-rendering: pixelated;
            image-rendering: crisp-edges;
            cursor: pointer;
        }

        .dpad-controls {
            display: flex;
            flex-wrap: wrap;
            justify-content: space-between;
            align-items: center;
            gap: 12px;
            margin-top: 12px;
        }

        .dpad-buttons {
            display: flex;
            gap: 8px;
            align-items: center;
        }

        .dpad-btn {
            background: rgba(230, 184, 92, 0.16);
            border: 1px solid var(--border);
            color: var(--gold-bright);
            border-radius: 8px;
            padding: 8px 14px;
            font-weight: 800;
            cursor: pointer;
        }

        .dpad-btn:hover {
            background: var(--gold);
            color: #120e08;
        }

        .location-info-card {
            background: rgba(230, 184, 92, 0.09);
            border: 1px solid var(--gold);
            border-radius: 14px;
            padding: 18px 20px;
            margin-bottom: 18px;
        }

        .location-title {
            font-size: 1.16rem;
            font-weight: 800;
            color: var(--gold-bright);
            margin: 0 0 6px;
        }

        .location-desc {
            margin: 0 0 10px;
            line-height: 1.65;
            color: var(--text);
            font-size: 0.98rem;
        }

        .location-char-note {
            margin: 0;
            font-size: 0.9rem;
            color: var(--sand);
            font-style: italic;
        }

        .chapters-toolbar {
            display: flex;
            flex-wrap: wrap;
            justify-content: space-between;
            align-items: center;
            gap: 12px;
            background: var(--bg-elevated);
            border: 1px solid var(--border);
            border-radius: 14px;
            padding: 14px 18px;
            margin-bottom: 18px;
        }

        .chapters-list {
            display: flex;
            flex-direction: column;
            gap: 18px;
            margin-bottom: 28px;
        }

        .chapter-card {
            background: linear-gradient(135deg, rgba(33, 29, 22, 0.96), rgba(22, 20, 16, 0.96));
            border: 1px solid var(--border);
            border-left: 4px solid var(--gold);
            border-radius: 15px;
            padding: 22px 24px;
            box-shadow: 0 10px 28px rgba(0, 0, 0, 0.36);
        }

        .chapter-card.reading {
            border-color: var(--gold-bright);
            box-shadow: 0 0 0 1px var(--gold-bright), 0 12px 30px rgba(0, 0, 0, 0.45);
        }

        .chapter-card-header {
            display: flex;
            flex-wrap: wrap;
            justify-content: space-between;
            align-items: center;
            gap: 10px;
            margin-bottom: 12px;
        }

        .chapter-card-title {
            font-size: 1.14rem;
            font-weight: 700;
            color: var(--gold-bright);
            margin: 0;
        }

        .chapter-card-actions {
            display: flex;
            align-items: center;
            gap: 8px;
        }

        .chapter-card-pill {
            font-size: 0.76rem;
            font-weight: 700;
            letter-spacing: 0.8px;
            text-transform: uppercase;
            color: var(--sand);
            background: rgba(230, 184, 92, 0.12);
            border: 1px solid rgba(230, 184, 92, 0.25);
            padding: 4px 11px;
            border-radius: 999px;
        }

        .chapter-paragraphs {
            display: flex;
            flex-direction: column;
            gap: 10px;
        }

        .chapter-card-body {
            margin: 0;
            font-size: 1rem;
            line-height: 1.74;
            color: var(--text);
        }

        .exam-info-box {
            background: var(--bg-elevated);
            border: 1px solid var(--border);
            border-radius: 16px;
            padding: 22px 24px;
            margin-bottom: 24px;
        }

        .exam-info-title {
            font-size: 1.15rem;
            font-weight: 700;
            color: var(--gold-bright);
            margin: 0 0 8px;
        }

        .exam-info-text {
            margin: 0;
            color: var(--sand);
            line-height: 1.65;
            font-size: 0.98rem;
        }

        .btn-primary {
            width: 100%;
            padding: 16px 22px;
            border: none;
            border-radius: 12px;
            background: linear-gradient(135deg, var(--gold), var(--terracotta));
            color: #120e08;
            font-weight: 800;
            font-size: 1.08rem;
            letter-spacing: 0.4px;
            cursor: pointer;
            transition: transform 0.15s ease, filter 0.15s ease;
        }

        .btn-primary:hover {
            filter: brightness(1.08);
            transform: translateY(-1px);
        }

        .btn-secondary {
            width: 100%;
            padding: 13px 20px;
            border-radius: 12px;
            background: var(--bg-elevated);
            border: 1px solid var(--gold);
            color: var(--gold-bright);
            font-weight: 700;
            font-size: 0.98rem;
            cursor: pointer;
            margin-bottom: 12px;
            transition: all 0.2s ease;
        }

        .btn-secondary:hover {
            background: rgba(230, 184, 92, 0.14);
        }

        .hud-top {
            display: flex;
            flex-wrap: wrap;
            justify-content: space-between;
            align-items: center;
            gap: 12px;
            margin-bottom: 12px;
        }

        .hud-right {
            display: flex;
            align-items: center;
            gap: 12px;
        }

        .chapter-tag {
            background: rgba(230, 184, 92, 0.15);
            border: 1px solid var(--border);
            color: var(--gold-bright);
            padding: 6px 14px;
            border-radius: 999px;
            font-size: 0.85rem;
            font-weight: 700;
        }

        .step-counter {
            font-size: 0.9rem;
            color: var(--text-muted);
            font-weight: 600;
        }

        .timer-badge {
            background: rgba(230, 184, 92, 0.14);
            border: 1px solid var(--gold);
            color: var(--gold-bright);
            padding: 5px 12px;
            border-radius: 999px;
            font-size: 0.88rem;
            font-weight: 800;
        }

        .timer-badge.urgent {
            border-color: var(--danger);
            color: #ff8b87;
            background: rgba(217, 83, 79, 0.16);
        }

        .progress-track {
            width: 100%;
            height: 8px;
            background: var(--bg-elevated);
            border-radius: 999px;
            overflow: hidden;
            margin-bottom: 22px;
        }

        .progress-fill {
            height: 100%;
            width: 10%;
            background: linear-gradient(90deg, var(--gold), var(--gold-bright));
            transition: width 0.3s ease;
        }

        .stats-bar {
            display: grid;
            grid-template-columns: repeat(3, 1fr);
            gap: 14px;
            margin-bottom: 24px;
        }

        @media (max-width: 560px) {
            .stats-bar {
                grid-template-columns: 1fr;
            }
        }

        .stat-box {
            background: var(--bg-elevated);
            border: 1px solid var(--border);
            border-radius: 12px;
            padding: 14px;
            text-align: center;
        }

        .stat-label {
            font-size: 0.8rem;
            color: var(--text-muted);
            text-transform: uppercase;
            letter-spacing: 0.8px;
        }

        .stat-number {
            margin-top: 5px;
            font-size: 1.35rem;
            font-weight: 800;
            color: var(--gold-bright);
        }

        .question-title {
            font-size: 1.14rem;
            color: var(--gold);
            font-weight: 700;
            margin-bottom: 10px;
        }

        .story-box {
            font-size: 1.06rem;
            line-height: 1.72;
            color: var(--text);
            background: rgba(255, 255, 255, 0.025);
            border-left: 3px solid var(--gold);
            padding: 16px 20px;
            border-radius: 0 12px 12px 0;
            margin-bottom: 22px;
        }

        .choices-list {
            display: flex;
            flex-direction: column;
            gap: 12px;
        }

        .choice-btn {
            background: var(--bg-elevated);
            border: 1px solid var(--border);
            border-radius: 12px;
            padding: 15px 18px;
            color: var(--text);
            font-size: 1rem;
            line-height: 1.48;
            text-align: left;
            cursor: pointer;
            transition: all 0.2s ease;
            display: flex;
            gap: 12px;
            align-items: flex-start;
        }

        .choice-key {
            background: rgba(230, 184, 92, 0.16);
            color: var(--gold-bright);
            border: 1px solid var(--border);
            border-radius: 7px;
            padding: 2px 8px;
            font-size: 0.82rem;
            font-weight: 800;
            flex-shrink: 0;
            margin-top: 2px;
        }

        .choice-btn:hover {
            border-color: var(--gold-bright);
            background: rgba(230, 184, 92, 0.12);
            transform: translateX(4px);
        }

        .feedback-box {
            background: rgba(230, 184, 92, 0.09);
            border: 1px solid var(--gold);
            border-radius: 14px;
            padding: 20px;
            margin-bottom: 18px;
        }

        .feedback-ref {
            font-size: 0.86rem;
            font-weight: 700;
            color: var(--gold-bright);
            margin-bottom: 8px;
        }

        .feedback-deltas {
            display: flex;
            flex-wrap: wrap;
            gap: 8px;
            margin-bottom: 12px;
        }

        .delta-chip {
            font-size: 0.85rem;
            font-weight: 700;
            padding: 4px 10px;
            border-radius: 8px;
            background: rgba(255, 255, 255, 0.04);
            border: 1px solid var(--border);
            color: var(--sand);
        }

        .delta-chip.pos {
            color: var(--positive);
            border-color: rgba(116, 214, 128, 0.45);
            background: rgba(116, 214, 128, 0.09);
        }

        .delta-chip.neg {
            color: #ff8b87;
            border-color: rgba(217, 83, 79, 0.45);
            background: rgba(217, 83, 79, 0.1);
        }

        .feedback-note {
            margin: 0;
            line-height: 1.65;
            color: var(--text);
        }

        .shortcut-hint {
            font-size: 0.82rem;
            color: var(--text-muted);
        }

        .secondary-row {
            margin-top: 16px;
            display: flex;
            flex-wrap: wrap;
            gap: 10px;
            justify-content: space-between;
            align-items: center;
        }

        .link-btn {
            background: none;
            border: none;
            color: var(--text-muted);
            font-size: 0.92rem;
            cursor: pointer;
            text-decoration: underline;
            padding: 4px 0;
        }

        .link-btn:hover {
            color: var(--gold-bright);
        }

        .ending-card {
            background: var(--bg-elevated);
            border: 1px solid var(--border);
            border-radius: 16px;
            padding: 24px;
            margin-bottom: 20px;
        }

        .ending-tag {
            display: inline-block;
            font-size: 0.8rem;
            text-transform: uppercase;
            letter-spacing: 1px;
            color: var(--gold);
            margin-bottom: 6px;
            font-weight: 700;
        }

        .ending-title {
            font-size: 1.5rem;
            color: var(--gold-bright);
            margin: 0 0 10px;
        }

        .ending-text {
            line-height: 1.68;
            color: var(--text);
            margin: 0;
        }

        .run-meta-banner {
            display: flex;
            flex-wrap: wrap;
            justify-content: space-between;
            gap: 10px;
            background: rgba(230, 184, 92, 0.08);
            border: 1px solid var(--border);
            border-radius: 12px;
            padding: 12px 16px;
            margin-bottom: 20px;
            font-size: 0.92rem;
            color: var(--sand);
            font-weight: 600;
        }

        .summary-box {
            background: var(--bg-elevated);
            border: 1px solid var(--border);
            border-radius: 14px;
            padding: 20px;
            margin-bottom: 22px;
        }

        .weak-box {
            border-color: rgba(217, 83, 79, 0.45);
            background: rgba(217, 83, 79, 0.06);
        }

        .summary-heading {
            font-size: 0.95rem;
            font-weight: 700;
            color: var(--gold);
            margin: 0 0 14px;
            text-transform: uppercase;
            letter-spacing: 0.7px;
        }

        .history-list {
            list-style: none;
            padding: 0;
            margin: 0;
            display: flex;
            flex-direction: column;
            gap: 10px;
        }

        .history-item {
            font-size: 0.92rem;
            line-height: 1.5;
            color: var(--text-muted);
            border-bottom: 1px solid rgba(230, 184, 92, 0.12);
            padding-bottom: 9px;
        }

        .history-item strong {
            color: var(--text);
        }

        .copy-status {
            text-align: center;
            font-size: 0.88rem;
            color: var(--gold-bright);
            margin-bottom: 10px;
            min-height: 1.2em;
        }

        .hidden {
            display: none;
        }
    </style>
</head>
<body>

<div class="container">
    <div class="top-bar">
        <div class="subtitle-top" id="ui-top-ref">Genezis 37 &bull; 39–50</div>
        <div class="top-controls">
            <button type="button" id="btn-sound" class="icon-btn active" onclick="toggleSound()">Zvuk: ON</button>
            <div class="lang-switch">
                <button type="button" id="lang-sk" class="lang-btn active" onclick="setLanguage('sk')">SK</button>
                <button type="button" id="lang-en" class="lang-btn" onclick="setLanguage('en')">EN</button>
            </div>
        </div>
    </div>

    <!-- LOBBY SHELL -->
    <div id="lobby-shell">
        <h1 id="ui-title">Jozef: Cesta z jamy na trón</h1>
        <p id="ui-lead" class="lead">
            Vitaj v lobby. Prejdi 10 obmenených situácií z kapitol o Jozefovi, preskúmaj pixelovanú mapu vo Free Play, prečítaj si skrátené kapitoly alebo si otestuj prehľad v skúšobnej písomke.
        </p>

        <div class="lobby-nav">
            <button type="button" id="tab-lobby" class="nav-tab-btn active" onclick="switchLobbyTab('lobby')">Lobby</button>
            <button type="button" id="tab-freeplay" class="nav-tab-btn" onclick="switchLobbyTab('freeplay')">Free Play (Mapa)</button>
            <button type="button" id="tab-chapters" class="nav-tab-btn" onclick="switchLobbyTab('chapters')">Prečítať skrátené kapitoly</button>
            <button type="button" id="tab-exam" class="nav-tab-btn" onclick="switchLobbyTab('exam')">Skúšobná písomka</button>
        </div>

        <!-- TAB 1: LOBBY -->
        <div id="lobby-main-view">
            <div class="save-banner">
                <span id="save-summary-text">Najlepšie skóre: 0 • Odomknuté konce: 0 / 5</span>
                <button type="button" id="btn-reset-save" class="link-btn" onclick="resetSavedProgress()">Vymazať uložený postup</button>
            </div>

            <div id="endings-guide-grid" class="endings-guide-grid"></div>

            <div class="audio-panel">
                <div class="audio-header">
                    <div id="ui-audio-title" class="audio-title">Pred hraním si vypočuj text</div>
                    <div class="audio-controls">
                        <button type="button" id="ui-btn-listen" class="btn-audio" onclick="playSummarySpeech()">Vypočuť text</button>
                        <button type="button" id="ui-btn-stop" class="btn-audio" onclick="stopSpeech()">Zastaviť</button>
                    </div>
                </div>
                <p id="summary-text" class="brief-text"></p>
                <div id="audio-status" class="audio-status"></div>
            </div>

            <div class="stats-guide">
                <div class="guide-pill">
                    <strong id="guide-w-title">Múdrosť</strong>
                    <span id="guide-w-desc">Rozvaha, výklad snov, obozretnosť a cit pre situáciu.</span>
                </div>
                <div class="guide-pill">
                    <strong id="guide-f-title">Viera</strong>
                    <span id="guide-f-desc">Dôvera, vernosť svedomiu a schopnosť odpustiť.</span>
                </div>
                <div class="guide-pill">
                    <strong id="guide-r-title">Správa Egypta</strong>
                    <span id="guide-r-desc">Poriadok v dome a štáte, zásoby na hladomor a autorita.</span>
                </div>
            </div>

            <div class="mode-grid">
                <div class="mode-card active" data-mode="balanced" onclick="selectMode('balanced', this)">
                    <div id="mode-balanced-title" class="mode-title">Zlatý stred</div>
                    <div id="mode-balanced-desc" class="mode-desc">Štandardný štart (Múdrosť 10, Viera 10, Správa 10).</div>
                </div>
                <div class="mode-card" data-mode="wise" onclick="selectMode('wise', this)">
                    <div id="mode-wise-title" class="mode-title">Radca faraóna</div>
                    <div id="mode-wise-desc" class="mode-desc">Vyššia múdrosť na štarte (Múdrosť 20, Viera 10, Správa 12).</div>
                </div>
                <div class="mode-card" data-mode="hard" onclick="selectMode('hard', this)">
                    <div id="mode-hard-title" class="mode-title">Tvrdá skúška</div>
                    <div id="mode-hard-desc" class="mode-desc">Náročnejší začiatok (Múdrosť 5, Viera 5, Správa 5).</div>
                </div>
                <div class="mode-card" data-mode="timed" onclick="selectMode('timed', this)">
                    <div id="mode-timed-title" class="mode-title">Rýchly dvor faraóna</div>
                    <div id="mode-timed-desc" class="mode-desc">15 sekúnd na každú otázku – rozhoduj sa pod tlakom času.</div>
                </div>
            </div>

            <div class="server-board-box">
                <div id="ui-server-board-title" class="server-board-title">Posledné výsledky na serveri</div>
                <ul id="server-runs-list" class="server-runs-list"></ul>
            </div>

            <button type="button" id="ui-btn-start" class="btn-primary" onclick="startGame('story')">Vstúpiť do príbehu</button>
        </div>

        <!-- TAB 2: FREE PLAY PIXEL MAP -->
        <div id="lobby-freeplay-view" class="hidden">
            <div id="char-picker-grid" class="char-picker-grid"></div>

            <div class="freeplay-stage">
                <div class="freeplay-hud">
                    <span id="fp-active-char-badge" class="chapter-tag">Postava: Jozef</span>
                    <span id="fp-move-hint" class="shortcut-hint">Pohyb: Šípky / WASD alebo klik na miesto na mape</span>
                </div>

                <div class="pixel-canvas-wrap">
                    <canvas id="pixel-map" width="320" height="176" onclick="handleCanvasClick(event)"></canvas>
                </div>

                <div class="dpad-controls">
                    <div class="dpad-buttons">
                        <button type="button" class="dpad-btn" onclick="stepPlayer(0, -1)">▲</button>
                        <button type="button" class="dpad-btn" onclick="stepPlayer(-1, 0)">◀</button>
                        <button type="button" class="dpad-btn" onclick="stepPlayer(0, 1)">▼</button>
                        <button type="button" class="dpad-btn" onclick="stepPlayer(1, 0)">▶</button>
                    </div>
                    <button type="button" id="ui-btn-read-loc" class="btn-audio" onclick="readCurrentLocation()">Vypočuť miesto</button>
                </div>
            </div>

            <div id="location-info-card" class="location-info-card">
                <h3 id="fp-loc-title" class="location-title"></h3>
                <p id="fp-loc-desc" class="location-desc"></p>
                <p id="fp-loc-char-note" class="location-char-note"></p>
            </div>
        </div>

        <!-- TAB 3: SKRÁTENÉ KAPITOLY -->
        <div id="lobby-chapters-view" class="hidden">
            <div class="chapters-toolbar">
                <div class="audio-controls">
                    <button type="button" id="ui-btn-play-all" class="btn-audio" onclick="playAllChapters()">Prehrať celý príbeh</button>
                    <button type="button" id="ui-btn-stop-all" class="btn-audio" onclick="stopSpeech()">Zastaviť čítanie</button>
                </div>
                <span id="chapters-read-status" class="audio-status" style="margin-top: 0;"></span>
            </div>
            <div id="chapters-list" class="chapters-list"></div>
            <button type="button" id="ui-btn-start-from-chapters" class="btn-primary" onclick="startGame('story')">Prejsť na hru</button>
        </div>

        <!-- TAB 4: SKÚŠOBNÁ PÍSOMKA -->
        <div id="lobby-exam-view" class="hidden">
            <div class="exam-info-box">
                <h3 id="exam-info-title" class="exam-info-title">Skúšobná písomka z kapitol o Jozefovi (60 s na otázku)</h3>
                <p id="exam-info-desc" class="exam-info-text">
                    Klasická testová písomka z kapitol Genezis 37 a 39–50. Na každú otázku máš 60 sekúnd, poradie odpovedí sa vždy náhodne premieša a na konci uvidíš úspešnosť, známku a prehľad otázok na zopakovanie.
                </p>
            </div>
            <button type="button" id="ui-btn-start-exam" class="btn-primary" onclick="startGame('exam')">Spustiť skúšobnú písomku</button>
        </div>
    </div>

    <!-- HRA / PÍSOMKA -->
    <div id="game-screen" class="hidden">
        <div class="hud-top">
            <span id="chapter-badge" class="chapter-tag">Kapitola</span>
            <div class="hud-right">
                <span id="timer-badge" class="timer-badge hidden">60s</span>
                <span id="step-text" class="step-counter">Otázka 1 / 10</span>
            </div>
        </div>

        <div class="progress-track">
            <div id="progress-bar" class="progress-fill"></div>
        </div>

        <div id="stats-bar-game" class="stats-bar">
            <div class="stat-box">
                <div id="lbl-wisdom" class="stat-label">Múdrosť</div>
                <div id="stat-wisdom" class="stat-number">10</div>
            </div>
            <div class="stat-box">
                <div id="lbl-faith" class="stat-label">Viera</div>
                <div id="stat-faith" class="stat-number">10</div>
            </div>
            <div class="stat-box">
                <div id="lbl-rule" class="stat-label">Správa Egypta</div>
                <div id="stat-rule" class="stat-number">10</div>
            </div>
        </div>

        <div id="question-heading" class="question-title">Otázka</div>
        <div id="story-text" class="story-box"></div>
        <div id="choices-box" class="choices-list"></div>

        <div id="feedback-panel" class="feedback-box hidden">
            <div id="feedback-ref" class="feedback-ref"></div>
            <div id="feedback-deltas" class="feedback-deltas"></div>
            <p id="feedback-note" class="feedback-note"></p>
            <div style="margin-top: 14px;">
                <button type="button" id="ui-btn-next" class="btn-primary" onclick="advanceFromFeedback()">Pokračovať</button>
            </div>
        </div>

        <div class="secondary-row">
            <button type="button" id="ui-btn-lobby" class="link-btn" onclick="backToLobby()">Späť do lobby</button>
            <span id="ui-shortcut-hint" class="shortcut-hint">Klávesy: 1–3 odpoveď • Enter pokračovať</span>
        </div>
    </div>

    <!-- KONIEC -->
    <div id="end-screen" class="hidden">
        <div id="ui-end-top" class="subtitle-top">Záver príbehu</div>
        <div class="ending-card">
            <div id="ending-badge" class="ending-tag">Koniec 1 / 5</div>
            <h2 id="ending-title" class="ending-title"></h2>
            <p id="ending-desc" class="ending-text"></p>
        </div>

        <div class="run-meta-banner">
            <span id="end-mode-label">Režim: Zlatý stred</span>
            <span id="end-total-score">Celkové skóre: 0</span>
        </div>

        <div id="stats-bar-end" class="stats-bar">
            <div class="stat-box">
                <div id="end-lbl-wisdom" class="stat-label">Múdrosť</div>
                <div id="end-wisdom" class="stat-number">0</div>
            </div>
            <div class="stat-box">
                <div id="end-lbl-faith" class="stat-label">Viera</div>
                <div id="end-faith" class="stat-number">0</div>
            </div>
            <div class="stat-box">
                <div id="end-lbl-rule" class="stat-label">Správa Egypta</div>
                <div id="end-rule" class="stat-number">0</div>
            </div>
        </div>

        <div id="weak-spots-box" class="summary-box weak-box hidden">
            <div id="ui-weak-heading" class="summary-heading">Slabšie miesta na zopakovanie</div>
            <ul id="weak-spots-list" class="history-list"></ul>
        </div>

        <div class="summary-box">
            <div id="ui-summary-heading" class="summary-heading">Prehľad tvojich odpovedí</div>
            <ul id="history-list" class="history-list"></ul>
        </div>

        <div id="copy-status" class="copy-status"></div>
        <button type="button" id="ui-btn-copy" class="btn-secondary" onclick="copyResultSummary()">Skopírovať výsledok</button>
        <button type="button" id="ui-btn-restart" class="btn-primary" onclick="restartCurrentSession()">Hrať znova</button>
        <div class="secondary-row">
            <button type="button" id="ui-btn-lobby-end" class="link-btn" onclick="backToLobby()">Späť do lobby</button>
        </div>
    </div>
</div>

<script>
    const STORAGE_KEY = "jozef_game_save_v8";
    const STORY_TIMED_LIMIT = 15;
    const EXAM_TIME_LIMIT = 60;

    const modes = {
        balanced: { wisdom: 10, faith: 10, rule: 10, timed: false },
        wise:     { wisdom: 20, faith: 10, rule: 12, timed: false },
        hard:     { wisdom: 5,  faith: 5,  rule: 5,  timed: false },
        timed:    { wisdom: 10, faith: 10, rule: 10, timed: true  }
    };

    const MAP_LOCATIONS = [
        {
            id: "home",
            x: 52,
            y: 40,
            color: "#e6b85c",
            title: { sk: "Jakubov domov v Kanaáne", en: "Jacob's Home in Canaan" },
            desc: {
                sk: "Rodinný tábor a stany Jakuba. Tu otec daroval Jozefovi pestrý plášť, tu Jozef rozprával svoje sny a neskôr sem prišla správa o údajnej smrti syna aj správa, že v Egypte je obilie.",
                en: "Jacob's family camp and tents. Here Jacob gave Joseph his ornate coat, Joseph shared his dreams, and later word arrived of his supposed death and of grain in Egypt."
            },
            charNotes: {
                joseph: { sk: "Jozef tu vyrastal v otcovej priazni a sníval o budúcich zmenách.", en: "Joseph grew up here in his father's favor and dreamed of what lay ahead." },
                jacob: { sk: "Jakub tu mal Jozefa najradšej a dlho smútil nad jeho stratou.", en: "Jacob cherished Joseph most here and grieved deeply over his loss." },
                brothers: { sk: "Bratia tu cítili rastúcu žiarlivosť a neskôr sa odtiaľ vydali po obilie.", en: "The brothers felt growing jealousy here and later set out from here for grain." }
            }
        },
        {
            id: "dothan",
            x: 118,
            y: 36,
            color: "#d97b54",
            title: { sk: "Pastviny pri Dótane (Jama)", en: "Pastures at Dothan (The Pit)" },
            desc: {
                sk: "Miesto, kde bratia pásli stáda a kam otec poslal Jozefa. Bratia sa proti nemu vzbúrili, hodili ho do prázdnej jamy a predali obchodníkom smerujúcim do Egypta.",
                en: "Where the brothers herded flocks and Jacob sent Joseph. The brothers turned on him, threw him into a pit, and sold him to merchants bound for Egypt."
            },
            charNotes: {
                joseph: { sk: "Kľúčový pád do jamy a začiatok cesty do egyptského otroctva.", en: "The pivotal drop into the pit and the start of the road to Egypt." },
                jacob: { sk: "Jakub sa o tom dozvedel len cez zakrvavený Jozefov plášť.", en: "Jacob learned of it only through Joseph's blood-stained coat." },
                brothers: { sk: "Bratia tu vykonali zradu, ktorú si neskôr vyčítali v Egypte.", en: "The brothers committed the betrayal here that weighed on them later in Egypt." }
            }
        },
        {
            id: "potiphar",
            x: 192,
            y: 84,
            color: "#74d680",
            title: { sk: "Putifarov dom v Egypte", en: "Potiphar's House in Egypt" },
            desc: {
                sk: "Dom vysokého faraónovho hodnostára Putifara. Jozefovi sa darilo, stal sa správcom celého domu, no po odmietnutí Putifarovej ženy bol krivo obvinený a uväznený.",
                en: "The estate of Pharaoh's high official Potiphar. Joseph prospered and managed the household, but after refusing Potiphar's wife he was falsely accused and imprisoned."
            },
            charNotes: {
                joseph: { sk: "Jozef tu preukázal spoľahlivosť aj vernosť svedomiu tvárou v tvár pokušeniu.", en: "Joseph showed both dependability and loyalty to conscience amid temptation." },
                jacob: { sk: "Jakub vtedy veril, že Jozef je už dávno mŕtvy.", en: "Jacob believed at this time that Joseph was already dead." },
                brothers: { sk: "Bratia zatiaľ netušili, že Jozef žije v egyptskej domácnosti.", en: "The brothers had no idea Joseph was alive in an Egyptian household." }
            }
        },
        {
            id: "prison_court",
            x: 256,
            y: 54,
            color: "#ffd37a",
            title: { sk: "Väzenie a faraónov dvor", en: "Royal Prison & Pharaoh's Court" },
            desc: {
                sk: "Vo väzení Jozef správne vyložil sny čašníka a pekára. Po dvoch rokoch predviedli Jozefa pred faraóna, vyložil jeho sny o kravách a klasoch a stal sa správcom celého Egypta.",
                en: "In prison Joseph interpreted the cupbearer's and baker's dreams. Two years later he stood before Pharaoh, interpreted the dreams of cows and grain, and became ruler over Egypt."
            },
            charNotes: {
                joseph: { sk: "Najvýraznejší obrat Jozefovho života – z väzenia priamo k moci v Egypte.", en: "The sharpest turn in Joseph's life – from prison straight to authority in Egypt." },
                jacob: { sk: "Jakub neskôr prišiel do Egypta a opäť objal Jozefa.", en: "Jacob later traveled to Egypt and embraced Joseph once more." },
                brothers: { sk: "Bratia sa neskôr poklonili pred týmto mocným správcom Egypta.", en: "The brothers later bowed down before this powerful ruler of Egypt." }
            }
        },
        {
            id: "granaries",
            x: 242,
            y: 132,
            color: "#8ab6ff",
            title: { sk: "Sýpky a cesta hladomoru", en: "Granaries & The Famine Route" },
            desc: {
                sk: "Sýpky plné obilia zo siedmich úrodných rokov, ktoré zachránili ľudí počas siedmich rokov hladomoru. Sem prišli bratia po obilie a prebehla skúška so strieborným pohárom a Júdovou obetou.",
                en: "Granaries stocked during seven plenty years that sustained people through seven famine years. The brothers came here for grain, leading to the silver cup test and Judah's plea."
            },
            charNotes: {
                joseph: { sk: "Jozef tu spravoval zásoby, preveril bratov a napokon im odpustil.", en: "Joseph managed grain reserves here, tested his brothers, and forgave them." },
                jacob: { sk: "Jakub poslal synov po obilie a napokon sa presťahoval do Egypta.", en: "Jacob sent his sons for grain and eventually moved his household to Egypt." },
                brothers: { sk: "Bratia tu zažili stretnutie so správcom, Júda ponúkol seba a nastalo zmierenie.", en: "The brothers faced the governor here, Judah offered himself, and reconciliation followed." }
            }
        }
    ];

    const CHARACTERS = {
        joseph: {
            id: "joseph",
            color: "#f2ebd9",
            hairColor: "#4a2c18",
            skinColor: "#e6b38a",
            legColor: "#2d3a4b",
            hasCoat: true,
            startX: 56,
            startY: 44,
            name: { sk: "Jozef", en: "Joseph" },
            momentTitle: { sk: "Najvýznamnejší moment", en: "Defining Moment" },
            momentText: {
                sk: "Výklad faraónových snov a odpustenie bratom v Egypte – keď z väzenia vystúpil na správcu a zmenil rodinnú zradu na záchranu.",
                en: "Interpreting Pharaoh's dreams and forgiving his brothers in Egypt – rising from prison to governor and turning family betrayal into survival."
            }
        },
        jacob: {
            id: "jacob",
            color: "#9e7b56",
            hairColor: "#cfc7ba",
            skinColor: "#dfb088",
            legColor: "#3b3229",
            hasCoat: false,
            startX: 48,
            startY: 48,
            name: { sk: "Jakub", en: "Jacob" },
            momentTitle: { sk: "Najvýznamnejší moment", en: "Defining Moment" },
            momentText: {
                sk: "Keď v starobe zistil, že jeho milovaný Jozef žije a je správcom Egypta, a znova ho objal pred odchodom rodiny do Egypta.",
                en: "Discovering in his old age that beloved Joseph was alive and ruling Egypt, and embracing him again before the family settled in Egypt."
            }
        },
        brothers: {
            id: "brothers",
            color: "#b85d3b",
            hairColor: "#3b2314",
            skinColor: "#dda87e",
            legColor: "#2c2824",
            hasCoat: false,
            startX: 112,
            startY: 44,
            name: { sk: "Bratia", en: "The Brothers" },
            momentTitle: { sk: "Najvýznamnejší moment", en: "Defining Moment" },
            momentText: {
                sk: "Júdova obeta namiesto Benjamína v Egypte – keď bratia ukázali úprimnú zmenu a starosť o otca namiesto niekdajšej žiarlivosti.",
                en: "Judah offering himself in Benjamin's place in Egypt – showing genuine change and care for their father instead of past jealousy."
            }
        }
    };

    const i18n = {
        sk: {
            topRef: "Genezis 37 • 39–50",
            title: "Jozef: Cesta z jamy na trón",
            lead: "Vitaj v lobby. Prejdi 10 obmenených situácií z kapitol o Jozefovi, preskúmaj pixelovanú mapu vo Free Play, prečítaj si skrátené kapitoly alebo si otestuj prehľad v skúšobnej písomke.",
            tabLobby: "Lobby",
            tabFreeplay: "Free Play (Mapa)",
            tabChapters: "Prečítať skrátené kapitoly",
            tabExam: "Skúšobná písomka",
            fpCharPrefix: "Postava",
            fpMoveHint: "Pohyb: Šípky / WASD alebo klik na miesto na mape",
            btnReadLoc: "Vypočuť miesto",
            btnListenChapter: "Vypočuť kapitolu",
            btnStopChapter: "Zastaviť",
            btnPlayAll: "Prehrať celý príbeh",
            btnStopAll: "Zastaviť čítanie",
            btnStartFromChapters: "Prejsť na hru",
            serverBoardTitle: "Posledné výsledky na serveri",
            serverBoardEmpty: "Zatiaľ nie sú uložené žiadne výsledky na serveri.",
            serverBoardItem: (item) => `${item.ending_title} (${item.mode}) — ${item.total_score} b.`,
            examInfoTitle: "Skúšobná písomka z kapitol o Jozefovi (60 s na otázku)",
            examInfoDesc: "Klasická testová písomka z kapitol Genezis 37 a 39–50. Na každú otázku máš 60 sekúnd, poradie odpovedí sa vždy náhodne premieša a na konci uvidíš úspešnosť, známku a prehľad otázok na zopakovanie.",
            btnStartExam: "Spustiť skúšobnú písomku",
            examModeLabel: "Písomka Jozef (60 s / otázka)",
            examEndTop: "Výsledok skúšobnej písomky",
            examScoreSummary: (pct, correctCount, totalCount) => `Správne odpovede: ${correctCount}/${totalCount} (${pct}%)`,
            examAccuracyLabel: (pct, correctCount, totalCount) => `Úspešnosť: ${pct}% (${correctCount}/${totalCount} správne)`,
            weakHeading: "Otázky na zopakovanie",
            recommendedChoicePrefix: "Správna odpoveď",
            correctBadge: "Správne",
            incorrectBadge: "Nesprávne",
            examGrades: [
                { minPct: 85, grade: "Výborný (1)", title: "Výborný prehľad v kapitolách o Jozefovi", desc: "S istotou si odpovedal na väčšinu otázok z Genezis 37 a 39–50." },
                { minPct: 65, grade: "Chválitebný (2)", title: "Dobrá znalosť Jozefovho príbehu", desc: "Väčšinu otázok si zvládol správne; pozri si otázky na zopakovanie." },
                { minPct: 45, grade: "Dobrý (3)", title: "Pevný základ, priestor na zlepšenie", desc: "Hlavné udalosti poznáš, oplatí sa ešte prejsť detaily z kapitol." },
                { minPct: 0, grade: "Potrebuje zopakovanie", title: "Oplatí sa zopakovať kapitoly o Jozefovi", desc: "Prečítaj si skrátené kapitoly alebo zopakuj hlavné body a vyskúšaj písomku znova." }
            ],
            guideWTitle: "Múdrosť",
            guideWDesc: "Rozvaha, výklad snov, obozretnosť a cit pre situáciu.",
            guideFTitle: "Viera",
            guideFDesc: "Dôvera, vernosť svedomiu a schopnosť odpustiť.",
            guideRTitle: "Správa Egypta",
            guideRDesc: "Poriadok v dome a štáte, zásoby na hladomor a autorita.",
            unlockedBadge: "Odomknuté",
            lockedBadge: "Neodomknuté",
            audioTitle: "Pred hraním si vypočuj text",
            btnListen: "Vypočuť text",
            btnStop: "Zastaviť",
            summaryText: "Bratia žiarlia na Jozefa pre otcovu priazeň a sny, hodia ho do jamy a predajú do Egypta. Tam ho neprávom uväznia, no on vyloží sny spoluväzňom aj faraónovi. Faraón ho urobí správcom Egypta, kde počas hladomoru preverí prichádzajúcich bratov a napokon im odpustí, aby zachránil celú rodinu.",
            audioIdle: "Klikni na „Vypočuť text“ pri úvode, mieste alebo pri ktorejkoľvek kapitole.",
            audioSpeaking: "Čítam text...",
            audioChapterSpeaking: (title) => `Čítam: ${title}...`,
            audioAllChaptersDone: "Celý príbeh kapitol bol prečítaný.",
            audioDone: "Čítanie dokončené.",
            audioStopped: "Čítanie zastavené.",
            audioUnsupported: "Tvoj prehliadač nepodporuje hlasové čítanie – prečítaj si text vyššie.",
            audioError: "Nepodarilo sa spustiť hlasové čítanie.",
            modeBalancedTitle: "Zlatý stred",
            modeBalancedDesc: "Štandardný štart (Múdrosť 10, Viera 10, Správa 10).",
            modeWiseTitle: "Radca faraóna",
            modeWiseDesc: "Vyššia múdrosť na štarte (Múdrosť 20, Viera 10, Správa 12).",
            modeHardTitle: "Tvrdá skúška",
            modeHardDesc: "Náročnejší začiatok (Múdrosť 5, Viera 5, Správa 5).",
            modeTimedTitle: "Rýchly dvor faraóna",
            modeTimedDesc: "15 sekúnd na každú otázku – rozhoduj sa pod tlakom času.",
            btnStart: "Vstúpiť do príbehu",
            stepFormat: (cur, total) => `Otázka ${cur} / ${total}`,
            lblWisdom: "Múdrosť",
            lblFaith: "Viera",
            lblRule: "Správa Egypta",
            noChangeLabel: "Bez zmeny",
            btnNext: "Pokračovať",
            btnFinish: "Zobraziť výsledok",
            btnLobby: "Späť do lobby",
            shortcutHint: "Klávesy: 1–3 odpoveď • Enter pokračovať",
            endTop: "Záver príbehu",
            modePrefix: "Režim",
            totalScorePrefix: "Celkové skóre",
            summaryHeading: "Prehľad tvojich odpovedí",
            btnCopy: "Skopírovať výsledok",
            copiedMsg: "Výsledok bol skopírovaný do schránky.",
            copyFallbackMsg: "Nepodarilo sa automaticky skopírovať výsledok.",
            btnRestart: "Hrať znova",
            btnLobbyEnd: "Späť do lobby",
            soundOn: "Zvuk: ON",
            soundOff: "Zvuk: OFF",
            saveFormat: (bestScore, unlockedCount, totalEndings) =>
                `Najlepšie skóre: ${bestScore} • Odomknuté konce: ${unlockedCount} / ${totalEndings}`,
            btnResetSave: "Vymazať uložený postup",
            timeoutChoiceText: "Vypršal čas – nestihol si odpovedať v časovom limite.",
            timeoutRef: "Časový limit",
            timeoutNote: "Čas na túto otázku vypršal predtým, než si zvolil odpoveď.",
            speechLang: "sk-SK",
            shortChapters: [
                {
                    pill: "Kapitola 37",
                    title: "Genezis 37: Zrada v rodine a cesta do otroctva",
                    paragraphs: [
                        "Jakub má Jozefa zo všetkých synov najradšej, keďže sa mu narodil v starobe, a daruje mu vzácny pestrý plášť. Starší bratia preto cítia rastúcu žiarlivosť a nevraživosť, ktorú ešte prehĺbia Jozefove sny o tom, že sa mu raz poklonia jeho snopy aj hviezdy.",
                        "Keď Jozef príde za bratmi na pastviny pri Dótane, bratia sa proti nemu spoja, strhnú z neho plášť, hodia ho do prázdnej jamy a napokon ho predajú prechádzajúcim obchodníkom smerujúcim do Egypta. Otcovi Jakubovi potom namočia Jozefov plášť do kozlej krvi a dajú mu uveriť, že ho zožrala divá zver."
                    ]
                },
                {
                    pill: "Kapitoly 39–40",
                    title: "Genezis 39–40: Skúšky v Egypte a snové veštenie vo väzení",
                    paragraphs: [
                        "V Egypte Jozefa kúpil Putifar, vysoký faraónov hodnostár, a pretože Jozefovi sa darilo v každej úlohe, zveril mu správu celého domu. Keď ho však Putifarova manželka neúspešne zvádza a on odmietne, falošne ho obviní a Jozef končí v kráľovskom väzení.",
                        "Ani za mrežami sa však nevzdáva, získa si dôveru veliteľa väznice a pomáha spoluväzňom – faraónovmu čašníkovi a pekárovi – keď im správne vyloží ich znepokojujúce sny. Čašník sa po prepustení vráti na dvor, no na Jozefa na celé dva roky zabudne."
                    ]
                },
                {
                    pill: "Kapitola 41",
                    title: "Genezis 41: Faraónove sny a vzostup na správcu Egypta",
                    paragraphs: [
                        "Po dvoch rokoch má samotný faraón dva záhadné sny o siedmich tučných kravách, ktoré pohltí sedem vychudnutých kráv, a o siedmich plných klasoch, ktoré spáli suchý východný vietor. Keď si čašník konečne spomenie na Jozefa, predvedú ho pred faraóna a Jozef vysvetlí, že múdrosť pochádza od Boha: Egypt čaká sedem rokov mimoriadnej úrody, po ktorých príde sedem rokov ťažkého hladomoru.",
                        "Zároveň faraónovi poradí, aby vymenoval múdreho správcu na ukladanie zásob obilia do sýpok. Faraón ohromený jeho rozvahou a prehľadom ustanoví Jozefa za druhého najmocnejšieho muža v celom Egypte."
                    ]
                },
                {
                    pill: "Kapitoly 42–44",
                    title: "Genezis 42–44: Hladomor, návrat bratov a náročná skúška",
                    paragraphs: [
                        "Keď hladomor zasiahne Egypt aj okolité krajiny vrátane Kanaánu, otec Jakub pošle svojich synov nakúpiť obilie do Egypta. Bratia predstúpia pred mocného egyptského správcu, nespoznajú v ňom Jozefa a poklonia sa mu až po zem, čím sa naplnia jeho dávne sny.",
                        "Jozef sa rozhodne preveriť, či sa bratia zmenili a či im naozaj záleží na rodine: správa sa prísne, žiada, aby priviedli najmladšieho brata Benjamína, a pri druhom príchode dá do Benjamínovho vreca ukryť svoj strieborný pohár, aby otestoval ich reakciu."
                    ]
                },
                {
                    pill: "Kapitoly 45–50",
                    title: "Genezis 45–50: Obeta Júdu, odpustenie a záchrana celého rodu",
                    paragraphs: [
                        "Keď sa strieborný pohár nájde pri Benjamínovi a hrozí mu otroctvo, Júda predstúpi a ponúkne sa ako otrok namiesto neho, aby smrť chlapca nezlomila srdce ich zostarnutému otcovi. Vtedy Jozef vidí úprimné pokánie a obetu svojich bratov, neudrží emócie a odhalí im svoju pravú totožnosť.",
                        "Upokojuje ich, že ich niekdajšie zlé úmysly sa napokon obrátili na záchranu mnohých životov, pozve celú rodinu do bezpečia v Egypte a aj po Jakubovej smrti zostáva bratom oporou a odpúšťajúcim zmieriteľom."
                    ]
                }
            ],
            questions: [
                {
                    chapter: "Genezis 37 • Otázka 1",
                    question: "Po tom, čo si vyrozprával sny o snopoch a nebeských telesách, bratia ťa podozrievajú z túžby vládnuť. Ako na to zareaguješ?",
                    story: "V dome v Kanaáne cítíš, že bratia sa na teba pozerajú s čoraz väčšou nedôverou a otec si všíma ich napätie.",
                    choices: [
                        { text: "Dodáš, že kým sa sny nenaplnia, nech ťa berú ako najmladšieho člena rodiny, nie ako panovníka.", wisdom: 9, faith: 6, rule: 0, ref: "Genezis 37, 5–11", note: "Uznanie súčasného postavenia v rodine zmierňuje okamžitý výbuch, hoci napätie pretrváva." },
                        { text: "Zopakuješ sny ešte dôraznejšie, aby si dokázal, že majú pravdu.", wisdom: -5, faith: 2, rule: 0, ref: "Genezis 37, 8–10", note: "Ďalšie zdôrazňovanie snov iba prehlbuje odpor starších bratov." },
                        { text: "Odídeš bokom a necháš otca, nech to v dome posúdi sám.", wisdom: 6, faith: 7, rule: 0, ref: "Genezis 37, 10–11", note: "Snažíš sa nezasahovať do hádky a nechať veci dozrieť." }
                    ]
                },
                {
                    chapter: "Genezis 37 • Otázka 2",
                    question: "Bratia ti strhli pestrý plášť a spúšťajú ťa do prázdnej cisterny. Aký bude tvoj prvý vnútorný krok?",
                    story: "Na pastvinách pri Dótane zmizla otcova ochrana a nad hlavou máš len otvor do jamy.",
                    choices: [
                        { text: "Spoľahneš sa na Boha, že ťa v tejto tme nenechá napospas osudu.", wisdom: 6, faith: 13, rule: 0, ref: "Genezis 37, 23–28", note: "Dôvera v pomoc zhora ti dáva vnútornú oporu aj v bezvýchodiskovej situácii." },
                        { text: "Snažíš sa zapamätať si tváre a hlasy všetkých, kto sa na tom podieľal, kvôli budúcemu účtovaniu.", wisdom: 3, faith: -6, rule: 0, ref: "Genezis 37, 24–28", note: "Pamäť na krivdu ti ostane, no živenie zášti ťa vnútorne zaťažuje." },
                        { text: "Hľadáš v jame oporu pre nohy a sleduješ, kam mieria karavány na obzore.", wisdom: 9, faith: 5, rule: 2, ref: "Genezis 37, 25–28", note: "Praktická pozornosť ti pomáha lepšie vnímať, čo sa deje v okolí." }
                    ]
                },
                {
                    chapter: "Genezis 39 • Otázka 3",
                    question: "Putifar ti zveril správu celého svojho domu. Ako nastavíš chod domácnosti a majetku?",
                    story: "Všetko, čo robíš v Putifarovej domácnosti, napreduje a pán ti necháva voľnú ruku pri riadení chodu domu.",
                    choices: [
                        { text: "Zavedieš prehľadný poriadok, spoľahlivú evidenciu a poctivú prácu bez podvádzania.", wisdom: 11, faith: 9, rule: 11, ref: "Genezis 39, 4–6", note: "Poriadok a poctivosť upevňujú tvoje postavenie správcu." },
                        { text: "Budeš prísny len navonok a hlavne sa postaráš o vlastné zásoby.", wisdom: 3, faith: -4, rule: 6, ref: "Genezis 39, 4–6", note: "Majetok pod správou funguje, ale chýba mu úprimná vernosť." },
                        { text: "Necháš veci plynúť samy, aby si na seba príliš neupozorňoval.", wisdom: -4, faith: 0, rule: -5, ref: "Genezis 39, 2–6", note: "Nedbalosť by oslabila dôveru, ktorú ti Putifar preukázal." }
                    ]
                },
                {
                    chapter: "Genezis 39 • Otázka 4",
                    question: "Putifarova žena ťa opakovane pokúša a chytí ťa za plášť. Ako sa zachováš v rozhodujúcej chvíli?",
                    story: "Si v dome sám a tlak na teba vrcholí; ak ustúpiš, stratíš vernosť Bohu aj svojmu pánovi.",
                    choices: [
                        { text: "Okamžite odmietneš a vybehneš von, hoci ti v ruke ostane plášť.", wisdom: 9, faith: 15, rule: 2, ref: "Genezis 39, 11–13", note: "Rozhodný útek chráni tvoje svedomie, aj keď to vedie ku krivému obvineniu." },
                        { text: "Skúsiš ju presvedčiť dlhým rozhovorom v izbe, aby nevznikol rozruch.", wisdom: 2, faith: -5, rule: -2, ref: "Genezis 39, 10–12", note: "Zdržiavanie sa v nebezpečnej blízkosti zvyšuje riziko pasce." },
                        { text: "Ustúpiš, aby si si udržal pokojný život v dome.", wisdom: -10, faith: -12, rule: -6, ref: "Genezis 39, 7–10", note: "Zradil si zverenú dôveru a stratil vnútornú celistvosť." }
                    ]
                },
                {
                    chapter: "Genezis 40 • Otázka 5",
                    question: "Vo väzení ti čašník a pekár vyrozprávajú svoje sny. Po výklade prosíš čašníka, aby si na teba spomenul.",
                    story: "Obaja majú sny, ktoré súvisia s ich osudom na faraónovom dvore, a ty im ich vysvetlíš podľa Božieho vedenia.",
                    choices: [
                        { text: "Vyložíš sny jasne a poctivo a požiadaš čašníka o prihovorenie, keď sa vráti do služby.", wisdom: 10, faith: 11, rule: 5, ref: "Genezis 40, 8–15", note: "Urobil si, čo bolo v tvojich silách; čašník však na sľub načas zabudne." },
                        { text: "Povíš len čašníkovi dobrú správu a pekárovi zatajíš zmysel jeho sna.", wisdom: -3, faith: -4, rule: 0, ref: "Genezis 40, 16–19", note: "Zatajovanie pravdy narúša úprimnosť, s ktorou si pristupoval k výkladu." },
                        { text: "Odmietneš vykladať sny, kým ťa neprepustia z väzenia.", wisdom: -5, faith: -5, rule: -2, ref: "Genezis 40, 6–8", note: "Podmieňovanie pomoci by ťa pripravilo o dôležitú príležitosť." }
                    ]
                },
                {
                    chapter: "Genezis 41 • Otázka 6",
                    question: "Faraón mal dva sny o kravách a klasoch a nikto v Egypte ich nevie vyložiť. Ako podáš ich význam?",
                    story: "Predvolali ťa priamo z väzenia pred panovníka, ktorého sny trápia celú krajinu.",
                    choices: [
                        { text: "Spojíš oba sny do jedného výkladu: príde 7 rokov hojnosti a po nich 7 rokov hladomoru.", wisdom: 13, faith: 13, rule: 11, ref: "Genezis 41, 25–32", note: "Jasne ukážeš, že oba sny majú ten istý zmysel a vyžadujú včasnú prípravu." },
                        { text: "Vyložíš len sny o kravách a sny o klasoch necháš bez vysvetlenia.", wisdom: 2, faith: 2, rule: 2, ref: "Genezis 41, 25–27", note: "Čiastočný výklad by neodpovedal na celú vážnosť faraónovho varovania." },
                        { text: "Povieš faraónovi, že sny netreba riešiť, kým sa neprešetrí tvoje uväznenie.", wisdom: -5, faith: -3, rule: -5, ref: "Genezis 41, 14–16", note: "Odklon od podstaty faraónových snov by oslabil tvoje postavenie." }
                    ]
                },
                {
                    chapter: "Genezis 41 • Otázka 7",
                    question: "Ako správca Egypta organizuješ zber a uskladnenie obilia počas siedmich úrodných rokov?",
                    story: "Faraón ti zveril správu krajiny a čaká, ako pripravíš Egypt na nadchádzajúci hladomor.",
                    choices: [
                        { text: "Vybuduješ mestské sýpky a sústredíš do nich obilie z úrodných rokov pre čas núdze.", wisdom: 14, faith: 8, rule: 16, ref: "Genezis 41, 46–49", note: "Systematické ukladanie obilia zachráni Egypt aj okolité krajiny pred hladom." },
                        { text: "Rozdáš všetku úrodu hneď počas dobrých rokov, aby bol ľud spokojný dnes.", wisdom: -12, faith: -4, rule: -14, ref: "Genezis 41, 47–57", note: "Bez zásob by krajina v rokoch hladomoru čelila ťažkému nedostatku." },
                        { text: "Sústredíš obilie len do hlavného mesta a na ostatné oblasti nebudeš brať ohľad.", wisdom: 3, faith: -4, rule: 6, ref: "Genezis 41, 48", note: "Nerovnomerná príprava by zhoršila situáciu v ďalších častiach krajiny." }
                    ]
                },
                {
                    chapter: "Genezis 42–43 • Otázka 8",
                    question: "Bratia prišli do Egypta po obilie, no chýba najmladší Benjamín. Ako ich preveríš?",
                    story: "Poklonili sa ti ako egyptskému správcovi a ty chceš vedieť, ako sa správajú k rodine a k najmladšiemu bratovi.",
                    choices: [
                        { text: "Požiadaš, aby nabudúce priviedli Benjamína, a zatiaľ si preveríš ich pravdivosť a zásoby.", wisdom: 11, faith: 7, rule: 10, ref: "Genezis 42, 15–20", note: "Skúška ukáže, či bratia dodržia slovo a či ochránia Benjamína." },
                        { text: "Hneď im dáš obilie a bez akýchkoľvek otázok ich pošleš domov.", wisdom: 1, faith: 8, rule: 2, ref: "Genezis 42, 7–14", note: "Rýchle vybavenie pomôže s obilím, ale neoverí zmenu ich prístupu." },
                        { text: "Odmietneš im predať akékoľvek obilie pre dávnu zradu v Dótane.", wisdom: -8, faith: -9, rule: -6, ref: "Genezis 42, 21–24", note: "Odmietnutie pomoci by ublížilo aj nevinným ľuďom a otcovi doma." }
                    ]
                },
                {
                    chapter: "Genezis 44 • Otázka 9",
                    question: "Strieborný pohár sa našiel v Benjamínovom vreci a Júda prosí za otca a chlapca. Čo urobíš?",
                    story: "Júda pred tebou otvorene hovorí o tom, ako by strata Benjamína zničila vášho otca.",
                    choices: [
                        { text: "Odpustíš skúšku, prepustíš bratov zo zovretia a odhalíš im, že si Jozef.", wisdom: 12, faith: 15, rule: 8, ref: "Genezis 44, 33–34; 45, 1–4", note: "Júdova obeta pre otca je kľúčovým dôkazom zmeny – nastáva odhalenie a zmierenie." },
                        { text: "Ponecháš Benjamína v službe a ostatných bratov pošleš preč.", wisdom: -4, faith: -6, rule: 3, ref: "Genezis 44, 17", note: "Oddelenie Benjamína by prinieslo presne tú bolesť, ktorej chcel Júda zabrániť." },
                        { text: "Predĺžiš skúšku o ďalší rok, kým opäť neprídu.", wisdom: -3, faith: -4, rule: 2, ref: "Genezis 44, 16–34", note: "Zbytočné naťahovanie skúšky by len predĺžilo napätie v rodine." }
                    ]
                },
                {
                    chapter: "Genezis 45–50 • Otázka 10",
                    question: "Po príchode rodiny do Egypta a neskôr po Jakubovej smrti bratia prosia o odpustenie. Aké je tvoje slovo?",
                    story: "Celý rod našiel útočisko v Egypte, no bratia stále cítia tiahu minulosti.",
                    choices: [
                        { text: "Potvrdíš im odpustenie a ukážeš, že Boh dokáže obrátiť aj zlé plány na záchranu.", wisdom: 14, faith: 16, rule: 12, ref: "Genezis 45, 5–8; 50, 19–21", note: "Úprimné odpustenie a pokojné slovo prinášajú rodine istotu a zmierenie." },
                        { text: "Prijmeš ich do krajiny, ale pripomenieš im, že o všetkom rozhoduješ len ty.", wisdom: 4, faith: 2, rule: 9, ref: "Genezis 50, 18–20", note: "Moc ostáva v tvojich rukách, no chýba hlbšie zmierenie srdca." },
                        { text: "Odmietneš odpustiť a vyčítaš im všetko, čím si prešiel od mladosti.", wisdom: -10, faith: -10, rule: -6, ref: "Genezis 50, 17–20", note: "Nevypustené krivdy bránia skutočnému uzdraveniu rodinných vzťahov." }
                    ]
                }
            ],
            bibleExamQuestions: [
                {
                    chapter: "Genezis 37 • Pestrý plášť a jama",
                    question: "Čím namočili bratia Jozefov plášť, aby presvedčili otca Jakuba, že Jozefa zožrala divá zver?",
                    story: "Bratia chceli zakryť predaj Jozefa a vytvoriť falošný dôkaz v Kanaáne.",
                    choices: [
                        { text: "Do krvi zabitého kozľaťa.", correct: true, ref: "Genezis 37, 31–32", note: "Správne – plášť namočili do krvi kozľaťa." },
                        { text: "Do vody z rieky Jordán.", correct: false, ref: "Genezis 37, 31–32", note: "Nie – použili krv zabitého kozľaťa." },
                        { text: "Do šťavy z granátových jabĺk.", correct: false, ref: "Genezis 37, 31–32", note: "Nie – išlo o krv kozľaťa." }
                    ]
                },
                {
                    chapter: "Genezis 37 • Dótan",
                    question: "Kde našiel Jozef svojich bratov, keď ho otec Jakub poslal zistiť, ako sa im darí?",
                    story: "Jozef najprv hľadal bratov pri Sicheme a napokon ich našiel inde.",
                    choices: [
                        { text: "V Dótane.", correct: true, ref: "Genezis 37, 17", note: "Správne – bratia boli v Dótane." },
                        { text: "V Beteli.", correct: false, ref: "Genezis 37, 17", note: "Nie – bratia sa presunuli do Dótanu." },
                        { text: "V Hebrone.", correct: false, ref: "Genezis 37, 17", note: "Nie – odpoveď je Dótan." }
                    ]
                },
                {
                    chapter: "Genezis 39 • Putifarov dom",
                    question: "Kto kúpil Jozefa v Egypte a zveril mu správu svojho domu?",
                    story: "Jozef sa po príchode do Egypta dostal do domácnosti vysokého úradníka.",
                    choices: [
                        { text: "Putifar, faraónov dvoran a veliteľ telesnej stráže.", correct: true, ref: "Genezis 39, 1–4", note: "Správne – Jozefa kúpil Putifar." },
                        { text: "Najvyšší kňaz v On (Heliopole).", correct: false, ref: "Genezis 39, 1–4", note: "Nie – kúpil ho Putifar." },
                        { text: "Hlavný pekár kráľovského dvora.", correct: false, ref: "Genezis 39, 1–4", note: "Nie – išlo o Putifara." }
                    ]
                },
                {
                    chapter: "Genezis 40 • Sny vo väzení",
                    question: "Ktorí dvaja faraónovi úradníci mali sny vo väzení, ktoré im Jozef vyložil?",
                    story: "Obaja sa dostali do väzenia a znepokojili ich sny, ktoré sa o tri dni naplnili.",
                    choices: [
                        { text: "Hlavný čašník a hlavný pekár.", correct: true, ref: "Genezis 40, 1–5; 12–19", note: "Správne – išlo o hlavného čašníka a hlavného pekára." },
                        { text: "Hlavný pisár a veliteľ vojska.", correct: false, ref: "Genezis 40, 1–5", note: "Nie – boli to hlavný čašník a hlavný pekár." },
                        { text: "Správca sýpok a kráľovský lekár.", correct: false, ref: "Genezis 40, 1–5", note: "Nie – správna odpoveď je hlavný čašník a hlavný pekár." }
                    ]
                },
                {
                    chapter: "Genezis 41 • Faraónove sny",
                    question: "Aké dva sny mal faraón, ktoré Jozef vyložil ako sedem rokov hojnosti a sedem rokov hladomoru?",
                    story: "Faraón mal dva sny s rovnakým významom o budúcnosti Egypta.",
                    choices: [
                        { text: "O siedmich tučných a siedmich vychudnutých kravách a o siedmich plných a siedmich tenkých klasoch.", correct: true, ref: "Genezis 41, 1–7; 25–30", note: "Správne – sny o kravách a klasoch." },
                        { text: "O siedmich hviezdach a siedmich horiacich kríkoch.", correct: false, ref: "Genezis 41, 1–7", note: "Nie – sny hovorili o kravách a klasoch." },
                        { text: "O siedmich zlatých sochách a siedmich riekach.", correct: false, ref: "Genezis 41, 1–7", note: "Nie – išlo o kravy a klasy." }
                    ]
                },
                {
                    chapter: "Genezis 41 • Správca Egypta",
                    question: "Aké postavenie dostal Jozef po tom, čo vyložil faraónove sny?",
                    story: "Faraón uznal Jozefovu rozvahu a múdrosť pri riadení krajiny.",
                    choices: [
                        { text: "Stal sa správcom celého Egypta – druhým po faraónovi.", correct: true, ref: "Genezis 41, 40–43", note: "Správne – Jozef bol ustanovený za správcu celého Egypta." },
                        { text: "Stal sa veliteľom hraničnej pevnosti pri rieke.", correct: false, ref: "Genezis 41, 40–43", note: "Nie – zverili mu správu celého Egypta." },
                        { text: "Vrátil sa okamžite domov do Kanaánu s darom obilia.", correct: false, ref: "Genezis 41, 40–43", note: "Nie – zostal spravovať Egypt." }
                    ]
                },
                {
                    chapter: "Genezis 42–44 • Benjamín a strieborný pohár",
                    question: "Ktorý predmet dal Jozef ukryť do vreca najmladšieho brata Benjamína pri skúške bratov?",
                    story: "Po nájdení tohto predmetu sa bratia vrátili pred správcu a Júda prosil za Benjamína.",
                    choices: [
                        { text: "Svoj strieborný pohár.", correct: true, ref: "Genezis 44, 1–2; 12", note: "Správne – do vreca dali Jozefov strieborný pohár." },
                        { text: "Zlatý pečaťný prsteň.", correct: false, ref: "Genezis 44, 1–2", note: "Nie – išlo o strieborný pohár." },
                        { text: "Bronzový meč egyptskej stráže.", correct: false, ref: "Genezis 44, 1–2", note: "Nie – bol to strieborný pohár." }
                    ]
                },
                {
                    chapter: "Genezis 45–50 • Záchrana rodu",
                    question: "Kto z bratov vystúpil pred Jozefom a ponúkol sa namiesto Benjamína, aby uchránil otca Jakuba?",
                    story: "Tento príhovor zlomil Jozefovo zdržanlivé vystupovanie a viedol k odhaleniu pravdy.",
                    choices: [
                        { text: "Júda.", correct: true, ref: "Genezis 44, 18; 33–34", note: "Správne – pred Jozefom prehovoril a ponúkol sa Júda." },
                        { text: "Rúben.", correct: false, ref: "Genezis 44, 18", note: "Nie – vtedy sa ponúkol Júda." },
                        { text: "Lévi.", correct: false, ref: "Genezis 44, 18", note: "Nie – správna odpoveď je Júda." }
                    ]
                }
            ],
            endings: {
                savior: { code: "savior", shortName: "Zjednotiteľ", pathHint: "Vysoké skóre, silná viera a úprimné odpustenie na záver.", badge: "Koniec 1 / 5 • Zjednotiteľ", title: "Múdry záchranca Egypta a zjednotiteľ rodiny", desc: "Prešiel si jamou, otroctvom aj väzením bez toho, aby ťa zlomila zatrpknutosť. Zachránil si Egypt pred hladomorom a odpustil bratom tak, že z ťažkých čias vznikla nová nádej pre celý rod." },
                faithful: { code: "faithful", shortName: "Svedok viery", pathHint: "Dôraz na vieru, svedomie a dôveru v ťažkých skúškach.", badge: "Koniec 2 / 5 • Svedok viery", title: "Muž neochvejnej viery a vytrvalosti", desc: "V skúškach si sa opieral predovšetkým o dôveru a vnútornú vernosť. Aj keď cesta nebola jednoduchá, tvoja viera ti pomohla ustáť krivdy a udržať nádej." },
                governor: { code: "governor", shortName: "Hospodár", pathHint: "Silná správa Egypta, sýpky a štátny poriadok.", badge: "Koniec 3 / 5 • Hospodár", title: "Mocný hospodár a organizátor Egypta", desc: "Vynikol si v správe sýpok, plánovaní a štátnom poriadku. Egypt pod tebou prežil hladomor, no vzťahy v rodine zostali vecnejšie a menej vrelé." },
                strict: { code: "strict", shortName: "Prísny vládca", pathHint: "Slušné skóre, no bez plného odpustenia na konci.", badge: "Koniec 4 / 5 • Prísny vládca", title: "Prísny miestodržiteľ bez ľahkého odpustenia", desc: "Ovládol si situáciu a udržal moc v rukách, no staré krivdy a prísne podmienky zanechali odstup medzi tebou a tvojimi blízkymi." },
                desert: { code: "desert", shortName: "Púštna cesta", pathHint: "Nižšie body alebo riskantné rozhodnutia počas cesty.", badge: "Koniec 5 / 5 • Púštna cesta", title: "Ťažká cesta cez púšť", desc: "Skúšky, zlé odhady alebo tvrdosť zanechali na tvojej ceste výrazné stopy. Príbeh ukazuje, aké náročné je prejsť od jamy až k zmiereniu." }
            }
        },
        en: {
            topRef: "Genesis 37 • 39–50",
            title: "Joseph: From the Pit to the Throne",
            lead: "Welcome to the lobby. Walk through 10 refreshed moments from the chapters on Joseph, explore the pixel map in Free Play, read shortened chapters, or test your knowledge in a practice exam.",
            tabLobby: "Lobby",
            tabFreeplay: "Free Play (Map)",
            tabChapters: "Read Shortened Chapters",
            tabExam: "Practice Test",
            fpCharPrefix: "Character",
            fpMoveHint: "Move: Arrow keys / WASD or click a spot on the map",
            btnReadLoc: "Listen to place",
            btnListenChapter: "Listen to chapter",
            btnStopChapter: "Stop",
            btnPlayAll: "Play full story",
            btnStopAll: "Stop reading",
            btnStartFromChapters: "Go to Game",
            serverBoardTitle: "Recent Server Results",
            serverBoardEmpty: "No server results recorded yet.",
            serverBoardItem: (item) => `${item.ending_title} (${item.mode}) — ${item.total_score} pts`,
            examInfoTitle: "Joseph Chapters Practice Test (60s per question)",
            examInfoDesc: "A regular test from Genesis 37 and 39–50. Each question gives you 60 seconds, choices are shuffled on every run, and at the end you get score percentage, grade, and review items.",
            btnStartExam: "Start Practice Test",
            examModeLabel: "Joseph Test (60s / question)",
            examEndTop: "Practice Test Result",
            examScoreSummary: (pct, correctCount, totalCount) => `Correct answers: ${correctCount}/${totalCount} (${pct}%)`,
            examAccuracyLabel: (pct, correctCount, totalCount) => `Accuracy: ${pct}% (${correctCount}/${totalCount} correct)`,
            weakHeading: "Questions to Review",
            recommendedChoicePrefix: "Correct answer",
            correctBadge: "Correct",
            incorrectBadge: "Incorrect",
            examGrades: [
                { minPct: 85, grade: "A (Excellent)", title: "Strong Command of the Joseph Chapters", desc: "You answered most questions accurately across Genesis 37 and 39–50." },
                { minPct: 65, grade: "B (Good)", title: "Solid Grasp of Joseph's Story", desc: "Most answers hit the mark; check the questions listed for review." },
                { minPct: 45, grade: "C (Fair)", title: "Working Foundation, Room to Grow", desc: "You know the main events – reviewing chapter details will raise your score." },
                { minPct: 0, grade: "Review Needed", title: "Worth Another Read Through the Chapters", desc: "Review the shortened chapters or key events and try the test again." }
            ],
            guideWTitle: "Wisdom",
            guideWDesc: "Discernment, dream interpretation, caution, and reading the moment.",
            guideFTitle: "Faith",
            guideFDesc: "Trust, loyalty to conscience, and willingness to forgive.",
            guideRTitle: "Rule of Egypt",
            guideRDesc: "Order in household and state, famine reserves, and authority.",
            unlockedBadge: "Unlocked",
            lockedBadge: "Locked",
            audioTitle: "Listen to the summary before playing",
            btnListen: "Listen to text",
            btnStop: "Stop",
            summaryText: "Jealous of his father's favor and Joseph's dreams, his brothers throw him into a pit and sell him into Egypt. Falsely accused and imprisoned there, he interprets dreams for fellow prisoners and Pharaoh, becomes ruler over Egypt, tests his brothers during the famine, and forgives them to save the family.",
            audioIdle: "Click “Listen to text” on the summary, a place, or any chapter.",
            audioSpeaking: "Reading text...",
            audioChapterSpeaking: (title) => `Reading: ${title}...`,
            audioAllChaptersDone: "All chapters have been read.",
            audioDone: "Reading finished.",
            audioStopped: "Reading stopped.",
            audioUnsupported: "Your browser does not support speech synthesis – read the text above.",
            audioError: "Could not start speech synthesis.",
            modeBalancedTitle: "Golden Balance",
            modeBalancedDesc: "Standard start (Wisdom 10, Faith 10, Rule 10).",
            modeWiseTitle: "Pharaoh's Advisor",
            modeWiseDesc: "Higher starting wisdom (Wisdom 20, Faith 10, Rule 12).",
            modeHardTitle: "Harsh Trial",
            modeHardDesc: "Tougher start (Wisdom 5, Faith 5, Rule 5).",
            modeTimedTitle: "Pharaoh's Swift Court",
            modeTimedDesc: "15 seconds per question – decide under time pressure.",
            btnStart: "Enter the Story",
            stepFormat: (cur, total) => `Question ${cur} / ${total}`,
            lblWisdom: "Wisdom",
            lblFaith: "Faith",
            lblRule: "Rule of Egypt",
            noChangeLabel: "No change",
            btnNext: "Continue",
            btnFinish: "Show Result",
            btnLobby: "Back to lobby",
            shortcutHint: "Keys: 1–3 answer • Enter continue",
            endTop: "End of the Story",
            modePrefix: "Mode",
            totalScorePrefix: "Total score",
            summaryHeading: "Summary of Your Answers",
            btnCopy: "Copy Result",
            copiedMsg: "Result copied to clipboard.",
            copyFallbackMsg: "Could not copy result automatically.",
            btnRestart: "Play Again",
            btnLobbyEnd: "Back to lobby",
            soundOn: "Sound: ON",
            soundOff: "Sound: OFF",
            saveFormat: (bestScore, unlockedCount, totalEndings) =>
                `Best score: ${bestScore} • Endings unlocked: ${unlockedCount} / ${totalEndings}`,
            btnResetSave: "Reset saved progress",
            timeoutChoiceText: "Time ran out – no answer selected before the timer expired.",
            timeoutRef: "Time Limit",
            timeoutNote: "The timer ran out before a choice was recorded.",
            speechLang: "en-US",
            shortChapters: [
                {
                    pill: "Chapter 37",
                    title: "Genesis 37: Family Betrayal and the Road to Slavery",
                    paragraphs: [
                        "Jacob loves Joseph more than all his other sons because Joseph was born to him in his old age, and gives him a prized ornate coat. His older brothers grow fiercely resentful, a tension deepened when Joseph shares dreams of sheaves and stars bowing down to him.",
                        "When Joseph goes out to check on his brothers near Dothan, they turn on him, strip off his coat, throw him into an empty pit, and sell him to passing traders bound for Egypt. Afterward, they dip Joseph's coat in goat's blood and convince Jacob that a wild beast killed him."
                    ]
                },
                {
                    pill: "Chapters 39–40",
                    title: "Genesis 39–40: Trials in Egypt and Dreams in Prison",
                    paragraphs: [
                        "In Egypt Joseph is bought by Potiphar, a high official of Pharaoh, and because success follows his hands, he is placed in charge of the entire household. When Potiphar's wife tries to seduce him and Joseph refuses, she falsely accuses him and he is cast into the royal prison.",
                        "Even behind bars he remains steadfast, earns the warden's trust, and accurately interprets the troubling dreams of Pharaoh's cupbearer and baker. Once restored to court, however, the cupbearer forgets Joseph for two full years."
                    ]
                },
                {
                    pill: "Chapter 41",
                    title: "Genesis 41: Pharaoh's Dreams and Rise to Ruler of Egypt",
                    paragraphs: [
                        "Two years later, Pharaoh himself is troubled by vivid dreams of seven fat cows swallowed by seven gaunt cows, and seven healthy heads of grain scorched by a dry east wind. When the cupbearer finally remembers Joseph, Joseph is brought before Pharaoh and declares that God will reveal the meaning: Egypt will see seven years of great abundance followed by seven years of severe famine.",
                        "He advises Pharaoh to appoint a wise overseer to store grain in the plenty years, and Pharaoh places Joseph in charge of all Egypt as second only to the throne."
                    ]
                },
                {
                    pill: "Chapters 42–44",
                    title: "Genesis 42–44: Famine, the Brothers' Return, and a Crucial Test",
                    paragraphs: [
                        "When famine spreads across Egypt and surrounding lands including Canaan, Jacob sends his sons to Egypt to buy grain. The brothers bow low before Egypt's powerful governor without recognizing Joseph, fulfilling his youthful dreams.",
                        "Determined to see whether his brothers have changed and care for their family, Joseph speaks sternly, demands they bring youngest brother Benjamin, and on their second visit hides his silver cup in Benjamin's sack to test their loyalty."
                    ]
                },
                {
                    pill: "Chapters 45–50",
                    title: "Genesis 45–50: Judah's Plea, Forgiveness, and Saving the Clan",
                    paragraphs: [
                        "When the silver cup is discovered with Benjamin and slavery threatens him, Judah steps forward and offers himself as a slave in Benjamin's place so the boy's loss will not break their aging father's heart. Seeing genuine repentance and sacrifice in his brothers, Joseph reveals his true identity with deep emotion.",
                        "He reassures them that what they intended for harm was turned toward preserving life, settles the whole family safely in Egypt, and remains a forgiving protector even after Jacob's death."
                    ]
                }
            ],
            questions: [
                {
                    chapter: "Genesis 37 • Question 1",
                    question: "After you share dreams of sheaves and celestial bodies, your brothers suspect you of wanting rule. How do you respond?",
                    story: "At home in Canaan, you sense growing distrust from your brothers and notice your father watching the tension.",
                    choices: [
                        { text: "Add that until dreams are fulfilled, they should treat you as a younger brother, not a ruler.", wisdom: 9, faith: 6, rule: 0, ref: "Genesis 37:5–11", note: "Acknowledging your place in the family eases immediate friction, though tension remains." },
                        { text: "Repeat the dreams even more forcefully to prove they are right.", wisdom: -5, faith: 2, rule: 0, ref: "Genesis 37:8–10", note: "Pressing the dreams further deepens your older brothers' resentment." },
                        { text: "Step aside and let your father weigh the matter at home.", wisdom: 6, faith: 7, rule: 0, ref: "Genesis 37:10–11", note: "You try not to fuel an argument and let things settle." }
                    ]
                },
                {
                    chapter: "Genesis 37 • Question 2",
                    question: "Your brothers strip off your ornate coat and lower you into an empty pit. What is your first inner step?",
                    story: "Out on the pastures at Dothan, your father's protection is gone and only the pit opening is above you.",
                    choices: [
                        { text: "Trust God that you will not be abandoned to fate in the dark.", wisdom: 6, faith: 13, rule: 0, ref: "Genesis 37:23–28", note: "Trust in help from above gives you inner steadiness even in a tight spot." },
                        { text: "Memorize every face and voice involved so you can settle scores later.", wisdom: 3, faith: -6, rule: 0, ref: "Genesis 37:24–28", note: "You remember the wrong, yet holding onto resentment weighs you down inside." },
                        { text: "Find footing in the pit and watch which caravans appear on the horizon.", wisdom: 9, faith: 5, rule: 2, ref: "Genesis 37:25–28", note: "Practical awareness helps you track what unfolds around you." }
                    ]
                },
                {
                    chapter: "Genesis 39 • Question 3",
                    question: "Potiphar puts you in charge of his whole household. How do you run the house and estate?",
                    story: "Everything you touch in Potiphar's household prospers, and your master leaves wide responsibility in your hands.",
                    choices: [
                        { text: "Set up clear order, reliable tracking, and honest work without shortcuts.", wisdom: 11, faith: 9, rule: 11, ref: "Genesis 39:4–6", note: "Order and honesty strengthen your standing as steward." },
                        { text: "Appear strict on the surface while quietly securing your own reserves.", wisdom: 3, faith: -4, rule: 6, ref: "Genesis 39:4–6", note: "The household runs, but genuine faithfulness is missing." },
                        { text: "Let things drift so you draw as little attention to yourself as possible.", wisdom: -4, faith: 0, rule: -5, ref: "Genesis 39:2–6", note: "Carelessness would weaken the trust Potiphar placed in you." }
                    ]
                },
                {
                    chapter: "Genesis 39 • Question 4",
                    question: "Potiphar's wife presses you repeatedly and grabs your garment. How do you act in that moment?",
                    story: "You are alone in the house under mounting pressure; giving in betrays God and your master.",
                    choices: [
                        { text: "Refuse immediately and run outside, even leaving your garment behind.", wisdom: 9, faith: 15, rule: 2, ref: "Genesis 39:11–13", note: "A decisive escape protects your conscience, even when false blame follows." },
                        { text: "Try to talk her down at length inside the room to avoid a scene.", wisdom: 2, faith: -5, rule: -2, ref: "Genesis 39:10–12", note: "Lingering in a risky spot raises the chance of a trap." },
                        { text: "Give in to keep an easy life inside the household.", wisdom: -10, faith: -12, rule: -6, ref: "Genesis 39:7–10", note: "You betray entrusted responsibility and lose inner integrity." }
                    ]
                },
                {
                    chapter: "Genesis 40 • Question 5",
                    question: "In prison, the cupbearer and baker share their dreams. After interpreting them, you ask the cupbearer to remember you.",
                    story: "Both men have dreams tied to their fate at court, and you explain them through God's guidance.",
                    choices: [
                        { text: "Give a clear, honest interpretation and ask the cupbearer to mention you when restored.", wisdom: 10, faith: 11, rule: 5, ref: "Genesis 40:8–15", note: "You do what you can; the cupbearer, however, forgets his promise for a time." },
                        { text: "Tell only the cupbearer good news and withhold the baker's dream meaning.", wisdom: -3, faith: -4, rule: 0, ref: "Genesis 40:16–19", note: "Withholding part of the truth goes against straightforward honesty." },
                        { text: "Refuse to interpret dreams unless you are released from prison first.", wisdom: -5, faith: -5, rule: -2, ref: "Genesis 40:6–8", note: "Making help conditional would close an important door." }
                    ]
                },
                {
                    chapter: "Genesis 41 • Question 6",
                    question: "Pharaoh had two dreams of cows and grain heads that no one in Egypt can interpret. How do you present their meaning?",
                    story: "Brought straight from prison before the king, you face a ruler troubled over his land's future.",
                    choices: [
                        { text: "Connect both dreams into one meaning: 7 years of plenty followed by 7 years of famine.", wisdom: 13, faith: 13, rule: 11, ref: "Genesis 41:25–32", note: "You show clearly that both dreams share one urgent message requiring preparation." },
                        { text: "Interpret only the cows and leave the grain heads unexplained.", wisdom: 2, faith: 2, rule: 2, ref: "Genesis 41:25–27", note: "A partial answer would miss the full weight of Pharaoh's warning." },
                        { text: "Tell Pharaoh not to address the dreams until your imprisonment is reviewed.", wisdom: -5, faith: -3, rule: -5, ref: "Genesis 41:14–16", note: "Sidestepping Pharaoh's dreams would weaken your standing." }
                    ]
                },
                {
                    chapter: "Genesis 41 • Question 7",
                    question: "As ruler over Egypt, how do you organize grain collection and storage during the seven abundant years?",
                    story: "Pharaoh placed Egypt's administration in your hands and looks to how you prepare for famine.",
                    choices: [
                        { text: "Build city granaries and store grain from plenty years for times of scarcity.", wisdom: 14, faith: 8, rule: 16, ref: "Genesis 41:46–49", note: "Systematic grain storage sustains Egypt and neighboring lands through famine." },
                        { text: "Distribute all harvest right away in good years so people stay happy today.", wisdom: -12, faith: -4, rule: -14, ref: "Genesis 41:47–57", note: "Without reserves, the land faces severe shortage when famine arrives." },
                        { text: "Concentrate grain only in the capital without regard for other districts.", wisdom: 3, faith: -4, rule: 6, ref: "Genesis 41:48", note: "Uneven preparation would worsen hardship elsewhere in the land." }
                    ]
                },
                {
                    chapter: "Genesis 42–43 • Question 8",
                    question: "Your brothers come to Egypt for grain, but youngest brother Benjamin is missing. How do you test them?",
                    story: "They bow before you as Egypt's governor while you look to see how they treat family and Benjamin.",
                    choices: [
                        { text: "Require them to bring Benjamin next time while testing their truthfulness and grain need.", wisdom: 11, faith: 7, rule: 10, ref: "Genesis 42:15–20", note: "The test shows whether they keep their word and protect Benjamin." },
                        { text: "Give them grain right away and send them home with no questions asked.", wisdom: 1, faith: 8, rule: 2, ref: "Genesis 42:7–14", note: "Quick grain helps them return, without testing whether their mindset shifted." },
                        { text: "Refuse any grain sale because of the old betrayal at Dothan.", wisdom: -8, faith: -9, rule: -6, ref: "Genesis 42:21–24", note: "Refusing help would harm innocent people and your father back home." }
                    ]
                },
                {
                    chapter: "Genesis 44 • Question 9",
                    question: "The silver cup is found in Benjamin's sack, and Judah pleads for your father and the boy. What do you do?",
                    story: "Judah speaks openly before you about how losing Benjamin would break your father's heart.",
                    choices: [
                        { text: "End the test, release the brothers' tension, and reveal that you are Joseph.", wisdom: 12, faith: 15, rule: 8, ref: "Genesis 44:33–34; 45:1–4", note: "Judah's plea for your father proves real change – bringing recognition and reunion." },
                        { text: "Keep Benjamin in service and send the other brothers away.", wisdom: -4, faith: -6, rule: 3, ref: "Genesis 44:17", note: "Holding Benjamin would inflict the exact grief Judah sought to prevent." },
                        { text: "Extend the test for another year until they return again.", wisdom: -3, faith: -4, rule: 2, ref: "Genesis 44:16–34", note: "Prolonging the test unnecessarily would keep family anxiety alive." }
                    ]
                },
                {
                    chapter: "Genesis 45–50 • Question 10",
                    question: "After the family settles in Egypt and later after Jacob's death, your brothers ask forgiveness. What is your word?",
                    story: "The whole clan has refuge in Egypt, yet your brothers still feel the weight of the past.",
                    choices: [
                        { text: "Affirm forgiveness and show that God can turn harmful plans toward preserving life.", wisdom: 14, faith: 16, rule: 12, ref: "Genesis 45:5–8; 50:19–21", note: "Wholehearted forgiveness and steady words bring reassurance and peace to the family." },
                        { text: "Welcome them in the land while reminding them that all authority rests with you.", wisdom: 4, faith: 2, rule: 9, ref: "Genesis 50:18–20", note: "Authority stays firmly yours, though deeper heart reconciliation is missing." },
                        { text: "Refuse to forgive and recount everything you endured since youth.", wisdom: -10, faith: -10, rule: -6, ref: "Genesis 50:17–20", note: "Unforgiven grievances keep family wounds from truly healing." }
                    ]
                }
            ],
            bibleExamQuestions: [
                {
                    chapter: "Genesis 37 • Ornate Coat and Pit",
                    question: "What did the brothers dip Joseph's coat into to convince Jacob that a wild beast devoured him?",
                    story: "The brothers wanted to hide selling Joseph and create false evidence back in Canaan.",
                    choices: [
                        { text: "The blood of a slaughtered goat.", correct: true, ref: "Genesis 37:31–32", note: "Correct – they dipped the coat in goat's blood." },
                        { text: "Water from the Jordan River.", correct: false, ref: "Genesis 37:31–32", note: "No – they used the blood of a slaughtered goat." },
                        { text: "Juice from crushed pomegranates.", correct: false, ref: "Genesis 37:31–32", note: "No – it was goat's blood." }
                    ]
                },
                {
                    chapter: "Genesis 37 • Dothan",
                    question: "Where did Joseph find his brothers after Jacob sent him to check on their welfare?",
                    story: "Joseph first looked near Shechem and then found them elsewhere.",
                    choices: [
                        { text: "At Dothan.", correct: true, ref: "Genesis 37:17", note: "Correct – the brothers were at Dothan." },
                        { text: "At Bethel.", correct: false, ref: "Genesis 37:17", note: "No – the brothers had moved to Dothan." },
                        { text: "At Hebron.", correct: false, ref: "Genesis 37:17", note: "No – the answer is Dothan." }
                    ]
                },
                {
                    chapter: "Genesis 39 • Potiphar's House",
                    question: "Who bought Joseph in Egypt and placed him in charge of his household?",
                    story: "After arriving in Egypt, Joseph entered the home of a high official.",
                    choices: [
                        { text: "Potiphar, an officer of Pharaoh and captain of the guard.", correct: true, ref: "Genesis 39:1–4", note: "Correct – Potiphar bought Joseph." },
                        { text: "The high priest of On (Heliopolis).", correct: false, ref: "Genesis 39:1–4", note: "No – Potiphar bought him." },
                        { text: "The chief baker of the royal court.", correct: false, ref: "Genesis 39:1–4", note: "No – it was Potiphar." }
                    ]
                },
                {
                    chapter: "Genesis 40 • Dreams in Prison",
                    question: "Which two royal officials had dreams in prison that Joseph interpreted?",
                    story: "Both were held in prison and troubled by dreams fulfilled three days later.",
                    choices: [
                        { text: "The chief cupbearer and the chief baker.", correct: true, ref: "Genesis 40:1–5; 12–19", note: "Correct – the chief cupbearer and chief baker." },
                        { text: "The chief scribe and army commander.", correct: false, ref: "Genesis 40:1–5", note: "No – they were the chief cupbearer and chief baker." },
                        { text: "The granary overseer and royal physician.", correct: false, ref: "Genesis 40:1–5", note: "No – the answer is the chief cupbearer and chief baker." }
                    ]
                },
                {
                    chapter: "Genesis 41 • Pharaoh's Dreams",
                    question: "Which two dreams did Pharaoh have that Joseph interpreted as seven plenty years and seven famine years?",
                    story: "Pharaoh had two dreams carrying the same message about Egypt's future.",
                    choices: [
                        { text: "Seven fat and seven gaunt cows, and seven full and seven thin heads of grain.", correct: true, ref: "Genesis 41:1–7; 25–30", note: "Correct – dreams of cows and grain heads." },
                        { text: "Seven stars and seven burning bushes.", correct: false, ref: "Genesis 41:1–7", note: "No – the dreams were about cows and grain heads." },
                        { text: "Seven golden statues and seven rivers.", correct: false, ref: "Genesis 41:1–7", note: "No – they were about cows and grain heads." }
                    ]
                },
                {
                    chapter: "Genesis 41 • Ruler of Egypt",
                    question: "What position did Joseph receive after interpreting Pharaoh's dreams?",
                    story: "Pharaoh recognized Joseph's discernment and wisdom for governing the land.",
                    choices: [
                        { text: "He became ruler over all Egypt – second only to Pharaoh.", correct: true, ref: "Genesis 41:40–43", note: "Correct – Joseph was made ruler over all Egypt." },
                        { text: "He became commander of a river border outpost.", correct: false, ref: "Genesis 41:40–43", note: "No – he was placed over all Egypt." },
                        { text: "He returned home to Canaan right away with a load of grain.", correct: false, ref: "Genesis 41:40–43", note: "No – he remained to govern Egypt." }
                    ]
                },
                {
                    chapter: "Genesis 42–44 • Benjamin and the Silver Cup",
                    question: "Which item did Joseph have placed inside youngest brother Benjamin's sack during the test?",
                    story: "After it was found, the brothers came back before the governor and Judah pleaded for Benjamin.",
                    choices: [
                        { text: "His silver cup.", correct: true, ref: "Genesis 44:1–2; 12", note: "Correct – Joseph's silver cup was placed in the sack." },
                        { text: "A gold signet ring.", correct: false, ref: "Genesis 44:1–2", note: "No – it was a silver cup." },
                        { text: "A bronze sword of the guard.", correct: false, ref: "Genesis 44:1–2", note: "No – it was a silver cup." }
                    ]
                },
                {
                    chapter: "Genesis 45–50 • Saving the Family",
                    question: "Which brother stepped forward before Joseph and offered himself in Benjamin's place to spare father Jacob?",
                    story: "That plea broke Joseph's restraint and led to revealing his identity.",
                    choices: [
                        { text: "Judah.", correct: true, ref: "Genesis 44:18; 33–34", note: "Correct – Judah stepped forward and offered himself." },
                        { text: "Reuben.", correct: false, ref: "Genesis 44:18", note: "No – Judah made that plea." },
                        { text: "Levi.", correct: false, ref: "Genesis 44:18", note: "No – the answer is Judah." }
                    ]
                }
            ],
            endings: {
                savior: { code: "savior", shortName: "Uniter", pathHint: "High score, strong faith, and wholehearted forgiveness at the end.", badge: "Ending 1 / 5 • Uniter", title: "Wise Savior of Egypt and Uniter of the Family", desc: "You moved through pit, slavery, and prison without letting bitterness break you. You saved Egypt from famine and forgave your brothers so new hope could grow for the entire family." },
                faithful: { code: "faithful", shortName: "Witness of Faith", pathHint: "Focus on faith, conscience, and trust through hardship.", badge: "Ending 2 / 5 • Witness of Faith", title: "Man of Unshakable Faith and Endurance", desc: "Through trials you leaned on trust and inner faithfulness. Even when the road was steep, your faith carried you through injustice and kept hope alive." },
                governor: { code: "governor", shortName: "Steward", pathHint: "Strong administration of Egypt, granaries, and state order.", badge: "Ending 3 / 5 • Steward", title: "Mighty Steward and Organizer of Egypt", desc: "You excelled in granaries, planning, and state order. Egypt endured the famine under your hand, while family bonds stayed more formal and guarded." },
                strict: { code: "strict", shortName: "Stern Ruler", pathHint: "Solid score, yet without full forgiveness at the close.", badge: "Ending 4 / 5 • Stern Ruler", title: "Stern Governor Without Easy Forgiveness", desc: "You kept control and authority firmly in hand, yet old grievances and strict terms left distance between you and your kin." },
                desert: { code: "desert", shortName: "Desert Road", pathHint: "Lower totals or risky choices along the journey.", badge: "Ending 5 / 5 • Desert Road", title: "A Hard Road Across the Desert", desc: "Trials, missteps, or harshness left deep marks along the way. The story shows how demanding it is to journey from the pit to reconciliation." }
            }
        }
    };

    let lang = "sk";
    let activeLobbyTab = "lobby";
    let selectedMode = "balanced";
    let sessionType = "story";
    let activeQuestions = [];
    let stats = { wisdom: 10, faith: 10, rule: 10 };
    let examCorrectCount = 0;
    let currentIndex = 0;
    let history = [];
    let pendingNextIndex = null;
    let soundEnabled = true;
    let audioCtx = null;
    let timerInterval = null;
    let timeLeft = STORY_TIMED_LIMIT;
    let lastResolvedEnding = null;
    let readingChapterIndex = null;
    let readingAllChapters = false;
    let speechQueue = [];
    let serverRecentRuns = [];

    let selectedCharacterId = "joseph";
    let playerPos = { x: CHARACTERS.joseph.startX, y: CHARACTERS.joseph.startY };
    let targetPos = { x: CHARACTERS.joseph.startX, y: CHARACTERS.joseph.startY };
    let walkAnimTime = 0;
    let isMoving = false;
    let mapAnimFrameId = null;
    let lastMapTick = 0;
    let currentLocationId = "home";

    let saveData = loadSaveData();

    function loadSaveData() {
        try {
            const raw = localStorage.getItem(STORAGE_KEY);
            if (!raw) return { bestScore: 0, unlockedEndings: [] };
            const parsed = JSON.parse(raw);
            return {
                bestScore: typeof parsed.bestScore === "number" ? parsed.bestScore : 0,
                unlockedEndings: Array.isArray(parsed.unlockedEndings) ? parsed.unlockedEndings : []
            };
        } catch (e) {
            return { bestScore: 0, unlockedEndings: [] };
        }
    }

    function persistSaveData() {
        try {
            localStorage.setItem(STORAGE_KEY, JSON.stringify(saveData));
        } catch (e) {}
    }

    function resetSavedProgress() {
        saveData = { bestScore: 0, unlockedEndings: [] };
        persistSaveData();
        updateSaveBanner();
        renderEndingsGuide();
        playTone(300, 0.08);
    }

    function updateSaveBanner() {
        const tr = t();
        const totalEndings = Object.keys(tr.endings).length;
        document.getElementById("save-summary-text").innerText =
            tr.saveFormat(saveData.bestScore, saveData.unlockedEndings.length, totalEndings);
    }

    function renderEndingsGuide() {
        const tr = t();
        const grid = document.getElementById("endings-guide-grid");
        grid.innerHTML = "";

        Object.values(tr.endings).forEach(endObj => {
            const unlocked = saveData.unlockedEndings.includes(endObj.code);
            const card = document.createElement("div");
            card.className = `ending-guide-card ${unlocked ? "unlocked" : ""}`;
            card.innerHTML = `
                <div class="ending-guide-top">
                    <span class="ending-guide-name">${endObj.shortName}</span>
                    <span class="ending-guide-status">${unlocked ? tr.unlockedBadge : tr.lockedBadge}</span>
                </div>
                <p class="ending-guide-path">${endObj.pathHint}</p>
            `;
            grid.appendChild(card);
        });
    }

    function renderServerRuns() {
        const tr = t();
        const list = document.getElementById("server-runs-list");
        list.innerHTML = "";

        if (!serverRecentRuns.length) {
            const li = document.createElement("li");
            li.innerText = tr.serverBoardEmpty;
            list.appendChild(li);
            return;
        }

        serverRecentRuns.slice().reverse().slice(0, 5).forEach(item => {
            const li = document.createElement("li");
            li.innerText = tr.serverBoardItem(item);
            list.appendChild(li);
        });
    }

    async function fetchServerRuns() {
        try {
            const res = await fetch("/api/scores");
            if (res.ok) {
                const data = await res.json();
                if (Array.isArray(data.recent_runs)) {
                    serverRecentRuns = data.recent_runs;
                    renderServerRuns();
                }
            }
        } catch (e) {}
    }

    function renderCharacterPicker() {
        const tr = t();
        const grid = document.getElementById("char-picker-grid");
        grid.innerHTML = "";

        Object.values(CHARACTERS).forEach(ch => {
            const isActive = selectedCharacterId === ch.id;
            const card = document.createElement("button");
            card.type = "button";
            card.className = `char-card ${isActive ? "active" : ""}`;
            card.onclick = () => selectCharacter(ch.id);
            card.innerHTML = `
                <div class="char-name">${ch.name[lang]}</div>
                <div class="char-moment-label">${ch.momentTitle[lang]}</div>
                <p class="char-moment-text">${ch.momentText[lang]}</p>
            `;
            grid.appendChild(card);
        });

        const activeChar = CHARACTERS[selectedCharacterId];
        document.getElementById("fp-active-char-badge").innerText = `${tr.fpCharPrefix}: ${activeChar.name[lang]}`;
        document.getElementById("fp-move-hint").innerText = tr.fpMoveHint;
        document.getElementById("ui-btn-read-loc").innerText = tr.btnReadLoc;
    }

    function selectCharacter(charId) {
        const ch = CHARACTERS[charId];
        if (!ch) return;
        playTone(560, 0.07);
        selectedCharacterId = charId;
        playerPos = { x: ch.startX, y: ch.startY };
        targetPos = { x: ch.startX, y: ch.startY };
        isMoving = false;
        renderCharacterPicker();
        updateNearestLocation();
        drawPixelMap();
    }

    function updateNearestLocation() {
        let nearest = MAP_LOCATIONS[0];
        let bestDist = Infinity;

        MAP_LOCATIONS.forEach(loc => {
            const dx = loc.x - targetPos.x;
            const dy = loc.y - targetPos.y;
            const dist = Math.hypot(dx, dy);
            if (dist < bestDist) {
                bestDist = dist;
                nearest = loc;
            }
        });

        const changed = currentLocationId !== nearest.id;
        currentLocationId = nearest.id;
        if (changed) {
            playTone(640, 0.06);
        }

        document.getElementById("fp-loc-title").innerText = nearest.title[lang];
        document.getElementById("fp-loc-desc").innerText = nearest.desc[lang];
        document.getElementById("fp-loc-char-note").innerText = nearest.charNotes[selectedCharacterId][lang];
    }

    function setMoveTarget(nx, ny) {
        const canvas = document.getElementById("pixel-map");
        if (!canvas) return;
        targetPos = {
            x: Math.max(16, Math.min(canvas.width - 16, nx)),
            y: Math.max(18, Math.min(canvas.height - 16, ny))
        };
        isMoving = true;
        updateNearestLocation();
        ensureMapLoop();
    }

    function stepPlayer(dx, dy) {
        const stepSize = 12;
        setMoveTarget(targetPos.x + dx * stepSize, targetPos.y + dy * stepSize);
    }

    function handleCanvasClick(event) {
        const canvas = document.getElementById("pixel-map");
        if (!canvas) return;
        const rect = canvas.getBoundingClientRect();
        const scaleX = canvas.width / rect.width;
        const scaleY = canvas.height / rect.height;
        const clickX = (event.clientX - rect.left) * scaleX;
        const clickY = (event.clientY - rect.top) * scaleY;

        let closestLoc = null;
        let minDist = 26;
        MAP_LOCATIONS.forEach(loc => {
            const d = Math.hypot(loc.x - clickX, loc.y - clickY);
            if (d < minDist) {
                minDist = d;
                closestLoc = loc;
            }
        });

        if (closestLoc) {
            setMoveTarget(closestLoc.x, closestLoc.y);
        } else {
            setMoveTarget(Math.round(clickX / 4) * 4, Math.round(clickY / 4) * 4);
        }
    }

    function updatePlayerMotion(dt) {
        const dx = targetPos.x - playerPos.x;
        const dy = targetPos.y - playerPos.y;
        const dist = Math.hypot(dx, dy);
        const speed = 78; // pixels per second

        if (dist > 0.6) {
            const step = Math.min(dist, speed * dt);
            playerPos.x += (dx / dist) * step;
            playerPos.y += (dy / dist) * step;
            walkAnimTime += dt * 13;
            isMoving = true;
        } else {
            playerPos.x = targetPos.x;
            playerPos.y = targetPos.y;
            isMoving = false;
        }
    }

    function ensureMapLoop() {
        if (mapAnimFrameId) return;
        lastMapTick = performance.now();
        const tick = (now) => {
            const dt = Math.min(0.05, (now - lastMapTick) / 1000);
            lastMapTick = now;
            updatePlayerMotion(dt);
            drawPixelMap();

            const tabOpen =
                !document.getElementById("lobby-shell").classList.contains("hidden") &&
                activeLobbyTab === "freeplay";

            if (tabOpen && (isMoving || Math.hypot(targetPos.x - playerPos.x, targetPos.y - playerPos.y) > 0.1)) {
                mapAnimFrameId = requestAnimationFrame(tick);
            } else {
                mapAnimFrameId = null;
                drawPixelMap();
            }
        };
        mapAnimFrameId = requestAnimationFrame(tick);
    }

    function readCurrentLocation() {
        const loc = MAP_LOCATIONS.find(l => l.id === currentLocationId) || MAP_LOCATIONS[0];
        const note = loc.charNotes[selectedCharacterId][lang];
        const fullText = `${loc.title[lang]}. ${loc.desc[lang]} ${note}`;
        stopSpeech(false);
        speechQueue = [{ text: fullText, startLabel: t().audioSpeaking, chapterIdx: null }];
        runSpeechQueue();
    }

    function drawDetailedCharacterSprite(ctx, cx, cy, ch, walking) {
        const bobOffset = walking ? Math.round(Math.abs(Math.sin(walkAnimTime)) * -2) : 0;
        const legSwing = walking ? Math.round(Math.sin(walkAnimTime) * 2) : 0;

        const px = Math.round(cx - 7);
        const py = Math.round(cy - 10 + bobOffset);

        // Ground shadow stays anchored on ground
        ctx.fillStyle = "rgba(0, 0, 0, 0.45)";
        ctx.fillRect(Math.round(cx - 5), Math.round(cy + 7), 10, 2);

        // If Joseph, draw multi-colored coat
        if (ch.hasCoat) {
            ctx.fillStyle = "#b85d3b";
            ctx.fillRect(px + 1, py + 6, 12, 8);
            ctx.fillStyle = "#e6b85c";
            ctx.fillRect(px + 2, py + 7, 10, 2);
            ctx.fillStyle = "#3b7ea1";
            ctx.fillRect(px + 2, py + 9, 10, 2);
            ctx.fillStyle = "#569c5e";
            ctx.fillRect(px + 2, py + 11, 10, 2);
        }

        // Animated legs & sandals
        const leftLegY = py + 12 + (legSwing > 0 ? -1 : 0);
        const rightLegY = py + 12 + (legSwing < 0 ? -1 : 0);
        ctx.fillStyle = ch.legColor;
        ctx.fillRect(px + 4, leftLegY, 2, 4);
        ctx.fillRect(px + 8, rightLegY, 2, 4);

        ctx.fillStyle = "#5c3a21";
        ctx.fillRect(px + 4, leftLegY + 4, 2, 1);
        ctx.fillRect(px + 8, rightLegY + 4, 2, 1);

        // Torso / tunic
        ctx.fillStyle = ch.color;
        ctx.fillRect(px + 4, py + 7, 6, 5);
        if (ch.hasCoat) {
            ctx.fillStyle = "#ffd37a";
            ctx.fillRect(px + 4, py + 8, 6, 1);
            ctx.fillStyle = "#c94a38";
            ctx.fillRect(px + 4, py + 10, 6, 1);
        }

        // Arms & hands
        ctx.fillStyle = ch.hasCoat ? "#e6b85c" : ch.color;
        ctx.fillRect(px + 2, py + 7, 2, 4);
        ctx.fillRect(px + 10, py + 7, 2, 4);
        ctx.fillStyle = ch.skinColor;
        ctx.fillRect(px + 2, py + 11, 2, 2);
        ctx.fillRect(px + 10, py + 11, 2, 2);

        // Head & hair
        ctx.fillStyle = ch.skinColor;
        ctx.fillRect(px + 4, py + 2, 6, 5);
        ctx.fillStyle = ch.hairColor;
        ctx.fillRect(px + 4, py + 1, 6, 2);
        ctx.fillRect(px + 3, py + 2, 1, 3);
        ctx.fillRect(px + 10, py + 2, 1, 2);

        // Eyes
        ctx.fillStyle = "#120e08";
        ctx.fillRect(px + 5, py + 4, 1, 1);
        ctx.fillRect(px + 8, py + 4, 1, 1);
    }

    function drawPixelTree(ctx, tx, ty, isPalm = false) {
        // Pixel trunk
        ctx.fillStyle = "#5e3c20";
        ctx.fillRect(tx, ty + 4, 4, 8);
        if (isPalm) {
            ctx.fillStyle = "#488f46";
            ctx.fillRect(tx - 4, ty, 4, 4);
            ctx.fillRect(tx + 4, ty, 4, 4);
            ctx.fillRect(tx, ty - 2, 4, 4);
            ctx.fillStyle = "#76bd5c";
            ctx.fillRect(tx, ty + 1, 4, 2);
        } else {
            ctx.fillStyle = "#3f6e34";
            ctx.fillRect(tx - 4, ty - 2, 12, 6);
            ctx.fillStyle = "#629446";
            ctx.fillRect(tx - 2, ty - 4, 8, 4);
        }
    }

    function drawPixelMap() {
        const canvas = document.getElementById("pixel-map");
        if (!canvas) return;
        const ctx = canvas.getContext("2d");
        const w = canvas.width;
        const h = canvas.height;
        ctx.imageSmoothingEnabled = false;

        // Chunky 8x8 pixel terrain tiles with dunes & hills
        const tile = 8;
        for (let py = 0; py < h; py += tile) {
            for (let px = 0; px < w; px += tile) {
                const isEgypt = px >= 168;
                const hash = ((px * 13 + py * 29) % 11);

                if (isEgypt) {
                    const duneWave = Math.sin((px + py * 0.5) * 0.08);
                    if (duneWave > 0.45) {
                        ctx.fillStyle = "#cfa252";
                    } else if (hash === 0 || hash === 1) {
                        ctx.fillStyle = "#b98e46";
                    } else if (hash === 2) {
                        ctx.fillStyle = "#916b2d";
                    } else {
                        ctx.fillStyle = "#a77d38";
                    }
                } else {
                    const hillWave = Math.cos((px * 0.07) - (py * 0.06));
                    if (hillWave > 0.45) {
                        ctx.fillStyle = "#6d7d43";
                    } else if (hash === 0 || hash === 1) {
                        ctx.fillStyle = "#5a6938";
                    } else if (hash === 2) {
                        ctx.fillStyle = "#3b4723";
                    } else {
                        ctx.fillStyle = "#4b592e";
                    }
                }
                ctx.fillRect(px, py, tile, tile);
            }
        }

        // Pixel border separating Canaan & Egypt
        for (let py = 0; py < h; py += 8) {
            ctx.fillStyle = "#7a5b32";
            ctx.fillRect(168, py, 4, 4);
        }

        // Chunky pixel river (Nile) with sandy banks & highlights
        for (let py = 0; py < h; py += 4) {
            const riverX = 216 + Math.round(Math.sin(py * 0.06) * 8);
            ctx.fillStyle = "#c4964b";
            ctx.fillRect(riverX - 4, py, 4, 4);
            ctx.fillRect(riverX + 12, py, 4, 4);

            ctx.fillStyle = "#266399";
            ctx.fillRect(riverX, py, 12, 4);
            ctx.fillStyle = "#5aa6e0";
            ctx.fillRect(riverX + 4, py, 4, 4);
        }

        // Pixel trees & palms scattered across the map
        drawPixelTree(ctx, 24, 68, false);
        drawPixelTree(ctx, 84, 20, false);
        drawPixelTree(ctx, 144, 118, false);
        drawPixelTree(ctx, 186, 36, true);
        drawPixelTree(ctx, 286, 108, true);

        // Pixelated trail connecting key locations
        ctx.fillStyle = "#f2cf7e";
        const pathPoints = [
            [52, 40], [118, 36], [192, 84], [256, 54], [242, 132]
        ];
        for (let i = 0; i < pathPoints.length - 1; i++) {
            const [x1, y1] = pathPoints[i];
            const [x2, y2] = pathPoints[i + 1];
            const steps = 18;
            for (let s = 0; s <= steps; s++) {
                const px = Math.round((x1 + ((x2 - x1) * s) / steps) / 4) * 4;
                const py = Math.round((y1 + ((y2 - y1) * s) / steps) / 4) * 4;
                ctx.fillRect(px, py, 4, 4);
            }
        }

        // Pixel location markers
        MAP_LOCATIONS.forEach(loc => {
            const isSelected = loc.id === currentLocationId;
            ctx.fillStyle = isSelected ? "#ffffff" : loc.color;
            ctx.fillRect(loc.x - 6, loc.y - 6, 12, 12);
            ctx.fillStyle = "#120e08";
            ctx.fillRect(loc.x - 3, loc.y - 3, 6, 6);

            ctx.font = "bold 7px monospace";
            ctx.fillStyle = "#fff7e0";
            const shortLabel = loc.title[lang].split(" ")[0];
            ctx.fillText(shortLabel, Math.max(4, Math.min(w - 42, loc.x - 14)), loc.y + 14);
        });

        drawDetailedCharacterSprite(ctx, playerPos.x, playerPos.y, CHARACTERS[selectedCharacterId], isMoving);
    }

    function renderShortChapters() {
        const tr = t();
        const list = document.getElementById("chapters-list");
        list.innerHTML = "";

        tr.shortChapters.forEach((ch, idx) => {
            const isReadingThis = readingChapterIndex === idx;
            const card = document.createElement("div");
            card.className = `chapter-card ${isReadingThis ? "reading" : ""}`;

            const parasHtml = ch.paragraphs
                .map(p => `<p class="chapter-card-body">${p}</p>`)
                .join("");

            const btnLabel = isReadingThis ? tr.btnStopChapter : tr.btnListenChapter;
            const btnHandler = isReadingThis ? "stopSpeech()" : `playChapterSpeech(${idx})`;

            card.innerHTML = `
                <div class="chapter-card-header">
                    <h3 class="chapter-card-title">${ch.title}</h3>
                    <div class="chapter-card-actions">
                        <button type="button" class="btn-audio ${isReadingThis ? "playing" : ""}" onclick="${btnHandler}">${btnLabel}</button>
                        <span class="chapter-card-pill">${ch.pill}</span>
                    </div>
                </div>
                <div class="chapter-paragraphs">${parasHtml}</div>
            `;
            list.appendChild(card);
        });
    }

    function switchLobbyTab(tabName) {
        stopSpeech();
        playTone(500, 0.06);
        activeLobbyTab = tabName;

        document.getElementById("tab-lobby").classList.toggle("active", tabName === "lobby");
        document.getElementById("tab-freeplay").classList.toggle("active", tabName === "freeplay");
        document.getElementById("tab-chapters").classList.toggle("active", tabName === "chapters");
        document.getElementById("tab-exam").classList.toggle("active", tabName === "exam");

        document.getElementById("lobby-main-view").classList.toggle("hidden", tabName !== "lobby");
        document.getElementById("lobby-freeplay-view").classList.toggle("hidden", tabName !== "freeplay");
        document.getElementById("lobby-chapters-view").classList.toggle("hidden", tabName !== "chapters");
        document.getElementById("lobby-exam-view").classList.toggle("hidden", tabName !== "exam");

        if (tabName === "lobby") {
            fetchServerRuns();
        } else if (tabName === "freeplay") {
            renderCharacterPicker();
            updateNearestLocation();
            drawPixelMap();
        }
    }

    function playTone(freq = 520, duration = 0.07) {
        if (!soundEnabled) return;
        try {
            if (!audioCtx) {
                const Ctx = window.AudioContext || window.webkitAudioContext;
                if (Ctx) audioCtx = new Ctx();
            }
            if (!audioCtx) return;
            if (audioCtx.state === "suspended") {
                audioCtx.resume();
            }
            const osc = audioCtx.createOscillator();
            const gain = audioCtx.createGain();
            osc.type = "triangle";
            osc.frequency.value = freq;
            gain.gain.setValueAtTime(0.04, audioCtx.currentTime);
            gain.gain.exponentialRampToValueAtTime(0.0001, audioCtx.currentTime + duration);
            osc.connect(gain);
            gain.connect(audioCtx.destination);
            osc.start();
            osc.stop(audioCtx.currentTime + duration);
        } catch (e) {}
    }

    function toggleSound() {
        soundEnabled = !soundEnabled;
        const btn = document.getElementById("btn-sound");
        btn.classList.toggle("active", soundEnabled);
        btn.innerText = soundEnabled ? t().soundOn : t().soundOff;
        if (soundEnabled) playTone(620, 0.07);
    }

    function clearTimer() {
        if (timerInterval) {
            clearInterval(timerInterval);
            timerInterval = null;
        }
    }

    function getActiveTimeLimit() {
        if (sessionType === "exam") return EXAM_TIME_LIMIT;
        if (modes[selectedMode].timed) return STORY_TIMED_LIMIT;
        return null;
    }

    function startQuestionTimer() {
        clearTimer();
        const badge = document.getElementById("timer-badge");
        const limit = getActiveTimeLimit();
        if (!limit) {
            badge.classList.add("hidden");
            return;
        }
        timeLeft = limit;
        badge.classList.remove("hidden", "urgent");
        badge.innerText = `${timeLeft}s`;

        timerInterval = setInterval(() => {
            timeLeft--;
            badge.innerText = `${Math.max(timeLeft, 0)}s`;
            const urgentThreshold = sessionType === "exam" ? 12 : 5;
            if (timeLeft <= urgentThreshold) {
                badge.classList.add("urgent");
                playTone(380, 0.05);
            }
            if (timeLeft <= 0) {
                clearTimer();
                handleTimeout();
            }
        }, 1000);
    }

    function renderDeltasBadges(deltasObj, isExamCorrect = null) {
        const tr = t();
        const container = document.getElementById("feedback-deltas");
        container.innerHTML = "";

        if (sessionType === "exam") {
            const span = document.createElement("span");
            span.className = `delta-chip ${isExamCorrect ? "pos" : "neg"}`;
            span.innerText = isExamCorrect ? tr.correctBadge : tr.incorrectBadge;
            container.appendChild(span);
            return;
        }

        const entries = [
            { label: tr.lblWisdom, val: deltasObj.wisdom },
            { label: tr.lblFaith, val: deltasObj.faith },
            { label: tr.lblRule, val: deltasObj.rule }
        ];

        const nonZero = entries.filter(item => item.val !== 0);
        if (!nonZero.length) {
            const span = document.createElement("span");
            span.className = "delta-chip";
            span.innerText = tr.noChangeLabel;
            container.appendChild(span);
            return;
        }

        nonZero.forEach(item => {
            const span = document.createElement("span");
            const isPos = item.val > 0;
            span.className = `delta-chip ${isPos ? "pos" : "neg"}`;
            const sign = isPos ? `+${item.val}` : `${item.val}`;
            span.innerText = `${sign} ${item.label}`;
            container.appendChild(span);
        });
    }

    function getCorrectExamChoice(q) {
        if (!q || !q.choices) return null;
        return q.choices.find(c => Boolean(c.correct)) || q.choices[0] || null;
    }

    function handleTimeout() {
        const tr = t();
        const q = activeQuestions[currentIndex];

        if (sessionType === "exam") {
            playTone(220, 0.16);
            history.push({
                qIdx: currentIndex,
                chosenText: tr.timeoutChoiceText,
                chosenObj: null,
                isCorrect: false,
                wisdom: 0,
                faith: 0,
                rule: 0
            });

            document.getElementById("choices-box").classList.add("hidden");
            const feedbackPanel = document.getElementById("feedback-panel");
            feedbackPanel.classList.remove("hidden");

            document.getElementById("feedback-ref").innerText = `${q.chapter} • ${tr.timeoutRef}`;
            renderDeltasBadges({ wisdom: 0, faith: 0, rule: 0 }, false);
            document.getElementById("feedback-note").innerText = tr.timeoutNote;
        } else {
            const penalty = { wisdom: -4, faith: -4, rule: -4 };
            stats.wisdom += penalty.wisdom;
            stats.faith += penalty.faith;
            stats.rule += penalty.rule;
            updateStatsUI();
            playTone(220, 0.16);

            history.push({
                qIdx: currentIndex,
                chosenText: tr.timeoutChoiceText,
                chosenObj: null,
                isCorrect: false,
                wisdom: penalty.wisdom,
                faith: penalty.faith,
                rule: penalty.rule
            });

            document.getElementById("choices-box").classList.add("hidden");
            const feedbackPanel = document.getElementById("feedback-panel");
            feedbackPanel.classList.remove("hidden");

            document.getElementById("feedback-ref").innerText = `${q.chapter} • ${tr.timeoutRef}`;
            renderDeltasBadges(penalty, null);
            document.getElementById("feedback-note").innerText = tr.timeoutNote;
        }

        const isLast = currentIndex + 1 >= activeQuestions.length;
        document.getElementById("ui-btn-next").innerText = isLast ? tr.btnFinish : tr.btnNext;
        pendingNextIndex = currentIndex + 1;
    }

    function t() {
        return i18n[lang];
    }

    function getSelectedModeTitle() {
        if (sessionType === "exam") return t().examModeLabel;
        const tr = t();
        const map = {
            balanced: tr.modeBalancedTitle,
            wise: tr.modeWiseTitle,
            hard: tr.modeHardTitle,
            timed: tr.modeTimedTitle
        };
        return map[selectedMode] || tr.modeBalancedTitle;
    }

    function formatDelta(label, delta) {
        if (delta === 0) return null;
        const sign = delta > 0 ? `+${delta}` : `${delta}`;
        return `${sign} ${label}`;
    }

    function setLanguage(newLang) {
        if (lang === newLang) return;
        stopSpeech();
        playTone(540, 0.06);
        lang = newLang;
        document.documentElement.lang = newLang;

        document.getElementById("lang-sk").classList.toggle("active", newLang === "sk");
        document.getElementById("lang-en").classList.toggle("active", newLang === "en");

        applyStaticTranslations();

        if (!document.getElementById("game-screen").classList.contains("hidden")) {
            renderQuestion();
        } else if (!document.getElementById("end-screen").classList.contains("hidden")) {
            showEnding();
        }
    }

    function applyStaticTranslations() {
        const tr = t();
        document.getElementById("ui-top-ref").innerHTML = tr.topRef;
        document.getElementById("btn-sound").innerText = soundEnabled ? tr.soundOn : tr.soundOff;
        document.getElementById("ui-title").innerText = tr.title;
        document.getElementById("ui-lead").innerText = tr.lead;
        document.getElementById("tab-lobby").innerText = tr.tabLobby;
        document.getElementById("tab-freeplay").innerText = tr.tabFreeplay;
        document.getElementById("tab-chapters").innerText = tr.tabChapters;
        document.getElementById("tab-exam").innerText = tr.tabExam;
        document.getElementById("ui-btn-play-all").innerText = tr.btnPlayAll;
        document.getElementById("ui-btn-stop-all").innerText = tr.btnStopAll;
        document.getElementById("ui-btn-start-from-chapters").innerText = tr.btnStartFromChapters;
        document.getElementById("ui-server-board-title").innerText = tr.serverBoardTitle;
        document.getElementById("exam-info-title").innerText = tr.examInfoTitle;
        document.getElementById("exam-info-desc").innerText = tr.examInfoDesc;
        document.getElementById("ui-btn-start-exam").innerText = tr.btnStartExam;
        document.getElementById("ui-weak-heading").innerText = tr.weakHeading;

        document.getElementById("guide-w-title").innerText = tr.guideWTitle;
        document.getElementById("guide-w-desc").innerText = tr.guideWDesc;
        document.getElementById("guide-f-title").innerText = tr.guideFTitle;
        document.getElementById("guide-f-desc").innerText = tr.guideFDesc;
        document.getElementById("guide-r-title").innerText = tr.guideRTitle;
        document.getElementById("guide-r-desc").innerText = tr.guideRDesc;

        document.getElementById("btn-reset-save").innerText = tr.btnResetSave;
        updateSaveBanner();
        renderEndingsGuide();
        renderServerRuns();
        renderCharacterPicker();
        updateNearestLocation();
        drawPixelMap();
        renderShortChapters();

        document.getElementById("ui-audio-title").innerText = tr.audioTitle;
        document.getElementById("ui-btn-listen").innerText = tr.btnListen;
        document.getElementById("ui-btn-stop").innerText = tr.btnStop;
        document.getElementById("summary-text").innerText = tr.summaryText;
        document.getElementById("audio-status").innerText = tr.audioIdle;
        document.getElementById("chapters-read-status").innerText = tr.audioIdle;

        document.getElementById("mode-balanced-title").innerText = tr.modeBalancedTitle;
        document.getElementById("mode-balanced-desc").innerText = tr.modeBalancedDesc;
        document.getElementById("mode-wise-title").innerText = tr.modeWiseTitle;
        document.getElementById("mode-wise-desc").innerText = tr.modeWiseDesc;
        document.getElementById("mode-hard-title").innerText = tr.modeHardTitle;
        document.getElementById("mode-hard-desc").innerText = tr.modeHardDesc;
        document.getElementById("mode-timed-title").innerText = tr.modeTimedTitle;
        document.getElementById("mode-timed-desc").innerText = tr.modeTimedDesc;

        document.getElementById("ui-btn-start").innerText = tr.btnStart;
        document.getElementById("lbl-wisdom").innerText = tr.lblWisdom;
        document.getElementById("lbl-faith").innerText = tr.lblFaith;
        document.getElementById("lbl-rule").innerText = tr.lblRule;
        document.getElementById("ui-btn-lobby").innerText = tr.btnLobby;
        document.getElementById("ui-shortcut-hint").innerText = tr.shortcutHint;

        document.getElementById("end-lbl-wisdom").innerText = tr.lblWisdom;
        document.getElementById("end-lbl-faith").innerText = tr.lblFaith;
        document.getElementById("end-lbl-rule").innerText = tr.lblRule;
        document.getElementById("ui-summary-heading").innerText = tr.summaryHeading;
        document.getElementById("ui-btn-copy").innerText = tr.btnCopy;
        document.getElementById("ui-btn-restart").innerText = tr.btnRestart;
        document.getElementById("ui-btn-lobby-end").innerText = tr.btnLobbyEnd;
    }

    function updateReadingStatus(msg) {
        const s1 = document.getElementById("audio-status");
        const s2 = document.getElementById("chapters-read-status");
        if (s1) s1.innerText = msg;
        if (s2) s2.innerText = msg;
    }

    function speakSingleUtterance(item, onCompleteItem) {
        const tr = t();
        if (!("speechSynthesis" in window)) {
            updateReadingStatus(tr.audioUnsupported);
            readingChapterIndex = null;
            readingAllChapters = false;
            speechQueue = [];
            renderShortChapters();
            return;
        }

        const utterance = new SpeechSynthesisUtterance(item.text);
        utterance.lang = tr.speechLang;
        utterance.rate = 0.98;

        utterance.onstart = () => {
            updateReadingStatus(item.startLabel || tr.audioSpeaking);
        };
        utterance.onend = () => {
            if (onCompleteItem) onCompleteItem();
        };
        utterance.onerror = () => {
            updateReadingStatus(tr.audioError);
            readingChapterIndex = null;
            readingAllChapters = false;
            speechQueue = [];
            renderShortChapters();
        };

        window.speechSynthesis.speak(utterance);
    }

    function runSpeechQueue() {
        const tr = t();
        if (!speechQueue.length) {
            const wasAll = readingAllChapters;
            readingChapterIndex = null;
            readingAllChapters = false;
            renderShortChapters();
            updateReadingStatus(wasAll ? tr.audioAllChaptersDone : tr.audioDone);
            return;
        }

        const current = speechQueue.shift();
        readingChapterIndex = typeof current.chapterIdx === "number" ? current.chapterIdx : null;
        renderShortChapters();

        speakSingleUtterance(current, () => {
            runSpeechQueue();
        });
    }

    function playSummarySpeech() {
        stopSpeech(false);
        const text = document.getElementById("summary-text").innerText;
        speechQueue = [{ text, startLabel: t().audioSpeaking, chapterIdx: null }];
        runSpeechQueue();
    }

    function playChapterSpeech(chapterIdx) {
        playTone(560, 0.06);
        const tr = t();
        const ch = tr.shortChapters[chapterIdx];
        if (!ch) return;
        stopSpeech(false);
        readingAllChapters = false;
        speechQueue = [{
            text: `${ch.title}. ${ch.paragraphs.join(" ")}`,
            startLabel: tr.audioChapterSpeaking(ch.pill),
            chapterIdx
        }];
        runSpeechQueue();
    }

    function playAllChapters() {
        playTone(600, 0.07);
        const tr = t();
        stopSpeech(false);
        readingAllChapters = true;
        speechQueue = tr.shortChapters.map((ch, idx) => ({
            text: `${ch.title}. ${ch.paragraphs.join(" ")}`,
            startLabel: tr.audioChapterSpeaking(ch.pill),
            chapterIdx: idx
        }));
        runSpeechQueue();
    }

    function stopSpeech(showStoppedStatus = true) {
        speechQueue = [];
        readingChapterIndex = null;
        readingAllChapters = false;
        if ("speechSynthesis" in window) {
            window.speechSynthesis.cancel();
        }
        renderShortChapters();
        if (showStoppedStatus) {
            updateReadingStatus(t().audioStopped);
        }
    }

    function selectMode(modeKey, element) {
        playTone(480, 0.06);
        selectedMode = modeKey;
        document.querySelectorAll(".mode-card").forEach(card => card.classList.remove("active"));
        element.classList.add("active");
    }

    function shuffleArray(arr) {
        const copy = arr.slice();
        for (let i = copy.length - 1; i > 0; i--) {
            const j = Math.floor(Math.random() * (i + 1));
            [copy[i], copy[j]] = [copy[j], copy[i]];
        }
        return copy;
    }

    function buildSessionQuestions(tr, type) {
        if (type === "exam") {
            return shuffleArray(tr.bibleExamQuestions).map(q => ({
                chapter: q.chapter,
                question: q.question,
                story: q.story,
                choices: shuffleArray(q.choices)
            }));
        }
        return tr.questions.map(q => ({
            chapter: q.chapter,
            question: q.question,
            story: q.story,
            choices: q.choices.slice()
        }));
    }

    function startGame(type = "story") {
        stopSpeech(false);
        clearTimer();
        playTone(660, 0.09);

        const tr = t();
        sessionType = type;
        activeQuestions = buildSessionQuestions(tr, type);

        const m = modes[selectedMode];
        stats = { wisdom: m.wisdom, faith: m.faith, rule: m.rule };
        examCorrectCount = 0;
        currentIndex = 0;
        history = [];
        pendingNextIndex = null;
        lastResolvedEnding = null;

        document.getElementById("stats-bar-game").classList.toggle("hidden", type === "exam");
        document.getElementById("stats-bar-end").classList.toggle("hidden", type === "exam");

        document.getElementById("lobby-shell").classList.add("hidden");
        document.getElementById("end-screen").classList.add("hidden");
        document.getElementById("game-screen").classList.remove("hidden");
        document.getElementById("feedback-panel").classList.add("hidden");
        document.getElementById("choices-box").classList.remove("hidden");

        updateStatsUI();
        renderQuestion();
    }

    function restartCurrentSession() {
        startGame(sessionType);
    }

    function backToLobby() {
        stopSpeech(false);
        clearTimer();
        playTone(420, 0.06);
        updateSaveBanner();
        renderEndingsGuide();
        document.getElementById("game-screen").classList.add("hidden");
        document.getElementById("end-screen").classList.add("hidden");
        document.getElementById("lobby-shell").classList.remove("hidden");
        switchLobbyTab(activeLobbyTab);
    }

    function updateStatsUI() {
        document.getElementById("stat-wisdom").innerText = stats.wisdom;
        document.getElementById("stat-faith").innerText = stats.faith;
        document.getElementById("stat-rule").innerText = stats.rule;
    }

    function renderQuestion() {
        if (currentIndex >= activeQuestions.length) {
            showEnding();
            return;
        }

        const q = activeQuestions[currentIndex];
        document.getElementById("chapter-badge").innerText = q.chapter;
        document.getElementById("step-text").innerText = t().stepFormat(currentIndex + 1, activeQuestions.length);
        document.getElementById("progress-bar").style.width = `${((currentIndex + 1) / activeQuestions.length) * 100}%`;
        document.getElementById("question-heading").innerText = q.question;
        document.getElementById("story-text").innerText = q.story;

        document.getElementById("feedback-panel").classList.add("hidden");
        const choicesBox = document.getElementById("choices-box");
        choicesBox.classList.remove("hidden");
        choicesBox.innerHTML = "";

        q.choices.forEach((choice, cIdx) => {
            const btn = document.createElement("button");
            btn.type = "button";
            btn.className = "choice-btn";
            btn.innerHTML = `<span class="choice-key">${cIdx + 1}</span><span>${choice.text}</span>`;
            btn.onclick = () => handleChoice(currentIndex, cIdx);
            choicesBox.appendChild(btn);
        });

        startQuestionTimer();
    }

    function handleChoice(qIdx, cIdx) {
        clearTimer();
        playTone(580, 0.07);

        const tr = t();
        const q = activeQuestions[qIdx];
        const choice = q.choices[cIdx];

        if (sessionType === "exam") {
            const isCorrect = Boolean(choice.correct);
            if (isCorrect) examCorrectCount++;

            history.push({
                qIdx,
                chosenText: choice.text,
                chosenObj: choice,
                isCorrect,
                wisdom: 0,
                faith: 0,
                rule: 0
            });

            document.getElementById("choices-box").classList.add("hidden");
            const feedbackPanel = document.getElementById("feedback-panel");
            feedbackPanel.classList.remove("hidden");

            document.getElementById("feedback-ref").innerText = choice.ref;
            renderDeltasBadges({ wisdom: 0, faith: 0, rule: 0 }, isCorrect);
            document.getElementById("feedback-note").innerText = choice.note;
        } else {
            stats.wisdom += choice.wisdom;
            stats.faith += choice.faith;
            stats.rule += choice.rule;
            updateStatsUI();

            history.push({
                qIdx,
                chosenText: choice.text,
                chosenObj: choice,
                isCorrect: null,
                wisdom: choice.wisdom,
                faith: choice.faith,
                rule: choice.rule
            });

            document.getElementById("choices-box").classList.add("hidden");
            const feedbackPanel = document.getElementById("feedback-panel");
            feedbackPanel.classList.remove("hidden");

            document.getElementById("feedback-ref").innerText = choice.ref;
            renderDeltasBadges(choice, null);
            document.getElementById("feedback-note").innerText = choice.note;
        }

        const isLast = qIdx + 1 >= activeQuestions.length;
        document.getElementById("ui-btn-next").innerText = isLast ? tr.btnFinish : tr.btnNext;
        pendingNextIndex = qIdx + 1;
    }

    function advanceFromFeedback() {
        playTone(620, 0.06);
        currentIndex = pendingNextIndex ?? (currentIndex + 1);
        pendingNextIndex = null;
        renderQuestion();
    }

    function resolveEnding(tr) {
        const total = stats.wisdom + stats.faith + stats.rule;
        const lastEntry = history[history.length - 1];
        const forgaveAtEnd = Boolean(lastEntry && lastEntry.chosenObj && lastEntry.chosenObj.faith >= 14);

        if (total >= 125 && stats.faith >= 50 && forgaveAtEnd) {
            return tr.endings.savior;
        }
        if (stats.faith >= stats.wisdom && stats.faith >= stats.rule && stats.faith >= 40) {
            return tr.endings.faithful;
        }
        if (stats.rule >= stats.faith && stats.rule >= 40 && total >= 70) {
            return tr.endings.governor;
        }
        if (total >= 65 && !forgaveAtEnd) {
            return tr.endings.strict;
        }
        return tr.endings.desert;
    }

    function resolveExamResult(tr) {
        const totalQuestions = activeQuestions.length;
        const weakItems = [];

        history.forEach(entry => {
            const q = activeQuestions[entry.qIdx];
            if (!q) return;
            if (!entry.isCorrect) {
                const correctChoice = getCorrectExamChoice(q);
                weakItems.push({
                    chapter: q.chapter,
                    question: q.question,
                    correctText: correctChoice ? correctChoice.text : ""
                });
            }
        });

        const pct = Math.round((examCorrectCount / Math.max(totalQuestions, 1)) * 100);
        const gradeObj = tr.examGrades.find(g => pct >= g.minPct) || tr.examGrades[tr.examGrades.length - 1];

        return {
            pct,
            correctCount: examCorrectCount,
            totalQuestions,
            weakItems,
            badge: gradeObj.grade,
            title: gradeObj.title,
            desc: `${gradeObj.desc} (${tr.examAccuracyLabel(pct, examCorrectCount, totalQuestions)})`
        };
    }

    function renderWeakSpots(tr, weakItems) {
        const box = document.getElementById("weak-spots-box");
        const list = document.getElementById("weak-spots-list");
        list.innerHTML = "";

        if (sessionType !== "exam" || !weakItems || !weakItems.length) {
            box.classList.add("hidden");
            return;
        }

        box.classList.remove("hidden");
        weakItems.forEach(item => {
            const li = document.createElement("li");
            li.className = "history-item";
            li.innerHTML = `<strong>${item.chapter}:</strong> ${item.question} — <span style="color: var(--positive);">${tr.recommendedChoicePrefix}: ${item.correctText}</span>`;
            list.appendChild(li);
        });
    }

    async function syncScoreToBackend(payload) {
        try {
            const res = await fetch("/api/scores", {
                method: "POST",
                headers: { "Content-Type": "application/json" },
                body: JSON.stringify(payload)
            });
            if (res.ok) {
                const data = await res.json();
                if (Array.isArray(data.recent_runs)) {
                    serverRecentRuns = data.recent_runs;
                    renderServerRuns();
                }
            }
        } catch (e) {}
    }

    function showEnding() {
        clearTimer();
        playTone(740, 0.14);

        const tr = t();
        document.getElementById("game-screen").classList.add("hidden");
        document.getElementById("end-screen").classList.remove("hidden");
        document.getElementById("copy-status").innerText = "";

        document.getElementById("end-mode-label").innerText = `${tr.modePrefix}: ${getSelectedModeTitle()}`;

        if (sessionType === "exam") {
            const examRes = resolveExamResult(tr);
            lastResolvedEnding = examRes;
            document.getElementById("end-total-score").innerText =
                tr.examScoreSummary(examRes.pct, examRes.correctCount, examRes.totalQuestions);
            document.getElementById("ui-end-top").innerText = tr.examEndTop;
            document.getElementById("ending-badge").innerText = examRes.badge;
            document.getElementById("ending-title").innerText = examRes.title;
            document.getElementById("ending-desc").innerText = examRes.desc;
            renderWeakSpots(tr, examRes.weakItems);

            syncScoreToBackend({
                mode: "joseph_exam_60s",
                ending_code: "exam_result",
                ending_title: examRes.title,
                wisdom: examRes.correctCount,
                faith: examRes.totalQuestions,
                rule: examRes.pct,
                total_score: examRes.pct,
                language: lang
            });
        } else {
            const totalScore = stats.wisdom + stats.faith + stats.rule;
            document.getElementById("end-total-score").innerText = `${tr.totalScorePrefix}: ${totalScore}`;
            document.getElementById("end-wisdom").innerText = stats.wisdom;
            document.getElementById("end-faith").innerText = stats.faith;
            document.getElementById("end-rule").innerText = stats.rule;

            const ending = resolveEnding(tr);
            lastResolvedEnding = ending;
            document.getElementById("ui-end-top").innerText = tr.endTop;
            document.getElementById("ending-badge").innerText = ending.badge;
            document.getElementById("ending-title").innerText = ending.title;
            document.getElementById("ending-desc").innerText = ending.desc;
            renderWeakSpots(tr, []);

            if (totalScore > saveData.bestScore) {
                saveData.bestScore = totalScore;
            }
            if (!saveData.unlockedEndings.includes(ending.code)) {
                saveData.unlockedEndings.push(ending.code);
            }
            persistSaveData();
            updateSaveBanner();
            renderEndingsGuide();

            syncScoreToBackend({
                mode: selectedMode,
                ending_code: ending.code,
                ending_title: ending.title,
                wisdom: stats.wisdom,
                faith: stats.faith,
                rule: stats.rule,
                total_score: totalScore,
                language: lang
            });
        }

        const listEl = document.getElementById("history-list");
        listEl.innerHTML = "";

        history.forEach((entry, idx) => {
            const q = activeQuestions[entry.qIdx];
            const choiceText = entry.chosenText || "";

            const li = document.createElement("li");
            li.className = "history-item";

            if (sessionType === "exam") {
                const statusLabel = entry.isCorrect ? tr.correctBadge : tr.incorrectBadge;
                const statusColor = entry.isCorrect ? "var(--positive)" : "#ff8b87";
                li.innerHTML = `<strong>${idx + 1}. ${q.chapter}:</strong> ${choiceText} <span style="color: ${statusColor};">(${statusLabel})</span>`;
            } else {
                const deltas = [
                    formatDelta(tr.lblWisdom, entry.wisdom),
                    formatDelta(tr.lblFaith, entry.faith),
                    formatDelta(tr.lblRule, entry.rule)
                ].filter(Boolean).join(", ");

                li.innerHTML = `<strong>${idx + 1}. ${q.chapter}:</strong> ${choiceText} <span style="color: var(--gold);">(${deltas || tr.noChangeLabel})</span>`;
            }

            listEl.appendChild(li);
        });
    }

    function copyResultSummary() {
        const tr = t();
        const endingTitle = lastResolvedEnding ? lastResolvedEnding.title : document.getElementById("ending-title").innerText;
        const modeTitle = getSelectedModeTitle();
        let text = "";

        if (sessionType === "exam" && lastResolvedEnding) {
            text = `${tr.title} — ${tr.examEndTop}: ${endingTitle} (${lastResolvedEnding.pct}%, ${lastResolvedEnding.correctCount}/${lastResolvedEnding.totalQuestions}) [${tr.modePrefix}: ${modeTitle}]`;
        } else {
            const total = stats.wisdom + stats.faith + stats.rule;
            text = `${tr.title} — ${endingTitle} [${tr.modePrefix}: ${modeTitle}] | ${tr.lblWisdom}: ${stats.wisdom}, ${tr.lblFaith}: ${stats.faith}, ${tr.lblRule}: ${stats.rule} | ${tr.totalScorePrefix}: ${total}`;
        }

        if (navigator.clipboard && navigator.clipboard.writeText) {
            navigator.clipboard.writeText(text).then(() => {
                playTone(680, 0.07);
                document.getElementById("copy-status").innerText = tr.copiedMsg;
            }).catch(() => {
                document.getElementById("copy-status").innerText = tr.copyFallbackMsg;
            });
        } else {
            document.getElementById("copy-status").innerText = tr.copyFallbackMsg;
        }
    }

    document.addEventListener("keydown", (e) => {
        const freeplayVisible =
            !document.getElementById("lobby-shell").classList.contains("hidden") &&
            activeLobbyTab === "freeplay";

        if (freeplayVisible) {
            if (e.key === "ArrowUp" || e.key === "w" || e.key === "W") {
                e.preventDefault();
                stepPlayer(0, -1);
                return;
            }
            if (e.key === "ArrowDown" || e.key === "s" || e.key === "S") {
                e.preventDefault();
                stepPlayer(0, 1);
                return;
            }
            if (e.key === "ArrowLeft" || e.key === "a" || e.key === "A") {
                e.preventDefault();
                stepPlayer(-1, 0);
                return;
            }
            if (e.key === "ArrowRight" || e.key === "d" || e.key === "D") {
                e.preventDefault();
                stepPlayer(1, 0);
                return;
            }
        }

        const gameVisible = !document.getElementById("game-screen").classList.contains("hidden");
        if (!gameVisible) return;

        const choicesVisible = !document.getElementById("choices-box").classList.contains("hidden");
        const feedbackVisible = !document.getElementById("feedback-panel").classList.contains("hidden");

        if (choicesVisible && ["1", "2", "3"].includes(e.key)) {
            const idx = parseInt(e.key, 10) - 1;
            const q = activeQuestions[currentIndex];
            if (q && q.choices[idx]) {
                e.preventDefault();
                handleChoice(currentIndex, idx);
            }
        } else if (feedbackVisible && (e.key === "Enter" || e.key === " ")) {
            e.preventDefault();
            advanceFromFeedback();
        }
    });

    applyStaticTranslations();
    fetchServerRuns();
</script>

</body>
</html>
"""


@app.get("/", response_class=HTMLResponse)
async def serve_game():
    return HTML_CONTENT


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
    record = submission.model_dump()
    records = save_persisted_score(record)
    return JSONResponse(
        status_code=201,
        content={
            "status": "saved",
            "total_runs": len(records),
            "recent_runs": records[-10:],
        },
    )
