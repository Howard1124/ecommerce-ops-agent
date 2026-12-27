from pathlib import Path

KB_PATH = Path("data/kb/policies.md")

def retrieve_policy(query: str, top_k: int = 2) -> list[dict]:
    if not KB_PATH.exists():
        return []
    text = KB_PATH.read_text(encoding="utf-8")
    sections = [s.strip() for s in text.split("\n## ") if s.strip()]
    scored = []
    for idx, sec in enumerate(sections):
        title = sec.splitlines()[0].replace("#", "").strip()
        score = sum(1 for ch in set(query) if ch in sec and not ch.isspace())
        scored.append((score, idx, title, sec))
    scored.sort(key=lambda x: x[0], reverse=True)
    results = []
    for score, idx, title, sec in scored[:top_k]:
        results.append({
            "source": "data/kb/policies.md",
            "section_id": idx,
            "title": title,
            "score": score,
            "snippet": sec[:240],
        })
    return results
