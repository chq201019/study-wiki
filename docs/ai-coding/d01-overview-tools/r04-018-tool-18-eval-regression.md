---
title: "OpenHands 事实卡：评测基准与回归样例的版本、价格与边界"
description: "围绕 OpenHands 核验评测基准与回归样例并映射到过流/过温保护状态机任务：价格档位、许可、数据条款、上下文限制、命令、权限沙箱与官方来源（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d01", "总览与工具选型", "工具事实卡", "power-protect"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
fact_card: true
sources:
  - "OpenHands 文档 · https://docs.all-hands.dev/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "OpenHands 仓库 · https://github.com/All-Hands-AI/OpenHands · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "OpenAI 提示工程指南 · https://platform.openai.com/docs/guides/prompt-engineering · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Anthropic 上下文工程 · https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# OpenHands 事实卡：评测基准与回归样例的版本、价格与边界

本页处理「OpenHands 事实卡：评测基准与回归样例的版本、价格与边界」中的具体环节——「围绕 OpenHands 核验评测基准与回归样例并映射到过流/过温保护状态机任务：价格档位、许可…」，所有建议都落到命令、表格、代码块或检查项上。本页记录 D01-new-018：验收命令 `idf.py set-target esp32s3 && idf.py build`，通过标准为「逐项核对 OpenHands 的价格档位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱…」，核验日期 2026-12-16。

## 本页事实锚点：OpenHands 事实卡…（D01-new-018）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | OpenHands（开源自主编码代理平台 · All Hands AI） · 记录 D01-new-018 |
| 主题焦点 | 围绕 OpenHands 核验评测基准与回归样例并映射到过流/过温保护状态机任务：价格档位、许可、数据条款、上下文限制、命令、权限沙箱与官方来源 · 记录 D01-new-018 |
| 关键参数/锚点 | 版本：2026-12 当前稳定版；命令：docker run 启动 OpenHands 镜像；CLI 使用 openhands 命令；config.toml 配置模型、runtime 与…；计费口径：开源免费（MIT，核心仓库）… · 记录 D01-new-018 |
| 寄存器/事实/环境 | 许可：MIT 开源（All-Hands-AI/OpenHands 仓库为准），企业版有附加商业功能。；权限：所有 bash/browser 操作在隔离容器内执行，可限制网络与挂载目录；Docker runtime 隔离是主要安全边界…；上下文：代理在 Docker 沙箱中操作终端、浏览器与编辑器；上下文由事件流与仓库状态构建… · 记录 D01-new-018 |
| 主验证命令 | `idf.py set-target esp32s3 && idf.py build` · 记录 D01-new-018 |
| 验收指标 | 逐项核对 OpenHands 的价格档位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱、版本与来源日期（D01-new-018） · 记录 D01-new-018 |
| 适用版本/核验日期 | 2026-12 当前稳定版；核验日期：2026-12-16；核验日期：2026-12-16 · 记录 D01-new-018 |

## 可核验事实清单（D01-new-018）

