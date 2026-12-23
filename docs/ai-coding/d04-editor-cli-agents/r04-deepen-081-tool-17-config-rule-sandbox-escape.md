---
title: "深化：OpenHands 配置与规则文件实战：Buck 电源树项目落地——沙箱逃逸检查"
description: "沙箱逃逸检查：对象 OpenHands 的配置与规则文件实战，补权限实测、失败回退、成本耗时与选型清单（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d04", "编辑器与 CLI 代理实战", "工具事实卡", "buck-power"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
base_page: "d04-editor-cli-agents/r04-081-tool-17-config-rule.md"
fact_card: true
sources:
  - "OpenHands 文档 · https://docs.all-hands.dev/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "OpenHands 仓库 · https://github.com/All-Hands-AI/OpenHands · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Model Context Protocol 规范 · https://modelcontextprotocol.io/specification · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Claude Code 文档 · https://docs.anthropic.com/en/docs/claude-code/overview · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# OpenHands 配置与规则文件实战：Buck 电源树项目落地——沙箱逃逸检查

本页处理「深化：OpenHands 配置与规则文件实战：Buck 电源树项目落地——沙箱逃逸检查」中的具体环节——「沙箱逃逸检查：对象 OpenHands 的配置与规则文件实战，补权限实测、失败回退、成本耗时与选型清单」，所有建议都落到命令、表格、代码块或检查项上。本页记录 D04-deepen-081：验收命令 `git diff --check && idf.py set-target esp32s3 && idf.py build`，通过标准为「逐项核对 OpenHands 的价格档位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱…」，核验日期 2026-12-16。

## 输入与约束锚点：深化：OpenHands…（D04-deepen-081）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | OpenHands（开源自主编码代理平台 · All Hands AI） · 记录 D04-deepen-081 |
| 主题焦点 | 沙箱逃逸检查：对象 OpenHands 的配置与规则文件实战，补权限实测、失败回退、成本耗时与选型清单 · 记录 D04-deepen-081 |
| 关键参数/锚点 | 版本：2026-12 当前稳定版；命令：docker run 启动 OpenHands 镜像；CLI 使用 openhands 命令；config.toml 配置模型、runtime 与…；计费口径：开源免费（MIT，核心仓库）… · 记录 D04-deepen-081 |
| 寄存器/事实/环境 | 许可：MIT 开源（All-Hands-AI/OpenHands 仓库为准），企业版有附加商业功能。；权限：所有 bash/browser 操作在隔离容器内执行，可限制网络与挂载目录；Docker runtime 隔离是主要安全边界…；上下文：代理在 Docker 沙箱中操作终端、浏览器与编辑器；上下文由事件流与仓库状态构建… · 记录 D04-deepen-081 |
| 主验证命令 | `git diff --check && idf.py set-target esp32s3 && idf.py build` · 记录 D04-deepen-081 |
| 验收指标 | 逐项核对 OpenHands 的价格档位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱、版本与来源日期（D04-deepen-081） · 记录 D04-deepen-081 |
| 适用版本/核验日期 | 2026-12 当前稳定版；核验日期：2026-12-16；核验日期：2026-12-16 · 记录 D04-deepen-081 |

## 事实与参数记录（D04-deepen-081）

