---
title: "权限审批与沙箱实战手册：OpenHands × 锂电池充电与保护"
description: "围绕 OpenHands 的权限审批与沙箱实战（审批档位、白名单/拒绝规则、只读模式与沙箱隔离）：真实版本配置、命令、权限边界、沙箱、失败回退与可复现验证，服务锂电池充电与保护任务（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d04", "编辑器与 CLI 代理实战", "工具事实卡", "battery-charge"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
fact_card: true
sources:
  - "OpenHands 文档 · https://docs.all-hands.dev/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "OpenHands 仓库 · https://github.com/All-Hands-AI/OpenHands · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Model Context Protocol 规范 · https://modelcontextprotocol.io/specification · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Claude Code 文档 · https://docs.anthropic.com/en/docs/claude-code/overview · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# 权限审批与沙箱实战手册：OpenHands × 锂电池充电与保护

本页处理「权限审批与沙箱实战手册：OpenHands × 锂电池充电与保护」中的具体环节——「围绕 OpenHands 的权限审批与沙箱实战（审批档位、白名单/拒绝规则、只读模式与沙箱隔离）…」，所有建议都落到命令、表格、代码块或检查项上。本页记录 D04-new-082：验收命令 `git diff --check && idf.py set-target esp32s3 && idf.py build`，通过标准为「逐项核对 OpenHands 的价格档位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱…」，核验日期 2026-12-16。

## 场景锚点与输入事实：权限审批与沙箱实战手册：OpenHa…（D04-new-082）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | OpenHands（开源自主编码代理平台 · All Hands AI） · 记录 D04-new-082 |
| 主题焦点 | 围绕 OpenHands 的权限审批与沙箱实战（审批档位、白名单/拒绝规则、只读模式与沙箱隔离）：真实版本配置、命令、权限边界、沙箱、失败回退与可复现验证，服务锂电池充电与保护任务 · 记录 D04-new-082 |
| 关键参数/锚点 | 版本：2026-12 当前稳定版；命令：docker run 启动 OpenHands 镜像；CLI 使用 openhands 命令；config.toml 配置模型、runtime 与…；计费口径：开源免费（MIT，核心仓库）… · 记录 D04-new-082 |
| 寄存器/事实/环境 | 许可：MIT 开源（All-Hands-AI/OpenHands 仓库为准），企业版有附加商业功能。；权限：所有 bash/browser 操作在隔离容器内执行，可限制网络与挂载目录；Docker runtime 隔离是主要安全边界…；上下文：代理在 Docker 沙箱中操作终端、浏览器与编辑器；上下文由事件流与仓库状态构建… · 记录 D04-new-082 |
| 主验证命令 | `git diff --check && idf.py set-target esp32s3 && idf.py build` · 记录 D04-new-082 |
| 验收指标 | 逐项核对 OpenHands 的价格档位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱、版本与来源日期（D04-new-082） · 记录 D04-new-082 |
| 适用版本/核验日期 | 2026-12 当前稳定版；核验日期：2026-12-16；核验日期：2026-12-16 · 记录 D04-new-082 |

## 具体事实（10 项）（D04-new-082）

