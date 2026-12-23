---
title: "Gemini CLI 事实卡：数据留存与训练条款的版本、价格与边界"
description: "围绕 Gemini CLI 核验数据留存与训练条款并映射到锂电池充电与保护任务：价格档位、许可、数据条款、上下文限制、命令、权限沙箱与官方来源（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d01", "总览与工具选型", "工具事实卡", "battery-charge"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
fact_card: true
sources:
  - "Gemini CLI 文档 · https://google-gemini.github.io/gemini-cli/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Gemini API 定价 · https://ai.google.dev/gemini-api/docs/pricing · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "OpenAI 提示工程指南 · https://platform.openai.com/docs/guides/prompt-engineering · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Anthropic 上下文工程 · https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# Gemini CLI 事实卡：数据留存与训练条款的版本、价格与边界

「Gemini CLI 事实卡：数据留存与训练条款的版本、价格与边界」面向需要交付结果的读者：读完应能说清对象 Gemini CLI（终端编码代理 · Google）、关键参数版本：2026-12 当前稳定版；命令：gemini --version；gemini -p… 与如何证明结果正确。本页记录 D01-new-004：验收命令 `idf.py set-target esp32s3 && idf.py build`，通过标准为「逐项核对 Gemini CLI 的价格档位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱…」，核验日期 2026-12-16。

## 输入与约束锚点：Gemini CLI 事实卡…（D01-new-004）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | Gemini CLI（终端编码代理 · Google） · 记录 D01-new-004 |
| 主题焦点 | 围绕 Gemini CLI 核验数据留存与训练条款并映射到锂电池充电与保护任务：价格档位、许可、数据条款、上下文限制、命令、权限沙箱与官方来源 · 记录 D01-new-004 |
| 关键参数/锚点 | 版本：2026-12 当前稳定版；命令：gemini --version；gemini -p "解释构建失败"；gemini --approval-mode plan；/memory show；…；计费口径：开源 CLI 免费… · 记录 D01-new-004 |
| 寄存器/事实/环境 | 许可：Apache-2.0 开源（google-gemini/gemini-cli 仓库为准）；Gemini…；权限：approval-mode 含 default/auto_edit/yolo/plan，默认询问；支持沙箱模式（容器…；上下文：上下文窗口取决于所选 Gemini 模型（以模型卡为准），支持大窗口但按 token… · 记录 D01-new-004 |
| 主验证命令 | `idf.py set-target esp32s3 && idf.py build` · 记录 D01-new-004 |
| 验收指标 | 逐项核对 Gemini CLI 的价格档位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱、版本与来源日期（D01-new-004） · 记录 D01-new-004 |
| 适用版本/核验日期 | 2026-12 当前稳定版；核验日期：2026-12-16；核验日期：2026-12-16 · 记录 D01-new-004 |

## 事实与参数记录（D01-new-004）

