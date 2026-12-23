---
title: "深化：OpenHands 团队策略成本与退出实战拆分与验收：模拟前端案例——权限边界实测复盘"
description: "权限边界实测复盘：对象 OpenHands 的团队策略成本与退出实战，补权限实测、失败回退、成本耗时与选型清单（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d04", "编辑器与 CLI 代理实战", "工具事实卡", "analog-frontend"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
base_page: "d04-editor-cli-agents/r04-085-tool-17-team-cost.md"
fact_card: true
sources:
  - "OpenHands 文档 · https://docs.all-hands.dev/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "OpenHands 仓库 · https://github.com/All-Hands-AI/OpenHands · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Model Context Protocol 规范 · https://modelcontextprotocol.io/specification · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Claude Code 文档 · https://docs.anthropic.com/en/docs/claude-code/overview · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# OpenHands 团队策略成本与退出实战拆分与验收：模拟前端案例——权限边界实测复盘

「深化：OpenHands 团队策略成本与退出实战拆分与验收：模拟前端案例——权限边界实测复盘」不假设读者已记住手册细节，因此把对象 OpenHands（开源自主编码代理平台 · All Hands AI） 的关键寄存器/命令、来源版本与失败样例都写在本页。本页记录 D04-deepen-085：验收命令 `git diff --check && idf.py set-target esp32s3 && idf.py build`，通过标准为「逐项核对 OpenHands 的价格档位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱…」，核验日期 2026-12-16。

## 输入与约束锚点：深化：OpenHands…（D04-deepen-085）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | OpenHands（开源自主编码代理平台 · All Hands AI） · 记录 D04-deepen-085 |
| 主题焦点 | 权限边界实测复盘：对象 OpenHands 的团队策略成本与退出实战，补权限实测、失败回退、成本耗时与选型清单 · 记录 D04-deepen-085 |
| 关键参数/锚点 | 版本：2026-12 当前稳定版；命令：docker run 启动 OpenHands 镜像；CLI 使用 openhands 命令；config.toml 配置模型、runtime 与…；计费口径：开源免费（MIT，核心仓库）… · 记录 D04-deepen-085 |
| 寄存器/事实/环境 | 许可：MIT 开源（All-Hands-AI/OpenHands 仓库为准），企业版有附加商业功能。；权限：所有 bash/browser 操作在隔离容器内执行，可限制网络与挂载目录；Docker runtime 隔离是主要安全边界…；上下文：代理在 Docker 沙箱中操作终端、浏览器与编辑器；上下文由事件流与仓库状态构建… · 记录 D04-deepen-085 |
| 主验证命令 | `git diff --check && idf.py set-target esp32s3 && idf.py build` · 记录 D04-deepen-085 |
| 验收指标 | 逐项核对 OpenHands 的价格档位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱、版本与来源日期（D04-deepen-085） · 记录 D04-deepen-085 |
| 适用版本/核验日期 | 2026-12 当前稳定版；核验日期：2026-12-16；核验日期：2026-12-16 · 记录 D04-deepen-085 |

## 事实与参数记录（D04-deepen-085）