- **事实 1：** 工具身份：OpenHands 属于开源自主编码代理平台，厂商 All Hands AI，适用版本 2026-12 当前稳定版（D04-new-082）（补充：见「权限审批与沙箱实战手册：OpenHands × 锂电池充电与保护」）
- **事实 2：** 计费事实：开源免费（MIT，核心仓库）；云端托管版按席位/额度付费；自托管只需承担模型 API 与容器运行成本（D04-new-082）（补充：见「权限审批与沙箱实战手册：OpenHands × 锂电池充电与保护」）
- **事实 3：** 许可事实：MIT 开源（All-Hands-AI/OpenHands 仓库为准），企业版有附加商业功能（D04-new-082）（补充：见「权限审批与沙箱实战手册：OpenHands × 锂电池充电与保护」）
- **事实 4：** 数据条款：自托管时数据留在自有容器与数据库，模型请求发往所选 provider；云版留存与训练按隐私条款，企业可用自托管（D04-new-082）（补充：见「权限审批与沙箱实战手册：OpenHands × 锂电池充电与保护」）
- **事实 5：** 上下文限制：代理在 Docker 沙箱中操作终端、浏览器与编辑器；上下文由事件流与仓库状态构建，长任务可压缩（D04-new-082）（补充：见「权限审批与沙箱实战手册：OpenHands × 锂电池充电与保护」）
- **事实 6：** 平台与模型：Linux/macOS（Docker）；Web UI 与 CLI；支持任意 LiteLLM 兼容模型（OpenAI/Anthropic/本地等）（D04-new-082）（补充：见「权限审批与沙箱实战手册：OpenHands × 锂电池充电与保护」）
- **事实 7：** 命令示例：`docker run 启动 OpenHands 镜像；CLI 使用 openhands 命令；config.toml 配置模型、runtime 与 sandbox 设置`（D04-new-082）（补充：见「权限审批与沙箱实战手册：OpenHands × 锂电池充电与保护」）
- **事实 8：** 权限与沙箱：所有 bash/browser 操作在隔离容器内执行，可限制网络与挂载目录；Docker runtime 隔离是主要安全边界，不应挂载宿主敏感目录（D04-new-082）（补充：见「权限审批与沙箱实战手册：OpenHands × 锂电池充电与保护」）
- **事实 9：** 补充配置事实：支持多代理协作、GitHub/GitLab 集成、微代理与评测框架；适合需要完整可审计事件流的自托管场景；场景锂电池充电与保护：ADC 采样与阈值比较、I2C/SMBus 充电 IC 配置寄存器、CHG/FAULT 状态 GPIO；nRF52840 SAADC…（D04-new-082）（补充：见「权限审批与沙箱实战手册：OpenHands × 锂电池充电与保护」）
- **事实 10：** 官方来源：OpenHands 文档 https://docs.all-hands.dev/；核验日期 2026-12-16（D04-new-082）（补充：见「权限审批与沙箱实战手册：OpenHands × 锂电池充电与保护」）

## 场景拆解与适用边界：权限审批与沙箱实战手册：OpenHa…（D04-new-082）

本页从工程落地角度拆解「权限审批与沙箱实战手册：OpenHands × 锂电池充电与保护」，把「围绕 OpenHands 的权限审批与沙箱实战（审批档位、白名单/拒绝规则…」转成可执行的输入、动作、产物与证据，覆盖 OpenHands（开源自主编码代理平台 · All Hands AI）。

本页 tool-17-permission-sandbox 强调证据层级：编译通过不等于测试通过，主机模型通过也不等于上板通过；涉及围绕 OpenHands 的权限审批与沙箱实战（审批档位、白名单/拒绝规则… 的寄存器、时序或电气参数必须回到 OpenHands 文档核对并标注验证方式（D04-new-082）。

场景补充（tool-17-permission-sandbox）：对象为 OpenHands（开源自主编码代理平台 · All Hands AI），当前核验版本与日期是 2026-12 当前稳定版；核验日期：2026-12-16。执行时只开放必要目录与工具，敏感数据先脱敏，预算按计费口径：开源免费（MIT，核心仓库）；云端托管版按席位/额度付费…；按任务记录调用量、返工与人工复核工时… 记录（D04-new-082）（补充：见「权限审批与沙箱实战手册：OpenHands × 锂电池充电与保护」）。

## 关键要点（8 条）（D04-new-082）

