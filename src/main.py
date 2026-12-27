import json
from src.agent.loop import run_agent

if __name__ == "__main__":
    print("=== 電商營運 AI Agent Demo (S1) ===")
    result = run_agent(order_id="ORD-1001", want_refund=True, max_steps=5)
    print("\n=== 執行結果 ===")
    print(json.dumps(result, ensure_ascii=False, indent=2))