- **事实 1：** 工具身份：OpenHands 属于开源自主编码代理平台，厂商 All Hands AI，适用版本 2026-12 当前稳定版（D04-deepen-085）（补充：见「深化：OpenHands 团队策略成本与退出实战拆分与验收：模拟前端案例——权限边界实测复盘」）
- **事实 2：** 计费事实：开源免费（MIT，核心仓库）；云端托管版按席位/额度付费；自托管只需承担模型 API 与容器运行成本（D04-deepen-085）（补充：见「深化：OpenHands 团队策略成本与退出实战拆分与验收：模拟前端案例——权限边界实测复盘」）
- **事实 3：** 许可事实：MIT 开源（All-Hands-AI/OpenHands 仓库为准），企业版有附加商业功能（D04-deepen-085）（补充：见「深化：OpenHands 团队策略成本与退出实战拆分与验收：模拟前端案例——权限边界实测复盘」）
- **事实 4：** 数据条款：自托管时数据留在自有容器与数据库，模型请求发往所选 provider；云版留存与训练按隐私条款，企业可用自托管（D04-deepen-085）（补充：见「深化：OpenHands 团队策略成本与退出实战拆分与验收：模拟前端案例——权限边界实测复盘」）
- **事实 5：** 上下文限制：代理在 Docker 沙箱中操作终端、浏览器与编辑器；上下文由事件流与仓库状态构建，长任务可压缩（D04-deepen-085）（补充：见「深化：OpenHands 团队策略成本与退出实战拆分与验收：模拟前端案例——权限边界实测复盘」）
- **事实 6：** 平台与模型：Linux/macOS（Docker）；Web UI 与 CLI；支持任意 LiteLLM 兼容模型（OpenAI/Anthropic/本地等）（D04-deepen-085）（补充：见「深化：OpenHands 团队策略成本与退出实战拆分与验收：模拟前端案例——权限边界实测复盘」）
- **事实 7：** 命令示例：`docker run 启动 OpenHands 镜像；CLI 使用 openhands 命令；config.toml 配置模型、runtime 与 sandbox 设置`（D04-deepen-085）（补充：见「深化：OpenHands 团队策略成本与退出实战拆分与验收：模拟前端案例——权限边界实测复盘」）
- **事实 8：** 权限与沙箱：所有 bash/browser 操作在隔离容器内执行，可限制网络与挂载目录；Docker runtime 隔离是主要安全边界，不应挂载宿主敏感目录（D04-deepen-085）（补充：见「深化：OpenHands 团队策略成本与退出实战拆分与验收：模拟前端案例——权限边界实测复盘」）
- **事实 9：** 补充配置事实：支持多代理协作、GitHub/GitLab 集成、微代理与评测框架；适合需要完整可审计事件流的自托管场景；场景运放/电桥模拟前端：STM32G4 OPAMP_CSR 与 ADC 通道配置、内部 PGA 增益；外部仪表放大器增益电阻与基准（D04-deepen-085）（补充：见「深化：OpenHands 团队策略成本与退出实战拆分与验收：模拟前端案例——权限边界实测复盘」）
- **事实 10：** 官方来源：OpenHands 文档 https://docs.all-hands.dev/；核验日期 2026-12-16（D04-deepen-085）（补充：见「深化：OpenHands 团队策略成本与退出实战拆分与验收：模拟前端案例——权限边界实测复盘」）

## 场景拆解与适用边界：深化：OpenHands…（D04-deepen-085）

本页从工程落地角度拆解「深化：OpenHands 团队策略成本与退出实战拆分与验收：模拟前端案例——权限边界实测复盘」，把「权限边界实测复盘：对象 OpenHands 的团队策略成本与退出实战，补权限实测、失败回退…」转成可执行的输入、动作、产物与证据，覆盖 OpenHands（开源自主编码代理平台 · All Hands AI）。

若要把本页 tool-17-team-cost-perm-audit 迁移到新芯片、新 SDK 或新工具版本，先重跑 git diff --check && idf.py set-target esp32s3… 与关键边界样例，确认所有 bash/browser 操作在隔离容器内执行，可限制网络与挂载目录；Docker… 与自托管时数据留在自有容器与数据库，模型请求发往所选 provider；云版留存与训练按隐私条款…… 的检查仍然有效，再更新来源日期与适用版本（D04-deepen-085）。

若本页 tool-17-team-cost-perm-audit 的检查结果与预期不一致，按三步处理：保存失败现场 → 对照 OpenHands 文档核对版本/章节 → 用 git diff --check && idf.py set-target esp32s3… 构造最小回归断言。修复后在记录 D04-deepen-085 中写明旧结论、新结论与复查日期。

## 操作要点（8 条）（D04-deepen-085）

