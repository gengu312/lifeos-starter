# LifeOS Starter

> **File over App · Local-First · Zero Vendor Lock-in · Progressive Context Disclosure**
>
> 一套**纯本地 Markdown + 零数据库依赖**的个人全景记忆与人生战略工作台（Personal Context OS）。不绑死任何第三方记忆 SaaS 或向量黑盒，不污染日常写代码的全局 Agent 记忆，兼容 Claude Code、Codex、OpenCode、T3 Code、Cursor、Obsidian 及未来任何大模型。

---

## 为什么做这套系统？（解决三个真实痛点）

1. **第三方记忆黑盒锁死与隐私焦虑**：云端 Memory 或专有数据库一旦停服、换客户端或切模型就得从零重新交代“我是谁”，且核心人生规划、财务与家庭思考不便交给第三方平台托管。
2. **“全局记忆污染写代码” vs “生活与技术能力割裂”**：如果把人生迷茫、副业点子和家庭琐事塞进 Coding Agent 的全局记忆，日常修 Bug 时既浪费 Token 又干扰注意力；但如果完全不建个人底牌，聊职业抉择或副业方向时 AI 又只能说正确的废话。
3. **空白模板“Fork 完三天就吃灰” & 长期使用变垃圾场**：传统笔记模板让人对着空白表格手填，冷启动门槛极高；而“有问必存”的自动记忆又会把随口问的夜宵、快递流水全塞进库里，半年后检索串味失效。

---

## 站在巨人的肩膀上：五大开源范式融合 + 两项实战创新

`LifeOS Starter` 深度吸收了开源社区经过实战检验的五大纯文本范式，并砍掉了过度工程化的繁琐流程：

