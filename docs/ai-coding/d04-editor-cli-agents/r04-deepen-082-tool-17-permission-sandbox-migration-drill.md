---
title: "深化：权限审批与沙箱实战手册：OpenHands × 锂电池充电与保护——迁移退出演练"
description: "迁移退出演练：对象 OpenHands 的权限审批与沙箱实战，补权限实测、失败回退、成本耗时与选型清单（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d04", "编辑器与 CLI 代理实战", "工具事实卡", "battery-charge"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
base_page: "d04-editor-cli-agents/r04-082-tool-17-permission-sandbox.md"
fact_card: true
sources:
  - "OpenHands 文档 · https://docs.all-hands.dev/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "OpenHands 仓库 · https://github.com/All-Hands-AI/OpenHands · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Model Context Protocol 规范 · https://modelcontextprotocol.io/specification · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Claude Code 文档 · https://docs.anthropic.com/en/docs/claude-code/overview · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# 权限审批与沙箱实战手册：OpenHands × 锂电池充电与保护——迁移退出演练

面对「深化：权限审批与沙箱实战手册：OpenHands × 锂电池充电与保护——迁移退出演练」，可靠做法是先固定对象、版本与证据，再讨论工具或模型选择；以下围绕「迁移退出演练：对象 OpenHands 的权限审批与沙箱实战，补权限实测、失败回退、成本耗时与选型清单」展开。本页记录 D04-deepen-082：验收命令 `git diff --check && idf.py set-target esp32s3 && idf.py build`，通过标准为「逐项核对 OpenHands 的价格档位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱…」，核验日期 2026-12-16。

## 本页信息卡：深化：权限审批与沙箱实战手册…（D04-deepen-082）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | OpenHands（开源自主编码代理平台 · All Hands AI） · 记录 D04-deepen-082 |
| 主题焦点 | 迁移退出演练：对象 OpenHands 的权限审批与沙箱实战，补权限实测、失败回退、成本耗时与选型清单 · 记录 D04-deepen-082 |
| 关键参数/锚点 | 版本：2026-12 当前稳定版；命令：docker run 启动 OpenHands 镜像；CLI 使用 openhands 命令；config.toml 配置模型、runtime 与…；计费口径：开源免费（MIT，核心仓库）… · 记录 D04-deepen-082 |
| 寄存器/事实/环境 | 许可：MIT 开源（All-Hands-AI/OpenHands 仓库为准），企业版有附加商业功能。；权限：所有 bash/browser 操作在隔离容器内执行，可限制网络与挂载目录；Docker runtime 隔离是主要安全边界…；上下文：代理在 Docker 沙箱中操作终端、浏览器与编辑器；上下文由事件流与仓库状态构建… · 记录 D04-deepen-082 |
| 主验证命令 | `git diff --check && idf.py set-target esp32s3 && idf.py build` · 记录 D04-deepen-082 |
| 验收指标 | 逐项核对 OpenHands 的价格档位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱、版本与来源日期（D04-deepen-082） · 记录 D04-deepen-082 |
| 适用版本/核验日期 | 2026-12 当前稳定版；核验日期：2026-12-16；核验日期：2026-12-16 · 记录 D04-deepen-082 |

## 可核验事实清单（10 项）（D04-deepen-082）