1. **范围与完成定义。** 处理「权限审批与沙箱实战手册：OpenHands × 锂电池充电与保护」时先把完成定义落成可执行条件：逐项核对 OpenHands 的价格档位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱、版本与来源日期…；改动范围限定在 OpenHands 的权限审批与沙箱实战与锂电池充电与保护项目落地，不顺手重构无关模块。记录 D04-new-082 的对象为 OpenHands（开源自主编码代理平台 · All Hands AI），范围为 OpenHands 的权限审批与沙箱实战与锂电池充电与保护项目落地。
2. **输入证据与上下文。** 为「权限审批与沙箱实战手册：OpenHands × 锂电池充电与保护」准备证据索引时，先列 OpenHands 文档的版本/章节/日期与本地仓库路径，再把版本：2026-12 当前稳定版；命令：docker run 启动 OpenHands 镜像；CLI 使用… 作为必带事实，避免整本手册倾倒进上下文。本页输入标识 tool-17-permission-sandbox，来源锚点 OpenHands 文档，禁止噪声旧套餐截图、未标版本的二手评测、过期价格与未脱敏的固件或原理图。
3. **事实参数与口径。** 事实层先锁定版本前提（2026-12 当前稳定版；核验日期：2026-12-16），再引用许可：MIT 开源（All-Hands-AI/OpenHands 仓库为准），企业版有附加商业功能（补充：见「权限审批与沙箱实战手册：OpenHands × 锂电池充电与保护」）。；权限：所有 bash/browser 操作在隔离容器内执行… 与版本：2026-12 当前稳定版；命令：docker run 启动 OpenHands 镜像；CLI 使用…；旧文章与当前官方文档冲突时以当前官方文档和可复现实验为准（补充：见「权限审批与沙箱实战手册：OpenHands × 锂电池充电与保护」）。核验口径 D04-new-082：参数版本：2026-12 当前稳定版；命令：docker run 启动 OpenHands 镜像；CLI 使用…；手册依据 2026-12 当前稳定版；核验日期：2026-12-16。
4. **执行步骤与复现。** 执行按小步推进：先运行 `docker run 启动 OpenHands 镜像` 记录基线，再实施与围绕 OpenHands 的权限审批与沙箱实战（审批档位、白名单/拒绝规则… 相关的最小改动，每步运行 `git diff --check && idf.py set-target esp32s3…` 并保存退出码、输出摘要与耗时。步骤记录 D04-new-082：基线命令 docker run 启动 OpenHands 镜像，验证命令 git diff --check && idf.py set-target esp32s3…。
5. **验证方法与通过标准。** 「权限审批与沙箱实战手册：OpenHands × 锂电池充电与保护」的通过标准不是“能跑”，而是逐项核对 OpenHands 的价格档位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱、版本与来源日期… 可重复复现；涉及硬件时明确区分主机模型验证与上板验证，不得混写。通过标准（D04-new-082）：逐项核对 OpenHands 的价格档位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱、版本与来源日期…；证据形态官方文档访问记录、版本命令输出、配置/权限片段、外部任务验收日志（D04-new-082）（补充：见「权限审批与沙箱实战手册：OpenHands × 锂电池充电与保护」）。
6. **失败模式与纠偏。** 重点检查所有 bash/browser 操作在隔离容器内执行，可限制网络与挂载目录；Docker… 与自托管时数据留在自有容器与数据库，模型请求发往所选 provider；云版留存与训练按隐私条款……：前者影响功能正确性，后者影响可追溯性与验收有效性，两者都应有对应检查项或测试用例（补充：见「权限审批与沙箱实战手册：OpenHands × 锂电池充电与保护」）。反例记录（D04-new-082）：所有 bash/browser 操作在隔离容器内执行，可限制网络与挂载目录；Docker…；次级风险自托管时数据留在自有容器与数据库，模型请求发往所选 provider；云版留存与训练按隐私条款……（补充：见「权限审批与沙箱实战手册：OpenHands × 锂电池充电与保护」）。
7. **权限数据与成本边界。** 执行前确认工具权限档位、沙箱范围与可写目录；不确定的命令先只读或干跑，再决定是否放行，并保存审批记录（补充：见「权限审批与沙箱实战手册：OpenHands × 锂电池充电与保护」）。边界记录（D04-new-082）：自托管时数据留在自有容器与数据库，模型请求发往所选 provider；云版留存与训练按隐私条款…；固件镜像…；成本口径计费口径：开源免费（MIT，核心仓库）；云端托管版按席位/额度付费…；按任务记录调用量、返工与人工复核工时…（补充：见「权限审批与沙箱实战手册：OpenHands × 锂电池充电与保护」）。
8. **归档复查与迁移。** 跨芯片、SDK、模型或工具版本迁移前，重跑 `git diff --check && idf.py set-target esp32s3…` 与关键边界样例，确认 OpenHands 事实卡九项字段（价格/许可/数据/限制/平台/命令/权限/版本/来源）落表并可复核（D04-new-082） 未退化后再切换并保留回滚路径（补充：见「权限审批与沙箱实战手册：OpenHands × 锂电池充电与保护」）。复查安排（D04-new-082）：下次重跑 git diff --check && idf.py set-target esp32s3… 并更新 2026-12 当前稳定版；核验日期：2026-12-16（补充：见「权限审批与沙箱实战手册：OpenHands × 锂电池充电与保护」）。

