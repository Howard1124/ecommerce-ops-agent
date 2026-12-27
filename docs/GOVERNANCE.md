# 治理說明 (GOVERNANCE)
- 工具權限分級：`lookup_order`、`check_inventory` 為唯讀；`issue_refund` 為高風險操作，必須人工確認（approve/reject）。
- 主要風險：越權退款、Prompt Injection、RAG 檢索失準。
- 留存紀錄：`logs/audit.jsonl`（時間戳、工具名稱、訂單編號、金額、核准/拒絕結果）、`logs/eval_before.json`、`logs/eval_after.json`。