- **事实 1：** 工具身份：Gemini CLI 属于终端编码代理，厂商 Google，适用版本 2026-12 当前稳定版（D01-new-004）（补充：见「Gemini CLI 事实卡：数据留存与训练条款的版本、价格与边界」）
- **事实 2：** 计费事实：开源 CLI 免费（Apache-2.0）；使用 Google 账户登录享个人免费额度（每分钟/每日请求数按官网），超出可切 Gemini API key 按每百万 token 计费或…（D01-new-004）（补充：见「Gemini CLI 事实卡：数据留存与训练条款的版本、价格与边界」）
- **事实 3：** 许可事实：Apache-2.0 开源（google-gemini/gemini-cli 仓库为准）；Gemini 模型为专有服务（D01-new-004）（补充：见「Gemini CLI 事实卡：数据留存与训练条款的版本、价格与边界」）
- **事实 4：** 数据条款：免费层与付费 API 的数据处理条款不同：免费层可能用于改进产品，付费/Vertex 需按 Google Cloud 数据条款与企业设置确认，不要把密钥提交到仓库（D01-new-004）（补充：见「Gemini CLI 事实卡：数据留存与训练条款的版本、价格与边界」）
- **事实 5：** 上下文限制：上下文窗口取决于所选 Gemini 模型（以模型卡为准），支持大窗口但按 token 计费；长会话可用 /compress（D01-new-004）（补充：见「Gemini CLI 事实卡：数据留存与训练条款的版本、价格与边界」）
- **事实 6：** 平台与模型：macOS、Linux、Windows（Node.js 环境）；支持 Google 登录、GEMINI_API_KEY、Vertex AI；可在 VS Code 侧栏使用（D01-new-004）（补充：见「Gemini CLI 事实卡：数据留存与训练条款的版本、价格与边界」）
- **事实 7：** 命令示例：`gemini --version；gemini -p "解释构建失败"；gemini --approval-mode plan；/memory show；/compress`（D01-new-004）（补充：见「Gemini CLI 事实卡：数据留存与训练条款的版本、价格与边界」）
- **事实 8：** 权限与沙箱：approval-mode 含 default/auto_edit/yolo/plan，默认询问；支持沙箱模式（容器/Podman/macOS Seatbelt）与 GEMINI.md…（D01-new-004）（补充：见「Gemini CLI 事实卡：数据留存与训练条款的版本、价格与边界」）
- **事实 9：** 补充配置事实：支持 MCP 服务器、GEMINI.md 分层上下文、内置 Google Search 与文件读取工具；--sandbox 指定隔离运行；场景锂电池充电与保护：ADC 采样与阈值比较、I2C/SMBus 充电 IC 配置寄存器、CHG/FAULT 状态 GPIO；nRF52840 SAADC…（D01-new-004）（补充：见「Gemini CLI 事实卡：数据留存与训练条款的版本、价格与边界」）
- **事实 10：** 官方来源：Gemini CLI 文档 https://google-gemini.github.io/gemini-cli/；核验日期 2026-12-16（D01-new-004）（补充：见「Gemini CLI 事实卡：数据留存与训练条款的版本、价格与边界」）

## 场景拆解与适用边界：Gemini CLI 事实卡…（D01-new-004）

这是一页可以照着执行的「Gemini CLI 事实卡：数据留存与训练条款的版本、价格与边界」记录：先看事实锚点与边界，再运行示例，最后用检查清单逐项签字。

本页 tool-04-data-terms 强调证据层级：编译通过不等于测试通过，主机模型通过也不等于上板通过；涉及围绕 Gemini CLI 核验数据留存与训练条款并映射到锂电池充电与保护任务：价格档位… 的寄存器、时序或电气参数必须回到 Gemini CLI 文档核对并标注验证方式（D01-new-004）。

若本页 tool-04-data-terms 的检查结果与预期不一致，按三步处理：保存失败现场 → 对照 Gemini CLI 文档核对版本/章节 → 用 idf.py set-target esp32s3 && idf.py build 构造最小回归断言。修复后在记录 D01-new-004 中写明旧结论、新结论与复查日期。

## 操作要点（8 条）（D01-new-004）

