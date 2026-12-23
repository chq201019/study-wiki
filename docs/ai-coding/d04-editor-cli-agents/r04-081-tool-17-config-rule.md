---
title: "OpenHands 配置与规则文件实战：Buck 电源树项目落地"
description: "围绕 OpenHands 的配置与规则文件实战（安装、项目规则文件、配置优先级与生效范围）：真实版本配置、命令、权限边界、沙箱、失败回退与可复现验证，服务 Buck/LDO 电源树与纹波任务（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d04", "编辑器与 CLI 代理实战", "工具事实卡", "buck-power"]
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

# OpenHands 配置与规则文件实战：Buck 电源树项目落地

面对「OpenHands 配置与规则文件实战：Buck 电源树项目落地」，可靠做法是先固定对象、版本与证据，再讨论工具或模型选择；以下围绕「围绕 OpenHands 的配置与规则文件实战（安装、项目规则文件、配置优先级与生效范围）：真实版本配置…」展开。本页记录 D04-new-081：验收命令 `git diff --check && idf.py set-target esp32s3 && idf.py build`，通过标准为「逐项核对 OpenHands 的价格档位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱…」，核验日期 2026-12-16。

## 场景锚点与输入事实：OpenHands 配置与规则文件实…（D04-new-081）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | OpenHands（开源自主编码代理平台 · All Hands AI） · 记录 D04-new-081 |
| 主题焦点 | 围绕 OpenHands 的配置与规则文件实战（安装、项目规则文件、配置优先级与生效范围）：真实版本配置、命令、权限边界、沙箱、失败回退与可复现验证，服务 Buck/LDO 电源树与纹波任务 · 记录 D04-new-081 |
| 关键参数/锚点 | 版本：2026-12 当前稳定版；命令：docker run 启动 OpenHands 镜像；CLI 使用 openhands 命令；config.toml 配置模型、runtime 与…；计费口径：开源免费（MIT，核心仓库）… · 记录 D04-new-081 |
| 寄存器/事实/环境 | 许可：MIT 开源（All-Hands-AI/OpenHands 仓库为准），企业版有附加商业功能。；权限：所有 bash/browser 操作在隔离容器内执行，可限制网络与挂载目录；Docker runtime 隔离是主要安全边界…；上下文：代理在 Docker 沙箱中操作终端、浏览器与编辑器；上下文由事件流与仓库状态构建… · 记录 D04-new-081 |
| 主验证命令 | `git diff --check && idf.py set-target esp32s3 && idf.py build` · 记录 D04-new-081 |
| 验收指标 | 逐项核对 OpenHands 的价格档位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱、版本与来源日期（D04-new-081） · 记录 D04-new-081 |
| 适用版本/核验日期 | 2026-12 当前稳定版；核验日期：2026-12-16；核验日期：2026-12-16 · 记录 D04-new-081 |

## 具体事实（10 项）（D04-new-081）

