---
title: "Qwen Code 配置与规则文件实战：DAC 波形项目落地"
description: "围绕 Qwen Code 的配置与规则文件实战（安装、项目规则文件、配置优先级与生效范围）：真实版本配置、命令、权限边界、沙箱、失败回退与可复现验证，服务 DAC 波形与滤波输出任务（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d04", "编辑器与 CLI 代理实战", "工具事实卡", "dac-waveform"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
fact_card: true
sources:
  - "Qwen Code 文档 · https://qwenlm.github.io/qwen-code-docs/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Qwen Code 仓库 · https://github.com/QwenLM/qwen-code · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Model Context Protocol 规范 · https://modelcontextprotocol.io/specification · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Claude Code 文档 · https://docs.anthropic.com/en/docs/claude-code/overview · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# Qwen Code 配置与规则文件实战：DAC 波形项目落地

围绕「Qwen Code 配置与规则文件实战：DAC 波形项目落地」，下面给出可直接复制的示例、参数表、反例与验收口径，核心焦点是「围绕 Qwen Code 的配置与规则文件实战（安装、项目规则文件、配置优先级与生效范围）：真实版本配置…」。本页记录 D04-new-071：验收命令 `git diff --check && idf.py set-target esp32s3 && idf.py build`，通过标准为「逐项核对 Qwen Code 的价格档位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱…」，核验日期 2026-12-16。

## 事实速查表：Qwen Code 配置与规则文件实…（D04-new-071）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | Qwen Code（终端编码代理 · Alibaba / Qwen） · 记录 D04-new-071 |
| 主题焦点 | 围绕 Qwen Code 的配置与规则文件实战（安装、项目规则文件、配置优先级与生效范围）：真实版本配置、命令、权限边界、沙箱、失败回退与可复现验证，服务 DAC 波形与滤波输出任务 · 记录 D04-new-071 |
| 关键参数/锚点 | 版本：2026-12 当前版本；命令：qwen --version；qwen -p "生成单元测试"；/auth 配置认证；/model 切换模型；配置文件位于 ~/.qwen/。；计费口径：CLI 开源免费（Apache-2.0）… · 记录 D04-new-071 |
| 寄存器/事实/环境 | 许可：Apache-2.0 开源（QwenLM/qwen-code 仓库为准）；Qwen 模型有开源权重与商业…；权限：默认询问工具执行与文件修改；支持 approval 模式与沙箱配置；项目规则可由 QWEN.md 提供。；上下文：支持大上下文 Qwen 模型（窗口按具体模型卡）；终端会话与文件读取受模型窗口限制，可配置压缩。· 记录 D04-new-071 |
| 主验证命令 | `git diff --check && idf.py set-target esp32s3 && idf.py build` · 记录 D04-new-071 |
| 验收指标 | 逐项核对 Qwen Code 的价格档位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱、版本与来源日期（D04-new-071） · 记录 D04-new-071 |
| 适用版本/核验日期 | 2026-12 当前版本；核验日期：2026-12-16；核验日期：2026-12-16 · 记录 D04-new-071 |

## 本页事实清单（D04-new-071）

