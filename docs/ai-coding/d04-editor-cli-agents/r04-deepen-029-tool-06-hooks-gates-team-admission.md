---
title: "深化：在锂电池充电与保护任务中核验 Cursor 的hooks 自定义命令与门禁实战——团队准入评分卡"
description: "团队准入评分卡：对象 Cursor 的hooks 自定义命令与门禁实战，补权限实测、失败回退、成本耗时与选型清单（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d04", "编辑器与 CLI 代理实战", "工具事实卡", "battery-charge"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
base_page: "d04-editor-cli-agents/r04-029-tool-06-hooks-gates.md"
fact_card: true
sources:
  - "Cursor 文档 · https://docs.cursor.com/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Cursor 定价 · https://cursor.com/pricing · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Model Context Protocol 规范 · https://modelcontextprotocol.io/specification · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Claude Code 文档 · https://docs.anthropic.com/en/docs/claude-code/overview · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# 在锂电池充电与保护任务中核验 Cursor 的hooks 自定义命令与门禁实战——团队准入评分卡

围绕「深化：在锂电池充电与保护任务中核验 Cursor 的hooks 自定义命令与门禁实战——团队准入评分卡」，下面给出可直接复制的示例、参数表、反例与验收口径，核心焦点是「团队准入评分卡：对象 Cursor 的hooks 自定义命令与门禁实战，补权限实测、失败回退…」。本页记录 D04-deepen-029：验收命令 `git diff --check && idf.py set-target esp32s3 && idf.py build`，通过标准为「逐项核对 Cursor 的价格档位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱、版本与来源日期…」，核验日期 2026-12-16。

## 场景锚点与输入事实：深化：在锂电池充电与保护任务中核验…（D04-deepen-029）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | Cursor（AI 编辑器（VS Code 分支） · Cursor / Anysphere） · 记录 D04-deepen-029 |
| 主题焦点 | 团队准入评分卡：对象 Cursor 的hooks 自定义命令与门禁实战，补权限实测、失败回退、成本耗时与选型清单 · 记录 D04-deepen-029 |
| 关键参数/锚点 | 版本：2026-12 当前稳定版；命令：Ctrl+K 内联编辑；Ctrl+L 打开 Chat；Ctrl+I 打开 Composer/Agent；Cursor CLI 用 cursor-agent…；计费口径：Hobby 免费；Pro 约… · 记录 D04-deepen-029 |
| 寄存器/事实/环境 | 许可：编辑器客户端为专有商业软件；基于 VS Code 开源生态并遵守其许可证与扩展市场条款。；权限：Agent 默认对命令与文件修改请求批准，可配置自动运行白名单/黑名单与受保护文件；支持 .cursorignore 与…；上下文：上下文来自代码库索引、打开文件、@ 引用与 Rules；Agent 对话上下文受模型窗口限制… · 记录 D04-deepen-029 |
| 主验证命令 | `git diff --check && idf.py set-target esp32s3 && idf.py build` · 记录 D04-deepen-029 |
| 验收指标 | 逐项核对 Cursor 的价格档位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱、版本与来源日期（D04-deepen-029） · 记录 D04-deepen-029 |
| 适用版本/核验日期 | 2026-12 当前稳定版；核验日期：2026-12-16；核验日期：2026-12-16 · 记录 D04-deepen-029 |

## 具体事实（10 项）（D04-deepen-029）

