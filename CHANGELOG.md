# 更新日志

## 1.0.0（2026-12-04 · 首个独立分发封版）

- 正式推出 **《文章策略检查单》（`cwf-content-intent` v1.0.0）** 独立分发包，同时作为 CWF 内容工作流与 `一键发文` 的前置策略与后置核对标准模块。
- 确定 6 项大白话 Checklist（写前诊断、写后核对同一把尺子）：
  1. **账号价值**（`account_value`）
  2. **核心观点 & 真实证据**（`core_thesis_evidence`）
  3. **写给谁 & 站哪边**（`audience_stance`）
  4. **用户认知**（`user_cognition`）
  5. **用户情绪**（`user_emotion`）
  6. **用户行为**（`user_action`，支持 `➖ 不适用` 须给理由）
- 配套纯 Python 标准库零依赖校验脚本 `scripts/score_strategy_card.py`（`✅/⚠️/❌` 门禁判定 `GO / TUNE / HOLD` 与 64 位 SHA-256 冻结指纹）及 8 项单元测试。
- 策略层与专栏归属、文章模板结构、个人文风完全解耦，既可单独拿来审选题和成稿，也可直接接入 CWF / 一键发文写作流水线。