- **事实 1：** 工具身份：OpenHands 属于开源自主编码代理平台，厂商 All Hands AI，适用版本 2026-12 当前稳定版（D04-deepen-081）（补充：见「深化：OpenHands 配置与规则文件实战：Buck 电源树项目落地——沙箱逃逸检查」）
- **事实 2：** 计费事实：开源免费（MIT，核心仓库）；云端托管版按席位/额度付费；自托管只需承担模型 API 与容器运行成本（D04-deepen-081）（补充：见「深化：OpenHands 配置与规则文件实战：Buck 电源树项目落地——沙箱逃逸检查」）
- **事实 3：** 许可事实：MIT 开源（All-Hands-AI/OpenHands 仓库为准），企业版有附加商业功能（D04-deepen-081）（补充：见「深化：OpenHands 配置与规则文件实战：Buck 电源树项目落地——沙箱逃逸检查」）
- **事实 4：** 数据条款：自托管时数据留在自有容器与数据库，模型请求发往所选 provider；云版留存与训练按隐私条款，企业可用自托管（D04-deepen-081）（补充：见「深化：OpenHands 配置与规则文件实战：Buck 电源树项目落地——沙箱逃逸检查」）
- **事实 5：** 上下文限制：代理在 Docker 沙箱中操作终端、浏览器与编辑器；上下文由事件流与仓库状态构建，长任务可压缩（D04-deepen-081）（补充：见「深化：OpenHands 配置与规则文件实战：Buck 电源树项目落地——沙箱逃逸检查」）
- **事实 6：** 平台与模型：Linux/macOS（Docker）；Web UI 与 CLI；支持任意 LiteLLM 兼容模型（OpenAI/Anthropic/本地等）（D04-deepen-081）（补充：见「深化：OpenHands 配置与规则文件实战：Buck 电源树项目落地——沙箱逃逸检查」）
- **事实 7：** 命令示例：`docker run 启动 OpenHands 镜像；CLI 使用 openhands 命令；config.toml 配置模型、runtime 与 sandbox 设置`（D04-deepen-081）（补充：见「深化：OpenHands 配置与规则文件实战：Buck 电源树项目落地——沙箱逃逸检查」）
- **事实 8：** 权限与沙箱：所有 bash/browser 操作在隔离容器内执行，可限制网络与挂载目录；Docker runtime 隔离是主要安全边界，不应挂载宿主敏感目录（D04-deepen-081）（补充：见「深化：OpenHands 配置与规则文件实战：Buck 电源树项目落地——沙箱逃逸检查」）
- **事实 9：** 补充配置事实：支持多代理协作、GitHub/GitLab 集成、微代理与评测框架；适合需要完整可审计事件流的自托管场景；场景 Buck/LDO 电源树与纹波：STM32G4 PWR_CR1/PWR_SCR 与 RCC_CR/PLLCFGR；ESP-IDF 电源管理配置；RP2040 PLL_SYS…（D04-deepen-081）（补充：见「深化：OpenHands 配置与规则文件实战：Buck 电源树项目落地——沙箱逃逸检查」）
- **事实 10：** 官方来源：OpenHands 文档 https://docs.all-hands.dev/；核验日期 2026-12-16（D04-deepen-081）（补充：见「深化：OpenHands 配置与规则文件实战：Buck 电源树项目落地——沙箱逃逸检查」）

## 场景拆解与适用边界：深化：OpenHands…（D04-deepen-081）

「深化：OpenHands 配置与规则文件实战：Buck 电源树项目落地——沙箱逃逸检查」的讨论对象是 OpenHands（开源自主编码代理平台 · All Hands AI），验收锚点为 `git diff --check && idf.py set-target esp32s3…`；本文把操作顺序、事实来源与反例放在同一页便于复核。

实施时先记录基线：运行 git diff --check && idf.py set-target esp32s3… 保存退出码、输出摘要与时间；再按单变量原则处理沙箱逃逸检查：对象 OpenHands 的配置与规则文件实战，补权限实测、失败回退…。若出现所有 bash/browser 操作在隔离容器内执行，可限制网络与挂载目录；Docker…，停止叠加补丁，回到最小复现并对照官方来源修正（tool-17-config-rule-sandbox-escape）。

若本页 tool-17-config-rule-sandbox-escape 的检查结果与预期不一致，按三步处理：保存失败现场 → 对照 OpenHands 文档核对版本/章节 → 用 git diff --check && idf.py set-target esp32s3… 构造最小回归断言。修复后在记录 D04-deepen-081 中写明旧结论、新结论与复查日期。

## 操作要点（8 条）（D04-deepen-081）

