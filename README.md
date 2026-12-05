# cwf-content-intent（文章策略检查单 Skill）

**文章策略检查单 Skill**：写前诊断方向、写后评估改稿的 **6 项大白话 Checklist**。用同一把尺子定清一篇内容给账号带来什么价值、核心观点与证据硬不硬，以及围绕目标用户的立场、认知、情绪与行为是否成立。

当前版本：`1.0.3`（支持独立写后核对、写后三审合流、单主线防分支与开篇直抛观点自检、`1+1` 单一顺滑行为承接约束）。

## 6 项大白话检查单（写前写后同一把尺子）

1. **账号价值**（`✅/⚠️/❌`）：这篇给账号带来什么？（流量涨粉 / 证明专业性 / 建立信任 / 引流私信 / 直接卖产品）
2. **核心观点 & 真实证据**（`✅/⚠️/❌`）：只讲透哪一个**具体核心观点（立论）** + 为什么成立？（有立场、可争辩、优先反认知，**开篇能直接抛观点，不靠前面讲道理/长铺垫藏立论**；**单主线只讲透这一件事**，写清本篇**不讲/坚决砍掉**哪些关联知识点、平行分支与内部沟通流水账）手上有什么真实案例、目录、实测截图或一手出处直接撑住这条主线？
3. **写给谁 & 站哪边**（`✅/⚠️/❌`）：写给哪类人、现在懂到哪/卡在哪？站在他的处境说话（不居高临下说教）
4. **用户认知**（`✅/⚠️/❌`）：相对起点，看完能搞懂什么、改变什么看法，或带走什么判断尺子？
5. **用户情绪**（`✅/⚠️/❌`）：戳中了他心里什么反差或没说透的话（张力）？看完希望他产生什么情绪或感受？
6. **用户行为**（`✅/⚠️/❌/➖`）：怎么从正文自然引出动作？遵循 **「1+1」单一顺滑承接**（1 个唯一核心主动作 ＋ 至多 1 个零摩擦顺手轻动作，或不设次动作；严禁叠加 2 个及以上有门槛动作）及入口在不在？谁最可能自然转给谁？

- **三档放行**：全 `✅` → 🟢 `GO`（直接开写）；无 `❌` 有 `⚠️` → 🟡 `TUNE`（补一下再写）；任一 `❌` → 🔴 `HOLD`（先别写）。
- **四层完全解耦 & 写后三审合流**：不绑具体模板结构、不绑个人文风、不绑特定赛道，既能单独用于写前诊断和写后评估，也能直接接入 CWF 内容工作流与 `一键发文`（v3.6.2）主链（写前定桩 + 写后显式调用，与内容专家盲审、AI 味评审三审合流）。
- **诚实边界**：只评估文章策略是否成立及正文是否兑现，不预测阅读量、点击率或成交率；不自动发布或篡改原文。

## 普通用户安装

使用标准 Skills CLI（发布到 GitHub 公开仓库后可用）：

```bash
npx skills add wukongai/cwf-content-intent --skill cwf-content-intent
```

完整使用提示词、写前/写后两种用法和宿主差异见 [安装与使用手册](docs/INSTALL.md)。

## 本地开发安装

在本仓库根目录执行：

```bash
npx skills add . --skill cwf-content-intent --copy --yes
```

若本机未安装 `npx skills`，可直接把 `skills/cwf-content-intent/` 复制到目标项目的 `.agents/skills/`（或对应宿主的项目 Skill 目录），再运行下方验证命令。

## 验证

```bash
python3 -B scripts/release_check.py
python3 -B -m unittest discover -s skills/cwf-content-intent/tests -p "test_*.py"
```

验证通过代表包结构、内部链接、零绝对路径/密钥扫描、6 项门禁校验器与单测全部通过；不代表真实流量或运营效果已验证。

## 目录结构

```text
cwf-content-intent/
├── README.md
├── VERSION
├── CHANGELOG.md
├── LICENSE
├── docs/
│   ├── INSTALL.md
│   └── RELEASE-CHECKLIST.md
├── scripts/
│   └── release_check.py
└── skills/
    └── cwf-content-intent/
        ├── SKILL.md
        ├── CHANGELOG.md
        ├── skill.contract.yaml
        ├── references/
        │   ├── decision-guide.md
        │   └── handoff.md
        ├── examples/
        │   └── one-card.md
        ├── scripts/
        │   └── score_strategy_card.py
        └── tests/
            └── test_score_strategy_card.py
```

## 维护来源与 CWF 关系

本 Skill 既是可独立安装使用的轻量 Skill，也是 **CWF 内容工作流** 写作主链的核心策略层。CWF 项目内的 `.agents/skills/cwf-content-intent/` 为唯一开发维护源，本仓库为对外独立分发包；迭代各维评判标准（主要维护 `references/decision-guide.md`）后须同步两边并重新运行 `scripts/release_check.py`。