1. **范围与完成定义。** 处理「Gemini CLI 事实卡：数据留存与训练条款的版本、价格与边界」时先把完成定义落成可执行条件：逐项核对 Gemini CLI 的价格档位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱、版本与来源日期…；改动范围限定在 Gemini CLI 的数据留存与训练条款与锂电池充电与保护项目落地，不顺手重构无关模块。记录 D01-new-004 的对象为 Gemini CLI（终端编码代理 · Google），范围为 Gemini CLI 的数据留存与训练条款与锂电池充电与保护项目落地。
2. **输入证据与上下文。** 为「Gemini CLI 事实卡：数据留存与训练条款的版本、价格与边界」准备证据索引时，先列 Gemini CLI 文档的版本/章节/日期与本地仓库路径，再把版本：2026-12 当前稳定版；命令：gemini --version；gemini -p "解释构建失败"；gemini… 作为必带事实，避免整本手册倾倒进上下文。本页输入标识 tool-04-data-terms，来源锚点 Gemini CLI 文档，禁止噪声旧套餐截图、未标版本的二手评测、过期价格与未脱敏的固件或原理图。
3. **事实参数与口径。** 把「Gemini CLI 事实卡：数据留存与训练条款的版本、价格与边界」的易变事实（价格、版本、寄存器、API、库行为）全部标注核验日期 2026-12-16 与适用版本，禁止把某一时点信息写成永久结论。核验口径 D01-new-004：参数版本：2026-12 当前稳定版；命令：gemini --version；gemini -p "解释构建失败"；gemini…；手册依据 2026-12 当前稳定版；核验日期：2026-12-16。
4. **执行步骤与复现。** 落地「Gemini CLI 事实卡：数据留存与训练条款的版本、价格与边界」的步骤是预检 → 最小改动 → `idf.py set-target esp32s3 && idf.py build` 验证 → 归档证据；`gemini --version` 用来确认工作区干净与基线可复现，单步只改一个变量。步骤记录 D01-new-004：基线命令 gemini --version，验证命令 idf.py set-target esp32s3 && idf.py build。
5. **验证方法与通过标准。** 以 `idf.py set-target esp32s3 && idf.py build` 为主验证命令，记录 Gemini CLI 事实卡九项字段（价格/许可/数据/限制/平台/命令/权限/版本/来源）落表并可复核（D01-new-004…，并把未覆盖边界、人工复核项与原始日志一并归档。通过标准（D01-new-004）：逐项核对 Gemini CLI 的价格档位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱、版本与来源日期…；证据形态官方文档访问记录、版本命令输出、配置/权限片段、外部任务验收日志（D01-new-004）（补充：见「Gemini CLI 事实卡：数据留存与训练条款的版本、价格与边界」）。
6. **失败模式与纠偏。** 「Gemini CLI 事实卡：数据留存与训练条款的版本、价格与边界」的风险清单至少包含 approval-mode 含 default/auto_edit/yolo/plan…；纠正方式是在最小复现中复现该风险、修复后补回归断言并保留失败日志。反例记录（D01-new-004）：approval-mode 含 default/auto_edit/yolo/plan…；次级风险免费层与付费 API 的数据处理条款不同：免费层可能用于改进产品，付费/Vertex 需按……（补充：见「Gemini CLI 事实卡：数据留存与训练条款的版本、价格与边界」）。
7. **权限数据与成本边界。** 把权限、脱敏与预算检查写入任务书与 hooks 门禁；不可逆操作（eFuse、量产烧录、写保护、签名密钥使用）必须人工确认并留痕（补充：见「Gemini CLI 事实卡：数据留存与训练条款的版本、价格与边界」）。边界记录（D01-new-004）：免费层与付费 API 的数据处理条款不同：免费层可能用于改进产品，付费/Vertex 需按 Google……；成本口径计费口径：开源 CLI 免费（Apache-2.0）；使用 Google…；按任务记录调用量、返工与人工复核工时…（补充：见「Gemini CLI 事实卡：数据留存与训练条款的版本、价格与边界」）。
8. **归档复查与迁移。** 复盘时保留成功路径、失败尝试与返工轮数，统计人工耗时与证据完整率，用趋势而非单次印象判断改进（补充：见「Gemini CLI 事实卡：数据留存与训练条款的版本、价格与边界」）。复查安排（D01-new-004）：下次重跑 idf.py set-target esp32s3 && idf.py build 并更新 2026-12 当前稳定版；核验日期：2026-12-16（补充：见「Gemini CLI 事实卡：数据留存与训练条款的版本、价格与边界」）。

### 选型核验命令：Gemini CLI（D01-new-004）