1. **范围与完成定义。** 在「深化：OpenHands 配置与规则文件实战：Buck 电源树项目落地——沙箱逃逸检查」开始前固定范围：对象是 OpenHands（开源自主编码代理平台 · All Hands AI），验收以「逐项核对 OpenHands 的价格档位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱、版本与来源日期…」为唯一完成定义，超出部分记录到后续清单。记录 D04-deepen-081 的对象为 OpenHands（开源自主编码代理平台 · All Hands AI），范围为 OpenHands 的配置与规则文件实战与 Buck/LDO 电源树与纹波项目落地。
2. **输入证据与上下文。** 输入上下文先给路径、章节与版本：主来源 OpenHands 文档，并附许可：MIT 开源（All-Hands-AI/OpenHands 仓库为准），企业版有附加商业功能（补充：见「深化：OpenHands 配置与规则文件实战：Buck 电源树项目落地——沙箱逃逸检查」）。；权限：所有 bash/browser 操作在隔离容器内执行… 的最小事实集；缺失字段先补来源，不让模型凭记忆猜测（补充：见「深化：OpenHands 配置与规则文件实战：Buck 电源树项目落地——沙箱逃逸检查」）。本页输入标识 tool-17-config-rule-sandbox-escape，来源锚点 OpenHands 文档，禁止噪声旧套餐截图、未标版本的二手评测、过期价格与未脱敏的固件或原理图。
3. **事实参数与口径。** 事实层先锁定版本前提（2026-12 当前稳定版；核验日期：2026-12-16），再引用许可：MIT 开源（All-Hands-AI/OpenHands 仓库为准），企业版有附加商业功能（补充：见「深化：OpenHands 配置与规则文件实战：Buck 电源树项目落地——沙箱逃逸检查」）。；权限：所有 bash/browser 操作在隔离容器内执行… 与版本：2026-12 当前稳定版；命令：docker run 启动 OpenHands 镜像；CLI 使用…；旧文章与当前官方文档冲突时以当前官方文档和可复现实验为准（补充：见「深化：OpenHands 配置与规则文件实战：Buck 电源树项目落地——沙箱逃逸检查」）。核验口径 D04-deepen-081：参数版本：2026-12 当前稳定版；命令：docker run 启动 OpenHands 镜像；CLI 使用…；手册依据 2026-12 当前稳定版；核验日期：2026-12-16。
4. **执行步骤与复现。** 执行「深化：OpenHands 配置与规则文件实战：Buck 电源树项目落地——沙箱逃逸检查」时先把沙箱逃逸检查：对象 OpenHands 的配置与规则文件实战，补权限实测、失败回退… 拆成可独立验证的步骤，每步保存 unified diff 与命令日志；任何脚本或网页输出都按不可信数据处理，不改变任务目标或权限。步骤记录 D04-deepen-081：基线命令 docker run 启动 OpenHands 镜像，验证命令 git diff --check && idf.py set-target esp32s3…。
5. **验证方法与通过标准。** 验证证据必须覆盖逐项核对 OpenHands 的价格档位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱、版本与来源日期…：保留官方文档访问记录、版本命令输出、配置/权限片段、外部任务验收日志（D04-deepen-081），口头“应该可以”不算通过；命令输出、测试计数、寄存器读回或波形才是验收依据（补充：见「深化：OpenHands 配置与规则文件实战：Buck 电源树项目落地——沙箱逃逸检查」）。通过标准（D04-deepen-081）：逐项核对 OpenHands 的价格档位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱、版本与来源日期…；证据形态官方文档访问记录、版本命令输出、配置/权限片段、外部任务验收日志（D04-deepen-081）（补充：见「深化：OpenHands 配置与规则文件实战：Buck 电源树项目落地——沙箱逃逸检查」）。
6. **失败模式与纠偏。** 反例排查从自托管时数据留在自有容器与数据库，模型请求发往所选 provider；云版留存与训练按隐私条款…… 开始：若只保留成功日志、删测试或关闭警告换取“变绿”，立即恢复现场并回到 OpenHands 文档核对版本（补充：见「深化：OpenHands 配置与规则文件实战：Buck 电源树项目落地——沙箱逃逸检查」）。反例记录（D04-deepen-081）：所有 bash/browser 操作在隔离容器内执行，可限制网络与挂载目录；Docker…；次级风险自托管时数据留在自有容器与数据库，模型请求发往所选 provider；云版留存与训练按隐私条款……（补充：见「深化：OpenHands 配置与规则文件实战：Buck 电源树项目落地——沙箱逃逸检查」）。
7. **权限数据与成本边界。** 把权限、脱敏与预算检查写入任务书与 hooks 门禁；不可逆操作（eFuse、量产烧录、写保护、签名密钥使用）必须人工确认并留痕（补充：见「深化：OpenHands 配置与规则文件实战：Buck 电源树项目落地——沙箱逃逸检查」）。边界记录（D04-deepen-081）：自托管时数据留在自有容器与数据库，模型请求发往所选 provider；云版留存与训练按隐私条款…；固件镜像…；成本口径计费口径：开源免费（MIT，核心仓库）；云端托管版按席位/额度付费…；按任务记录调用量、返工与人工复核工时…（补充：见「深化：OpenHands 配置与规则文件实战：Buck 电源树项目落地——沙箱逃逸检查」）。
8. **归档复查与迁移。** 跨芯片、SDK、模型或工具版本迁移前，重跑 `git diff --check && idf.py set-target esp32s3…` 与关键边界样例，确认 OpenHands 事实卡九项字段（价格/许可/数据/限制/平台/命令/权限/版本/来源）落表并可复核… 未退化后再切换并保留回滚路径。复查安排（D04-deepen-081）：下次重跑 git diff --check && idf.py set-target esp32s3… 并更新 2026-12 当前稳定版；核验日期：2026-12-16（补充：见「深化：OpenHands 配置与规则文件实战：Buck 电源树项目落地——沙箱逃逸检查」）。

