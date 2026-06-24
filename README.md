# 角色世代传承 Agent Lineage Inheritance

当一个 Codex 项目变复杂时，一个线程往往不够用。

你可能会开很多角色线程：项目经理、产品经理、UI 设计、前端、后端、测试、剧情策划、数值策划。每个角色都会在自己的线程里做判断、踩坑、确认方案、发现风险。

问题是：线程会结束，上下文会丢失。

新开的线程可能不知道上一世为什么这样设计，也不知道哪些方案已经试过、哪些坑不能再踩、哪些决策已经被确认。于是项目会反复解释、反复犯错、反复从零开始。

`agent-lineage-inheritance` 是一个给 Codex 用的“角色世代传承”Skill。

它会在项目里建立 `.codex-lineage/` 目录，把每个角色的一世、二世、三世记录下来，让新一世角色可以继承前代的知识、决策、风险、任务和交接说明。

## 这个 Skill 适合谁

如果你正在用 Codex 做这些事，它会很有用：

- 一个项目里开了多个角色线程
- 不同线程分别负责产品、设计、前端、后端、测试或策划
- 某个线程做了很多判断，希望下一条线程能接着干
- 项目周期比较长，聊天上下文经常丢
- 你想让“上一世角色”把经验交给“下一世角色”
- 你不想让重要决策只埋在某段聊天记录里

它不只是保存聊天记录。

它更像是一套项目内的角色传承制度：谁负责什么，做过什么，确认了什么，哪里有风险，下一世接手后第一步该做什么。

## 它能做什么

- 为项目创建 `.codex-lineage/` 传承目录
- 记录多个角色的不同世代
- 为上一世角色生成交接包
- 为下一世角色生成继承简报
- 支持 N 世到 N+1 世的对话式传授
- 保存项目级共享知识
- 记录跨角色决策和决策原因
- 标记知识状态：已确认、不确定、已过期、已否定、已被替代
- 审计哪些角色没有交接清楚
- 找出没有来源、没有验收、可能误传的知识

## 为什么需要这个 Skill

AI 编程线程很强，但线程本身是临时的。

一个线程可能已经理解了项目，知道很多细节，也做过很多判断。但当你换一个新线程继续开发时，这些上下文很容易丢掉。

这个 Skill 的目标不是保存所有聊天记录，而是保存未来角色真正需要继承的东西：

- 做了什么
- 为什么这么做
- 哪些方案已经试过
- 哪些坑不能再踩
- 哪些决策已经确认
- 哪些内容还不确定
- 下一世角色接手后第一步应该做什么

它把角色当成一个可以延续的“血脉”，而不是一次性聊天。

## 核心概念

这个 Skill 使用一套很简单的传承流程：

```text
对话传授 -> 文件沉淀 -> 后代复述 -> 主线程验收 -> 知识继承
```

前一世角色可以像师父一样，把自己知道的东西传给下一世。

下一世角色不能盲信前代，必须复述自己继承了什么、哪些地方还不确定、接下来要先验证什么。

最终，确认过的内容会写入项目文件，而不是只停留在聊天里。

## 基本用法

在 Codex 里，你可以直接这样说：

```text
使用 $agent-lineage-inheritance，给当前项目初始化角色世代传承系统。
```

创建新一世角色：

```text
使用 $agent-lineage-inheritance，创建 后端工程师二世，继承 后端工程师一世。
```

开启对话式传授：

```text
使用 $agent-lineage-inheritance，开启 UI 设计师一世 到 UI 设计师二世 的传承对话。
```

生成交接包：

```text
使用 $agent-lineage-inheritance，总结 产品经理一世 当前工作，并生成 handoff.md。
```

审计传承状态：

```text
使用 $agent-lineage-inheritance，审计所有角色世代，找出没有交接清楚的地方。
```

生成下一世启动提示词：

```text
使用 $agent-lineage-inheritance，生成 前端工程师二世 的启动提示词。
```

沉淀项目共识：

```text
使用 $agent-lineage-inheritance，把这次讨论中已经确认的项目决策写入 decision-log.md。
```

## 目录结构

启用后，项目里会出现类似这样的目录：

```text
.codex-lineage/
├── project-manifest.md
├── shared-knowledge.md
├── decision-log.md
├── role-index.md
├── roles/
│   └── backend-engineer/
│       ├── role.md
│       └── generations/
│           ├── 001/
│           │   ├── profile.md
│           │   ├── knowledge.md
│           │   ├── decisions.md
│           │   ├── current-tasks.md
│           │   ├── risks.md
│           │   ├── handoff.md
│           │   └── inheritance-brief.md
│           └── 002/
└── conversations/
    └── backend-engineer/
        └── 001-to-002/
            ├── teaching-request.md
            ├── mentor-brief.md
            ├── apprentice-questions.md
            ├── mentor-answers.md
            ├── apprentice-understanding.md
            ├── inheritance-brief.md
            └── transfer-log.md
```