- **事实 1：** 工具身份：Qwen Code 属于终端编码代理，厂商 Alibaba / Qwen，适用版本 2026-12 当前版本（D04-new-071）（补充：见「Qwen Code 配置与规则文件实战：DAC 波形项目落地」）
- **事实 2：** 计费事实：CLI 开源免费（Apache-2.0）；使用 Qwen 模型可经 DashScope/阿里云百炼按 token 计费，也可配置 OpenAI 兼容端点或本地模型；免费额度以官网为准（D04-new-071）（补充：见「Qwen Code 配置与规则文件实战：DAC 波形项目落地」）
- **事实 3：** 许可事实：Apache-2.0 开源（QwenLM/qwen-code 仓库为准）；Qwen 模型有开源权重与商业 API 两种形态（D04-new-071）（补充：见「Qwen Code 配置与规则文件实战：DAC 波形项目落地」）
- **事实 4：** 数据条款：请求发往所选端点；DashScope 与自部署模型的数据条款不同，企业应选择合规区域与零留存配置（D04-new-071）（补充：见「Qwen Code 配置与规则文件实战：DAC 波形项目落地」）
- **事实 5：** 上下文限制：支持大上下文 Qwen 模型（窗口按具体模型卡）；终端会话与文件读取受模型窗口限制，可配置压缩（D04-new-071）（补充：见「Qwen Code 配置与规则文件实战：DAC 波形项目落地」）
- **事实 6：** 平台与模型：macOS、Linux、Windows（Node.js）；支持 Qwen3-Coder 等模型、OpenAI 兼容端点与本地部署（D04-new-071）（补充：见「Qwen Code 配置与规则文件实战：DAC 波形项目落地」）
- **事实 7：** 命令示例：`qwen --version；qwen -p "生成单元测试"；/auth 配置认证；/model 切换模型；配置文件位于 ~/.qwen/`（D04-new-071）（补充：见「Qwen Code 配置与规则文件实战：DAC 波形项目落地」）
- **事实 8：** 权限与沙箱：默认询问工具执行与文件修改；支持 approval 模式与沙箱配置；项目规则可由 QWEN.md 提供（D04-new-071）（补充：见「Qwen Code 配置与规则文件实战：DAC 波形项目落地」）
- **事实 9：** 补充配置事实：支持 OpenAI 兼容 API、MCP、子代理/工具调用与 QWEN.md 项目上下文；适合在已有 Qwen 生态中复用密钥与配额；场景 DAC 波形与滤波输出：STM32G4 DAC_CR/DHR12R1 与 TIM6 触发、DMA 循环模式；RP2040 PWM 占空比与 PWM_CSR（D04-new-071）（补充：见「Qwen Code 配置与规则文件实战：DAC 波形项目落地」）
- **事实 10：** 官方来源：Qwen Code 文档 https://qwenlm.github.io/qwen-code-docs/；核验日期 2026-12-16（D04-new-071）（补充：见「Qwen Code 配置与规则文件实战：DAC 波形项目落地」）

## 场景拆解与适用边界：Qwen Code 配置与规则文件实…（D04-new-071）

面对「Qwen Code 配置与规则文件实战：DAC 波形项目落地」，可靠做法是先固定对象、版本与证据，再讨论工具或模型选择；以下围绕「围绕 Qwen Code 的配置与规则文件实战（安装、项目规则文件、配置优先级与生效范围）…」展开。

本页 tool-15-config-rule 强调证据层级：编译通过不等于测试通过，主机模型通过也不等于上板通过；涉及围绕 Qwen Code 的配置与规则文件实战（安装、项目规则文件、配置优先级与生效范围）… 的寄存器、时序或电气参数必须回到 Qwen Code 文档核对并标注验证方式（D04-new-071）。

记录 D04-new-071 的复核提示：把 Qwen Code 文档的章节号、本地命令输出与失败样本放进同一证据目录；涉及围绕 Qwen Code 的配置与规则文件实战（安装、项目规则文件、配置优先级与生效范围）… 的判断写清输入、预期、实测和差异，便于另一位工程师复现 tool-15-config-rule。

## 实践要点速览（D04-new-071）