- **事实 1：** 工具身份：OpenHands 属于开源自主编码代理平台，厂商 All Hands AI，适用版本 2026-12 当前稳定版（D01-new-018）（补充：见「OpenHands 事实卡：评测基准与回归样例的版本、价格与边界」）
- **事实 2：** 计费事实：开源免费（MIT，核心仓库）；云端托管版按席位/额度付费；自托管只需承担模型 API 与容器运行成本（D01-new-018）（补充：见「OpenHands 事实卡：评测基准与回归样例的版本、价格与边界」）
- **事实 3：** 许可事实：MIT 开源（All-Hands-AI/OpenHands 仓库为准），企业版有附加商业功能（D01-new-018）（补充：见「OpenHands 事实卡：评测基准与回归样例的版本、价格与边界」）
- **事实 4：** 数据条款：自托管时数据留在自有容器与数据库，模型请求发往所选 provider；云版留存与训练按隐私条款，企业可用自托管（D01-new-018）（补充：见「OpenHands 事实卡：评测基准与回归样例的版本、价格与边界」）
- **事实 5：** 上下文限制：代理在 Docker 沙箱中操作终端、浏览器与编辑器；上下文由事件流与仓库状态构建，长任务可压缩（D01-new-018）（补充：见「OpenHands 事实卡：评测基准与回归样例的版本、价格与边界」）
- **事实 6：** 平台与模型：Linux/macOS（Docker）；Web UI 与 CLI；支持任意 LiteLLM 兼容模型（OpenAI/Anthropic/本地等）（D01-new-018）（补充：见「OpenHands 事实卡：评测基准与回归样例的版本、价格与边界」）
- **事实 7：** 命令示例：`docker run 启动 OpenHands 镜像；CLI 使用 openhands 命令；config.toml 配置模型、runtime 与 sandbox 设置`（D01-new-018）（补充：见「OpenHands 事实卡：评测基准与回归样例的版本、价格与边界」）
- **事实 8：** 权限与沙箱：所有 bash/browser 操作在隔离容器内执行，可限制网络与挂载目录；Docker runtime 隔离是主要安全边界，不应挂载宿主敏感目录（D01-new-018）（补充：见「OpenHands 事实卡：评测基准与回归样例的版本、价格与边界」）
- **事实 9：** 补充配置事实：支持多代理协作、GitHub/GitLab 集成、微代理与评测框架；适合需要完整可审计事件流的自托管场景；场景过流/过温保护状态机：STM32G4 COMP_CSR 与 TIM1_BKIN/BDTR；ESP32-S3 MCPWM 故障检测与刹车；nRF52840 COMP…（D01-new-018）（补充：见「OpenHands 事实卡：评测基准与回归样例的版本、价格与边界」）
- **事实 10：** 官方来源：OpenHands 文档 https://docs.all-hands.dev/；核验日期 2026-12-16（D01-new-018）（补充：见「OpenHands 事实卡：评测基准与回归样例的版本、价格与边界」）

## 场景拆解与适用边界：OpenHands 事实卡…（D01-new-018）

「OpenHands 事实卡：评测基准与回归样例的版本、价格与边界」面向需要交付结果的读者：读完应能说清对象 OpenHands（开源自主编码代理平台 · All Hands AI）、关键参数版本：2026-12 当前稳定版；命令：docker run 启动 OpenHands 镜像；CLI 使用… 与如何证明结果正确。

从风险控制看，所有 bash/browser 操作在隔离容器内执行，可限制网络与挂载目录；Docker… 必须前置检查；同时要防止自托管时数据留在自有容器与数据库，模型请求发往所选 provider；云版留存与训练按隐私条款……（补充：见「OpenHands 事实卡：评测基准与回归样例的版本、价格与边界」）。建议把两项写成失败注入或反例，并在 idf.py set-target esp32s3 && idf.py build 的复验记录中附上原始输出与结论（D01-new-018）（补充：见「OpenHands 事实卡：评测基准与回归样例的版本、价格与边界」）。

对 tool-18-eval-regression 的后续维护：关注 OpenHands 文档的版本更新与条款变化，定期检查所有 bash/browser 操作在隔离容器内执行，可限制网络与挂载目录；Docker… 相关反例是否仍能复现；若工具、模型或芯片变更，先更新本页事实表与来源日期，再同步模板（D01-new-018）。

## 核心操作要点（D01-new-018）

