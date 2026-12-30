"""Select from checked evidence. Run with JSON on stdin. No network or saved history."""
import calendar
import json
import sys
from datetime import date
from pathlib import Path

DATA = json.loads((Path(__file__).resolve().parents[1]/"references/source-candidates.json").read_text())


def display_color(row):
    family = row["family"]
    name = row["color"].rstrip("色")
    shade = row.get("shade", "")
    if shade not in ("深", "浅"):
        shade = ""
    if not shade and name.startswith(("深", "浅", "淡", "淺")):
        shade = "深" if name.startswith("深") else "浅"
    if not shade and name in ("酒红", "栗红", "藏蓝", "ネイビー", "薄紅"):
        shade = "浅" if name == "薄紅" else "深"
    return shade + family


def select(request):
    day = date.fromisoformat(request["date"])
    sign = request["sign"]
    used = set()
    previous = None
    for row in request.get("history", []):
        when = date.fromisoformat(row["date"])
        if row["sign"] != sign or when == day or (when > day and row.get("preview") is True):
            continue
        if when.isocalendar()[:2] == day.isocalendar()[:2] or abs((day-when).days) == 1:
            used.add(row["family"])
            if (day-when).days == 1 and row["scope"] == "weekly":
                previous = row["author"]
    trace = []
    for scope in ("daily", "weekly", "monthly"):
        order = (DATA["monthly_fallback"] if scope == "monthly"
                 else DATA["published_rankings"][scope+"_colors"])
        if not order:
            raise ValueError("Missing source order")
        if scope == "weekly":
            start = day.weekday() % len(order)
            order = order[start:] + order[:start]
            if previous in order:
                order = [a for a in order if a != previous] + [previous]
        for author in order:
            key = scope + "/" + author
            row = request["checks"].get(key)
            if row is None:
                return dict(next_check=key, trace=trace)
            if row.get("failure"):
                trace.append([key, row["failure"]])
                continue
            if row.get("verified") is not True or not row.get("url") or row.get("sign") != sign or row.get("scope") != scope:
                trace.append([key, "invalid evidence"])
                continue
            start, end = map(date.fromisoformat, (row["start"], row["end"]))
            if not start <= day <= end or (scope == "daily" and start != end) or (
                scope == "weekly" and not 1 <= (end-start).days <= 6) or (
                scope == "monthly" and (start.day != 1 or end.month != day.month or
                start.month != day.month or end.year != start.year or
                end.day != calendar.monthrange(day.year, day.month)[1])):
                trace.append([key, "wrong period"])
                continue
            if not row.get("color") or not row.get("family") or row["family"] in used:
                trace.append([key, "missing or repeated color"])
                continue
            return dict(date=day.isoformat(), sign=sign, scope=scope, author=author,
                        preview=request.get("preview") is True,
                        display_color=display_color(row), color=row["color"], family=row["family"], url=row["url"], trace=trace)
    return dict(unavailable=True, trace=trace)


if __name__ == "__main__":
    print(json.dumps(select(json.load(sys.stdin)), ensure_ascii=False))