- **事实 1：** 工具身份：OpenHands 属于开源自主编码代理平台，厂商 All Hands AI，适用版本 2026-12 当前稳定版（D04-deepen-082）（补充：见「深化：权限审批与沙箱实战手册：OpenHands × 锂电池充电与保护——迁移退出演练」）
- **事实 2：** 计费事实：开源免费（MIT，核心仓库）；云端托管版按席位/额度付费；自托管只需承担模型 API 与容器运行成本（D04-deepen-082）（补充：见「深化：权限审批与沙箱实战手册：OpenHands × 锂电池充电与保护——迁移退出演练」）
- **事实 3：** 许可事实：MIT 开源（All-Hands-AI/OpenHands 仓库为准），企业版有附加商业功能（D04-deepen-082）（补充：见「深化：权限审批与沙箱实战手册：OpenHands × 锂电池充电与保护——迁移退出演练」）
- **事实 4：** 数据条款：自托管时数据留在自有容器与数据库，模型请求发往所选 provider；云版留存与训练按隐私条款，企业可用自托管（D04-deepen-082）（补充：见「深化：权限审批与沙箱实战手册：OpenHands × 锂电池充电与保护——迁移退出演练」）
- **事实 5：** 上下文限制：代理在 Docker 沙箱中操作终端、浏览器与编辑器；上下文由事件流与仓库状态构建，长任务可压缩（D04-deepen-082）（补充：见「深化：权限审批与沙箱实战手册：OpenHands × 锂电池充电与保护——迁移退出演练」）
- **事实 6：** 平台与模型：Linux/macOS（Docker）；Web UI 与 CLI；支持任意 LiteLLM 兼容模型（OpenAI/Anthropic/本地等）（D04-deepen-082）（补充：见「深化：权限审批与沙箱实战手册：OpenHands × 锂电池充电与保护——迁移退出演练」）
- **事实 7：** 命令示例：`docker run 启动 OpenHands 镜像；CLI 使用 openhands 命令；config.toml 配置模型、runtime 与 sandbox 设置`（D04-deepen-082）（补充：见「深化：权限审批与沙箱实战手册：OpenHands × 锂电池充电与保护——迁移退出演练」）
- **事实 8：** 权限与沙箱：所有 bash/browser 操作在隔离容器内执行，可限制网络与挂载目录；Docker runtime 隔离是主要安全边界，不应挂载宿主敏感目录（D04-deepen-082）（补充：见「深化：权限审批与沙箱实战手册：OpenHands × 锂电池充电与保护——迁移退出演练」）
- **事实 9：** 补充配置事实：支持多代理协作、GitHub/GitLab 集成、微代理与评测框架；适合需要完整可审计事件流的自托管场景；场景锂电池充电与保护：ADC 采样与阈值比较、I2C/SMBus 充电 IC 配置寄存器、CHG/FAULT 状态 GPIO；nRF52840 SAADC…（D04-deepen-082）（补充：见「深化：权限审批与沙箱实战手册：OpenHands × 锂电池充电与保护——迁移退出演练」）
- **事实 10：** 官方来源：OpenHands 文档 https://docs.all-hands.dev/；核验日期 2026-12-16（D04-deepen-082）（补充：见「深化：权限审批与沙箱实战手册：OpenHands × 锂电池充电与保护——迁移退出演练」）

## 场景拆解与适用边界：深化：权限审批与沙箱实战手册…（D04-deepen-082）

「深化：权限审批与沙箱实战手册：OpenHands × 锂电池充电与保护——迁移退出演练」的讨论对象是 OpenHands（开源自主编码代理平台 · All Hands AI），验收锚点为 `git diff --check && idf.py set-target esp32s3…`；本文把操作顺序、事实来源与反例放在同一页便于复核。

交付证据应包括命令、版本、diff、失败日志与复核日期（补充：见「深化：权限审批与沙箱实战手册：OpenHands × 锂电池充电与保护——迁移退出演练」）。对 OpenHands（开源自主编码代理平台 · All Hands AI） 而言，特别要检查所有 bash/browser 操作在隔离容器内执行，可限制网络与挂载目录；Docker… 与自托管时数据留在自有容器与数据库，模型请求发往所选 provider；云版留存与训练按隐私条款…… 是否已有对应检查项；无法自动验证的部分写明人工步骤与责任人（D04-deepen-082）（补充：见「深化：权限审批与沙箱实战手册：OpenHands × 锂电池充电与保护——迁移退出演练」）。

场景补充（tool-17-permission-sandbox-migration-drill）：对象为 OpenHands（开源自主编码代理平台 · All Hands AI），当前核验版本与日期是 2026-12 当前稳定版；核验日期：2026-12-16。执行时只开放必要目录与工具，敏感数据先脱敏，预算按计费口径：开源免费（MIT，核心仓库）；云端托管版按席位/额度付费…；按任务记录调用量、返工与人工复核工时… 记录（D04-deepen-082）（补充：见「深化：权限审批与沙箱实战手册：OpenHands × 锂电池充电与保护——迁移退出演练」）。

## 关键结论与口径（D04-deepen-082）

