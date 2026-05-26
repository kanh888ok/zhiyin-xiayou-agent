
from __future__ import annotations

import pandas as pd
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA_DIR = ROOT / "data"

def load_spots() -> pd.DataFrame:
    return pd.read_csv(DATA_DIR / "hanyang_spots.csv")

def load_merchants() -> pd.DataFrame:
    return pd.read_csv(DATA_DIR / "hanyang_merchants.csv")

def load_events() -> pd.DataFrame:
    return pd.read_csv(DATA_DIR / "sample_events.csv")

def _score_text(row_text: str, keywords: list[str]) -> int:
    text = row_text.lower()
    return sum(1 for k in keywords if k and k.lower() in text)

def recommend_spots(interests: list[str], want_night: bool, want_lobster: bool, hours: float) -> pd.DataFrame:
    spots = load_spots().copy()
    keywords = list(interests)
    if want_night:
        keywords += ["夜游", "夜经济", "江景"]
    if want_lobster:
        keywords += ["小龙虾", "餐饮", "商圈"]
    spots["score"] = spots.apply(lambda r: _score_text(" ".join(map(str, r.values)), keywords), axis=1)
    # duration constraint: select enough but not too many
    max_stops = 3 if hours <= 3 else 4 if hours <= 6 else 5
    selected = spots.sort_values(["score", "duration_min"], ascending=[False, True]).head(max_stops)
    # ensure cultural anchor included when possible
    if "古琴台" not in selected["name"].values and len(selected) > 0:
        guqin = spots[spots["name"] == "古琴台"]
        selected = pd.concat([guqin, selected]).drop_duplicates("name").head(max_stops)
    return selected.reset_index(drop=True)

def recommend_merchants(route_df: pd.DataFrame, want_lobster: bool, budget: str, companion: str) -> pd.DataFrame:
    merchants = load_merchants().copy()
    route_names = " ".join(route_df["name"].tolist()) if not route_df.empty else ""
    keywords = [companion]
    if want_lobster:
        keywords += ["小龙虾", "夜宵", "江景"]
    if "低" in budget:
        max_price = 70
    elif "高" in budget:
        max_price = 999
    else:
        max_price = 120
    merchants["score"] = merchants.apply(
        lambda r: _score_text(" ".join(map(str, r.values)) + " " + route_names, keywords) + (1 if r["avg_price"] <= max_price else 0),
        axis=1
    )
    return merchants.sort_values(["score", "avg_price"], ascending=[False, True]).head(2).reset_index(drop=True)

def make_timeline(route_df: pd.DataFrame, start_time: str) -> list[dict]:
    # simple fixed timeline; enough for demo
    hour, minute = [int(x) for x in start_time.split(":")]
    current = hour * 60 + minute
    rows = []
    for _, r in route_df.iterrows():
        start = current
        end = current + int(r["duration_min"])
        rows.append({
            "time": f"{start//60:02d}:{start%60:02d}-{end//60:02d}:{end%60:02d}",
            "place": r["name"],
            "reason": r["description"]
        })
        current = end + 20
    return rows
