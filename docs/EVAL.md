# 評估與自我改進報告 (EVAL.md)

## S2：RAG 10 題評估集基準（改進前 `top_k=1`）
- 評估集：`eval/eval_set.json`（共 10 題電商政策題）
- 輸出明細：`logs/eval_before.json`
- 結果：見下方對照表

## S3：一次自我改進前後數字
- 失敗案例分析：在 `before` 模式（僅取 `top_k=1` 且純字元交集計分）下，部分跨政策或措辭較短的問題容易漏掉正確段落。
- 改進措施：調整檢索策略至 `top_k=2` 並強制輸出 `source` 引用來源。
- 輸出明細：`logs/eval_after.json`

| 階段 | top_k | 命中題數 | 準確率 (Accuracy) | 引用來源率 |
| :--- | :---: | :---: | :---: | :---: |
| 改進前 (before) | 1 | 見 `logs/eval_before.json` | 見 `logs/eval_before.json` | 見 `logs/eval_before.json` |
| 改進後 (after) | 2 | 見 `logs/eval_after.json` | 見 `logs/eval_after.json` | 見 `logs/eval_after.json` |
