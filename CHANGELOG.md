# 更新日志

## 1.0.1（2026-12-05 · 写后核对显式接入三审合流）

- 在 `SKILL.md` 新增 **「写后核对模式」** 标准交付格式，明确支持「有写前卡按指纹 1:1 对照」与「无写前卡从成稿正文反推」两种写后评估场景，均须经 `score_strategy_card.py` 输出写后 `✅/⚠️/❌`、`GO/TUNE/HOLD` 与写后核对指纹。
- 更新 `references/handoff.md` 与 `一键发文`（v3.6.2）对齐：`Step 6.0.R` 升级为 **写后三审合流**（`content-expert-review` 盲审 ＋ 显式调用 `cwf-content-intent` 写后 6 项核对 ＋ `ai-writing-risk-review` 立场保护），统一汇入 `审稿汇总.md`，不设综合总分。
- 6 项键名、顺序、门禁规则与 `score_strategy_card.py` 接口完全向后兼容。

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