1. **范围与完成定义。** 把「OpenHands 事实卡：评测基准与回归样例的版本、价格与边界」当作一次可回滚的小工程：目标、禁止项与回滚点先写入任务卡，再启动任何命令或补丁。记录 D01-new-018 的对象为 OpenHands（开源自主编码代理平台 · All Hands AI），范围为 OpenHands 的评测基准与回归样例与过流/过温保护状态机项目落地。
2. **输入证据与上下文。** 为「OpenHands 事实卡：评测基准与回归样例的版本、价格与边界」准备证据索引时，先列 OpenHands 文档的版本/章节/日期与本地仓库路径，再把版本：2026-12 当前稳定版；命令：docker run 启动 OpenHands 镜像；CLI 使用… 作为必带事实，避免整本手册倾倒进上下文。本页输入标识 tool-18-eval-regression，来源锚点 OpenHands 文档，禁止噪声旧套餐截图、未标版本的二手评测、过期价格与未脱敏的固件或原理图。
3. **事实参数与口径。** 参数与事实以版本：2026-12 当前稳定版；命令：docker run 启动 OpenHands 镜像；CLI 使用… 为准，写明单位、位宽与量纲（ms/µs、kHz/MHz、‰/%、十六进制位域）；涉及寄存器时按许可：MIT 开源（All-Hands-AI/OpenHands 仓库为准），企业版有附加商业功能（补充：见「OpenHands 事实卡：评测基准与回归样例的版本、价格与边界」）。；权限：所有 bash/browser 操作在隔离容器内执行… 核对复位值与写后读回（补充：见「OpenHands 事实卡：评测基准与回归样例的版本、价格与边界」）。核验口径 D01-new-018：参数版本：2026-12 当前稳定版；命令：docker run 启动 OpenHands 镜像；CLI 使用…；手册依据 2026-12 当前稳定版；核验日期：2026-12-16。
4. **执行步骤与复现。** 把复现命令写成脚本并固定顺序：`docker run 启动 OpenHands 镜像` 采集基线，修改后执行 `idf.py set-target esp32s3 && idf.py build` 比较修复前后输出，失败则回退到上一可复现点。步骤记录 D01-new-018：基线命令 docker run 启动 OpenHands 镜像，验证命令 idf.py set-target esp32s3 && idf.py build。
5. **验证方法与通过标准。** 以 `idf.py set-target esp32s3 && idf.py build` 为主验证命令，记录 OpenHands 事实卡九项字段（价格/许可/数据/限制/平台/命令/权限/版本/来源）落表并可复核（D01-new-018），并把未覆盖边界、人工复核项与原始日志一并归档。通过标准（D01-new-018）：逐项核对 OpenHands 的价格档位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱、版本与来源日期…；证据形态官方文档访问记录、版本命令输出、配置/权限片段、外部任务验收日志（D01-new-018）（补充：见「OpenHands 事实卡：评测基准与回归样例的版本、价格与边界」）。
6. **失败模式与纠偏。** 「OpenHands 事实卡：评测基准与回归样例的版本、价格与边界」的风险清单至少包含所有 bash/browser 操作在隔离容器内执行，可限制网络与挂载目录；Docker…；纠正方式是在最小复现中复现该风险、修复后补回归断言并保留失败日志。反例记录（D01-new-018）：所有 bash/browser 操作在隔离容器内执行，可限制网络与挂载目录；Docker…；次级风险自托管时数据留在自有容器与数据库，模型请求发往所选 provider；云版留存与训练按隐私条款……（补充：见「OpenHands 事实卡：评测基准与回归样例的版本、价格与边界」）。
7. **权限数据与成本边界。** 权限按最小授权处理：只开放完成「OpenHands 事实卡：评测基准与回归样例的版本、价格与边界」所需的目录、工具与网络端点，写操作与命令执行保留审批，敏感路径与密钥不进入上下文。边界记录（D01-new-018）：自托管时数据留在自有容器与数据库，模型请求发往所选 provider；云版留存与训练按隐私条款…；固件镜像…；成本口径计费口径：开源免费（MIT，核心仓库）；云端托管版按席位/额度付费…；按任务记录调用量、返工与人工复核工时…（补充：见「OpenHands 事实卡：评测基准与回归样例的版本、价格与边界」）。
8. **归档复查与迁移。** 本页结论只适用于已核验的 2026-12 当前稳定版；核验日期：2026-12-16；升级后先做小样本回归，再更新页面事实、来源日期与相关模板（D01-new-018）（补充：见「OpenHands 事实卡：评测基准与回归样例的版本、价格与边界」）。复查安排（D01-new-018）：下次重跑 idf.py set-target esp32s3 && idf.py build 并更新 2026-12 当前稳定版；核验日期：2026-12-16（补充：见「OpenHands 事实卡：评测基准与回归样例的版本、价格与边界」）。

### 选型核验命令：OpenHands（D01-new-018）