1. **范围与完成定义。** 在「Qwen Code 配置与规则文件实战：DAC 波形项目落地」开始前固定范围：对象是 Qwen Code（终端编码代理 · Alibaba / Qwen），验收以「逐项核对 Qwen Code 的价格档位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱、版本与来源日期…」为唯一完成定义，超出部分记录到后续清单。记录 D04-new-071 的对象为 Qwen Code（终端编码代理 · Alibaba / Qwen），范围为 Qwen Code 的配置与规则文件实战与 DAC 波形与滤波输出项目落地。
2. **输入证据与上下文。** 把 Qwen Code 文档的官方章节与本地命令输出放在同一证据目录，按 Qwen Code（终端编码代理 · Alibaba / Qwen） 的版本过滤；与围绕 Qwen Code 的配置与规则文件实战（安装、项目规则文件、配置优先级与生效范围）… 无关的长日志先裁剪成带路径的索引。本页输入标识 tool-15-config-rule，来源锚点 Qwen Code 文档，禁止噪声旧套餐截图、未标版本的二手评测、过期价格与未脱敏的固件或原理图。
3. **事实参数与口径。** 事实层先锁定版本前提（2026-12 当前版本；核验日期：2026-12-16），再引用许可：Apache-2.0 开源（QwenLM/qwen-code 仓库为准）；Qwen 模型有开源权重与商业…；权限：默认询问工具执行与文件修改；支持… 与版本：2026-12 当前版本；命令：qwen --version；qwen -p "生成单元测试"；/auth 配置认证；…；旧文章与当前官方文档冲突时以当前官方文档和可复现实验为准（补充：见「Qwen Code 配置与规则文件实战：DAC 波形项目落地」）。核验口径 D04-new-071：参数版本：2026-12 当前版本；命令：qwen --version；qwen -p "生成单元测试"；/auth 配置认证；…；手册依据 2026-12 当前版本；核验日期：2026-12-16。
4. **执行步骤与复现。** 落地「Qwen Code 配置与规则文件实战：DAC 波形项目落地」的步骤是预检 → 最小改动 → `git diff --check && idf.py set-target esp32s3…` 验证 → 归档证据；`qwen --version` 用来确认工作区干净与基线可复现，单步只改一个变量。步骤记录 D04-new-071：基线命令 qwen --version，验证命令 git diff --check && idf.py set-target esp32s3…。
5. **验证方法与通过标准。** 验收时先核对版本与基线，再复跑 `git diff --check && idf.py set-target esp32s3…`：证据需包含 Qwen Code 事实卡九项字段（价格/许可/数据/限制/平台/命令/权限/版本/来源）落表并可复核（D04-new-071）、失败日志原文与结论；无法自动验证的部分写明人工步骤、检查人与日期（补充：见「Qwen Code 配置与规则文件实战：DAC 波形项目落地」）。通过标准（D04-new-071）：逐项核对 Qwen Code 的价格档位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱、版本与来源日期…；证据形态官方文档访问记录、版本命令输出、配置/权限片段、外部任务验收日志（D04-new-071）（补充：见「Qwen Code 配置与规则文件实战：DAC 波形项目落地」）。
6. **失败模式与纠偏。** 反例排查从请求发往所选端点；DashScope 与自部署模型的数据条款不同… 开始：若只保留成功日志、删测试或关闭警告换取“变绿”，立即恢复现场并回到 Qwen Code 文档核对版本（补充：见「Qwen Code 配置与规则文件实战：DAC 波形项目落地」）。反例记录（D04-new-071）：默认询问工具执行与文件修改；支持 approval 模式与沙箱配置；项目规则可由 QWEN.md…；次级风险请求发往所选端点；DashScope 与自部署模型的数据条款不同…（补充：见「Qwen Code 配置与规则文件实战：DAC 波形项目落地」）。
7. **权限数据与成本边界。** 权限按最小授权处理：只开放完成「Qwen Code 配置与规则文件实战：DAC 波形项目落地」所需的目录、工具与网络端点，写操作与命令执行保留审批，敏感路径与密钥不进入上下文。边界记录（D04-new-071）：请求发往所选端点；DashScope 与自部署模型的数据条款不同，企业应选择合规区域与零留存配置（补充：见「Qwen Code 配置与规则文件实战：DAC 波形项目落地」）。；固件镜像…；成本口径计费口径：CLI 开源免费（Apache-2.0）；使用 Qwen 模型可经…；按任务记录调用量、返工与人工复核工时…（补充：见「Qwen Code 配置与规则文件实战：DAC 波形项目落地」）。
8. **归档复查与迁移。** 复盘时保留成功路径、失败尝试与返工轮数，统计人工耗时与证据完整率，用趋势而非单次印象判断改进（补充：见「Qwen Code 配置与规则文件实战：DAC 波形项目落地」）。复查安排（D04-new-071）：下次重跑 git diff --check && idf.py set-target esp32s3… 并更新 2026-12 当前版本；核验日期：2026-12-16（补充：见「Qwen Code 配置与规则文件实战：DAC 波形项目落地」）。

### 配置与规则文件实战实操示例：Qwen Code（D04-new-071）