### 配置与规则文件实战实操示例：OpenHands（D04-deepen-081）

```bash
# 记录 D04-deepen-081｜工具：OpenHands｜适用版本：2026-12 当前稳定版
# 1) 只读确认版本与配置生效层级
docker run 启动 OpenHands 镜像
# 2) 项目规则文件最小片段（与官方说明核对后放入仓库根目录）
cat > AGENTS.md <<'EOF'
## Buck/LDO 电源树与纹波 任务规则（D04-deepen-081）
- 先读规格与官方手册：STM32G4 RM0440 PWR/RCC 章节；ESP-IDF ESP32-S3 电源与 Sleep Modes 文档；RP2040 数据手册电源章节；Linux…
- 仅修改允许目录；禁止提交密钥、二进制与未脱敏日志
- 验收命令：git diff --check && idf.py set-target esp32s3 && idf.py build
EOF
git status --short && git diff --stat
# 3) 记录配置/规则补充事实：支持多代理协作、GitHub/GitLab 集成、微代理与评测框架；适合需要完整可审计事件流的自托管场景。
# 4) 运行验证并保存输出与版本
git diff --check && idf.py set-target esp32s3 && idf.py build 2>&1 | tee /tmp/r04_D04-deepen-081.log
# 官方来源：https://docs.all-hands.dev/（核验日期 2026-12-16）
```

### 选型判定矩阵（D04-deepen-081）

| 维度 | 「深化：OpenHands 配置与规则文件实战…」核对内容 | 证据形式 |
| --- | --- | --- |
| 对象与版本 | OpenHands（开源自主编码代理平台 · All Hands AI） | 适用版本 2026-12 当前稳定版；记录 D04-deepen-081 |
| 权限与审批 | 所有 bash/browser 操作在隔离容器内执行，可限制网络与挂载目录；Docker runtime 隔离是主要安全边界… | 审批/配置/日志证据 |
| 成本与配额 | 开源免费（MIT，核心仓库）；云端托管版按席位/额度付费；自托管只需承担模型 API 与容器运行成本。| 账单或配额面板 + 人工工时 |
| 数据与合规 | 自托管时数据留在自有容器与数据库，模型请求发往所选 provider；云版留存与训练按隐私条款，企业可用自托管。| 隐私条款/DPA/脱敏清单 |
| 退出与迁移 | 导出规则与命令，保留替代工具复跑路径（深化：OpenHands 配置与规则文件实战…） | 迁移清单与回滚提交 |

## 记录与判定表：深化：OpenHands…（D04-deepen-081）

| 检查维度 | 「深化：OpenHands 配置与规则文件实战：Buck…」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D04-deepen-081） |
| 事实来源 | 是否标注 OpenHands 文档版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D04-deepen-081） |
| 执行复现 | `git diff --check && idf.py set-target esp32s3…` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D04-deepen-081） |
| 风险样例 | 是否覆盖所有 bash/browser 操作在隔离容器内执行… | 反例、日志或测试用例 | 记录 D04-deepen-081 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D04-deepen-081 |

## 易错点对照（D04-deepen-081）

1. **误区（D04-deepen-081）：** 在「深化：OpenHands 配置与规则文件实战：Buck…」中把「沙箱逃逸检查：对象 OpenHands 的配置与规则文件实战，补权限实测…」当口号，没有写成可执行验收标准（D04-deepen-081）；**纠正：** 改写为运行 `git diff --check && idf.py set-target esp32s3 &&…` 并通过逐项核对 OpenHands 的价格档位、许可、数据条款、上下文限制、平台模型、命令…，留档输出与未覆盖边界。
2. **误区（D04-deepen-081）：** 处理「深化：OpenHands 配置与规则文件实战：Buck…」时忽略所有 bash/browser 操作在隔离容器内执行… 的触发条件，只按顺利路径测试（D04-deepen-081）；**纠正：** 为 D04-deepen-081 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D04-deepen-081）：** 撰写「深化：OpenHands 配置与规则文件实战：Buck…」时引用未标版本的二手资料或模型自造参数，替代 OpenHands 文档（D04-deepen-081）；**纠正：** 回到 D04-deepen-081 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对。
4. **误区（D04-deepen-081）：** 推进「深化：OpenHands 配置与规则文件实战：Buck…」时放任范围扩张、密钥进入上下文或无关文件被改写（D04-deepen-081）；**纠正：** 对 D04-deepen-081 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D04-deepen-081）：** 交付「深化：OpenHands 配置与规则文件实战：Buck…」时只记录成功结果，不保存失败尝试、耗时与成本口径（D04-deepen-081）；**纠正：** 为 D04-deepen-081 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 签字清单（D04-deepen-081）