```bash
# 记录 D01-new-018｜工具：OpenHands｜适用版本：2026-12 当前稳定版
# 1) 只读确认版本，记录官方来源核验日期 2026-12-16
docker run 启动 OpenHands 镜像
# 2) 核对计费、许可、数据条款与上下文限制（事实必须回到官方页面）
#    计费：开源免费（MIT，核心仓库）；云端托管版按席位/额度付费；自托管只需承担模型 API 与容器运行成本。
#    许可：MIT 开源（All-Hands-AI/OpenHands 仓库为准），企业版有附加商业功能。
#    数据：自托管时数据留在自有容器与数据库，模型请求发往所选 provider；云版留存与训练按隐私条款，企业可用自托管。
# 3) 在 过流/过温保护状态机 样例仓库运行固定验证，对比耗时与预算口径
pwd && git status --short && git diff --stat
idf.py set-target esp32s3 && idf.py build 2>&1 | tee /tmp/r04_D01-new-018.log
# 4) 记录选型结论、替代方案与下一次复查日期
# 官方来源：https://docs.all-hands.dev/
```

### 选型判定矩阵（D01-new-018）

| 维度 | 「OpenHands 事实卡：评测基准与回归样例的…」核对内容 | 证据形式 |
| --- | --- | --- |
| 对象与版本 | OpenHands（开源自主编码代理平台 · All Hands AI） | 适用版本 2026-12 当前稳定版；记录 D01-new-018 |
| 权限与审批 | 所有 bash/browser 操作在隔离容器内执行，可限制网络与挂载目录；Docker runtime 隔离是主要安全边界… | 审批/配置/日志证据 |
| 成本与配额 | 开源免费（MIT，核心仓库）；云端托管版按席位/额度付费；自托管只需承担模型 API 与容器运行成本。| 账单或配额面板 + 人工工时 |
| 数据与合规 | 自托管时数据留在自有容器与数据库，模型请求发往所选 provider；云版留存与训练按隐私条款，企业可用自托管。| 隐私条款/DPA/脱敏清单 |
| 退出与迁移 | 导出规则与命令，保留替代工具复跑路径（OpenHands 事实卡：评测基准与回归样…） | 迁移清单与回滚提交 |

## 判定矩阵与证据：OpenHands 事实卡…（D01-new-018）

| 检查维度 | 「OpenHands 事实卡：评测基准与回归样例的版本…」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D01-new-018） |
| 事实来源 | 是否标注 OpenHands 文档版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D01-new-018） |
| 执行复现 | `idf.py set-target esp32s3 && idf.py build` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D01-new-018） |
| 风险样例 | 是否覆盖所有 bash/browser 操作在隔离容器内执行… | 反例、日志或测试用例 | 记录 D01-new-018 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D01-new-018 |

## 常见误区（D01-new-018）

1. **误区（D01-new-018）：** 在「OpenHands 事实卡：评测基准与回归样例的版本、价格与边界」中把「围绕 OpenHands 核验评测基准与回归样例并映射到过流…」当口号，没有写成可执行验收标准（D01-new-018）；**纠正：** 改写为运行 `idf.py set-target esp32s3 && idf.py build` 并通过逐项核对 OpenHands 的价格档位、许可、数据条款、上下文限制、平台模型、命令…，留档输出与未覆盖边界。
2. **误区（D01-new-018）：** 处理「OpenHands 事实卡：评测基准与回归样例的版本、价格与边界」时忽略所有 bash/browser 操作在隔离容器内执行… 的触发条件，只按顺利路径测试（D01-new-018）；**纠正：** 为 D01-new-018 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D01-new-018）：** 撰写「OpenHands 事实卡：评测基准与回归样例的版本、价格与边界」时引用未标版本的二手资料或模型自造参数，替代 OpenHands 文档（D01-new-018）；**纠正：** 回到 D01-new-018 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对。
4. **误区（D01-new-018）：** 推进「OpenHands 事实卡：评测基准与回归样例的版本、价格与边界」时放任范围扩张、密钥进入上下文或无关文件被改写（D01-new-018）；**纠正：** 对 D01-new-018 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D01-new-018）：** 交付「OpenHands 事实卡：评测基准与回归样例的版本、价格与边界」时只记录成功结果，不保存失败尝试、耗时与成本口径（D01-new-018）；**纠正：** 为 D01-new-018 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 验收检查清单（D01-new-018）