### 权限审批与沙箱实战实操示例：OpenHands（D04-new-082）

```bash
# 记录 D04-new-082｜工具：OpenHands｜适用版本：2026-12 当前稳定版
# 1) 只读确认版本与当前生效配置层级
docker run 启动 OpenHands 镜像
# 2) 记录权限/沙箱事实：所有 bash/browser 操作在隔离容器内执行，可限制网络与挂载目录；Docker runtime 隔离是主要安全边界，不应挂载宿主敏感目录。
# 3) 在干净临时分支核对可写目录与危险命令拦截
git switch -c r04-d04-082-perm
git status --short && git diff --stat
# 4) 保存审批与越界检查结果，再执行目标验证命令
grep -n -I -E '(sk-|ghp_|AKIA|BEGIN .*PRIVATE KEY)' -r . --exclude-dir=.git || true
git diff --check && idf.py set-target esp32s3 && idf.py build 2>&1 | tee /tmp/r04_D04-new-082.log
# 官方来源：https://docs.all-hands.dev/（核验日期 2026-12-16）
```

### 选型判定矩阵（D04-new-082）

| 维度 | 「权限审批与沙箱实战手册：OpenHands ×…」核对内容 | 证据形式 |
| --- | --- | --- |
| 对象与版本 | OpenHands（开源自主编码代理平台 · All Hands AI） | 适用版本 2026-12 当前稳定版；记录 D04-new-082 |
| 权限与审批 | 所有 bash/browser 操作在隔离容器内执行，可限制网络与挂载目录；Docker runtime 隔离是主要安全边界… | 审批/配置/日志证据 |
| 成本与配额 | 开源免费（MIT，核心仓库）；云端托管版按席位/额度付费；自托管只需承担模型 API 与容器运行成本。| 账单或配额面板 + 人工工时 |
| 数据与合规 | 自托管时数据留在自有容器与数据库，模型请求发往所选 provider；云版留存与训练按隐私条款，企业可用自托管。| 隐私条款/DPA/脱敏清单 |
| 退出与迁移 | 导出规则与命令，保留替代工具复跑路径（权限审批与沙箱实战手册：OpenHands…） | 迁移清单与回滚提交 |

## 核对矩阵：权限审批与沙箱实战手册：OpenHa…（D04-new-082）

| 检查维度 | 「权限审批与沙箱实战手册：OpenHands ×…」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D04-new-082） |
| 事实来源 | 是否标注 OpenHands 文档版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D04-new-082） |
| 执行复现 | `git diff --check && idf.py set-target esp32s3…` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D04-new-082） |
| 风险样例 | 是否覆盖所有 bash/browser 操作在隔离容器内执行… | 反例、日志或测试用例 | 记录 D04-new-082 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D04-new-082 |

## 反例与修正（D04-new-082）

1. **误区（D04-new-082）：** 在「权限审批与沙箱实战手册：OpenHands × 锂电池充电与保护」中把「围绕 OpenHands 的权限审批与沙箱实战（审批档位、白名单/拒绝规则…」当口号，没有写成可执行验收标准（D04-new-082）；**纠正：** 改写为运行 `git diff --check && idf.py set-target esp32s3 &&…` 并通过逐项核对 OpenHands 的价格档位、许可、数据条款、上下文限制、平台模型、命令…，留档输出与未覆盖边界。
2. **误区（D04-new-082）：** 处理「权限审批与沙箱实战手册：OpenHands × 锂电池充电与保护」时忽略所有 bash/browser 操作在隔离容器内执行… 的触发条件，只按顺利路径测试（D04-new-082）；**纠正：** 为 D04-new-082 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D04-new-082）：** 撰写「权限审批与沙箱实战手册：OpenHands × 锂电池充电与保护」时引用未标版本的二手资料或模型自造参数，替代 OpenHands 文档（D04-new-082）；**纠正：** 回到 D04-new-082 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对。
4. **误区（D04-new-082）：** 推进「权限审批与沙箱实战手册：OpenHands × 锂电池充电与保护」时放任范围扩张、密钥进入上下文或无关文件被改写（D04-new-082）；**纠正：** 对 D04-new-082 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D04-new-082）：** 交付「权限审批与沙箱实战手册：OpenHands × 锂电池充电与保护」时只记录成功结果，不保存失败尝试、耗时与成本口径（D04-new-082）；**纠正：** 为 D04-new-082 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 签字清单（D04-new-082）