1. **范围与完成定义。** 在「深化：OpenHands 团队策略成本与退出实战拆分与验收：模拟前端案例——权限边界实测复盘」开始前固定范围：对象是 OpenHands（开源自主编码代理平台 · All Hands AI），验收以「逐项核对 OpenHands 的价格档位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱、版本与来源日期…」为唯一完成定义，超出部分记录到后续清单。记录 D04-deepen-085 的对象为 OpenHands（开源自主编码代理平台 · All Hands AI），范围为 OpenHands 的团队策略成本与退出实战与运放/电桥模拟前端项目落地。
2. **输入证据与上下文。** 输入上下文先给路径、章节与版本：主来源 OpenHands 文档，并附许可：MIT 开源（All-Hands-AI/OpenHands 仓库为准），企业版有附加商业功能（补充：见「深化：OpenHands 团队策略成本与退出实战拆分与验收：模拟前端案例——权限边界实测复盘」）。；权限：所有 bash/browser 操作在隔离容器内执行… 的最小事实集；缺失字段先补来源，不让模型凭记忆猜测（补充：见「深化：OpenHands 团队策略成本与退出实战拆分与验收：模拟前端案例——权限边界实测复盘」）。本页输入标识 tool-17-team-cost-perm-audit，来源锚点 OpenHands 文档，禁止噪声旧套餐截图、未标版本的二手评测、过期价格与未脱敏的固件或原理图。
3. **事实参数与口径。** 「深化：OpenHands 团队策略成本与退出实战拆分与验收：模拟前端案例——权限边界实测复盘」涉及的核心事实包括版本：2026-12 当前稳定版；命令：docker run 启动 OpenHands 镜像；CLI 使用… 与许可：MIT 开源（All-Hands-AI/OpenHands 仓库为准），企业版有附加商业功能。；权限：所有 bash/browser 操作在隔离容器内执行…；引用官方手册时保留版本、章节、URL 与核验日期 2026-12-16，无法核验的标为待上板/待手册核对（补充：见「深化：OpenHands 团队策略成本与退出实战拆分与验收：模拟前端案例——权限边界实测复盘」）。核验口径 D04-deepen-085：参数版本：2026-12 当前稳定版；命令：docker run 启动 OpenHands 镜像；CLI 使用…；手册依据 2026-12 当前稳定版；核验日期：2026-12-16。
4. **执行步骤与复现。** 落地「深化：OpenHands 团队策略成本与退出实战拆分与验收：模拟前端案例——权限边界实测复盘」的步骤是预检 → 最小改动 → `git diff --check && idf.py set-target esp32s3…` 验证 → 归档证据；`docker run 启动 OpenHands 镜像` 用来确认工作区干净与基线可复现，单步只改一个变量。步骤记录 D04-deepen-085：基线命令 docker run 启动 OpenHands 镜像，验证命令 git diff --check && idf.py set-target esp32s3…。
5. **验证方法与通过标准。** 对「深化：OpenHands 团队策略成本与退出实战拆分与验收：模拟前端案例——权限边界实测复盘」的验收把在运放/电桥模拟前端项目运行 `docker run 启动 OpenHands 镜像` 并保存版本、配置、权限输出… 转成可执行断言或观测步骤，预期值、实测值、差异与三态结论（通过/需复核/驳回）写入官方文档访问记录、版本命令输出、配置/权限片段、外部任务验收日志（D04-deepen-085）。通过标准（D04-deepen-085）：逐项核对 OpenHands 的价格档位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱、版本与来源日期…；证据形态官方文档访问记录、版本命令输出、配置/权限片段、外部任务验收日志（D04-deepen-085）（补充：见「深化：OpenHands 团队策略成本与退出实战拆分与验收：模拟前端案例——权限边界实测复盘」）。
6. **失败模式与纠偏。** 重点检查所有 bash/browser 操作在隔离容器内执行，可限制网络与挂载目录；Docker… 与自托管时数据留在自有容器与数据库，模型请求发往所选 provider；云版留存与训练按隐私条款……：前者影响功能正确性，后者影响可追溯性与验收有效性，两者都应有对应检查项或测试用例（补充：见「深化：OpenHands 团队策略成本与退出实战拆分与验收：模拟前端案例——权限边界实测复盘」）。反例记录（D04-deepen-085）：所有 bash/browser 操作在隔离容器内执行，可限制网络与挂载目录；Docker…；次级风险自托管时数据留在自有容器与数据库，模型请求发往所选 provider；云版留存与训练按隐私条款……（补充：见「深化：OpenHands 团队策略成本与退出实战拆分与验收：模拟前端案例——权限边界实测复盘」）。
7. **权限数据与成本边界。** 权限按最小授权处理：只开放完成「深化：OpenHands 团队策略成本与退出实战拆分与验收：模拟前端案例——权限边界实测复盘」所需的目录、工具与网络端点，写操作与命令执行保留审批，敏感路径与密钥不进入上下文。边界记录（D04-deepen-085）：自托管时数据留在自有容器与数据库，模型请求发往所选 provider；云版留存与训练按隐私条款…；固件镜像…；成本口径计费口径：开源免费（MIT，核心仓库）；云端托管版按席位/额度付费…；按任务记录调用量、返工与人工复核工时…（补充：见「深化：OpenHands 团队策略成本与退出实战拆分与验收：模拟前端案例——权限边界实测复盘」）。
8. **归档复查与迁移。** 交付后写清「深化：OpenHands 团队策略成本与退出实战拆分与验收：模拟前端案例——权限边界实测复盘」的适用边界、权限边界实测复盘：对象 OpenHands 的团队策略成本与退出实战，补权限实测、失败回退… 的遗留项与下次复查日期，把有效做法回写团队模板与检查清单。复查安排（D04-deepen-085）：下次重跑 git diff --check && idf.py set-target esp32s3… 并更新 2026-12 当前稳定版；核验日期：2026-12-16（补充：见「深化：OpenHands 团队策略成本与退出实战拆分与验收：模拟前端案例——权限边界实测复盘」）。

