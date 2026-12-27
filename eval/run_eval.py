import argparse
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from src.agent.rag import retrieve_policy

def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--mode", choices=["before", "after"], default="before")
    args = parser.parse_args()

    eval_path = ROOT / "eval" / "eval_set.json"
    questions = json.loads(eval_path.read_text(encoding="utf-8-sig"))

    top_k = 1 if args.mode == "before" else 2
    hits = 0
    cited = 0
    details = []

    for item in questions:
        results = retrieve_policy(item["query"], top_k=top_k)
        titles = [r["title"] for r in results]
        has_source = all(bool(r.get("source")) for r in results) and len(results) > 0
        ok = item["expected_section"] in titles
        if ok:
            hits += 1
        if has_source:
            cited += 1
        details.append({
            "id": item["id"],
            "ok": ok,
            "expected": item["expected_section"],
            "got": titles,
        })

    accuracy = hits / len(questions)
    citation_rate = cited / len(questions)

    out_dir = ROOT / "logs"
    out_dir.mkdir(parents=True, exist_ok=True)
    out_file = out_dir / f"eval_{args.mode}.json"
    summary = {
        "mode": args.mode,
        "top_k": top_k,
        "total": len(questions),
        "hits": hits,
        "accuracy": round(accuracy, 4),
        "citation_rate": round(citation_rate, 4),
        "details": details,
    }
    out_file.write_text(json.dumps(summary, ensure_ascii=False, indent=2), encoding="utf-8-sig")
    print(f"[{args.mode}] accuracy={accuracy:.2%} ({hits}/{len(questions)}), citation_rate={citation_rate:.2%}")

if __name__ == "__main__":
    main()

