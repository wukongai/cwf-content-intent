# 更新日志

## 1.0.0（2026-12-04 · 正式封版）

- 正式更名为 **《文章策略检查单》**（底层 Skill ID 保持 `cwf-content-intent` 兼容既有软链与编排入口），定位为写前诊断、写后核对共用的 6 项统一标尺。
- 彻底取消旧五项表叠加、复杂百分制打分与模板耦合，收口为一条直线不跳线的 6 项大白话 Checklist：
  1. `account_value`：账号价值
  2. `core_thesis_evidence`：核心观点 & 真实证据
  3. `audience_stance`：写给谁 & 站哪边
  4. `user_cognition`：用户认知
  5. `user_emotion`：用户情绪
  6. `user_action`：用户行为（支持 `➖ 不适用` 须给理由）
- 配套确定性校验脚本 `scripts/score_strategy_card.py`（schema `article-strategy-checklist-v1`，按 `✅/⚠️/❌` 输出 `GO / TUNE / HOLD` 与 64 位 SHA-256 指纹）及 8 项单元测试。
- 完成与 `一键发文`（v3.6.1）四层解耦接入（归属层 → 策略层 → 独立模板池 → 单轨文风 `cwf-personal-writing-style`），以及写后 `Step 6.0.R` 双评审同标尺 1:1 Check 与 HCE 立场保护项联动。

## 0.1.0（2026-11-08 · 初始安装版）

- 初始内容目标判断（目标用户分析 + 五项目标卡）安装至 CWF 项目级入口并接入一键发文 v3.5.12 与口播入口 0.1.1。