- **事实 1：** 工具身份：OpenHands 属于开源自主编码代理平台，厂商 All Hands AI，适用版本 2026-12 当前稳定版（D04-new-081）（补充：见「OpenHands 配置与规则文件实战：Buck 电源树项目落地」）
- **事实 2：** 计费事实：开源免费（MIT，核心仓库）；云端托管版按席位/额度付费；自托管只需承担模型 API 与容器运行成本（D04-new-081）（补充：见「OpenHands 配置与规则文件实战：Buck 电源树项目落地」）
- **事实 3：** 许可事实：MIT 开源（All-Hands-AI/OpenHands 仓库为准），企业版有附加商业功能（D04-new-081）（补充：见「OpenHands 配置与规则文件实战：Buck 电源树项目落地」）
- **事实 4：** 数据条款：自托管时数据留在自有容器与数据库，模型请求发往所选 provider；云版留存与训练按隐私条款，企业可用自托管（D04-new-081）（补充：见「OpenHands 配置与规则文件实战：Buck 电源树项目落地」）
- **事实 5：** 上下文限制：代理在 Docker 沙箱中操作终端、浏览器与编辑器；上下文由事件流与仓库状态构建，长任务可压缩（D04-new-081）（补充：见「OpenHands 配置与规则文件实战：Buck 电源树项目落地」）
- **事实 6：** 平台与模型：Linux/macOS（Docker）；Web UI 与 CLI；支持任意 LiteLLM 兼容模型（OpenAI/Anthropic/本地等）（D04-new-081）（补充：见「OpenHands 配置与规则文件实战：Buck 电源树项目落地」）
- **事实 7：** 命令示例：`docker run 启动 OpenHands 镜像；CLI 使用 openhands 命令；config.toml 配置模型、runtime 与 sandbox 设置`（D04-new-081）（补充：见「OpenHands 配置与规则文件实战：Buck 电源树项目落地」）
- **事实 8：** 权限与沙箱：所有 bash/browser 操作在隔离容器内执行，可限制网络与挂载目录；Docker runtime 隔离是主要安全边界，不应挂载宿主敏感目录（D04-new-081）（补充：见「OpenHands 配置与规则文件实战：Buck 电源树项目落地」）
- **事实 9：** 补充配置事实：支持多代理协作、GitHub/GitLab 集成、微代理与评测框架；适合需要完整可审计事件流的自托管场景；场景 Buck/LDO 电源树与纹波：STM32G4 PWR_CR1/PWR_SCR 与 RCC_CR/PLLCFGR；ESP-IDF 电源管理配置；RP2040 PLL_SYS…（D04-new-081）（补充：见「OpenHands 配置与规则文件实战：Buck 电源树项目落地」）
- **事实 10：** 官方来源：OpenHands 文档 https://docs.all-hands.dev/；核验日期 2026-12-16（D04-new-081）（补充：见「OpenHands 配置与规则文件实战：Buck 电源树项目落地」）

## 场景拆解与适用边界：OpenHands 配置与规则文件实…（D04-new-081）

「OpenHands 配置与规则文件实战：Buck 电源树项目落地」不假设读者已记住手册细节，因此把对象 OpenHands（开源自主编码代理平台 · All Hands AI） 的关键寄存器/命令、来源版本与失败样例都写在本页。

实施时先记录基线：运行 git diff --check && idf.py set-target esp32s3… 保存退出码、输出摘要与时间；再按单变量原则处理围绕 OpenHands 的配置与规则文件实战（安装、项目规则文件、配置优先级与生效范围）…。若出现所有 bash/browser 操作在隔离容器内执行，可限制网络与挂载目录；Docker…，停止叠加补丁，回到最小复现并对照官方来源修正（tool-17-config-rule）。

若本页 tool-17-config-rule 的检查结果与预期不一致，按三步处理：保存失败现场 → 对照 OpenHands 文档核对版本/章节 → 用 git diff --check && idf.py set-target esp32s3… 构造最小回归断言。修复后在记录 D04-new-081 中写明旧结论、新结论与复查日期。

## 关键要点（8 条）（D04-new-081）