```bash
# 记录 D01-new-004｜工具：Gemini CLI｜适用版本：2026-12 当前稳定版
# 1) 只读确认版本，记录官方来源核验日期 2026-12-16
gemini --version
# 2) 核对计费、许可、数据条款与上下文限制（事实必须回到官方页面）
#    计费：开源 CLI 免费（Apache-2.0）；使用 Google 账户登录享个人免费额度（每分钟/每日请求数按官网），超出可切 Gemini API key 按每百万 token…
#    许可：Apache-2.0 开源（google-gemini/gemini-cli 仓库为准）；Gemini 模型为专有服务。
#    数据：免费层与付费 API 的数据处理条款不同：免费层可能用于改进产品，付费/Vertex 需按 Google Cloud 数据条款与企业设置确认，不要把密钥提交到仓库。
# 3) 在 锂电池充电与保护 样例仓库运行固定验证，对比耗时与预算口径
pwd && git status --short && git diff --stat
idf.py set-target esp32s3 && idf.py build 2>&1 | tee /tmp/r04_D01-new-004.log
# 4) 记录选型结论、替代方案与下一次复查日期
# 官方来源：https://google-gemini.github.io/gemini-cli/
```

### 选型判定矩阵（D01-new-004）

| 维度 | 「Gemini CLI 事实卡：数据留存与训练条款…」核对内容 | 证据形式 |
| --- | --- | --- |
| 对象与版本 | Gemini CLI（终端编码代理 · Google） | 适用版本 2026-12 当前稳定版；记录 D01-new-004 |
| 权限与审批 | approval-mode 含 default/auto_edit/yolo/plan，默认询问；支持沙箱模式（容器… | 审批/配置/日志证据 |
| 成本与配额 | 开源 CLI 免费（Apache-2.0）；使用 Google 账户登录享个人免费额度（每分钟/每日请求数按官网），超出可切… | 账单或配额面板 + 人工工时 |
| 数据与合规 | 免费层与付费 API 的数据处理条款不同：免费层可能用于改进产品，付费/Vertex 需按 Google Cloud… | 隐私条款/DPA/脱敏清单 |
| 退出与迁移 | 导出规则与命令，保留替代工具复跑路径（Gemini CLI 事实卡…） | 迁移清单与回滚提交 |

## 记录与判定表：Gemini CLI 事实卡…（D01-new-004）

| 检查维度 | 「Gemini CLI 事实卡：数据留存与训练条款的版本…」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D01-new-004） |
| 事实来源 | 是否标注 Gemini CLI 文档版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D01-new-004） |
| 执行复现 | `idf.py set-target esp32s3 && idf.py build` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D01-new-004） |
| 风险样例 | 是否覆盖 approval-mode 含 default/auto_edit… | 反例、日志或测试用例 | 记录 D01-new-004 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D01-new-004 |

## 失败样例（D01-new-004）

1. **误区（D01-new-004）：** 在「Gemini CLI 事实卡：数据留存与训练条款的版本…」中把「围绕 Gemini CLI 核验数据留存与训练条款并映射到锂电池充电与保护…」当口号，没有写成可执行验收标准（D01-new-004）；**纠正：** 改写为运行 `idf.py set-target esp32s3 && idf.py build` 并通过逐项核对 Gemini CLI 的价格档位、许可、数据条款、上下文限制、平台模型…，留档输出与未覆盖边界。
2. **误区（D01-new-004）：** 处理「Gemini CLI 事实卡：数据留存与训练条款的版本…」时忽略 approval-mode 含 default… 的触发条件，只按顺利路径测试（D01-new-004）；**纠正：** 为 D01-new-004 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D01-new-004）：** 撰写「Gemini CLI 事实卡：数据留存与训练条款的版本…」时引用未标版本的二手资料或模型自造参数，替代 Gemini CLI 文档（D01-new-004）；**纠正：** 回到 D01-new-004 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对。
4. **误区（D01-new-004）：** 推进「Gemini CLI 事实卡：数据留存与训练条款的版本…」时放任范围扩张、密钥进入上下文或无关文件被改写（D01-new-004）；**纠正：** 对 D01-new-004 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D01-new-004）：** 交付「Gemini CLI 事实卡：数据留存与训练条款的版本…」时只记录成功结果，不保存失败尝试、耗时与成本口径（D01-new-004）；**纠正：** 为 D01-new-004 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 交付前自查（D01-new-004）