### 团队策略成本与退出实战实操示例：OpenHands（D04-deepen-085）

```bash
# 记录 D04-deepen-085｜工具：OpenHands｜适用版本：2026-12 当前稳定版
# 1) 版本与官方来源核对
docker run 启动 OpenHands 镜像
# 2) 试用评分卡（每项 1–5 分）：团队策略成本与退出实战
#    数据条款：自托管时数据留在自有容器与数据库，模型请求发往所选 provider；云版留存与训练按隐私条款，企业可用自托管。
#    价格口径：开源免费（MIT，核心仓库）；云端托管版按席位/额度付费；自托管只需承担模型 API 与容器运行成本。
#    权限边界：所有 bash/browser 操作在隔离容器内执行，可限制网络与挂载目录；Docker runtime 隔离是主要安全边界，不应挂载宿主敏感目录。
# 3) 在 运放/电桥模拟前端 样例仓库跑一次固定任务，记录耗时与 token 预算
git diff --check && idf.py set-target esp32s3 && idf.py build 2>&1 | tee /tmp/r04_D04-deepen-085.log
# 4) 退出迁移：导出规则文件、命令别名与审批策略，并在替代工具复跑同一测试
# 官方来源：https://docs.all-hands.dev/（核验日期 2026-12-16）
```

### 选型判定矩阵（D04-deepen-085）

| 维度 | 「深化：OpenHands 团队策略成本与退出实战…」核对内容 | 证据形式 |
| --- | --- | --- |
| 对象与版本 | OpenHands（开源自主编码代理平台 · All Hands AI） | 适用版本 2026-12 当前稳定版；记录 D04-deepen-085 |
| 权限与审批 | 所有 bash/browser 操作在隔离容器内执行，可限制网络与挂载目录；Docker runtime 隔离是主要安全边界… | 审批/配置/日志证据 |
| 成本与配额 | 开源免费（MIT，核心仓库）；云端托管版按席位/额度付费；自托管只需承担模型 API 与容器运行成本。| 账单或配额面板 + 人工工时 |
| 数据与合规 | 自托管时数据留在自有容器与数据库，模型请求发往所选 provider；云版留存与训练按隐私条款，企业可用自托管。| 隐私条款/DPA/脱敏清单 |
| 退出与迁移 | 导出规则与命令，保留替代工具复跑路径（深化：OpenHands 团队策略成本与退出…） | 迁移清单与回滚提交 |

## 记录与判定表：深化：OpenHands…（D04-deepen-085）

| 检查维度 | 「深化：OpenHands 团队策略成本与退出实战拆分与验…」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D04-deepen-085） |
| 事实来源 | 是否标注 OpenHands 文档版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D04-deepen-085） |
| 执行复现 | `git diff --check && idf.py set-target esp32s3…` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D04-deepen-085） |
| 风险样例 | 是否覆盖所有 bash/browser 操作在隔离容器内执行… | 反例、日志或测试用例 | 记录 D04-deepen-085 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D04-deepen-085 |

## 反模式提醒（D04-deepen-085）

1. **误区（D04-deepen-085）：** 在「深化：OpenHands 团队策略成本与退出实战拆分与验收…」中把「权限边界实测复盘：对象 OpenHands 的团队策略成本与退出实战…」当口号，没有写成可执行验收标准（D04-deepen-085）；**纠正：** 改写为运行 `git diff --check && idf.py set-target esp32s3 &&…` 并通过逐项核对 OpenHands 的价格档位、许可、数据条款、上下文限制、平台模型、命令…，留档输出与未覆盖边界。
2. **误区（D04-deepen-085）：** 处理「深化：OpenHands 团队策略成本与退出实战拆分与验收…」时忽略所有 bash/browser 操作在隔离容器内执行… 的触发条件，只按顺利路径测试（D04-deepen-085）；**纠正：** 为 D04-deepen-085 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D04-deepen-085）：** 撰写「深化：OpenHands 团队策略成本与退出实战拆分与验收…」时引用未标版本的二手资料或模型自造参数，替代 OpenHands 文档（D04-deepen-085）；**纠正：** 回到 D04-deepen-085 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对。
4. **误区（D04-deepen-085）：** 推进「深化：OpenHands 团队策略成本与退出实战拆分与验收…」时放任范围扩张、密钥进入上下文或无关文件被改写（D04-deepen-085）；**纠正：** 对 D04-deepen-085 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D04-deepen-085）：** 交付「深化：OpenHands 团队策略成本与退出实战拆分与验收…」时只记录成功结果，不保存失败尝试、耗时与成本口径（D04-deepen-085）；**纠正：** 为 D04-deepen-085 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 放行检查（D04-deepen-085）

