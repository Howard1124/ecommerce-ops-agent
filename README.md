# 電商營運可自我改進 AI Agent 平台 (E-commerce Ops Agent)

資訊安全／AI Agent 期末專案（路線 A）— 單人組：王冠皓（S13490050）

## 一行指令啟動
docker compose up --build

## 評分對照表（只看 v1.0 tag）
- S1 Agent 與工具（12 分）：`src/agent/loop.py`、`src/mcp_server/server.py`、`docs/evidence/s1_agent_hitl.png`
- S2 RAG 與小型評估（8 分）：`src/agent/rag.py`、`eval/eval_set.json`、`docs/EVAL.md`、`docs/evidence/s2_eval.png`
- S3 一次自我改進（8 分）：`docs/EVAL.md`、`docs/evidence/s3_before_after.png`
- S4 容器化與 CI（8 分）：`compose.yaml`、`Dockerfile`、`.github/workflows/ci.yml`、`docs/evidence/s4_ci_green.png`
- S5 文件（4 分）：`README.md`、`docs/GOVERNANCE.md`、`AGENTS.md`、`docs/AI_USAGE.md`、`CONTRIBUTIONS.md`
- S6 發表（10 分）：現場 10 分鐘 Demo + 3 分鐘 Q&A