- [ ] 已写明「Gemini CLI 事实卡：数据留存与训练条款的版本、价格与边界」的范围、禁止项与完成定义（D01-new-004）
- [ ] 已核对 Gemini CLI 文档的版本/章节并记录核验日期 2026-12-16（D01-new-004）（补充：见「Gemini CLI 事实卡：数据留存与训练条款的版本、价格与边界」）
- [ ] 已确认关键参数版本：2026-12 当前稳定版；命令：gemini --version… 与 Gemini CLI（终端编码代理 · Google） 实际版本一致（D01-new-004）（补充：见「Gemini CLI 事实卡：数据留存与训练条款的版本、价格与边界」）
- [ ] 已运行 `idf.py set-target esp32s3 && idf.py build` 并保存输出、退出码或波形/日志证据（D01-new-004）（补充：见「Gemini CLI 事实卡：数据留存与训练条款的版本、价格与边界」）
- [ ] 已为 approval-mode 含 default… 准备失败注入或反例检查（D01-new-004）（补充：见「Gemini CLI 事实卡：数据留存与训练条款的版本、价格与边界」）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D01-new-004）（补充：见「Gemini CLI 事实卡：数据留存与训练条款的版本、价格与边界」）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D01-new-004）（补充：见「Gemini CLI 事实卡：数据留存与训练条款的版本、价格与边界」）
- [ ] 已将本页与相关页面互链并在团队模板/记录中归档（D01-new-004）（补充：见「Gemini CLI 事实卡：数据留存与训练条款的版本、价格与边界」）

## 相关条目（D01-new-004）

- 配套深化页：[r04-deepen-004-tool-04-data-terms-terms-change.md](r04-deepen-004-tool-04-data-terms-terms-change.md)
- 同模块关联：[r04-012-tool-12-hooks-gate.md](r04-012-tool-12-hooks-gate.md)（补充：见「Gemini CLI 事实卡：数据留存与训练条款的版本、价格与边界」）
- 跨模块阅读 D04：[r04-001-tool-01-config-rule.md](../d04-editor-cli-agents/r04-001-tool-01-config-rule.md)（补充：见「Gemini CLI 事实卡：数据留存与训练条款的版本、价格与边界」）
- 专栏入口：[index.mdx](../index.mdx)（补充：见「Gemini CLI 事实卡：数据留存与训练条款的版本、价格与边界」）

## 来源与核验日期（D01-new-004）

以下来源用于「Gemini CLI 事实卡：数据留存与训练条款的版本…」口径核对（记录 D01-new-004），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- Gemini CLI 文档：[https://google-gemini.github.io/gemini-cli/](https://google-gemini.github.io/gemini-cli/)（2026-12-16 访问；核验日期：2026-12-16；记录 D01-new-004）（补充：见「Gemini CLI 事实卡：数据留存与训练条款的版本、价格与边界」）
- Gemini API 定价：[https://ai.google.dev/gemini-api/docs/pricing](https://ai.google.dev/gemini-api/docs/pricing)（2026-12-16 访问；核验日期：2026-12-16；记录 D01-new-004）（补充：见「Gemini CLI 事实卡：数据留存与训练条款的版本、价格与边界」）
- OpenAI 提示工程指南：[https://platform.openai.com/docs/guides/prompt-engineering](https://platform.openai.com/docs/guides/prompt-engineering)（2026-12-16 访问；核验日期：2026-12-16；记录 D01-new-004）（补充：见「Gemini CLI 事实卡：数据留存与训练条款的版本、价格与边界」）
- Anthropic 上下文工程：[https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)（2026-12-16 访问；核验日期：2026-12-16；记录 D01-new-004）（补充：见「Gemini CLI 事实卡：数据留存与训练条款的版本、价格与边界」）

---

**上一篇**：[面向嵌入式硬件团队的 OpenAI Codex Cloud 许可与源码可得性核对](./r04-003-tool-03-license.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[GitHub Copilot 在电源与电机项目中的上下文窗口与压缩机制要点](./r04-005-tool-05-context-window.md)
