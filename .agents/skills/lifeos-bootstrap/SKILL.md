---
name: lifeos-bootstrap
description: Bootstrap a blank LifeOS vault via user-authorized local archaeology + interactive verification, or run periodic Lint health checks on an existing LifeOS vault.
---

# LifeOS Bootstrap & Maintenance Skill

本技能提供两大工作流：**① 空白仓库的半小时冷启动初始化（`Bootstrap`）** 与 **② 长期运行后的周期健康巡检（`Lint`）**。

---

## 工作流 A：冷启动初始化（Bootstrap）

当用户的 `PROFILE.md` 仍处于模板初始态，或用户要求“初始化我的 LifeOS”时，严格按以下 4 步推进：

### 第 1 步：确认数据源授权范围（先请示，不越界盲扫）
向用户简明列出本机可辅助拼出初版底牌的候选只读数据源，请用户勾选或一句话授权：
1. **本地简历与个人主页/作品集仓库**（最高信噪比：教育、履历、技能树）；
2. **本地代码工作区概览**（识别当前主业技术栈、个人开源项目与副业积木）；
3. **现有笔记库 / 知识库（如 Obsidian / Notion 导出）**（识别原创灵感与长期关注赛道）；
4. **本地历史 AI 对话归档或指定即时通讯归档**（可选，须严守原始数据不拷入 `LifeOS`、凭证全脱敏红线）；
5. **纯口述访谈模式**（不扫本地文件，直接由 AI 逐题采访用户 10 分钟生成底牌）。

### 第 2 步：并行只读考古与 `draft` 初版编译
- 若数据源体量较大，优先派发只读子代理（Subagents）分区提取结构化事实，避免原始流水撑爆主会话上下文。
- 将提取结果填入：
  - `PROFILE.md`（我是谁）
  - `SOUL.md`（提炼 4～6 条全序 `"X over Y"` 真实取舍价值栈与性格反内耗护栏）
  - `wiki/index.md`（≤180 行的此刻人生快照与单行路由）
  - `wiki/GOALS.md`（Telos 因果链：当前痛点 → 阶段使命 → P0-P3 目标 → 停做清单）
  - `wiki/areas/*.md`、`wiki/people/`、`wiki/projects/`
- **防幻觉铁律**：首轮由 AI 挖掘生成的所有文档必须设置 `status: draft`，每项关键判断注明来源依据；绝不写入任何密码、API Key、身份证号或银行卡号；顺手产出首份全景总结报告 `wiki/reviews/YYYY-MM-DD-initial-life-snapshot.md`。

### 第 3 步：人工纠偏与 `verified` 晋升（The Verification Fold）
- 向用户呈现一页精炼的《当前人生状态全景总结》，并列出 **3～6 个跨源存疑或缺失的关键问题**（如最新体重/健康状态、真实存款安全垫、最新副业意向、是否有 AI 误读的细节）。
- 根据用户的亲口纠偏执行**全库清扫更新（Retraction Walk）**，清除一切误判残留，并将已核实的核心主档正式更新为 `status: verified`（填入 `verified_at: YYYY-MM-DD`），记录首条 `wiki/log/YYYY-MM.md`。

### 第 4 步：按话题拆出干净的专题新对话
- 初始化完成后，引导用户保持创世贴封存，针对当下最想推进的 1～3 个具体议题（如副业变现、健康计划、大额财务/安居规划）在 `LifeOS` 项目内新建独立对话，验证自动索引体验。

---

## 工作流 B：周期健康巡检（Lint）

当用户要求“巡检 / 整理一下 LifeOS”或距离上次更新超过 30～90 天时执行：

1. **运行确定性脚本**：执行 `python3 tools/lint_lifeos.py` 检查 `wiki/index.md` 行数是否超 200 行预算、是否存在断链或疑似敏感凭证混入。
2. **排查过时状态（Staleness & Supersession）**：扫描 `wiki/GOALS.md` 与 `wiki/areas/*.md` 中已过期的阶段目标、已结清的账目或已化解的旧事件，询问用户最新进展后原地更新主档，并将旧记录标为 `status: archived`。
3. **跨页矛盾检查**：核对 `PROFILE.md`、`wiki/index.md` 与各 `wiki/areas/*.md` 之间的核心数字/状态是否一致，向用户汇报变更摘要。