- **事实 1：** 工具身份：Cursor 属于AI 编辑器（VS Code 分支），厂商 Cursor / Anysphere，适用版本 2026-12 当前稳定版（D04-deepen-029）（补充：见「深化：在锂电池充电与保护任务中核验 Cursor 的hooks 自定义命令与门禁实战——团队准入评分卡」）
- **事实 2：** 计费事实：Hobby 免费；Pro 约 20 美元/月、Pro+ 约 60 美元/月、Ultra 约 200 美元/月，Business 约 40 美元/用户/月，按席位与用量额度计费…（D04-deepen-029）（补充：见「深化：在锂电池充电与保护任务中核验 Cursor 的hooks 自定义命令与门禁实战——团队准入评分卡」）
- **事实 3：** 许可事实：编辑器客户端为专有商业软件；基于 VS Code 开源生态并遵守其许可证与扩展市场条款（D04-deepen-029）（补充：见「深化：在锂电池充电与保护任务中核验 Cursor 的hooks 自定义命令与门禁实战——团队准入评分卡」）
- **事实 4：** 数据条款：Privacy Mode 开启时承诺代码不用于训练并短期留存后删除；团队/企业版有零数据保留与审计控制，具体以隐私政策与设置页为准（D04-deepen-029）（补充：见「深化：在锂电池充电与保护任务中核验 Cursor 的hooks 自定义命令与门禁实战——团队准入评分卡」）
- **事实 5：** 上下文限制：上下文来自代码库索引、打开文件、@ 引用与 Rules；Agent 对话上下文受模型窗口限制，长任务触发自动摘要（D04-deepen-029）（补充：见「深化：在锂电池充电与保护任务中核验 Cursor 的hooks 自定义命令与门禁实战——团队准入评分卡」）
- **事实 6：** 平台与模型：macOS、Linux、Windows；内置模型含 OpenAI、Anthropic、Google 等系列及自定义 API key；支持 CLI（cursor-agent…（D04-deepen-029）（补充：见「深化：在锂电池充电与保护任务中核验 Cursor 的hooks 自定义命令与门禁实战——团队准入评分卡」）
- **事实 7：** 命令示例：`Ctrl+K 内联编辑；Ctrl+L 打开 Chat；Ctrl+I 打开 Composer/Agent；Cursor CLI 用 cursor-agent "任务" 或…`（D04-deepen-029）（补充：见「深化：在锂电池充电与保护任务中核验 Cursor 的hooks 自定义命令与门禁实战——团队准入评分卡」）
- **事实 8：** 权限与沙箱：Agent 默认对命令与文件修改请求批准，可配置自动运行白名单/黑名单与受保护文件；支持 .cursorignore 与 Rules 限制范围（D04-deepen-029）（补充：见「深化：在锂电池充电与保护任务中核验 Cursor 的hooks 自定义命令与门禁实战——团队准入评分卡」）
- **事实 9：** 补充配置事实：Rules 分 Project Rules（.cursor/rules/*.mdc）、User Rules 与 Team Rules；支持 MCP、预算上限与团队用量看板；场景锂电池充电与保护：ADC 采样与阈值比较、I2C/SMBus 充电 IC 配置寄存器、CHG/FAULT 状态 GPIO；nRF52840 SAADC…（D04-deepen-029）（补充：见「深化：在锂电池充电与保护任务中核验 Cursor 的hooks 自定义命令与门禁实战——团队准入评分卡」）
- **事实 10：** 官方来源：Cursor 文档 https://docs.cursor.com/；核验日期 2026-12-16（D04-deepen-029）（补充：见「深化：在锂电池充电与保护任务中核验 Cursor 的hooks 自定义命令与门禁实战——团队准入评分卡」）

## 场景拆解与适用边界：深化：在锂电池充电与保护任务中核验…（D04-deepen-029）

「深化：在锂电池充电与保护任务中核验 Cursor 的hooks…」不假设读者已记住手册细节，因此把对象 Cursor（AI 编辑器（VS Code 分支） · Cursor /… 的关键寄存器/命令、来源版本与失败样例都写在本页。

从风险控制看，Agent 默认对命令与文件修改请求批准，可配置自动运行白名单/黑名单与受保护文件；支持…… 必须前置检查；同时要防止 Privacy Mode 开启时承诺代码不用于训练并短期留存后删除；团队……（补充：见「深化：在锂电池充电与保护任务中核验 Cursor 的hooks 自定义命令与门禁实战——团队准入评分卡」）。建议把两项写成失败注入或反例，并在 git diff --check && idf.py set-target esp32s3… 的复验记录中附上原始输出与结论（D04-deepen-029）（补充：见「深化：在锂电池充电与保护任务中核验 Cursor 的hooks 自定义命令与门禁实战——团队准入评分卡」）。

页面 D04-deepen-029 的算例只用于说明口径：本页算例（示例条件，非实测）：12 位原始码 2766/4095、Vref 3300 mV → 2229 mV；周期 3862 tick、占空比 554‰ → 比较值 2140；2262 mA 经 22 mΩ 检流 → 497 mV；输入 2562 token、输出 762 token 按 0.30/1.20 美元每百万 token 估算 \$0.001683。；涉及硬件实测值时需补充仪器型号、量程、环境与原始波形，不得把示例计算冒充台架实测（补充：见「深化：在锂电池充电与保护任务中核验 Cursor 的hooks 自定义命令与门禁实战——团队准入评分卡」）。

## 关键要点（8 条）（D04-deepen-029）

1. **范围与完成定义。** 把「深化：在锂电池充电与保护任务中核验 Cursor 的hooks…」当作一次可回滚的小工程：目标、禁止项与回滚点先写入任务卡，再启动任何命令或补丁。记录 D04-deepen-029 的对象为 Cursor（AI 编辑器（VS Code 分支） · Cursor /…，范围为 Cursor 的hooks 自定义命令与门禁实战与锂电池充电与保护项目落地。
2. **输入证据与上下文。** 整理「深化：在锂电池充电与保护任务中核验 Cursor 的hooks…」输入时区分常驻规则、任务输入与按需证据三层：常驻层放许可：编辑器客户端为专有商业软件；基于 VS Code 开源生态并遵守其许可证与扩展市场条款。；权限：Agent 默认对命令与文件修改请求批准，可配置自动运行白名单…，按需层只给与版本：2026-12 当前稳定版；命令：Ctrl+K 内联编辑；Ctrl+L 打开 Chat；Ctrl+I 打开… 相关的片段，旧套餐截图、未标版本的二手评测、过期价格与未脱敏的固件或原理图全部排除（补充：见「深化：在锂电池充电与保护任务中核验 Cursor 的hooks 自定义命令与门禁实战——团队准入评分卡」）。本页输入标识 tool-06-hooks-gates-team-admission，来源锚点 Cursor 文档，禁止噪声旧套餐截图、未标版本的二手评测、过期价格与未脱敏的固件或原理图。
3. **事实参数与口径。** 「深化：在锂电池充电与保护任务中核验 Cursor 的hooks…」涉及的核心事实包括版本：2026-12 当前稳定版；命令：Ctrl+K 内联编辑；Ctrl+L 打开 Chat；Ctrl+I 打开… 与许可：编辑器客户端为专有商业软件；基于 VS Code 开源生态并遵守其许可证与扩展市场条款。；权限：Agent 默认对命令与文件修改请求批准，可配置自动运行白名单…；引用官方手册时保留版本、章节、URL 与核验日期 2026-12-16，无法核验的标为待上板/待手册核对（补充：见「深化：在锂电池充电与保护任务中核验 Cursor 的hooks 自定义命令与门禁实战——团队准入评分卡」）。核验口径 D04-deepen-029：参数版本：2026-12 当前稳定版；命令：Ctrl+K 内联编辑；Ctrl+L 打开 Chat；Ctrl+I 打开…；手册依据 2026-12 当前稳定版；核验日期：2026-12-16。
4. **执行步骤与复现。** 落地「深化：在锂电池充电与保护任务中核验 Cursor 的hooks…」的步骤是预检 → 最小改动 → `git diff --check && idf.py set-target esp32s3…` 验证 → 归档证据；`Ctrl+K 内联编辑` 用来确认工作区干净与基线可复现，单步只改一个变量。步骤记录 D04-deepen-029：基线命令 Ctrl+K 内联编辑，验证命令 git diff --check && idf.py set-target esp32s3…。
5. **验证方法与通过标准。** 验收时先核对版本与基线，再复跑 `git diff --check && idf.py set-target esp32s3…`：证据需包含 Cursor 事实卡九项字段（价格/许可/数据/限制/平台/命令/权限/版本/来源）落表并可复核（D04-deepen-029）、失败日志原文与结论；无法自动验证的部分写明人工步骤、检查人与日期（补充：见「深化：在锂电池充电与保护任务中核验 Cursor 的hooks 自定义命令与门禁实战——团队准入评分卡」）。通过标准（D04-deepen-029）：逐项核对 Cursor 的价格档位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱、版本与来源日期…；证据形态官方文档访问记录、版本命令输出、配置/权限片段、外部任务验收日志（D04-deepen-029）（补充：见「深化：在锂电池充电与保护任务中核验 Cursor 的hooks 自定义命令与门禁实战——团队准入评分卡」）。
6. **失败模式与纠偏。** 反例排查从 Privacy Mode 开启时承诺代码不用于训练并短期留存后删除；团队…… 开始：若只保留成功日志、删测试或关闭警告换取“变绿”，立即恢复现场并回到 Cursor 文档核对版本（补充：见「深化：在锂电池充电与保护任务中核验 Cursor 的hooks 自定义命令与门禁实战——团队准入评分卡」）。反例记录（D04-deepen-029）：Agent 默认对命令与文件修改请求批准，可配置自动运行白名单/黑名单与受保护文件；支持……；次级风险 Privacy Mode 开启时承诺代码不用于训练并短期留存后删除；团队……（补充：见「深化：在锂电池充电与保护任务中核验 Cursor 的hooks 自定义命令与门禁实战——团队准入评分卡」）。
7. **权限数据与成本边界。** 数据侧注意：Privacy Mode 开启时承诺代码不用于训练并短期留存后删除；团队/企业版有零数据保留与审计控制……；规则文件、提示词、提交信息与日志中不得出现密钥、令牌、未脱敏客户资料或整段固件镜像（补充：见「深化：在锂电池充电与保护任务中核验 Cursor 的hooks 自定义命令与门禁实战——团队准入评分卡」）。边界记录（D04-deepen-029）：Privacy Mode 开启时承诺代码不用于训练并短期留存后删除；团队/企业版有零数据保留与审计控制……；成本口径计费口径：Hobby 免费；Pro 约 20 美元/月、Pro+ 约 60 美元…；按任务记录调用量…（补充：见「深化：在锂电池充电与保护任务中核验 Cursor 的hooks 自定义命令与门禁实战——团队准入评分卡」）。
8. **归档复查与迁移。** 把官方文档访问记录、版本命令输出、配置/权限片段、外部任务验收日志（D04-deepen-029） 归档到约定目录，字段含命令、版本、日期、结论与遗留项；下次任务开始前先读上次记录避免重复踩坑（补充：见「深化：在锂电池充电与保护任务中核验 Cursor 的hooks 自定义命令与门禁实战——团队准入评分卡」）。复查安排（D04-deepen-029）：下次重跑 git diff --check && idf.py set-target esp32s3… 并更新 2026-12 当前稳定版；核验日期：2026-12-16（补充：见「深化：在锂电池充电与保护任务中核验 Cursor 的hooks 自定义命令与门禁实战——团队准入评分卡」）。

### hooks 自定义命令与门禁实战实操示例：Cursor（D04-deepen-029）

```bash
# 记录 D04-deepen-029｜工具：Cursor｜适用版本：2026-12 当前稳定版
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

### 选型判定矩阵（D04-deepen-029）

| 维度 | 「深化：在锂电池充电与保护任务中核验 Cursor…」核对内容 | 证据形式 |
| --- | --- | --- |
| 对象与版本 | Cursor（AI 编辑器（VS Code 分支） · Cursor / Anysphere） | 适用版本 2026-12 当前稳定版；记录 D04-deepen-029 |
| 权限与审批 | Agent 默认对命令与文件修改请求批准，可配置自动运行白名单/黑名单与受保护文件；支持 .cursorignore 与… | 审批/配置/日志证据 |
| 成本与配额 | Hobby 免费；Pro 约 20 美元/月、Pro+ 约 60 美元/月、Ultra 约 200 美元/月… | 账单或配额面板 + 人工工时 |
| 数据与合规 | Privacy Mode 开启时承诺代码不用于训练并短期留存后删除；团队/企业版有零数据保留与审计控制… | 隐私条款/DPA/脱敏清单 |
| 退出与迁移 | 导出规则与命令，保留替代工具复跑路径（深化：在锂电池充电与保护任务中核验…） | 迁移清单与回滚提交 |

## 核对矩阵：深化：在锂电池充电与保护任务中核验…（D04-deepen-029）

| 检查维度 | 「深化：在锂电池充电与保护任务中核验 Cursor…」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D04-deepen-029） |
| 事实来源 | 是否标注 Cursor 文档版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D04-deepen-029） |
| 执行复现 | `git diff --check && idf.py set-target esp32s3…` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D04-deepen-029） |
| 风险样例 | 是否覆盖 Agent 默认对命令与文件修改请求批准，可配置自动运行白名单… | 反例、日志或测试用例 | 记录 D04-deepen-029 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D04-deepen-029 |

## 反例与修正（D04-deepen-029）

1. **误区（D04-deepen-029）：** 在「深化：在锂电池充电与保护任务中核验 Cursor 的hooks…」中把「团队准入评分卡：对象 Cursor 的hooks 自定义命令与门禁实战…」当口号，没有写成可执行验收标准（D04-deepen-029）；**纠正：** 改写为运行 `git diff --check && idf.py set-target esp32s3 &&…` 并通过逐项核对 Cursor 的价格档位、许可、数据条款、上下文限制、平台模型、命令…，留档输出与未覆盖边界。
2. **误区（D04-deepen-029）：** 处理「深化：在锂电池充电与保护任务中核验 Cursor 的hooks…」时忽略 Agent 默认对命令与文件修改请求批准，可配置自动运行白名单… 的触发条件，只按顺利路径测试（D04-deepen-029）；**纠正：** 为 D04-deepen-029 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D04-deepen-029）：** 撰写「深化：在锂电池充电与保护任务中核验 Cursor 的hooks…」时引用未标版本的二手资料或模型自造参数，替代 Cursor 文档（D04-deepen-029）；**纠正：** 回到 D04-deepen-029 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对。
4. **误区（D04-deepen-029）：** 推进「深化：在锂电池充电与保护任务中核验 Cursor 的hooks…」时放任范围扩张、密钥进入上下文或无关文件被改写（D04-deepen-029）；**纠正：** 对 D04-deepen-029 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D04-deepen-029）：** 交付「深化：在锂电池充电与保护任务中核验 Cursor 的hooks…」时只记录成功结果，不保存失败尝试、耗时与成本口径（D04-deepen-029）；**纠正：** 为 D04-deepen-029 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 验收核对表（D04-deepen-029）

- [ ] 已写明「深化：在锂电池充电与保护任务中核验 Cursor 的hooks…」的范围、禁止项与完成定义（D04-deepen-029）
- [ ] 已核对 Cursor 文档的版本/章节并记录核验日期 2026-12-16（D04-deepen-029）（补充：见「深化：在锂电池充电与保护任务中核验 Cursor 的hooks 自定义命令与门禁实战——团队准入评分卡」）
- [ ] 已确认关键参数版本：2026-12 当前稳定版；命令：Ctrl+K 内联编辑；Ctrl+L 打开… 与 Cursor（AI 编辑器（VS Code 分支） ·… 实际版本一致（D04-deepen-029）（补充：见「深化：在锂电池充电与保护任务中核验 Cursor 的hooks 自定义命令与门禁实战——团队准入评分卡」）
- [ ] 已运行 `git diff --check && idf.py set-target esp32s3 &&…` 并保存输出、退出码或波形/日志证据（D04-deepen-029）（补充：见「深化：在锂电池充电与保护任务中核验 Cursor 的hooks 自定义命令与门禁实战——团队准入评分卡」）
- [ ] 已为 Agent 默认对命令与文件修改请求批准，可配置自动运行白名单… 准备失败注入或反例检查（D04-deepen-029）（补充：见「深化：在锂电池充电与保护任务中核验 Cursor 的hooks 自定义命令与门禁实战——团队准入评分卡」）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D04-deepen-029）（补充：见「深化：在锂电池充电与保护任务中核验 Cursor 的hooks 自定义命令与门禁实战——团队准入评分卡」）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D04-deepen-029）（补充：见「深化：在锂电池充电与保护任务中核验 Cursor 的hooks 自定义命令与门禁实战——团队准入评分卡」）
- [ ] 已将本页与相关页面互链并在团队模板/记录中归档（D04-deepen-029）（补充：见「深化：在锂电池充电与保护任务中核验 Cursor 的hooks 自定义命令与门禁实战——团队准入评分卡」）

## 延伸阅读（D04-deepen-029）

- 基础页：[r04-029-tool-06-hooks-gates.md](r04-029-tool-06-hooks-gates.md)
- 同模块关联：[r04-deepen-005-tool-01-team-cost-team-admission.md](r04-deepen-005-tool-01-team-cost-team-admission.md)（补充：见「深化：在锂电池充电与保护任务中核验 Cursor 的hooks 自定义命令与门禁实战——团队准入评分卡」）
- 跨模块阅读 D07：[r04-001-diff-review-checklist.md](../d07-ai-code-review/r04-001-diff-review-checklist.md)（补充：见「深化：在锂电池充电与保护任务中核验 Cursor 的hooks 自定义命令与门禁实战——团队准入评分卡」）
- 专栏入口：[index.mdx](../index.mdx)（补充：见「深化：在锂电池充电与保护任务中核验 Cursor 的hooks 自定义命令与门禁实战——团队准入评分卡」）

## 来源与核验日期（D04-deepen-029）

以下来源用于「深化：在锂电池充电与保护任务中核验 Cursor…」口径核对（记录 D04-deepen-029），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- Cursor 文档：[https://docs.cursor.com/](https://docs.cursor.com/)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-deepen-029）（补充：见「深化：在锂电池充电与保护任务中核验 Cursor 的hooks 自定义命令与门禁实战——团队准入评分卡」）
- Cursor 定价：[https://cursor.com/pricing](https://cursor.com/pricing)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-deepen-029）（补充：见「深化：在锂电池充电与保护任务中核验 Cursor 的hooks 自定义命令与门禁实战——团队准入评分卡」）
- Model Context Protocol 规范：[https://modelcontextprotocol.io/specification](https://modelcontextprotocol.io/specification)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-deepen-029）（补充：见「深化：在锂电池充电与保护任务中核验 Cursor 的hooks 自定义命令与门禁实战——团队准入评分卡」）
- Claude Code 文档：[https://docs.anthropic.com/en/docs/claude-code/overview](https://docs.anthropic.com/en/docs/claude-code/overview)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-deepen-029）（补充：见「深化：在锂电池充电与保护任务中核验 Cursor 的hooks 自定义命令与门禁实战——团队准入评分卡」）

---

**上一篇**：[Cursor 配置实录：非交互批量与多文件补丁实战（Buck 电源树）——跨工具同任务对照](./r04-deepen-028-tool-06-noninteractive-multifile-same-task-diff.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[Cursor 团队策略成本与退出实战拆分与验收：电量计均衡案例——配置优先级冲突排查](./r04-deepen-030-tool-06-team-cost-config-conflict.md)
