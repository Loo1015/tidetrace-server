# Agent Bad Case Evaluation Suite

本目录用于固化双 Agent（意图分流 + 后台结构化提取 + 前台陪伴）的回归评测集，每次改动 Prompt 或切换模型前运行验证。

- `cases.jsonl`：每行 1 条结构化评测样本（输入口述 + 精简目录上下文 + 期望 `mode` 与关键约束断言）。
- 后续阶段 B 接入 `ModelRouter` 后，在此补充 `run_eval.py` 自动化打分与 Token 成本统计。
