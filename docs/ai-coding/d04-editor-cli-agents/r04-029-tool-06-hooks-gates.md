---
title: "在锂电池充电与保护任务中核验 Cursor 的hooks 自定义命令与门禁实战"
description: "围绕 Cursor 的hooks 自定义命令与门禁实战（工具调用前后检查、危险命令拦截、测试与密钥扫描）：真实版本配置、命令、权限边界、沙箱、失败回退与可复现验证，服务锂电池充电与保护任务（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d04", "编辑器与 CLI 代理实战", "工具事实卡", "battery-charge"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
fact_card: true
sources:
  - "Cursor 文档 · https://docs.cursor.com/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Cursor 定价 · https://cursor.com/pricing · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Model Context Protocol 规范 · https://modelcontextprotocol.io/specification · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Claude Code 文档 · https://docs.anthropic.com/en/docs/claude-code/overview · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# 在锂电池充电与保护任务中核验 Cursor 的hooks 自定义命令与门禁实战

把「在锂电池充电与保护任务中核验 Cursor 的hooks 自定义命令与门禁实战」当作一个可复跑的小工程来读：先固定版本和来源，再执行示例并用清单验收。本页记录 D04-new-029：验收命令 `git diff --check && idf.py set-target esp32s3 && idf.py build`，通过标准为「逐项核对 Cursor 的价格档位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱、版本与来源日期…」，核验日期 2026-12-16。

## 场景锚点与输入事实：在锂电池充电与保护任务中核验…（D04-new-029）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | Cursor（AI 编辑器（VS Code 分支） · Cursor / Anysphere） · 记录 D04-new-029 |
| 主题焦点 | 围绕 Cursor 的hooks 自定义命令与门禁实战（工具调用前后检查、危险命令拦截、测试与密钥扫描）：真实版本配置、命令、权限边界、沙箱、失败回退与可复现验证，服务锂电池充电与保护任务 · 记录 D04-new-029 |
| 关键参数/锚点 | 版本：2026-12 当前稳定版；命令：Ctrl+K 内联编辑；Ctrl+L 打开 Chat；Ctrl+I 打开 Composer/Agent；Cursor CLI 用 cursor-agent…；计费口径：Hobby 免费；Pro 约… · 记录 D04-new-029 |
| 寄存器/事实/环境 | 许可：编辑器客户端为专有商业软件；基于 VS Code 开源生态并遵守其许可证与扩展市场条款。；权限：Agent 默认对命令与文件修改请求批准，可配置自动运行白名单/黑名单与受保护文件；支持 .cursorignore 与…；上下文：上下文来自代码库索引、打开文件、@ 引用与 Rules；Agent 对话上下文受模型窗口限制… · 记录 D04-new-029 |
| 主验证命令 | `git diff --check && idf.py set-target esp32s3 && idf.py build` · 记录 D04-new-029 |
| 验收指标 | 逐项核对 Cursor 的价格档位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱、版本与来源日期（D04-new-029） · 记录 D04-new-029 |
| 适用版本/核验日期 | 2026-12 当前稳定版；核验日期：2026-12-16；核验日期：2026-12-16 · 记录 D04-new-029 |

## 具体事实（10 项）（D04-new-029）

