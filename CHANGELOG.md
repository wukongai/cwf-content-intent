# 更新日志

## 1.0.3（2026-12-05 · 单主线防分支、开篇直抛观点与 1+1 单一行为承接）

- **第 2 项 `core_thesis_evidence` 收紧单主线与开篇直抛约束**：明确全篇只死磕 1 个核心观点、把 1 件事讲透；将“塞入 2 个及以上并列大观点、平行分支/知识点大杂烩、把内部沟通交流/试错流水账倒进正文、以及写后发现开头大段讲道理把立论藏在后面”纳入 `❌ HOLD` 拦截；标准交付格式新增「单主线只讲这一件事」与「本篇不讲/坚决砍掉」显式栏位，并在 `references/decision-guide.md` 补充第 4 条单主线尺子与 Hook+Skill 反例。
- **第 6 项 `user_action` 固化「1+1」单一顺滑承接约束**：每篇只推 **1 个唯一核心主动作**（至多配 **1 个零摩擦顺手轻动作**如关注/收藏，或不设次动作）；严禁叠加 2 个及以上有门槛动作（如又评论又下载又购买），违者判 `❌ HOLD`；自然转发场景不作为文末叠加的第三个操作指令。
- 更新 `references/handoff.md`、`examples/one-card.md`（补充多分支/多动作拦截反例 3）及 `tests/test_score_strategy_card.py` 防漂移回归测试；6 项键名、顺序、门禁规则与 `score_strategy_card.py` 接口完全向后兼容。

## 1.0.2（2026-12-05 · 统一「核心观点」口径并明确立论标准）

- 统一 `SKILL.md` 与 `references/decision-guide.md` 口径：全链路统一称 **「核心观点」**，移除易导致立论弱化的“核心判断”混用称谓。
- 在 `references/decision-guide.md` 补强第 2 项 `core_thesis_evidence` 立论自检：明确合格核心观点 3 条尺子（是具体结论而非泛泛大概念/话题词、可争辩有立场并优先反认知、能一句先抛结论再讲来由），新增 3 组「伪观点（❌）→ 顺常识（⚠️）→ 反认知真观点（✅）」对照表，并将“只有泛概念/正确废话、无明确立论”纳入 `❌ HOLD` 拦截，“结论偏平淡/顺常识”纳入 `⚠️ TUNE` 提示。
- 在 `examples/one-card.md` 补充伪观点触发 `🔴 HOLD` 的反例，在 `tests/test_score_strategy_card.py` 新增口径与立论标准防漂移回归测试；6 项键名、顺序、门禁规则与 `score_strategy_card.py` 接口完全向后兼容。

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