- [ ] 已写明「OpenHands 事实卡：评测基准与回归样例的版本、价格与边界」的范围、禁止项与完成定义（D01-new-018）
- [ ] 已核对 OpenHands 文档的版本/章节并记录核验日期 2026-12-16（D01-new-018）（补充：见「OpenHands 事实卡：评测基准与回归样例的版本、价格与边界」）
- [ ] 已确认关键参数版本：2026-12 当前稳定版；命令：docker run 启动… 与 OpenHands（开源自主编码代理平台 · All… 实际版本一致（D01-new-018）（补充：见「OpenHands 事实卡：评测基准与回归样例的版本、价格与边界」）
- [ ] 已运行 `idf.py set-target esp32s3 && idf.py build` 并保存输出、退出码或波形/日志证据（D01-new-018）（补充：见「OpenHands 事实卡：评测基准与回归样例的版本、价格与边界」）
- [ ] 已为所有 bash/browser 操作在隔离容器内执行… 准备失败注入或反例检查（D01-new-018）（补充：见「OpenHands 事实卡：评测基准与回归样例的版本、价格与边界」）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D01-new-018）（补充：见「OpenHands 事实卡：评测基准与回归样例的版本、价格与边界」）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D01-new-018）（补充：见「OpenHands 事实卡：评测基准与回归样例的版本、价格与边界」）
- [ ] 已将本页与相关页面互链并在团队模板/记录中归档（D01-new-018）（补充：见「OpenHands 事实卡：评测基准与回归样例的版本、价格与边界」）

## 关联页面（D01-new-018）

- 配套深化页：[r04-deepen-018-tool-18-eval-regression-lockin-mitigate.md](r04-deepen-018-tool-18-eval-regression-lockin-mitigate.md)
- 同模块关联：[r04-020-tool-20-license-compat.md](r04-020-tool-20-license-compat.md)
- 跨模块阅读 D04：[r04-001-tool-01-config-rule.md](../d04-editor-cli-agents/r04-001-tool-01-config-rule.md)（补充：见「OpenHands 事实卡：评测基准与回归样例的版本、价格与边界」）
- 专栏入口：[index.mdx](../index.mdx)（补充：见「OpenHands 事实卡：评测基准与回归样例的版本、价格与边界」）

## 来源与核验日期（D01-new-018）

以下来源用于「OpenHands 事实卡：评测基准与回归样例的版本…」口径核对（记录 D01-new-018），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- OpenHands 文档：[https://docs.all-hands.dev/](https://docs.all-hands.dev/)（2026-12-16 访问；核验日期：2026-12-16；记录 D01-new-018）（补充：见「OpenHands 事实卡：评测基准与回归样例的版本、价格与边界」）
- OpenHands 仓库：[https://github.com/All-Hands-AI/OpenHands](https://github.com/All-Hands-AI/OpenHands)（2026-12-16 访问；核验日期：2026-12-16；记录 D01-new-018）（补充：见「OpenHands 事实卡：评测基准与回归样例的版本、价格与边界」）
- OpenAI 提示工程指南：[https://platform.openai.com/docs/guides/prompt-engineering](https://platform.openai.com/docs/guides/prompt-engineering)（2026-12-16 访问；核验日期：2026-12-16；记录 D01-new-018）（补充：见「OpenHands 事实卡：评测基准与回归样例的版本、价格与边界」）
- Anthropic 上下文工程：[https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)（2026-12-16 访问；核验日期：2026-12-16；记录 D01-new-018）（补充：见「OpenHands 事实卡：评测基准与回归样例的版本、价格与边界」）

---

**上一篇**：[面向嵌入式硬件团队的 Goose 缓存计费与命中率核对](./r04-017-tool-17-cache-billing.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[Devin 在电源与电机项目中的反馈闭环与模板沉淀要点](./r04-019-tool-19-feedback-loop.md)