- **事实 1：** 工具身份：Cursor 属于AI 编辑器（VS Code 分支），厂商 Cursor / Anysphere，适用版本 2026-12 当前稳定版（D04-new-029）（补充：见「在锂电池充电与保护任务中核验 Cursor 的hooks 自定义命令与门禁实战」）
- **事实 2：** 计费事实：Hobby 免费；Pro 约 20 美元/月、Pro+ 约 60 美元/月、Ultra 约 200 美元/月，Business 约 40 美元/用户/月，按席位与用量额度计费…（D04-new-029）（补充：见「在锂电池充电与保护任务中核验 Cursor 的hooks 自定义命令与门禁实战」）
- **事实 3：** 许可事实：编辑器客户端为专有商业软件；基于 VS Code 开源生态并遵守其许可证与扩展市场条款（D04-new-029）（补充：见「在锂电池充电与保护任务中核验 Cursor 的hooks 自定义命令与门禁实战」）
- **事实 4：** 数据条款：Privacy Mode 开启时承诺代码不用于训练并短期留存后删除；团队/企业版有零数据保留与审计控制，具体以隐私政策与设置页为准（D04-new-029）（补充：见「在锂电池充电与保护任务中核验 Cursor 的hooks 自定义命令与门禁实战」）
- **事实 5：** 上下文限制：上下文来自代码库索引、打开文件、@ 引用与 Rules；Agent 对话上下文受模型窗口限制，长任务触发自动摘要（D04-new-029）（补充：见「在锂电池充电与保护任务中核验 Cursor 的hooks 自定义命令与门禁实战」）
- **事实 6：** 平台与模型：macOS、Linux、Windows；内置模型含 OpenAI、Anthropic、Google 等系列及自定义 API key；支持 CLI（cursor-agent…（D04-new-029）（补充：见「在锂电池充电与保护任务中核验 Cursor 的hooks 自定义命令与门禁实战」）
- **事实 7：** 命令示例：`Ctrl+K 内联编辑；Ctrl+L 打开 Chat；Ctrl+I 打开 Composer/Agent；Cursor CLI 用 cursor-agent "任务" 或…`（D04-new-029）（补充：见「在锂电池充电与保护任务中核验 Cursor 的hooks 自定义命令与门禁实战」）
- **事实 8：** 权限与沙箱：Agent 默认对命令与文件修改请求批准，可配置自动运行白名单/黑名单与受保护文件；支持 .cursorignore 与 Rules 限制范围（D04-new-029）（补充：见「在锂电池充电与保护任务中核验 Cursor 的hooks 自定义命令与门禁实战」）
- **事实 9：** 补充配置事实：Rules 分 Project Rules（.cursor/rules/*.mdc）、User Rules 与 Team Rules；支持 MCP、预算上限与团队用量看板；场景锂电池充电与保护：ADC 采样与阈值比较、I2C/SMBus 充电 IC 配置寄存器、CHG/FAULT 状态 GPIO；nRF52840 SAADC…（D04-new-029）（补充：见「在锂电池充电与保护任务中核验 Cursor 的hooks 自定义命令与门禁实战」）
- **事实 10：** 官方来源：Cursor 文档 https://docs.cursor.com/；核验日期 2026-12-16（D04-new-029）（补充：见「在锂电池充电与保护任务中核验 Cursor 的hooks 自定义命令与门禁实战」）

## 场景拆解与适用边界：在锂电池充电与保护任务中核验…（D04-new-029）

「在锂电池充电与保护任务中核验 Cursor 的hooks 自定义命令与门禁实战」面向需要交付结果的读者：读完应能说清对象 Cursor（AI 编辑器（VS Code 分支） · Cursor /…、关键参数版本：2026-12 当前稳定版；命令：Ctrl+K 内联编辑；Ctrl+L 打开 Chat；Ctrl+I 打开… 与如何证明结果正确。

本页 tool-06-hooks-gates 强调证据层级：编译通过不等于测试通过，主机模型通过也不等于上板通过；涉及围绕 Cursor 的hooks 自定义命令与门禁实战（工具调用前后检查、危险命令拦截… 的寄存器、时序或电气参数必须回到 Cursor 文档核对并标注验证方式（D04-new-029）。

页面 D04-new-029 的算例只用于说明口径：本页算例（示例条件，非实测）：12 位原始码 2753/4095、Vref 3300 mV → 2218 mV；周期 3849 tick、占空比 541‰ → 比较值 2082；2249 mA 经 59 mΩ 检流 → 1326 mV；输入 2549 token、输出 749 token 按 0.30/1.20 美元每百万 token 估算 \$0.001664。；涉及硬件实测值时需补充仪器型号、量程、环境与原始波形，不得把示例计算冒充台架实测（补充：见「在锂电池充电与保护任务中核验 Cursor 的hooks 自定义命令与门禁实战」）。

## 关键要点（8 条）（D04-new-029）

1. **范围与完成定义。** 在「在锂电池充电与保护任务中核验 Cursor 的hooks 自定义命令与门禁实战」开始前固定范围：对象是 Cursor（AI 编辑器（VS Code 分支） · Cursor /…，验收以「逐项核对 Cursor 的价格档位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱、版本与来源日期…」为唯一完成定义，超出部分记录到后续清单。记录 D04-new-029 的对象为 Cursor（AI 编辑器（VS Code 分支） · Cursor /…，范围为 Cursor 的hooks 自定义命令与门禁实战与锂电池充电与保护项目落地。
2. **输入证据与上下文。** 上下文从 Cursor 文档和当前工作区状态构建：先贴版本输出与文件清单，再按需引用与围绕 Cursor 的hooks 自定义命令与门禁实战（工具调用前后检查、危险命令拦截… 直接相关的行号窗口。本页输入标识 tool-06-hooks-gates，来源锚点 Cursor 文档，禁止噪声旧套餐截图、未标版本的二手评测、过期价格与未脱敏的固件或原理图。
3. **事实参数与口径。** 参数与事实以版本：2026-12 当前稳定版；命令：Ctrl+K 内联编辑；Ctrl+L 打开 Chat；Ctrl+I 打开… 为准，写明单位、位宽与量纲（ms/µs、kHz/MHz、‰/%、十六进制位域）；涉及寄存器时按许可：编辑器客户端为专有商业软件；基于 VS Code 开源生态并遵守其许可证与扩展市场条款（补充：见「在锂电池充电与保护任务中核验 Cursor 的hooks 自定义命令与门禁实战」）。；权限：Agent 默认对命令与文件修改请求批准，可配置自动运行白名单… 核对复位值与写后读回（补充：见「在锂电池充电与保护任务中核验 Cursor 的hooks 自定义命令与门禁实战」）。核验口径 D04-new-029：参数版本：2026-12 当前稳定版；命令：Ctrl+K 内联编辑；Ctrl+L 打开 Chat；Ctrl+I 打开…；手册依据 2026-12 当前稳定版；核验日期：2026-12-16。
4. **执行步骤与复现。** 用 `Ctrl+K 内联编辑` 确认起始状态后，仅修改允许目录内文件；每次修改立即运行 `git diff --check && idf.py set-target esp32s3…` 并记录耗时与失败原因，连续两轮不收敛就回到最小复现（补充：见「在锂电池充电与保护任务中核验 Cursor 的hooks 自定义命令与门禁实战」）。步骤记录 D04-new-029：基线命令 Ctrl+K 内联编辑，验证命令 git diff --check && idf.py set-target esp32s3…。
5. **验证方法与通过标准。** 验证证据必须覆盖逐项核对 Cursor 的价格档位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱、版本与来源日期…：保留官方文档访问记录、版本命令输出、配置/权限片段、外部任务验收日志（D04-new-029），口头“应该可以”不算通过；命令输出、测试计数、寄存器读回或波形才是验收依据（补充：见「在锂电池充电与保护任务中核验 Cursor 的hooks 自定义命令与门禁实战」）。通过标准（D04-new-029）：逐项核对 Cursor 的价格档位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱、版本与来源日期…；证据形态官方文档访问记录、版本命令输出、配置/权限片段、外部任务验收日志（D04-new-029）（补充：见「在锂电池充电与保护任务中核验 Cursor 的hooks 自定义命令与门禁实战」）。
6. **失败模式与纠偏。** 最常见失误是把 Agent 默认对命令与文件修改请求批准，可配置自动运行白名单/黑名单与受保护文件；支持…… 当成小问题跳过，结果在 Cursor（AI 编辑器（VS Code 分支） · Cursor /… 上表现为间歇性故障、重复返工或无法复现的回归；把它写成反例与失败注入（补充：见「在锂电池充电与保护任务中核验 Cursor 的hooks 自定义命令与门禁实战」）。反例记录（D04-new-029）：Agent 默认对命令与文件修改请求批准，可配置自动运行白名单/黑名单与受保护文件；支持……；次级风险 Privacy Mode 开启时承诺代码不用于训练并短期留存后删除；团队……（补充：见「在锂电池充电与保护任务中核验 Cursor 的hooks 自定义命令与门禁实战」）。
7. **权限数据与成本边界。** 成本口径按计费口径：Hobby 免费；Pro 约 20 美元/月、Pro+ 约 60 美元…；按任务记录调用量… 记录；调用量或工时超限时先压缩上下文、缩小任务或切换更小模型，而不是无上限重试（补充：见「在锂电池充电与保护任务中核验 Cursor 的hooks 自定义命令与门禁实战」）。边界记录（D04-new-029）：Privacy Mode 开启时承诺代码不用于训练并短期留存后删除；团队/企业版有零数据保留与审计控制……；成本口径计费口径：Hobby 免费；Pro 约 20 美元/月、Pro+ 约 60 美元…；按任务记录调用量…（补充：见「在锂电池充电与保护任务中核验 Cursor 的hooks 自定义命令与门禁实战」）。
8. **归档复查与迁移。** 跨芯片、SDK、模型或工具版本迁移前，重跑 `git diff --check && idf.py set-target esp32s3…` 与关键边界样例，确认 Cursor 事实卡九项字段（价格/许可/数据/限制/平台/命令/权限/版本/来源）落表并可复核（D04-new-029） 未退化后再切换并保留回滚路径（补充：见「在锂电池充电与保护任务中核验 Cursor 的hooks 自定义命令与门禁实战」）。复查安排（D04-new-029）：下次重跑 git diff --check && idf.py set-target esp32s3… 并更新 2026-12 当前稳定版；核验日期：2026-12-16（补充：见「在锂电池充电与保护任务中核验 Cursor 的hooks 自定义命令与门禁实战」）。

### hooks 自定义命令与门禁实战实操示例：Cursor（D04-new-029）

```bash
# 记录 D04-new-029｜工具：Cursor｜适用版本：2026-12 当前稳定版
# 1) 核对版本与 hooks/自定义命令入口
Ctrl+K 内联编辑
# 2) 在 hooks 脚本中阻止密钥与越界写入，并运行验收命令
cat > .githooks/pre-commit <<'EOF'
#!/bin/sh
set -eu
git diff --cached --check
git diff --cached -U0 | grep -E '^\+.*(sk-|ghp_|AKIA)' && exit 1 || true
git diff --check && idf.py set-target esp32s3 && idf.py build
EOF
chmod +x .githooks/pre-commit
git config core.hooksPath .githooks
# 3) 记录角色/权限事实：Agent 默认对命令与文件修改请求批准，可配置自动运行白名单/黑名单与受保护文件；支持 .cursorignore 与 Rules 限制范围。
# 官方来源：https://docs.cursor.com/（核验日期 2026-12-16）
```

### 选型判定矩阵（D04-new-029）

| 维度 | 「在锂电池充电与保护任务中核验 Cursor…」核对内容 | 证据形式 |
| --- | --- | --- |
| 对象与版本 | Cursor（AI 编辑器（VS Code 分支） · Cursor / Anysphere） | 适用版本 2026-12 当前稳定版；记录 D04-new-029 |
| 权限与审批 | Agent 默认对命令与文件修改请求批准，可配置自动运行白名单/黑名单与受保护文件；支持 .cursorignore 与… | 审批/配置/日志证据 |
| 成本与配额 | Hobby 免费；Pro 约 20 美元/月、Pro+ 约 60 美元/月、Ultra 约 200 美元/月… | 账单或配额面板 + 人工工时 |
| 数据与合规 | Privacy Mode 开启时承诺代码不用于训练并短期留存后删除；团队/企业版有零数据保留与审计控制… | 隐私条款/DPA/脱敏清单 |
| 退出与迁移 | 导出规则与命令，保留替代工具复跑路径（在锂电池充电与保护任务中核验 Cursor…） | 迁移清单与回滚提交 |

## 核对矩阵：在锂电池充电与保护任务中核验…（D04-new-029）

| 检查维度 | 「在锂电池充电与保护任务中核验 Cursor 的hooks…」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D04-new-029） |
| 事实来源 | 是否标注 Cursor 文档版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D04-new-029） |
| 执行复现 | `git diff --check && idf.py set-target esp32s3…` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D04-new-029） |
| 风险样例 | 是否覆盖 Agent 默认对命令与文件修改请求批准，可配置自动运行白名单… | 反例、日志或测试用例 | 记录 D04-new-029 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D04-new-029 |

## 失败样例（D04-new-029）

1. **误区（D04-new-029）：** 在「在锂电池充电与保护任务中核验 Cursor 的hooks…」中把「围绕 Cursor 的hooks 自定义命令与门禁实战（工具调用前后检查…」当口号，没有写成可执行验收标准（D04-new-029）；**纠正：** 改写为运行 `git diff --check && idf.py set-target esp32s3 &&…` 并通过逐项核对 Cursor 的价格档位、许可、数据条款、上下文限制、平台模型、命令…，留档输出与未覆盖边界。
2. **误区（D04-new-029）：** 处理「在锂电池充电与保护任务中核验 Cursor 的hooks…」时忽略 Agent 默认对命令与文件修改请求批准，可配置自动运行白名单… 的触发条件，只按顺利路径测试（D04-new-029）；**纠正：** 为 D04-new-029 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D04-new-029）：** 撰写「在锂电池充电与保护任务中核验 Cursor 的hooks…」时引用未标版本的二手资料或模型自造参数，替代 Cursor 文档（D04-new-029）；**纠正：** 回到 D04-new-029 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对。
4. **误区（D04-new-029）：** 推进「在锂电池充电与保护任务中核验 Cursor 的hooks…」时放任范围扩张、密钥进入上下文或无关文件被改写（D04-new-029）；**纠正：** 对 D04-new-029 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D04-new-029）：** 交付「在锂电池充电与保护任务中核验 Cursor 的hooks…」时只记录成功结果，不保存失败尝试、耗时与成本口径（D04-new-029）；**纠正：** 为 D04-new-029 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 验收检查清单（D04-new-029）

- [ ] 已写明「在锂电池充电与保护任务中核验 Cursor 的hooks…」的范围、禁止项与完成定义（D04-new-029）
- [ ] 已核对 Cursor 文档的版本/章节并记录核验日期 2026-12-16（D04-new-029）（补充：见「在锂电池充电与保护任务中核验 Cursor 的hooks 自定义命令与门禁实战」）
- [ ] 已确认关键参数版本：2026-12 当前稳定版；命令：Ctrl+K 内联编辑；Ctrl+L 打开… 与 Cursor（AI 编辑器（VS Code 分支） ·… 实际版本一致（D04-new-029）（补充：见「在锂电池充电与保护任务中核验 Cursor 的hooks 自定义命令与门禁实战」）
- [ ] 已运行 `git diff --check && idf.py set-target esp32s3 &&…` 并保存输出、退出码或波形/日志证据（D04-new-029）（补充：见「在锂电池充电与保护任务中核验 Cursor 的hooks 自定义命令与门禁实战」）
- [ ] 已为 Agent 默认对命令与文件修改请求批准，可配置自动运行白名单… 准备失败注入或反例检查（D04-new-029）（补充：见「在锂电池充电与保护任务中核验 Cursor 的hooks 自定义命令与门禁实战」）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D04-new-029）（补充：见「在锂电池充电与保护任务中核验 Cursor 的hooks 自定义命令与门禁实战」）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D04-new-029）（补充：见「在锂电池充电与保护任务中核验 Cursor 的hooks 自定义命令与门禁实战」）
- [ ] 已将本页与相关页面互链并在团队模板/记录中归档（D04-new-029）（补充：见「在锂电池充电与保护任务中核验 Cursor 的hooks 自定义命令与门禁实战」）

## 延伸阅读（D04-new-029）

- 配套深化页：[r04-deepen-029-tool-06-hooks-gates-team-admission.md](r04-deepen-029-tool-06-hooks-gates-team-admission.md)
- 同模块关联：[r04-008-tool-02-noninteractive-multifile.md](r04-008-tool-02-noninteractive-multifile.md)（补充：见「在锂电池充电与保护任务中核验 Cursor 的hooks 自定义命令与门禁实战」）
- 跨模块阅读 D07：[r04-001-diff-review-checklist.md](../d07-ai-code-review/r04-001-diff-review-checklist.md)（补充：见「在锂电池充电与保护任务中核验 Cursor 的hooks 自定义命令与门禁实战」）
- 专栏入口：[index.mdx](../index.mdx)（补充：见「在锂电池充电与保护任务中核验 Cursor 的hooks 自定义命令与门禁实战」）

## 来源与核验日期（D04-new-029）

以下来源用于「在锂电池充电与保护任务中核验 Cursor 的hooks…」口径核对（记录 D04-new-029），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- Cursor 文档：[https://docs.cursor.com/](https://docs.cursor.com/)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-new-029）（补充：见「在锂电池充电与保护任务中核验 Cursor 的hooks 自定义命令与门禁实战」）
- Cursor 定价：[https://cursor.com/pricing](https://cursor.com/pricing)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-new-029）（补充：见「在锂电池充电与保护任务中核验 Cursor 的hooks 自定义命令与门禁实战」）
- Model Context Protocol 规范：[https://modelcontextprotocol.io/specification](https://modelcontextprotocol.io/specification)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-new-029）（补充：见「在锂电池充电与保护任务中核验 Cursor 的hooks 自定义命令与门禁实战」）
- Claude Code 文档：[https://docs.anthropic.com/en/docs/claude-code/overview](https://docs.anthropic.com/en/docs/claude-code/overview)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-new-029）（补充：见「在锂电池充电与保护任务中核验 Cursor 的hooks 自定义命令与门禁实战」）

---

**上一篇**：[Cursor 配置实录：非交互批量与多文件补丁实战（Buck 电源树）](./r04-028-tool-06-noninteractive-multifile.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[Cursor 团队策略成本与退出实战拆分与验收：电量计均衡案例](./r04-030-tool-06-team-cost.md)