## 关键文件说明

| 文件 | 作用 |
|---|---|
| `project-manifest.md` | 项目总目标、当前方向、全局约束 |
| `shared-knowledge.md` | 所有角色都应该知道的共享知识 |
| `decision-log.md` | 跨角色决策、原因和废弃方案 |
| `role-index.md` | 当前有哪些角色、各自到了第几世 |
| `role.md` | 某个角色长期稳定的职责和边界 |
| `knowledge.md` | 某一世角色沉淀的知识 |
| `current-tasks.md` | 当前任务、阻塞点、下一步 |
| `risks.md` | 风险、坑、容易出错的位置 |
| `handoff.md` | 上一世交接给下一世的交接包 |
| `inheritance-brief.md` | 下一世真正继承到的内容 |
| `transfer-log.md` | 传授过程和验收状态 |

## 知识状态

每条被继承的知识都应该有状态：

| 状态 | 含义 |
|---|---|
| `confirmed` | 已确认，可以继承 |
| `uncertain` | 不确定，下一世需要验证 |
| `stale` | 可能过期 |
| `rejected` | 已否定，不能作为当前方案继承 |
| `superseded` | 已被新决策替代 |

这样可以避免“上一世说错了，下一世继续错”。

## 对话式传授

这个 Skill 不只支持文件交接，也支持对话式传授。

比如：

```text
使用 $agent-lineage-inheritance，开启 后端工程师一世 到 后端工程师二世 的传承对话。
```

理想流程是：

1. 一世生成 `mentor-brief.md`
2. 二世读取传授包
3. 二世生成 `apprentice-questions.md`
4. 一世回答问题，形成 `mentor-answers.md`
5. 二世复述理解，形成 `apprentice-understanding.md`
6. 主线程或前代角色验收
7. 最终写入 `inheritance-brief.md`

换句话说，传承不是“上一世说什么就是什么”。

下一世必须理解、复述、验证，才算真正继承。

## 安装方式

把 `agent-lineage-inheritance` 文件夹复制到 Codex skills 目录：

```powershell
mkdir -Force $HOME\.codex\skills
Copy-Item -Recurse .\agent-lineage-inheritance $HOME\.codex\skills\
```

然后在 Codex 里执行：

```text
Force Reload Skills
```

之后就可以使用：

```text
使用 $agent-lineage-inheritance，初始化当前项目的角色世代传承系统。
```

## 命令行脚本

Skill 内置了一些脚本，Codex 可以在需要时调用。

初始化项目：

```powershell
python .\agent-lineage-inheritance\scripts\init_lineage.py "D:\path\to\project"
```

创建新一世：

```powershell
python .\agent-lineage-inheritance\scripts\create_generation.py "D:\path\to\project" --role backend-engineer --from-generation 001 --to-generation 002
```

开启传承对话：

```powershell
python .\agent-lineage-inheritance\scripts\build_transfer_session.py "D:\path\to\project" --role backend-engineer --mentor-generation 001 --apprentice-generation 002
```

审计传承系统：

```powershell
python .\agent-lineage-inheritance\scripts\audit_lineage.py "D:\path\to\project"
```

## 推荐工作方式

建议你在项目中这样使用：

1. 项目开始时初始化 `.codex-lineage/`
2. 每个角色开始工作前读取自己的 `inheritance-brief.md`
3. 每次做出跨角色决策时写入 `decision-log.md`
4. 每次发现项目共识时写入 `shared-knowledge.md`
5. 每个角色线程结束前生成 `handoff.md`
6. 新一世角色启动前创建传承对话或继承简报
7. 定期运行审计，检查有没有断代、误传、缺交接

## 不建议这样用

不要把它当成普通笔记本。

它不是为了记录所有聊天内容，而是为了保存未来角色真正需要继承的内容。

也不要把某个角色的私人判断直接写成项目共识。只有经过确认、适用于多个角色的内容，才应该进入 `shared-knowledge.md` 或 `decision-log.md`。

## 适用场景示例

游戏项目：

```text
项目经理一世 -> 项目经理二世
剧情策划一世 -> 剧情策划二世
数值策划一世 -> 数值策划二世
前端工程师一世 -> 前端工程师二世
```

产品项目：

```text
产品经理一世 -> 产品经理二世
UI设计师一世 -> UI设计师二世
后端工程师一世 -> 后端工程师二世
测试工程师一世 -> 测试工程师二世
```

长期研究项目：

```text
研究员一世 -> 研究员二世
资料整理员一世 -> 资料整理员二世
审稿角色一世 -> 审稿角色二世
```

## 一句话总结

`agent-lineage-inheritance` 让 Codex 多角色项目不再靠聊天记忆续命，而是让每个角色都能把经验、判断、风险和任务正式交接给下一世。