1. **范围与完成定义。** 把「OpenHands 配置与规则文件实战：Buck 电源树项目落地」当作一次可回滚的小工程：目标、禁止项与回滚点先写入任务卡，再启动任何命令或补丁。记录 D04-new-081 的对象为 OpenHands（开源自主编码代理平台 · All Hands AI），范围为 OpenHands 的配置与规则文件实战与 Buck/LDO 电源树与纹波项目落地。
2. **输入证据与上下文。** 为「OpenHands 配置与规则文件实战：Buck 电源树项目落地」准备证据索引时，先列 OpenHands 文档的版本/章节/日期与本地仓库路径，再把版本：2026-12 当前稳定版；命令：docker run 启动 OpenHands 镜像；CLI 使用… 作为必带事实，避免整本手册倾倒进上下文。本页输入标识 tool-17-config-rule，来源锚点 OpenHands 文档，禁止噪声旧套餐截图、未标版本的二手评测、过期价格与未脱敏的固件或原理图。
3. **事实参数与口径。** 参数与事实以版本：2026-12 当前稳定版；命令：docker run 启动 OpenHands 镜像；CLI 使用… 为准，写明单位、位宽与量纲（ms/µs、kHz/MHz、‰/%、十六进制位域）；涉及寄存器时按许可：MIT 开源（All-Hands-AI/OpenHands 仓库为准），企业版有附加商业功能（补充：见「OpenHands 配置与规则文件实战：Buck 电源树项目落地」）。；权限：所有 bash/browser 操作在隔离容器内执行… 核对复位值与写后读回（补充：见「OpenHands 配置与规则文件实战：Buck 电源树项目落地」）。核验口径 D04-new-081：参数版本：2026-12 当前稳定版；命令：docker run 启动 OpenHands 镜像；CLI 使用…；手册依据 2026-12 当前稳定版；核验日期：2026-12-16。
4. **执行步骤与复现。** 落地「OpenHands 配置与规则文件实战：Buck 电源树项目落地」的步骤是预检 → 最小改动 → `git diff --check && idf.py set-target esp32s3…` 验证 → 归档证据；`docker run 启动 OpenHands 镜像` 用来确认工作区干净与基线可复现，单步只改一个变量。步骤记录 D04-new-081：基线命令 docker run 启动 OpenHands 镜像，验证命令 git diff --check && idf.py set-target esp32s3…。
5. **验证方法与通过标准。** 对「OpenHands 配置与规则文件实战：Buck 电源树项目落地」的验收把在 Buck/LDO 电源树与纹波项目运行 `docker run 启动 OpenHands 镜像` 并保存版本、配置… 转成可执行断言或观测步骤，预期值、实测值、差异与三态结论（通过/需复核/驳回）写入官方文档访问记录、版本命令输出、配置/权限片段、外部任务验收日志（D04-new-081）。通过标准（D04-new-081）：逐项核对 OpenHands 的价格档位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱、版本与来源日期…；证据形态官方文档访问记录、版本命令输出、配置/权限片段、外部任务验收日志（D04-new-081）（补充：见「OpenHands 配置与规则文件实战：Buck 电源树项目落地」）。
6. **失败模式与纠偏。** 反例排查从自托管时数据留在自有容器与数据库，模型请求发往所选 provider；云版留存与训练按隐私条款…… 开始：若只保留成功日志、删测试或关闭警告换取“变绿”，立即恢复现场并回到 OpenHands 文档核对版本（补充：见「OpenHands 配置与规则文件实战：Buck 电源树项目落地」）。反例记录（D04-new-081）：所有 bash/browser 操作在隔离容器内执行，可限制网络与挂载目录；Docker…；次级风险自托管时数据留在自有容器与数据库，模型请求发往所选 provider；云版留存与训练按隐私条款……（补充：见「OpenHands 配置与规则文件实战：Buck 电源树项目落地」）。
7. **权限数据与成本边界。** 成本口径按计费口径：开源免费（MIT，核心仓库）；云端托管版按席位/额度付费…；按任务记录调用量、返工与人工复核工时… 记录；调用量或工时超限时先压缩上下文、缩小任务或切换更小模型，而不是无上限重试（补充：见「OpenHands 配置与规则文件实战：Buck 电源树项目落地」）。边界记录（D04-new-081）：自托管时数据留在自有容器与数据库，模型请求发往所选 provider；云版留存与训练按隐私条款…；固件镜像…；成本口径计费口径：开源免费（MIT，核心仓库）；云端托管版按席位/额度付费…；按任务记录调用量、返工与人工复核工时…（补充：见「OpenHands 配置与规则文件实战：Buck 电源树项目落地」）。
8. **归档复查与迁移。** 跨芯片、SDK、模型或工具版本迁移前，重跑 `git diff --check && idf.py set-target esp32s3…` 与关键边界样例，确认 OpenHands 事实卡九项字段（价格/许可/数据/限制/平台/命令/权限/版本/来源）落表并可复核（D04-new-081） 未退化后再切换并保留回滚路径（补充：见「OpenHands 配置与规则文件实战：Buck 电源树项目落地」）。复查安排（D04-new-081）：下次重跑 git diff --check && idf.py set-target esp32s3… 并更新 2026-12 当前稳定版；核验日期：2026-12-16（补充：见「OpenHands 配置与规则文件实战：Buck 电源树项目落地」）。

