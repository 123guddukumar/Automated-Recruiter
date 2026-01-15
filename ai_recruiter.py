from openai import OpenAI
import os
from dotenv import load_dotenv

load_dotenv()
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

def analyze_candidates(employees):
    results = []

    for emp in employees:
        title = emp["title"].lower()

        # Rule-based scoring (clear + explainable)
        score = 0
        if "react" in title:
            score += 30
        if "node" in title:
            score += 30
        if "mongo" in title:
            score += 20
        if "express" in title:
            score += 20

        prompt = f"""
You are an AI technical recruiter.

Candidate:
Name: {emp['name']}
Title: {emp['title']}

Give a short 1–2 line reasoning explaining MERN Stack suitability.
Do NOT include any score or labels.
"""

        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[{"role": "user", "content": prompt}]
        )

        reasoning = response.choices[0].message.content.strip()

        results.append({
            "name": emp["name"],
            "title": emp["title"],
            "match_score": score,
            "reasoning": reasoning
        })

    results.sort(key=lambda x: x["match_score"], reverse=True)
    return results