1. **范围与完成定义。** 「深化：权限审批与沙箱实战手册：OpenHands × 锂电池充电与保护——迁移退出演练」的第一项约束是写清目标与禁止项：只围绕迁移退出演练：对象 OpenHands 的权限审批与沙箱实战，补权限实测、失败回退… 交付可复查改动，任何范围外优化另开任务并留存基线。记录 D04-deepen-082 的对象为 OpenHands（开源自主编码代理平台 · All Hands AI），范围为 OpenHands 的权限审批与沙箱实战与锂电池充电与保护项目落地。
2. **输入证据与上下文。** 把 OpenHands 文档的官方章节与本地命令输出放在同一证据目录，按 OpenHands（开源自主编码代理平台 · All Hands AI） 的版本过滤；与迁移退出演练：对象 OpenHands 的权限审批与沙箱实战，补权限实测、失败回退… 无关的长日志先裁剪成带路径的索引。本页输入标识 tool-17-permission-sandbox-migration-drill，来源锚点 OpenHands 文档，禁止噪声旧套餐截图、未标版本的二手评测、过期价格与未脱敏的固件或原理图。
3. **事实参数与口径。** 核对参数时同时记录数值、单位与测试条件：版本：2026-12 当前稳定版；命令：docker run 启动 OpenHands 镜像；CLI 使用…；寄存器/配置项按许可：MIT 开源（All-Hands-AI/OpenHands 仓库为准），企业版有附加商业功能（补充：见「深化：权限审批与沙箱实战手册：OpenHands × 锂电池充电与保护——迁移退出演练」）。；权限：所有 bash/browser 操作在隔离容器内执行… 逐位确认复位值、只读属性与写 1 清除语义（补充：见「深化：权限审批与沙箱实战手册：OpenHands × 锂电池充电与保护——迁移退出演练」）。核验口径 D04-deepen-082：参数版本：2026-12 当前稳定版；命令：docker run 启动 OpenHands 镜像；CLI 使用…；手册依据 2026-12 当前稳定版；核验日期：2026-12-16。
4. **执行步骤与复现。** 把复现命令写成脚本并固定顺序：`docker run 启动 OpenHands 镜像` 采集基线，修改后执行 `git diff --check && idf.py set-target esp32s3…` 比较修复前后输出，失败则回退到上一可复现点（补充：见「深化：权限审批与沙箱实战手册：OpenHands × 锂电池充电与保护——迁移退出演练」）。步骤记录 D04-deepen-082：基线命令 docker run 启动 OpenHands 镜像，验证命令 git diff --check && idf.py set-target esp32s3…。
5. **验证方法与通过标准。** 验收时先核对版本与基线，再复跑 `git diff --check && idf.py set-target esp32s3…`：证据需包含 OpenHands 事实卡九项字段（价格/许可/数据/限制/平台/命令/权限/版本/来源）落表并可复核…、失败日志原文与结论；无法自动验证的部分写明人工步骤、检查人与日期（补充：见「深化：权限审批与沙箱实战手册：OpenHands × 锂电池充电与保护——迁移退出演练」）。通过标准（D04-deepen-082）：逐项核对 OpenHands 的价格档位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱、版本与来源日期…；证据形态官方文档访问记录、版本命令输出、配置/权限片段、外部任务验收日志（D04-deepen-082）（补充：见「深化：权限审批与沙箱实战手册：OpenHands × 锂电池充电与保护——迁移退出演练」）。
6. **失败模式与纠偏。** 失败模式按现象、假设、证据、修复、回归五栏记录；针对所有 bash/browser 操作在隔离容器内执行，可限制网络与挂载目录；Docker… 做一次故障注入，确认失败可复现且修复真实生效（补充：见「深化：权限审批与沙箱实战手册：OpenHands × 锂电池充电与保护——迁移退出演练」）。反例记录（D04-deepen-082）：所有 bash/browser 操作在隔离容器内执行，可限制网络与挂载目录；Docker…；次级风险自托管时数据留在自有容器与数据库，模型请求发往所选 provider；云版留存与训练按隐私条款……（补充：见「深化：权限审批与沙箱实战手册：OpenHands × 锂电池充电与保护——迁移退出演练」）。
7. **权限数据与成本边界。** 成本口径按计费口径：开源免费（MIT，核心仓库）；云端托管版按席位/额度付费…；按任务记录调用量、返工与人工复核工时… 记录；调用量或工时超限时先压缩上下文、缩小任务或切换更小模型，而不是无上限重试（补充：见「深化：权限审批与沙箱实战手册：OpenHands × 锂电池充电与保护——迁移退出演练」）。边界记录（D04-deepen-082）：自托管时数据留在自有容器与数据库，模型请求发往所选 provider；云版留存与训练按隐私条款…；固件镜像…；成本口径计费口径：开源免费（MIT，核心仓库）；云端托管版按席位/额度付费…；按任务记录调用量、返工与人工复核工时…（补充：见「深化：权限审批与沙箱实战手册：OpenHands × 锂电池充电与保护——迁移退出演练」）。
8. **归档复查与迁移。** 复盘时保留成功路径、失败尝试与返工轮数，统计人工耗时与证据完整率，用趋势而非单次印象判断改进（补充：见「深化：权限审批与沙箱实战手册：OpenHands × 锂电池充电与保护——迁移退出演练」）。复查安排（D04-deepen-082）：下次重跑 git diff --check && idf.py set-target esp32s3… 并更新 2026-12 当前稳定版；核验日期：2026-12-16（补充：见「深化：权限审批与沙箱实战手册：OpenHands × 锂电池充电与保护——迁移退出演练」）。