### 配置与规则文件实战实操示例：OpenHands（D04-new-081）

```bash
# 记录 D04-new-081｜工具：OpenHands｜适用版本：2026-12 当前稳定版
# 1) 只读确认版本与配置生效层级
docker run 启动 OpenHands 镜像
# 2) 项目规则文件最小片段（与官方说明核对后放入仓库根目录）
cat > AGENTS.md <<'EOF'
## Buck/LDO 电源树与纹波 任务规则（D04-new-081）
- 先读规格与官方手册：STM32G4 RM0440 PWR/RCC 章节；ESP-IDF ESP32-S3 电源与 Sleep Modes 文档；RP2040 数据手册电源章节；Linux…
- 仅修改允许目录；禁止提交密钥、二进制与未脱敏日志
- 验收命令：git diff --check && idf.py set-target esp32s3 && idf.py build
EOF
git status --short && git diff --stat
# 3) 记录配置/规则补充事实：支持多代理协作、GitHub/GitLab 集成、微代理与评测框架；适合需要完整可审计事件流的自托管场景。
# 4) 运行验证并保存输出与版本
git diff --check && idf.py set-target esp32s3 && idf.py build 2>&1 | tee /tmp/r04_D04-new-081.log
# 官方来源：https://docs.all-hands.dev/（核验日期 2026-12-16）
```

### 选型判定矩阵（D04-new-081）

| 维度 | 「OpenHands 配置与规则文件实战：Buck…」核对内容 | 证据形式 |
| --- | --- | --- |
| 对象与版本 | OpenHands（开源自主编码代理平台 · All Hands AI） | 适用版本 2026-12 当前稳定版；记录 D04-new-081 |
| 权限与审批 | 所有 bash/browser 操作在隔离容器内执行，可限制网络与挂载目录；Docker runtime 隔离是主要安全边界… | 审批/配置/日志证据 |
| 成本与配额 | 开源免费（MIT，核心仓库）；云端托管版按席位/额度付费；自托管只需承担模型 API 与容器运行成本。| 账单或配额面板 + 人工工时 |
| 数据与合规 | 自托管时数据留在自有容器与数据库，模型请求发往所选 provider；云版留存与训练按隐私条款，企业可用自托管。| 隐私条款/DPA/脱敏清单 |
| 退出与迁移 | 导出规则与命令，保留替代工具复跑路径（OpenHands 配置与规则文件实战…） | 迁移清单与回滚提交 |

## 核对矩阵：OpenHands 配置与规则文件实…（D04-new-081）

| 检查维度 | 「OpenHands 配置与规则文件实战：Buck…」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D04-new-081） |
| 事实来源 | 是否标注 OpenHands 文档版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D04-new-081） |
| 执行复现 | `git diff --check && idf.py set-target esp32s3…` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D04-new-081） |
| 风险样例 | 是否覆盖所有 bash/browser 操作在隔离容器内执行… | 反例、日志或测试用例 | 记录 D04-new-081 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D04-new-081 |

## 常见误区（D04-new-081）

1. **误区（D04-new-081）：** 在「OpenHands 配置与规则文件实战：Buck 电源树项目落地」中把「围绕 OpenHands 的配置与规则文件实战（安装、项目规则文件…」当口号，没有写成可执行验收标准（D04-new-081）；**纠正：** 改写为运行 `git diff --check && idf.py set-target esp32s3 &&…` 并通过逐项核对 OpenHands 的价格档位、许可、数据条款、上下文限制、平台模型、命令…，留档输出与未覆盖边界。
2. **误区（D04-new-081）：** 处理「OpenHands 配置与规则文件实战：Buck 电源树项目落地」时忽略所有 bash/browser 操作在隔离容器内执行… 的触发条件，只按顺利路径测试（D04-new-081）；**纠正：** 为 D04-new-081 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D04-new-081）：** 撰写「OpenHands 配置与规则文件实战：Buck 电源树项目落地」时引用未标版本的二手资料或模型自造参数，替代 OpenHands 文档（D04-new-081）；**纠正：** 回到 D04-new-081 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对。
4. **误区（D04-new-081）：** 推进「OpenHands 配置与规则文件实战：Buck 电源树项目落地」时放任范围扩张、密钥进入上下文或无关文件被改写（D04-new-081）；**纠正：** 对 D04-new-081 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D04-new-081）：** 交付「OpenHands 配置与规则文件实战：Buck 电源树项目落地」时只记录成功结果，不保存失败尝试、耗时与成本口径（D04-new-081）；**纠正：** 为 D04-new-081 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 验收核对表（D04-new-081）