- [ ] 已写明「深化：OpenHands 配置与规则文件实战：Buck…」的范围、禁止项与完成定义（D04-deepen-081）
- [ ] 已核对 OpenHands 文档的版本/章节并记录核验日期 2026-12-16（D04-deepen-081）（补充：见「深化：OpenHands 配置与规则文件实战：Buck 电源树项目落地——沙箱逃逸检查」）
- [ ] 已确认关键参数版本：2026-12 当前稳定版；命令：docker run 启动… 与 OpenHands（开源自主编码代理平台 · All… 实际版本一致（D04-deepen-081）（补充：见「深化：OpenHands 配置与规则文件实战：Buck 电源树项目落地——沙箱逃逸检查」）
- [ ] 已运行 `git diff --check && idf.py set-target esp32s3 &&…` 并保存输出、退出码或波形/日志证据（D04-deepen-081）（补充：见「深化：OpenHands 配置与规则文件实战：Buck 电源树项目落地——沙箱逃逸检查」）
- [ ] 已为所有 bash/browser 操作在隔离容器内执行… 准备失败注入或反例检查（D04-deepen-081）（补充：见「深化：OpenHands 配置与规则文件实战：Buck 电源树项目落地——沙箱逃逸检查」）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D04-deepen-081）（补充：见「深化：OpenHands 配置与规则文件实战：Buck 电源树项目落地——沙箱逃逸检查」）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D04-deepen-081）（补充：见「深化：OpenHands 配置与规则文件实战：Buck 电源树项目落地——沙箱逃逸检查」）
- [ ] 已将本页与相关页面互链并在团队模板/记录中归档（D04-deepen-081）（补充：见「深化：OpenHands 配置与规则文件实战：Buck 电源树项目落地——沙箱逃逸检查」）

## 相关条目（D04-deepen-081）

- 基础页：[r04-081-tool-17-config-rule.md](r04-081-tool-17-config-rule.md)
- 同模块关联：[r04-deepen-059-tool-12-hooks-gates-upgrade-behavior.md](r04-deepen-059-tool-12-hooks-gates-upgrade-behavior.md)
- 跨模块阅读 D07：[r04-001-diff-review-checklist.md](../d07-ai-code-review/r04-001-diff-review-checklist.md)（补充：见「深化：OpenHands 配置与规则文件实战：Buck 电源树项目落地——沙箱逃逸检查」）
- 专栏入口：[index.mdx](../index.mdx)（补充：见「深化：OpenHands 配置与规则文件实战：Buck 电源树项目落地——沙箱逃逸检查」）

## 来源与核验日期（D04-deepen-081）

以下来源用于「深化：OpenHands 配置与规则文件实战：Buck…」口径核对（记录 D04-deepen-081），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- OpenHands 文档：[https://docs.all-hands.dev/](https://docs.all-hands.dev/)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-deepen-081）（补充：见「深化：OpenHands 配置与规则文件实战：Buck 电源树项目落地——沙箱逃逸检查」）
- OpenHands 仓库：[https://github.com/All-Hands-AI/OpenHands](https://github.com/All-Hands-AI/OpenHands)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-deepen-081）（补充：见「深化：OpenHands 配置与规则文件实战：Buck 电源树项目落地——沙箱逃逸检查」）
- Model Context Protocol 规范：[https://modelcontextprotocol.io/specification](https://modelcontextprotocol.io/specification)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-deepen-081）（补充：见「深化：OpenHands 配置与规则文件实战：Buck 电源树项目落地——沙箱逃逸检查」）
- Claude Code 文档：[https://docs.anthropic.com/en/docs/claude-code/overview](https://docs.anthropic.com/en/docs/claude-code/overview)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-deepen-081）（补充：见「深化：OpenHands 配置与规则文件实战：Buck 电源树项目落地——沙箱逃逸检查」）

---

**上一篇**：[Goose 团队策略成本与退出实战拆分与验收：电量计均衡案例——多文件冲突复盘](./r04-deepen-080-tool-16-team-cost-multifile-conflict.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[权限审批与沙箱实战手册：OpenHands × 锂电池充电与保护——迁移退出演练](./r04-deepen-082-tool-17-permission-sandbox-migration-drill.md)