- [ ] 已写明「权限审批与沙箱实战手册：OpenHands × 锂电池充电与保护」的范围、禁止项与完成定义（D04-new-082）
- [ ] 已核对 OpenHands 文档的版本/章节并记录核验日期 2026-12-16（D04-new-082）（补充：见「权限审批与沙箱实战手册：OpenHands × 锂电池充电与保护」）
- [ ] 已确认关键参数版本：2026-12 当前稳定版；命令：docker run 启动… 与 OpenHands（开源自主编码代理平台 · All… 实际版本一致（D04-new-082）（补充：见「权限审批与沙箱实战手册：OpenHands × 锂电池充电与保护」）
- [ ] 已运行 `git diff --check && idf.py set-target esp32s3 &&…` 并保存输出、退出码或波形/日志证据（D04-new-082）（补充：见「权限审批与沙箱实战手册：OpenHands × 锂电池充电与保护」）
- [ ] 已为所有 bash/browser 操作在隔离容器内执行… 准备失败注入或反例检查（D04-new-082）（补充：见「权限审批与沙箱实战手册：OpenHands × 锂电池充电与保护」）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D04-new-082）（补充：见「权限审批与沙箱实战手册：OpenHands × 锂电池充电与保护」）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D04-new-082）（补充：见「权限审批与沙箱实战手册：OpenHands × 锂电池充电与保护」）
- [ ] 已将本页与相关页面互链并在团队模板/记录中归档（D04-new-082）（补充：见「权限审批与沙箱实战手册：OpenHands × 锂电池充电与保护」）

## 延伸阅读（D04-new-082）

- 配套深化页：[r04-deepen-082-tool-17-permission-sandbox-migration-drill.md](r04-deepen-082-tool-17-permission-sandbox-migration-drill.md)
- 同模块关联：[r04-053-tool-11-noninteractive-multifile.md](r04-053-tool-11-noninteractive-multifile.md)
- 跨模块阅读 D07：[r04-001-diff-review-checklist.md](../d07-ai-code-review/r04-001-diff-review-checklist.md)（补充：见「权限审批与沙箱实战手册：OpenHands × 锂电池充电与保护」）
- 专栏入口：[index.mdx](../index.mdx)（补充：见「权限审批与沙箱实战手册：OpenHands × 锂电池充电与保护」）

## 来源与核验日期（D04-new-082）

以下来源用于「权限审批与沙箱实战手册：OpenHands ×…」口径核对（记录 D04-new-082），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- OpenHands 文档：[https://docs.all-hands.dev/](https://docs.all-hands.dev/)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-new-082）（补充：见「权限审批与沙箱实战手册：OpenHands × 锂电池充电与保护」）
- OpenHands 仓库：[https://github.com/All-Hands-AI/OpenHands](https://github.com/All-Hands-AI/OpenHands)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-new-082）（补充：见「权限审批与沙箱实战手册：OpenHands × 锂电池充电与保护」）
- Model Context Protocol 规范：[https://modelcontextprotocol.io/specification](https://modelcontextprotocol.io/specification)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-new-082）（补充：见「权限审批与沙箱实战手册：OpenHands × 锂电池充电与保护」）
- Claude Code 文档：[https://docs.anthropic.com/en/docs/claude-code/overview](https://docs.anthropic.com/en/docs/claude-code/overview)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-new-082）（补充：见「权限审批与沙箱实战手册：OpenHands × 锂电池充电与保护」）

---

**上一篇**：[OpenHands 配置与规则文件实战：Buck 电源树项目落地](./r04-081-tool-17-config-rule.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[OpenHands 配置实录：非交互批量与多文件补丁实战（电量计均衡）](./r04-083-tool-17-noninteractive-multifile.md)
