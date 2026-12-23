---
title: "深化：权限审批与沙箱实战手册：Cursor × PWM 死区与互补输出——成本耗时实测对比"
description: "成本耗时实测对比：对象 Cursor 的权限审批与沙箱实战，补权限实测、失败回退、成本耗时与选型清单（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d04", "编辑器与 CLI 代理实战", "工具事实卡", "pwm-deadtime"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
base_page: "d04-editor-cli-agents/r04-027-tool-06-permission-sandbox.md"
fact_card: true
sources:
  - "Cursor 文档 · https://docs.cursor.com/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Cursor 定价 · https://cursor.com/pricing · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Model Context Protocol 规范 · https://modelcontextprotocol.io/specification · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Claude Code 文档 · https://docs.anthropic.com/en/docs/claude-code/overview · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# 权限审批与沙箱实战手册：Cursor × PWM 死区与互补输出——成本耗时实测对比

本页从工程落地角度拆解「深化：权限审批与沙箱实战手册：Cursor × PWM 死区与互补输出——成本耗时实测对比」，把「成本耗时实测对比：对象 Cursor 的权限审批与沙箱实战，补权限实测、失败回退、成本耗时与选型清单」转成可执行的输入、动作、产物与证据，覆盖 Cursor（AI 编辑器（VS Code 分支） · Cursor /…。本页记录 D04-deepen-027：验收命令 `git diff --check && idf.py set-target esp32s3 && idf.py build`，通过标准为「逐项核对 Cursor 的价格档位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱、版本与来源日期…」，核验日期 2026-12-16。

## 事实速查表：深化：权限审批与沙箱实战手册…（D04-deepen-027）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | Cursor（AI 编辑器（VS Code 分支） · Cursor / Anysphere） · 记录 D04-deepen-027 |
| 主题焦点 | 成本耗时实测对比：对象 Cursor 的权限审批与沙箱实战，补权限实测、失败回退、成本耗时与选型清单 · 记录 D04-deepen-027 |
| 关键参数/锚点 | 版本：2026-12 当前稳定版；命令：Ctrl+K 内联编辑；Ctrl+L 打开 Chat；Ctrl+I 打开 Composer/Agent；Cursor CLI 用 cursor-agent…；计费口径：Hobby 免费；Pro 约… · 记录 D04-deepen-027 |
| 寄存器/事实/环境 | 许可：编辑器客户端为专有商业软件；基于 VS Code 开源生态并遵守其许可证与扩展市场条款。；权限：Agent 默认对命令与文件修改请求批准，可配置自动运行白名单/黑名单与受保护文件；支持 .cursorignore 与…；上下文：上下文来自代码库索引、打开文件、@ 引用与 Rules；Agent 对话上下文受模型窗口限制… · 记录 D04-deepen-027 |
| 主验证命令 | `git diff --check && idf.py set-target esp32s3 && idf.py build` · 记录 D04-deepen-027 |
| 验收指标 | 逐项核对 Cursor 的价格档位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱、版本与来源日期（D04-deepen-027） · 记录 D04-deepen-027 |
| 适用版本/核验日期 | 2026-12 当前稳定版；核验日期：2026-12-16；核验日期：2026-12-16 · 记录 D04-deepen-027 |

## 本页事实清单（D04-deepen-027）