- [ ] 已写明「OpenHands 配置与规则文件实战：Buck 电源树项目落地」的范围、禁止项与完成定义（D04-new-081）
- [ ] 已核对 OpenHands 文档的版本/章节并记录核验日期 2026-12-16（D04-new-081）（补充：见「OpenHands 配置与规则文件实战：Buck 电源树项目落地」）
- [ ] 已确认关键参数版本：2026-12 当前稳定版；命令：docker run 启动… 与 OpenHands（开源自主编码代理平台 · All… 实际版本一致（D04-new-081）（补充：见「OpenHands 配置与规则文件实战：Buck 电源树项目落地」）
- [ ] 已运行 `git diff --check && idf.py set-target esp32s3 &&…` 并保存输出、退出码或波形/日志证据（D04-new-081）（补充：见「OpenHands 配置与规则文件实战：Buck 电源树项目落地」）
- [ ] 已为所有 bash/browser 操作在隔离容器内执行… 准备失败注入或反例检查（D04-new-081）（补充：见「OpenHands 配置与规则文件实战：Buck 电源树项目落地」）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D04-new-081）（补充：见「OpenHands 配置与规则文件实战：Buck 电源树项目落地」）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D04-new-081）（补充：见「OpenHands 配置与规则文件实战：Buck 电源树项目落地」）
- [ ] 已将本页与相关页面互链并在团队模板/记录中归档（D04-new-081）（补充：见「OpenHands 配置与规则文件实战：Buck 电源树项目落地」）

## 延伸阅读（D04-new-081）

- 配套深化页：[r04-deepen-081-tool-17-config-rule-sandbox-escape.md](r04-deepen-081-tool-17-config-rule-sandbox-escape.md)
- 同模块关联：[r04-050-tool-10-team-cost.md](r04-050-tool-10-team-cost.md)
- 跨模块阅读 D07：[r04-001-diff-review-checklist.md](../d07-ai-code-review/r04-001-diff-review-checklist.md)（补充：见「OpenHands 配置与规则文件实战：Buck 电源树项目落地」）
- 专栏入口：[index.mdx](../index.mdx)（补充：见「OpenHands 配置与规则文件实战：Buck 电源树项目落地」）

## 来源与核验日期（D04-new-081）

以下来源用于「OpenHands 配置与规则文件实战：Buck…」口径核对（记录 D04-new-081），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- OpenHands 文档：[https://docs.all-hands.dev/](https://docs.all-hands.dev/)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-new-081）（补充：见「OpenHands 配置与规则文件实战：Buck 电源树项目落地」）
- OpenHands 仓库：[https://github.com/All-Hands-AI/OpenHands](https://github.com/All-Hands-AI/OpenHands)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-new-081）（补充：见「OpenHands 配置与规则文件实战：Buck 电源树项目落地」）
- Model Context Protocol 规范：[https://modelcontextprotocol.io/specification](https://modelcontextprotocol.io/specification)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-new-081）（补充：见「OpenHands 配置与规则文件实战：Buck 电源树项目落地」）
- Claude Code 文档：[https://docs.anthropic.com/en/docs/claude-code/overview](https://docs.anthropic.com/en/docs/claude-code/overview)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-new-081）（补充：见「OpenHands 配置与规则文件实战：Buck 电源树项目落地」）

---

**上一篇**：[Goose 团队策略成本与退出实战拆分与验收：电量计均衡案例](./r04-080-tool-16-team-cost.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[权限审批与沙箱实战手册：OpenHands × 锂电池充电与保护](./r04-082-tool-17-permission-sandbox.md)