### 权限审批与沙箱实战实操示例：OpenHands（D04-deepen-082）

```bash
# 记录 D04-deepen-082｜工具：OpenHands｜适用版本：2026-12 当前稳定版
# 1) 只读确认版本与当前生效配置层级
docker run 启动 OpenHands 镜像
# 2) 记录权限/沙箱事实：所有 bash/browser 操作在隔离容器内执行，可限制网络与挂载目录；Docker runtime 隔离是主要安全边界，不应挂载宿主敏感目录。
# 3) 在干净临时分支核对可写目录与危险命令拦截
git switch -c r04-d04-082-perm
git status --short && git diff --stat
# 4) 保存审批与越界检查结果，再执行目标验证命令
grep -n -I -E '(sk-|ghp_|AKIA|BEGIN .*PRIVATE KEY)' -r . --exclude-dir=.git || true
git diff --check && idf.py set-target esp32s3 && idf.py build 2>&1 | tee /tmp/r04_D04-deepen-082.log
# 官方来源：https://docs.all-hands.dev/（核验日期 2026-12-16）
```

### 选型判定矩阵（D04-deepen-082）

| 维度 | 「深化：权限审批与沙箱实战手册：OpenHands…」核对内容 | 证据形式 |
| --- | --- | --- |
| 对象与版本 | OpenHands（开源自主编码代理平台 · All Hands AI） | 适用版本 2026-12 当前稳定版；记录 D04-deepen-082 |
| 权限与审批 | 所有 bash/browser 操作在隔离容器内执行，可限制网络与挂载目录；Docker runtime 隔离是主要安全边界… | 审批/配置/日志证据 |
| 成本与配额 | 开源免费（MIT，核心仓库）；云端托管版按席位/额度付费；自托管只需承担模型 API 与容器运行成本。| 账单或配额面板 + 人工工时 |
| 数据与合规 | 自托管时数据留在自有容器与数据库，模型请求发往所选 provider；云版留存与训练按隐私条款，企业可用自托管。| 隐私条款/DPA/脱敏清单 |
| 退出与迁移 | 导出规则与命令，保留替代工具复跑路径（深化：权限审批与沙箱实战手册…） | 迁移清单与回滚提交 |

## 检查维度对照：深化：权限审批与沙箱实战手册…（D04-deepen-082）

| 检查维度 | 「深化：权限审批与沙箱实战手册：OpenHands ×…」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D04-deepen-082） |
| 事实来源 | 是否标注 OpenHands 文档版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D04-deepen-082） |
| 执行复现 | `git diff --check && idf.py set-target esp32s3…` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D04-deepen-082） |
| 风险样例 | 是否覆盖所有 bash/browser 操作在隔离容器内执行… | 反例、日志或测试用例 | 记录 D04-deepen-082 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D04-deepen-082 |

## 误区与纠正（D04-deepen-082）

1. **误区（D04-deepen-082）：** 在「深化：权限审批与沙箱实战手册：OpenHands ×…」中把「迁移退出演练：对象 OpenHands 的权限审批与沙箱实战，补权限实测…」当口号，没有写成可执行验收标准（D04-deepen-082）；**纠正：** 改写为运行 `git diff --check && idf.py set-target esp32s3 &&…` 并通过逐项核对 OpenHands 的价格档位、许可、数据条款、上下文限制、平台模型、命令…，留档输出与未覆盖边界。
2. **误区（D04-deepen-082）：** 处理「深化：权限审批与沙箱实战手册：OpenHands ×…」时忽略所有 bash/browser 操作在隔离容器内执行… 的触发条件，只按顺利路径测试（D04-deepen-082）；**纠正：** 为 D04-deepen-082 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D04-deepen-082）：** 撰写「深化：权限审批与沙箱实战手册：OpenHands ×…」时引用未标版本的二手资料或模型自造参数，替代 OpenHands 文档（D04-deepen-082）；**纠正：** 回到 D04-deepen-082 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对。
4. **误区（D04-deepen-082）：** 推进「深化：权限审批与沙箱实战手册：OpenHands ×…」时放任范围扩张、密钥进入上下文或无关文件被改写（D04-deepen-082）；**纠正：** 对 D04-deepen-082 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D04-deepen-082）：** 交付「深化：权限审批与沙箱实战手册：OpenHands ×…」时只记录成功结果，不保存失败尝试、耗时与成本口径（D04-deepen-082）；**纠正：** 为 D04-deepen-082 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 自查清单（D04-deepen-082）