- [ ] 已写明「深化：OpenHands 团队策略成本与退出实战拆分与验收…」的范围、禁止项与完成定义（D04-deepen-085）
- [ ] 已核对 OpenHands 文档的版本/章节并记录核验日期 2026-12-16（D04-deepen-085）（补充：见「深化：OpenHands 团队策略成本与退出实战拆分与验收：模拟前端案例——权限边界实测复盘」）
- [ ] 已确认关键参数版本：2026-12 当前稳定版；命令：docker run 启动… 与 OpenHands（开源自主编码代理平台 · All… 实际版本一致（D04-deepen-085）（补充：见「深化：OpenHands 团队策略成本与退出实战拆分与验收：模拟前端案例——权限边界实测复盘」）
- [ ] 已运行 `git diff --check && idf.py set-target esp32s3 &&…` 并保存输出、退出码或波形/日志证据（D04-deepen-085）（补充：见「深化：OpenHands 团队策略成本与退出实战拆分与验收：模拟前端案例——权限边界实测复盘」）
- [ ] 已为所有 bash/browser 操作在隔离容器内执行… 准备失败注入或反例检查（D04-deepen-085）（补充：见「深化：OpenHands 团队策略成本与退出实战拆分与验收：模拟前端案例——权限边界实测复盘」）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D04-deepen-085）（补充：见「深化：OpenHands 团队策略成本与退出实战拆分与验收：模拟前端案例——权限边界实测复盘」）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D04-deepen-085）（补充：见「深化：OpenHands 团队策略成本与退出实战拆分与验收：模拟前端案例——权限边界实测复盘」）
- [ ] 已将本页与相关页面互链并在团队模板/记录中归档（D04-deepen-085）（补充：见「深化：OpenHands 团队策略成本与退出实战拆分与验收：模拟前端案例——权限边界实测复盘」）

## 相关条目（D04-deepen-085）

- 基础页：[r04-085-tool-17-team-cost.md](r04-085-tool-17-team-cost.md)
- 同模块关联：[r04-deepen-071-tool-15-config-rule-upgrade-behavior.md](r04-deepen-071-tool-15-config-rule-upgrade-behavior.md)
- 跨模块阅读 D07：[r04-001-diff-review-checklist.md](../d07-ai-code-review/r04-001-diff-review-checklist.md)（补充：见「深化：OpenHands 团队策略成本与退出实战拆分与验收：模拟前端案例——权限边界实测复盘」）
- 专栏入口：[index.mdx](../index.mdx)（补充：见「深化：OpenHands 团队策略成本与退出实战拆分与验收：模拟前端案例——权限边界实测复盘」）

## 来源与核验日期（D04-deepen-085）

以下来源用于「深化：OpenHands 团队策略成本与退出实战拆分与验收…」口径核对（记录 D04-deepen-085），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- OpenHands 文档：[https://docs.all-hands.dev/](https://docs.all-hands.dev/)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-deepen-085）（补充：见「深化：OpenHands 团队策略成本与退出实战拆分与验收：模拟前端案例——权限边界实测复盘」）
- OpenHands 仓库：[https://github.com/All-Hands-AI/OpenHands](https://github.com/All-Hands-AI/OpenHands)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-deepen-085）（补充：见「深化：OpenHands 团队策略成本与退出实战拆分与验收：模拟前端案例——权限边界实测复盘」）
- Model Context Protocol 规范：[https://modelcontextprotocol.io/specification](https://modelcontextprotocol.io/specification)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-deepen-085）（补充：见「深化：OpenHands 团队策略成本与退出实战拆分与验收：模拟前端案例——权限边界实测复盘」）
- Claude Code 文档：[https://docs.anthropic.com/en/docs/claude-code/overview](https://docs.anthropic.com/en/docs/claude-code/overview)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-deepen-085）（补充：见「深化：OpenHands 团队策略成本与退出实战拆分与验收：模拟前端案例——权限边界实测复盘」）

---

**上一篇**：[在电机编码器与速度环任务中核验 OpenHands 的hooks 自定义命令与门禁实战—](./r04-deepen-084-tool-17-hooks-gates-data-terms-recheck.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[Devin 配置与规则文件实战：电量计均衡项目落地——失败回退与越权拦截](./r04-deepen-086-tool-18-config-rule-fail-rollback.md)