- **事实 1：** 工具身份：Cursor 属于AI 编辑器（VS Code 分支），厂商 Cursor / Anysphere，适用版本 2026-12 当前稳定版（D04-deepen-027）（补充：见「深化：权限审批与沙箱实战手册：Cursor × PWM 死区与互补输出——成本耗时实测对比」）
- **事实 2：** 计费事实：Hobby 免费；Pro 约 20 美元/月、Pro+ 约 60 美元/月、Ultra 约 200 美元/月，Business 约 40 美元/用户/月，按席位与用量额度计费…（D04-deepen-027）（补充：见「深化：权限审批与沙箱实战手册：Cursor × PWM 死区与互补输出——成本耗时实测对比」）
- **事实 3：** 许可事实：编辑器客户端为专有商业软件；基于 VS Code 开源生态并遵守其许可证与扩展市场条款（D04-deepen-027）（补充：见「深化：权限审批与沙箱实战手册：Cursor × PWM 死区与互补输出——成本耗时实测对比」）
- **事实 4：** 数据条款：Privacy Mode 开启时承诺代码不用于训练并短期留存后删除；团队/企业版有零数据保留与审计控制，具体以隐私政策与设置页为准（D04-deepen-027）（补充：见「深化：权限审批与沙箱实战手册：Cursor × PWM 死区与互补输出——成本耗时实测对比」）
- **事实 5：** 上下文限制：上下文来自代码库索引、打开文件、@ 引用与 Rules；Agent 对话上下文受模型窗口限制，长任务触发自动摘要（D04-deepen-027）（补充：见「深化：权限审批与沙箱实战手册：Cursor × PWM 死区与互补输出——成本耗时实测对比」）
- **事实 6：** 平台与模型：macOS、Linux、Windows；内置模型含 OpenAI、Anthropic、Google 等系列及自定义 API key；支持 CLI（cursor-agent…（D04-deepen-027）（补充：见「深化：权限审批与沙箱实战手册：Cursor × PWM 死区与互补输出——成本耗时实测对比」）
- **事实 7：** 命令示例：`Ctrl+K 内联编辑；Ctrl+L 打开 Chat；Ctrl+I 打开 Composer/Agent；Cursor CLI 用 cursor-agent "任务" 或…`（D04-deepen-027）（补充：见「深化：权限审批与沙箱实战手册：Cursor × PWM 死区与互补输出——成本耗时实测对比」）
- **事实 8：** 权限与沙箱：Agent 默认对命令与文件修改请求批准，可配置自动运行白名单/黑名单与受保护文件；支持 .cursorignore 与 Rules 限制范围（D04-deepen-027）（补充：见「深化：权限审批与沙箱实战手册：Cursor × PWM 死区与互补输出——成本耗时实测对比」）
- **事实 9：** 补充配置事实：Rules 分 Project Rules（.cursor/rules/*.mdc）、User Rules 与 Team Rules；支持 MCP、预算上限与团队用量看板；场景 PWM 死区与互补输出：STM32G4 TIM1_CCMR/CCER/CCR/BDTR 与 TIMx_ARR；ESP32-S3 MCPWM 死区与故障配置…（D04-deepen-027）（补充：见「深化：权限审批与沙箱实战手册：Cursor × PWM 死区与互补输出——成本耗时实测对比」）
- **事实 10：** 官方来源：Cursor 文档 https://docs.cursor.com/；核验日期 2026-12-16（D04-deepen-027）（补充：见「深化：权限审批与沙箱实战手册：Cursor × PWM 死区与互补输出——成本耗时实测对比」）

## 场景拆解与适用边界：深化：权限审批与沙箱实战手册…（D04-deepen-027）

「深化：权限审批与沙箱实战手册：Cursor × PWM 死区与互补输出——成本耗时实测对比」不假设读者已记住手册细节，因此把对象 Cursor（AI 编辑器（VS Code 分支） · Cursor /… 的关键寄存器/命令、来源版本与失败样例都写在本页。

记录 D04-deepen-027 的成本与权限边界：计费口径：Hobby 免费；Pro 约 20 美元/月、Pro+ 约 60 美元…；按任务记录调用量…；只开放完成任务必需的目录与网络端点，敏感日志先脱敏，超出预算先缩小范围而不是无限重试。

场景补充（tool-06-permission-sandbox-cost-time）：对象为 Cursor（AI 编辑器（VS Code 分支） · Cursor /…，当前核验版本与日期是 2026-12 当前稳定版；核验日期：2026-12-16。执行时只开放必要目录与工具，敏感数据先脱敏，预算按计费口径：Hobby 免费；Pro 约 20 美元/月、Pro+ 约 60 美元…；按任务记录调用量… 记录（D04-deepen-027）。

## 实践要点速览（D04-deepen-027）

1. **范围与完成定义。** 在「深化：权限审批与沙箱实战手册：Cursor × PWM 死区与互补输出——成本耗时实测对比」开始前固定范围：对象是 Cursor（AI 编辑器（VS Code 分支） · Cursor /…，验收以「逐项核对 Cursor 的价格档位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱、版本与来源日期…」为唯一完成定义，超出部分记录到后续清单。记录 D04-deepen-027 的对象为 Cursor（AI 编辑器（VS Code 分支） · Cursor /…，范围为 Cursor 的权限审批与沙箱实战与 PWM 死区与互补输出项目落地。
2. **输入证据与上下文。** 为「深化：权限审批与沙箱实战手册：Cursor × PWM 死区与互补输出——成本耗时实测对比」准备证据索引时，先列 Cursor 文档的版本/章节/日期与本地仓库路径，再把版本：2026-12 当前稳定版；命令：Ctrl+K 内联编辑；Ctrl+L 打开 Chat；Ctrl+I 打开… 作为必带事实，避免整本手册倾倒进上下文。本页输入标识 tool-06-permission-sandbox-cost-time，来源锚点 Cursor 文档，禁止噪声旧套餐截图、未标版本的二手评测、过期价格与未脱敏的固件或原理图。
3. **事实参数与口径。** 把「深化：权限审批与沙箱实战手册：Cursor × PWM 死区与互补输出——成本耗时实测对比」的易变事实（价格、版本、寄存器、API、库行为）全部标注核验日期 2026-12-16 与适用版本，禁止把某一时点信息写成永久结论。核验口径 D04-deepen-027：参数版本：2026-12 当前稳定版；命令：Ctrl+K 内联编辑；Ctrl+L 打开 Chat；Ctrl+I 打开…；手册依据 2026-12 当前稳定版；核验日期：2026-12-16。
4. **执行步骤与复现。** 落地「深化：权限审批与沙箱实战手册：Cursor × PWM 死区与互补输出——成本耗时实测对比」的步骤是预检 → 最小改动 → `git diff --check && idf.py set-target esp32s3…` 验证 → 归档证据；`Ctrl+K 内联编辑` 用来确认工作区干净与基线可复现，单步只改一个变量。步骤记录 D04-deepen-027：基线命令 Ctrl+K 内联编辑，验证命令 git diff --check && idf.py set-target esp32s3…。
5. **验证方法与通过标准。** 「深化：权限审批与沙箱实战手册：Cursor × PWM 死区与互补输出——成本耗时实测对比」的通过标准不是“能跑”，而是逐项核对 Cursor 的价格档位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱、版本与来源日期… 可重复复现；涉及硬件时明确区分主机模型验证与上板验证，不得混写。通过标准（D04-deepen-027）：逐项核对 Cursor 的价格档位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱、版本与来源日期…；证据形态官方文档访问记录、版本命令输出、配置/权限片段、外部任务验收日志（D04-deepen-027）（补充：见「深化：权限审批与沙箱实战手册：Cursor × PWM 死区与互补输出——成本耗时实测对比」）。
6. **失败模式与纠偏。** 反例排查从 Privacy Mode 开启时承诺代码不用于训练并短期留存后删除；团队…… 开始：若只保留成功日志、删测试或关闭警告换取“变绿”，立即恢复现场并回到 Cursor 文档核对版本（补充：见「深化：权限审批与沙箱实战手册：Cursor × PWM 死区与互补输出——成本耗时实测对比」）。反例记录（D04-deepen-027）：Agent 默认对命令与文件修改请求批准，可配置自动运行白名单/黑名单与受保护文件；支持……；次级风险 Privacy Mode 开启时承诺代码不用于训练并短期留存后删除；团队……（补充：见「深化：权限审批与沙箱实战手册：Cursor × PWM 死区与互补输出——成本耗时实测对比」）。
7. **权限数据与成本边界。** 权限按最小授权处理：只开放完成「深化：权限审批与沙箱实战手册：Cursor × PWM 死区与互补输出——成本耗时实测对比」所需的目录、工具与网络端点，写操作与命令执行保留审批，敏感路径与密钥不进入上下文。边界记录（D04-deepen-027）：Privacy Mode 开启时承诺代码不用于训练并短期留存后删除；团队/企业版有零数据保留与审计控制……；成本口径计费口径：Hobby 免费；Pro 约 20 美元/月、Pro+ 约 60 美元…；按任务记录调用量…（补充：见「深化：权限审批与沙箱实战手册：Cursor × PWM 死区与互补输出——成本耗时实测对比」）。
8. **归档复查与迁移。** 本页结论只适用于已核验的 2026-12 当前稳定版；核验日期：2026-12-16；升级后先做小样本回归，再更新页面事实、来源日期与相关模板（D04-deepen-027）（补充：见「深化：权限审批与沙箱实战手册：Cursor × PWM 死区与互补输出——成本耗时实测对比」）。复查安排（D04-deepen-027）：下次重跑 git diff --check && idf.py set-target esp32s3… 并更新 2026-12 当前稳定版；核验日期：2026-12-16（补充：见「深化：权限审批与沙箱实战手册：Cursor × PWM 死区与互补输出——成本耗时实测对比」）。

### 权限审批与沙箱实战实操示例：Cursor（D04-deepen-027）

```bash
# 记录 D04-deepen-027｜工具：Cursor｜适用版本：2026-12 当前稳定版
# 1) 只读确认版本与当前生效配置层级
Ctrl+K 内联编辑
# 2) 记录权限/沙箱事实：Agent 默认对命令与文件修改请求批准，可配置自动运行白名单/黑名单与受保护文件；支持 .cursorignore 与 Rules 限制范围。
# 3) 在干净临时分支核对可写目录与危险命令拦截
git switch -c r04-d04-027-perm
git status --short && git diff --stat
# 4) 保存审批与越界检查结果，再执行目标验证命令
grep -n -I -E '(sk-|ghp_|AKIA|BEGIN .*PRIVATE KEY)' -r . --exclude-dir=.git || true
git diff --check && idf.py set-target esp32s3 && idf.py build 2>&1 | tee /tmp/r04_D04-deepen-027.log
# 官方来源：https://docs.cursor.com/（核验日期 2026-12-16）
```

### 选型判定矩阵（D04-deepen-027）

| 维度 | 「深化：权限审批与沙箱实战手册：Cursor ×…」核对内容 | 证据形式 |
| --- | --- | --- |
| 对象与版本 | Cursor（AI 编辑器（VS Code 分支） · Cursor / Anysphere） | 适用版本 2026-12 当前稳定版；记录 D04-deepen-027 |
| 权限与审批 | Agent 默认对命令与文件修改请求批准，可配置自动运行白名单/黑名单与受保护文件；支持 .cursorignore 与… | 审批/配置/日志证据 |
| 成本与配额 | Hobby 免费；Pro 约 20 美元/月、Pro+ 约 60 美元/月、Ultra 约 200 美元/月… | 账单或配额面板 + 人工工时 |
| 数据与合规 | Privacy Mode 开启时承诺代码不用于训练并短期留存后删除；团队/企业版有零数据保留与审计控制… | 隐私条款/DPA/脱敏清单 |
| 退出与迁移 | 导出规则与命令，保留替代工具复跑路径（深化：权限审批与沙箱实战手册：Cursor…） | 迁移清单与回滚提交 |

## 证据与判定表：深化：权限审批与沙箱实战手册…（D04-deepen-027）

| 检查维度 | 「深化：权限审批与沙箱实战手册：Cursor × PWM…」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D04-deepen-027） |
| 事实来源 | 是否标注 Cursor 文档版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D04-deepen-027） |
| 执行复现 | `git diff --check && idf.py set-target esp32s3…` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D04-deepen-027） |
| 风险样例 | 是否覆盖 Agent 默认对命令与文件修改请求批准，可配置自动运行白名单… | 反例、日志或测试用例 | 记录 D04-deepen-027 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D04-deepen-027 |

## 反例与修正（D04-deepen-027）

1. **误区（D04-deepen-027）：** 在「深化：权限审批与沙箱实战手册：Cursor × PWM…」中把「成本耗时实测对比：对象 Cursor 的权限审批与沙箱实战，补权限实测…」当口号，没有写成可执行验收标准（D04-deepen-027）；**纠正：** 改写为运行 `git diff --check && idf.py set-target esp32s3 &&…` 并通过逐项核对 Cursor 的价格档位、许可、数据条款、上下文限制、平台模型、命令…，留档输出与未覆盖边界。
2. **误区（D04-deepen-027）：** 处理「深化：权限审批与沙箱实战手册：Cursor × PWM…」时忽略 Agent 默认对命令与文件修改请求批准，可配置自动运行白名单… 的触发条件，只按顺利路径测试（D04-deepen-027）；**纠正：** 为 D04-deepen-027 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D04-deepen-027）：** 撰写「深化：权限审批与沙箱实战手册：Cursor × PWM…」时引用未标版本的二手资料或模型自造参数，替代 Cursor 文档（D04-deepen-027）；**纠正：** 回到 D04-deepen-027 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对。
4. **误区（D04-deepen-027）：** 推进「深化：权限审批与沙箱实战手册：Cursor × PWM…」时放任范围扩张、密钥进入上下文或无关文件被改写（D04-deepen-027）；**纠正：** 对 D04-deepen-027 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D04-deepen-027）：** 交付「深化：权限审批与沙箱实战手册：Cursor × PWM…」时只记录成功结果，不保存失败尝试、耗时与成本口径（D04-deepen-027）；**纠正：** 为 D04-deepen-027 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 验收检查清单（D04-deepen-027）

- [ ] 已写明「深化：权限审批与沙箱实战手册：Cursor × PWM…」的范围、禁止项与完成定义（D04-deepen-027）
- [ ] 已核对 Cursor 文档的版本/章节并记录核验日期 2026-12-16（D04-deepen-027）（补充：见「深化：权限审批与沙箱实战手册：Cursor × PWM 死区与互补输出——成本耗时实测对比」）
- [ ] 已确认关键参数版本：2026-12 当前稳定版；命令：Ctrl+K 内联编辑；Ctrl+L 打开… 与 Cursor（AI 编辑器（VS Code 分支） ·… 实际版本一致（D04-deepen-027）（补充：见「深化：权限审批与沙箱实战手册：Cursor × PWM 死区与互补输出——成本耗时实测对比」）
- [ ] 已运行 `git diff --check && idf.py set-target esp32s3 &&…` 并保存输出、退出码或波形/日志证据（D04-deepen-027）（补充：见「深化：权限审批与沙箱实战手册：Cursor × PWM 死区与互补输出——成本耗时实测对比」）
- [ ] 已为 Agent 默认对命令与文件修改请求批准，可配置自动运行白名单… 准备失败注入或反例检查（D04-deepen-027）（补充：见「深化：权限审批与沙箱实战手册：Cursor × PWM 死区与互补输出——成本耗时实测对比」）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D04-deepen-027）（补充：见「深化：权限审批与沙箱实战手册：Cursor × PWM 死区与互补输出——成本耗时实测对比」）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D04-deepen-027）（补充：见「深化：权限审批与沙箱实战手册：Cursor × PWM 死区与互补输出——成本耗时实测对比」）
- [ ] 已将本页与相关页面互链并在团队模板/记录中归档（D04-deepen-027）（补充：见「深化：权限审批与沙箱实战手册：Cursor × PWM 死区与互补输出——成本耗时实测对比」）

## 相关页面（D04-deepen-027）

- 基础页：[r04-027-tool-06-permission-sandbox.md](r04-027-tool-06-permission-sandbox.md)
- 同模块关联：[r04-deepen-102-tool-21-permission-sandbox-config-conflict.md](r04-deepen-102-tool-21-permission-sandbox-config-conflict.md)（补充：见「深化：权限审批与沙箱实战手册：Cursor × PWM 死区与互补输出——成本耗时实测对比」）
- 跨模块阅读 D07：[r04-001-diff-review-checklist.md](../d07-ai-code-review/r04-001-diff-review-checklist.md)（补充：见「深化：权限审批与沙箱实战手册：Cursor × PWM 死区与互补输出——成本耗时实测对比」）
- 专栏入口：[index.mdx](../index.mdx)（补充：见「深化：权限审批与沙箱实战手册：Cursor × PWM 死区与互补输出——成本耗时实测对比」）

## 来源与核验日期（D04-deepen-027）

以下来源用于「深化：权限审批与沙箱实战手册：Cursor × PWM…」口径核对（记录 D04-deepen-027），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- Cursor 文档：[https://docs.cursor.com/](https://docs.cursor.com/)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-deepen-027）（补充：见「深化：权限审批与沙箱实战手册：Cursor × PWM 死区与互补输出——成本耗时实测对比」）
- Cursor 定价：[https://cursor.com/pricing](https://cursor.com/pricing)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-deepen-027）（补充：见「深化：权限审批与沙箱实战手册：Cursor × PWM 死区与互补输出——成本耗时实测对比」）
- Model Context Protocol 规范：[https://modelcontextprotocol.io/specification](https://modelcontextprotocol.io/specification)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-deepen-027）（补充：见「深化：权限审批与沙箱实战手册：Cursor × PWM 死区与互补输出——成本耗时实测对比」）
- Claude Code 文档：[https://docs.anthropic.com/en/docs/claude-code/overview](https://docs.anthropic.com/en/docs/claude-code/overview)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-deepen-027）（补充：见「深化：权限审批与沙箱实战手册：Cursor × PWM 死区与互补输出——成本耗时实测对比」）

---

**上一篇**：[Cursor 配置与规则文件实战：ADC 采样校准项目落地——失败回退与越权拦截](./r04-deepen-026-tool-06-config-rule-fail-rollback.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[Cursor 配置实录：非交互批量与多文件补丁实战（Buck 电源树）——跨工具同任务对照](./r04-deepen-028-tool-06-noninteractive-multifile-same-task-diff.md)
