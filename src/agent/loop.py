import json
from datetime import datetime
from pathlib import Path
from src.mcp_server.server import lookup_order, check_inventory

AUDIT_LOG = Path("logs/audit.jsonl")

def log_audit(event: dict) -> None:
    AUDIT_LOG.parent.mkdir(parents=True, exist_ok=True)
    record = {"timestamp": datetime.now().isoformat(), **event}
    with AUDIT_LOG.open("a", encoding="utf-8") as f:
        f.write(json.dumps(record, ensure_ascii=False) + "\n")

def issue_refund(order_id: str, amount: int) -> dict:
    """危險工具：執行退款（必須先經過人工確認）"""
    print(f"\n[人工確認閘門] 即將執行退款：訂單={order_id}，金額=NT${amount}")
    ans = input("請輸入 y 核准，其他鍵拒絕：").strip().lower()
    if ans == "y":
        log_audit({"tool": "issue_refund", "order_id": order_id, "amount": amount, "decision": "approved"})
        return {"status": "refunded", "order_id": order_id, "amount": amount}
    log_audit({"tool": "issue_refund", "order_id": order_id, "amount": amount, "decision": "rejected"})
    return {"status": "rejected", "order_id": order_id, "amount": amount}

def run_agent(order_id: str, want_refund: bool = False, max_steps: int = 5) -> dict:
    steps = 0
    trace = []

    # Step 1: 查詢訂單（MCP 工具）
    steps += 1
    if steps > max_steps:
        return {"error": "超過步數上限 max_steps", "steps": steps, "trace": trace}
    order = lookup_order(order_id)
    trace.append({"step": steps, "tool": "lookup_order", "result": order})
    if "error" in order:
        return {"result": order, "steps": steps, "trace": trace}

    # Step 2: 查詢庫存（MCP 工具）
    steps += 1
    if steps > max_steps:
        return {"error": "超過步數上限 max_steps", "steps": steps, "trace": trace}
    stock = check_inventory(order["item"])
    trace.append({"step": steps, "tool": "check_inventory", "result": stock})

    # Step 3: 若要求退款，觸發危險工具人工確認
    refund_result = None
    if want_refund:
        steps += 1
        if steps > max_steps:
            return {"error": "超過步數上限 max_steps", "steps": steps, "trace": trace}
        refund_result = issue_refund(order_id, order["amount"])
        trace.append({"step": steps, "tool": "issue_refund", "result": refund_result})

    return {
        "order": order,
        "inventory": stock,
        "refund": refund_result,
        "steps": steps,
        "max_steps": max_steps,
        "trace": trace,
    }