| 灵感来源 | 吸收进本框架的核心机制 | 本框架的轻量化改良 |
| :--- | :--- | :--- |
| **[`danielmiessler/Telos`](https://github.com/danielmiessler/Telos)** | `wiki/GOALS.md` 的 **Problems → Mission → P0-P3 指数权重目标 → Stop-Doing 停做清单 → 认知纠偏账本** 因果链 | 将单巨型文件拆入 L2 专题层，随年份增长不撑爆上下文 |
| **Andrej Karpathy [`LLM Wiki`](https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f)** | **入库即编译（替代碎片化向量 RAG）** + `wiki/index.md`（薄路由）与 `wiki/log/`（时序演进账本）双枢轴 | 保持零向量库进程依赖；预留千篇规模后的本地只读检索扩展口 |
| **[`AlexHagemeister/exocortex`](https://github.com/AlexHagemeister/exocortex)** | **`notes/`（人类原话只读圣域）与 `wiki/`（AI 编译层）物理隔离** + `draft / verified` 状态分级与句内出处（反洗白推断） | 去除繁杂的状态哈希管线，浓缩为任何 LLM 开箱可读的 Markdown 契约 |
| **[`mifisher/personal-os`](https://github.com/mifisher/personal-os)** | **根目录三明治控制面解耦**：`AGENTS.md`（运转宪法）+ `PROFILE.md`（我是谁）+ `SOUL.md`（价值与沟通边界） | 统一兼容全系 Coding Agent 的根目录自动加载协议 |
| **[`jasonhnd/life_OS`](https://github.com/jasonhnd/life_OS)** | `SOUL.md` 的 **`"X over Y"` 全序真实取舍句式** + 重大决策账本 `reopen_condition` + 原地标 `archived` 防搬家断链 | 摒弃多角色强制官僚剧场，日常问答零仪式直答 |

### 本项目的两项独创工作流
1. **半小时「全机考古 → 语音纠偏」冷启动 Skill（`.agents/skills/lifeos-bootstrap/`）**：告别手填空白表格。内置初始化 Skill 引导你的本地 Agent 在授权范围内并行只读扫描你的简历、代码仓、笔记库或历史 AI 对话导出，自动编译出带出处的 `status: draft` 初版底牌，再通过一问一答纠偏访谈升格为 `status: verified`。
2. **「三级金字塔渐进读取」+「三层防垃圾沉淀漏斗」**：
   - **读取不爆上下文**：每次新开对话仅先读 L1 薄入口（`< 3,500 Tokens`），按话题精准点开 1～3 个 L2 领域主档，L3 历史记录平时 0 Token 休眠。
   - **写入不留垃圾**：日常琐碎生活咨询执行 **L0 只读不落盘**；客观进展走 **L1 轻量归档**；核心底牌与目标变更走 **L2 本人确认保护**。

---

## 目录架构

```text
lifeos-starter/
├── AGENTS.md                        # 【唯一运行契约】L1→L3 渐进读取、三层沉淀漏斗、读写边界与隐私红线
├── PROFILE.md                       # 【我是谁】基础身份、求学与职业主线、技术/资源底牌、核心关系速查
├── SOUL.md                          # 【价值与心法】全序 "X over Y" 价值栈、性格双刃剑与反内耗护栏、参谋沟通契约
├── .agents/skills/lifeos-bootstrap/ # 【冷启动与巡检 Skill】全机只读考古初始化 + Grill-Me 纠偏 + 周期 Lint
│   └── SKILL.md
├── notes/                           # 【人类原话圣域 · Agent 正文只读】亲笔信件、口述原文与随手闪念 inbox.md
├── wiki/                            # 【结构化复利知识层 · 状态演进 + 句内出处】
│   ├── index.md                     #   L1 总控地图：此刻人生快照 + 全库单行文件路由（严格 ≤200 行）
│   ├── GOALS.md                     #   Telos 对齐中枢：痛点 → 使命 → P0-P3 目标 → 停做清单 → 认知纠偏
│   ├── areas/                       #   L2 核心生命域当前态（career / side-hustles / finance / health / relationships / lifestyle）
│   ├── people/                      #   重要人际与协作网络图谱
│   ├── projects/                    #   个人项目资产与可复用积木矩阵
│   ├── decisions/                   #   跨期重大决策账本（含 reopen_condition 与 supersedes）
│   ├── reviews/                     #   阶段性全景人生状态复盘
│   └── log/                         #   可 grep 的时序演进账本
└── tools/
    └── lint_lifeos.py               # 【可选零依赖脚本】检查 index 行数预算、Markdown 断链与疑似密钥泄露
```

---

## 3 分钟快速上手（Quick Start）

1. **创建你自己的私有仓库（切勿设为 Public！）**
   点击右上角 **`Use this template`** 创建一个 **GitHub Private（私有）仓库**（如 `my-lifeos`），克隆到本地工作区：
   ```bash
   git clone git@github.com:<your-name>/my-lifeos.git ~/WorkSpace/LifeOS
   ```
2. **一句话完成冷启动考古与纠偏**
   在你的 Coding Agent（Claude Code / Codex / OpenCode / T3 Code / Cursor）中将 `~/WorkSpace/LifeOS` 作为独立项目打开，发送：
   > “请读取 `.agents/skills/lifeos-bootstrap/SKILL.md`，帮我初始化我的 LifeOS 底牌。”
3. **日常零负担使用**
   - 写业务代码时留在你的代码项目里（零干扰）；
   - 凡是聊**职业抉择、副业探索、财务买房、健身减脂、关系沟通或阶段复盘**，直接在 `LifeOS` 项目下**新建对话（New Thread）**即可自动索引你的全景底牌，按话题独立深聊。
4. **本地健康自检（可选）**
   ```bash
   python3 tools/lint_lifeos.py
   ```

---

## 隐私与安全建议

- **个人实例请保持 `Private`**：你的真实 `LifeOS` 数据仓务必设为私有仓库，或仅在本地磁盘 / Tailscale 私有设备间同步。
- **原始重数据外置**：数十万条原始聊天数据库、录音原件、高清照片与压缩包请保留在本机外部归档盘，`LifeOS` 内只沉淀提炼后的纯文本认知（写 30 年也占不到 50 MB）。

## License

[MIT](./LICENSE) © GenGu ([@gengu312](https://github.com/gengu312))