- [ ] 已写明「深化：权限审批与沙箱实战手册：OpenHands ×…」的范围、禁止项与完成定义（D04-deepen-082）
- [ ] 已核对 OpenHands 文档的版本/章节并记录核验日期 2026-12-16（D04-deepen-082）（补充：见「深化：权限审批与沙箱实战手册：OpenHands × 锂电池充电与保护——迁移退出演练」）
- [ ] 已确认关键参数版本：2026-12 当前稳定版；命令：docker run 启动… 与 OpenHands（开源自主编码代理平台 · All… 实际版本一致（D04-deepen-082）（补充：见「深化：权限审批与沙箱实战手册：OpenHands × 锂电池充电与保护——迁移退出演练」）
- [ ] 已运行 `git diff --check && idf.py set-target esp32s3 &&…` 并保存输出、退出码或波形/日志证据（D04-deepen-082）（补充：见「深化：权限审批与沙箱实战手册：OpenHands × 锂电池充电与保护——迁移退出演练」）
- [ ] 已为所有 bash/browser 操作在隔离容器内执行… 准备失败注入或反例检查（D04-deepen-082）（补充：见「深化：权限审批与沙箱实战手册：OpenHands × 锂电池充电与保护——迁移退出演练」）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D04-deepen-082）（补充：见「深化：权限审批与沙箱实战手册：OpenHands × 锂电池充电与保护——迁移退出演练」）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D04-deepen-082）（补充：见「深化：权限审批与沙箱实战手册：OpenHands × 锂电池充电与保护——迁移退出演练」）
- [ ] 已将本页与相关页面互链并在团队模板/记录中归档（D04-deepen-082）（补充：见「深化：权限审批与沙箱实战手册：OpenHands × 锂电池充电与保护——迁移退出演练」）

## 深化与延伸（D04-deepen-082）

- 基础页：[r04-082-tool-17-permission-sandbox.md](r04-082-tool-17-permission-sandbox.md)
- 同模块关联：[r04-deepen-062-tool-13-permission-sandbox-fail-rollback.md](r04-deepen-062-tool-13-permission-sandbox-fail-rollback.md)
- 跨模块阅读 D07：[r04-001-diff-review-checklist.md](../d07-ai-code-review/r04-001-diff-review-checklist.md)（补充：见「深化：权限审批与沙箱实战手册：OpenHands × 锂电池充电与保护——迁移退出演练」）
- 专栏入口：[index.mdx](../index.mdx)（补充：见「深化：权限审批与沙箱实战手册：OpenHands × 锂电池充电与保护——迁移退出演练」）

## 来源与核验日期（D04-deepen-082）

以下来源用于「深化：权限审批与沙箱实战手册：OpenHands ×…」口径核对（记录 D04-deepen-082），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- OpenHands 文档：[https://docs.all-hands.dev/](https://docs.all-hands.dev/)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-deepen-082）（补充：见「深化：权限审批与沙箱实战手册：OpenHands × 锂电池充电与保护——迁移退出演练」）
- OpenHands 仓库：[https://github.com/All-Hands-AI/OpenHands](https://github.com/All-Hands-AI/OpenHands)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-deepen-082）（补充：见「深化：权限审批与沙箱实战手册：OpenHands × 锂电池充电与保护——迁移退出演练」）
- Model Context Protocol 规范：[https://modelcontextprotocol.io/specification](https://modelcontextprotocol.io/specification)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-deepen-082）（补充：见「深化：权限审批与沙箱实战手册：OpenHands × 锂电池充电与保护——迁移退出演练」）
- Claude Code 文档：[https://docs.anthropic.com/en/docs/claude-code/overview](https://docs.anthropic.com/en/docs/claude-code/overview)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-deepen-082）（补充：见「深化：权限审批与沙箱实战手册：OpenHands × 锂电池充电与保护——迁移退出演练」）

---

**上一篇**：[OpenHands 配置与规则文件实战：Buck 电源树项目落地——沙箱逃逸检查](./r04-deepen-081-tool-17-config-rule-sandbox-escape.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[OpenHands 配置实录：非交互批量与多文件补丁实战（电量计均衡）——版本升级行为回归](./r04-deepen-083-tool-17-noninteractive-multifile-upgrade-behavior.md)
