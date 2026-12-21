#!/usr/bin/env python3
"""Lot du 21/12/2026 : C147-C167 programmés du 22 au 28/12/2026 (3 vidéos/jour/réseau).
Créneaux identiques au lot précédent (schedule_1412.py) : TikTok 10:00/12:00/18:00 · Instagram 11:00/12:30/18:00 ·
Facebook 10:00/12:00/17:00 · YouTube 14:00/15:00/16:00. Rotation quotidienne des catégories sur les créneaux.
Sortie : posts_2112.json (mêmes champs que posts.json)."""
import json, datetime as dt
import schedule as S
S.SLOTS = {"tiktok": ["10:00", "12:00", "18:00"], "instagram": ["11:00", "12:30", "18:00"],
           "facebook": ["10:00", "12:00", "17:00"], "youtube": ["14:00", "15:00", "16:00"]}
START = dt.date(2026, 12, 22)
CAL = [tuple(f"C{147 + 3 * i + j}" for j in range(3)) for i in range(7)]
cmap = {c["id"]: c for c in json.load(open("concepts.json", encoding="utf-8"))}
posts = []
for i, ids in enumerate(CAL):
    day = (START + dt.timedelta(i)).isoformat()
    for net, times in S.SLOTS.items():
        rot = i % 3; order = times[rot:] + times[:rot]
        for cid, t in zip(ids, order): posts.append(S.payload(net, cmap[cid], day, t))
json.dump(posts, open("posts_2112.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
json.dump({(START + dt.timedelta(i)).isoformat(): list(ids) for i, ids in enumerate(CAL)}, open("calendar_2112.json", "w"), indent=1)
from collections import Counter; print(len(posts), Counter(p["network"] for p in posts))