```bash
# 记录 D04-new-071｜工具：Qwen Code｜适用版本：2026-12 当前版本
# 1) 只读确认版本与配置生效层级
qwen --version
# 2) 项目规则文件最小片段（与官方说明核对后放入仓库根目录）
cat > AGENTS.md <<'EOF'
## DAC 波形与滤波输出 任务规则（D04-new-071）
- 先读规格与官方手册：STM32G4 RM0440 DAC/DMA/TIM 章节；RP2040 数据手册 PWM 章节；ESP-IDF ESP32-S3 MCPWM 文档
- 仅修改允许目录；禁止提交密钥、二进制与未脱敏日志
- 验收命令：git diff --check && idf.py set-target esp32s3 && idf.py build
EOF
git status --short && git diff --stat
# 3) 记录配置/规则补充事实：支持 OpenAI 兼容 API、MCP、子代理/工具调用与 QWEN.md 项目上下文；适合在已有 Qwen 生态中复用密钥与配额。
# 4) 运行验证并保存输出与版本
git diff --check && idf.py set-target esp32s3 && idf.py build 2>&1 | tee /tmp/r04_D04-new-071.log
# 官方来源：https://qwenlm.github.io/qwen-code-docs/（核验日期 2026-12-16）
```

### 选型判定矩阵（D04-new-071）

| 维度 | 「Qwen Code 配置与规则文件实战：DAC…」核对内容 | 证据形式 |
| --- | --- | --- |
| 对象与版本 | Qwen Code（终端编码代理 · Alibaba / Qwen） | 适用版本 2026-12 当前版本；记录 D04-new-071 |
| 权限与审批 | 默认询问工具执行与文件修改；支持 approval 模式与沙箱配置；项目规则可由 QWEN.md 提供。| 审批/配置/日志证据 |
| 成本与配额 | CLI 开源免费（Apache-2.0）；使用 Qwen 模型可经 DashScope/阿里云百炼按 token 计费… | 账单或配额面板 + 人工工时 |
| 数据与合规 | 请求发往所选端点；DashScope 与自部署模型的数据条款不同，企业应选择合规区域与零留存配置。| 隐私条款/DPA/脱敏清单 |
| 退出与迁移 | 导出规则与命令，保留替代工具复跑路径（Qwen Code 配置与规则文件实战…） | 迁移清单与回滚提交 |

## 证据与判定表：Qwen Code 配置与规则文件实…（D04-new-071）

| 检查维度 | 「Qwen Code 配置与规则文件实战：DAC…」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D04-new-071） |
| 事实来源 | 是否标注 Qwen Code 文档版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D04-new-071） |
| 执行复现 | `git diff --check && idf.py set-target esp32s3…` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D04-new-071） |
| 风险样例 | 是否覆盖默认询问工具执行与文件修改；支持 approval 模式与沙箱配置… | 反例、日志或测试用例 | 记录 D04-new-071 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D04-new-071 |

## 反模式提醒（D04-new-071）

1. **误区（D04-new-071）：** 在「Qwen Code 配置与规则文件实战：DAC 波形项目落地」中把「围绕 Qwen Code 的配置与规则文件实战（安装、项目规则文件…」当口号，没有写成可执行验收标准（D04-new-071）；**纠正：** 改写为运行 `git diff --check && idf.py set-target esp32s3 &&…` 并通过逐项核对 Qwen Code 的价格档位、许可、数据条款、上下文限制、平台模型、命令…，留档输出与未覆盖边界。
2. **误区（D04-new-071）：** 处理「Qwen Code 配置与规则文件实战：DAC 波形项目落地」时忽略默认询问工具执行与文件修改；支持 approval… 的触发条件，只按顺利路径测试（D04-new-071）；**纠正：** 为 D04-new-071 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D04-new-071）：** 撰写「Qwen Code 配置与规则文件实战：DAC 波形项目落地」时引用未标版本的二手资料或模型自造参数，替代 Qwen Code 文档（D04-new-071）；**纠正：** 回到 D04-new-071 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对。
4. **误区（D04-new-071）：** 推进「Qwen Code 配置与规则文件实战：DAC 波形项目落地」时放任范围扩张、密钥进入上下文或无关文件被改写（D04-new-071）；**纠正：** 对 D04-new-071 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D04-new-071）：** 交付「Qwen Code 配置与规则文件实战：DAC 波形项目落地」时只记录成功结果，不保存失败尝试、耗时与成本口径（D04-new-071）；**纠正：** 为 D04-new-071 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 放行检查（D04-new-071）

- [ ] 已写明「Qwen Code 配置与规则文件实战：DAC 波形项目落地」的范围、禁止项与完成定义（D04-new-071）
- [ ] 已核对 Qwen Code 文档的版本/章节并记录核验日期 2026-12-16（D04-new-071）（补充：见「Qwen Code 配置与规则文件实战：DAC 波形项目落地」）
- [ ] 已确认关键参数版本：2026-12 当前版本；命令：qwen --version；qwen -p… 与 Qwen Code（终端编码代理 · Alibaba /… 实际版本一致（D04-new-071）（补充：见「Qwen Code 配置与规则文件实战：DAC 波形项目落地」）
- [ ] 已运行 `git diff --check && idf.py set-target esp32s3 &&…` 并保存输出、退出码或波形/日志证据（D04-new-071）（补充：见「Qwen Code 配置与规则文件实战：DAC 波形项目落地」）
- [ ] 已为默认询问工具执行与文件修改；支持 approval… 准备失败注入或反例检查（D04-new-071）（补充：见「Qwen Code 配置与规则文件实战：DAC 波形项目落地」）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D04-new-071）（补充：见「Qwen Code 配置与规则文件实战：DAC 波形项目落地」）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D04-new-071）（补充：见「Qwen Code 配置与规则文件实战：DAC 波形项目落地」）
- [ ] 已将本页与相关页面互链并在团队模板/记录中归档（D04-new-071）（补充：见「Qwen Code 配置与规则文件实战：DAC 波形项目落地」）

## 相关页面（D04-new-071）

- 配套深化页：[r04-deepen-071-tool-15-config-rule-upgrade-behavior.md](r04-deepen-071-tool-15-config-rule-upgrade-behavior.md)
- 同模块关联：[r04-020-tool-04-team-cost.md](r04-020-tool-04-team-cost.md)（补充：见「Qwen Code 配置与规则文件实战：DAC 波形项目落地」）
- 跨模块阅读 D07：[r04-001-diff-review-checklist.md](../d07-ai-code-review/r04-001-diff-review-checklist.md)（补充：见「Qwen Code 配置与规则文件实战：DAC 波形项目落地」）
- 专栏入口：[index.mdx](../index.mdx)（补充：见「Qwen Code 配置与规则文件实战：DAC 波形项目落地」）

## 来源与核验日期（D04-new-071）

以下来源用于「Qwen Code 配置与规则文件实战：DAC 波形项目落地」口径核对（记录 D04-new-071），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- Qwen Code 文档：[https://qwenlm.github.io/qwen-code-docs/](https://qwenlm.github.io/qwen-code-docs/)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-new-071）（补充：见「Qwen Code 配置与规则文件实战：DAC 波形项目落地」）
- Qwen Code 仓库：[https://github.com/QwenLM/qwen-code](https://github.com/QwenLM/qwen-code)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-new-071）（补充：见「Qwen Code 配置与规则文件实战：DAC 波形项目落地」）
- Model Context Protocol 规范：[https://modelcontextprotocol.io/specification](https://modelcontextprotocol.io/specification)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-new-071）（补充：见「Qwen Code 配置与规则文件实战：DAC 波形项目落地」）
- Claude Code 文档：[https://docs.anthropic.com/en/docs/claude-code/overview](https://docs.anthropic.com/en/docs/claude-code/overview)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-new-071）（补充：见「Qwen Code 配置与规则文件实战：DAC 波形项目落地」）

---

**上一篇**：[dsh (DeepSeek Harness) 团队策略成本与退出实战拆分与验收：ADC 采样校准](./r04-070-tool-14-team-cost.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[权限审批与沙箱实战手册：Qwen Code × 上电时序与低功耗唤醒](./r04-072-tool-15-permission-sandbox.md)
