---
title: "在锂电池充电与保护任务中核验 Claude Code 的hooks 自定义命令与门禁实战"
description: "围绕 Claude Code 的hooks 自定义命令与门禁实战（工具调用前后检查、危险命令拦截、测试与密钥扫描）：真实版本配置、命令、权限边界、沙箱、失败回退与可复现验证，服务锂电池充电与保护任务（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d04", "编辑器与 CLI 代理实战", "工具事实卡", "battery-charge"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
fact_card: true
sources:
  - "Claude Code 文档 · https://docs.anthropic.com/en/docs/claude-code/overview · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Anthropic 定价 · https://www.anthropic.com/pricing · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Model Context Protocol 规范 · https://modelcontextprotocol.io/specification · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# 在锂电池充电与保护任务中核验 Claude Code 的hooks 自定义命令与门禁实战

这是一页可以照着执行的「在锂电池充电与保护任务中核验 Claude Code 的hooks 自定义命令与门禁实战」记录：先看事实锚点与边界，再运行示例，最后用检查清单逐项签字。本页记录 D04-new-004：验收命令 `git diff --check && idf.py set-target esp32s3 && idf.py build`，通过标准为「逐项核对 Claude Code 的价格档位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱…」，核验日期 2026-12-16。

## 事实速查表：在锂电池充电与保护任务中核验…（D04-new-004）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | Claude Code（终端编码代理 / IDE 插件 · Anthropic） · 记录 D04-new-004 |
| 主题焦点 | 围绕 Claude Code 的hooks 自定义命令与门禁实战（工具调用前后检查、危险命令拦截、测试与密钥扫描）：真实版本配置、命令、权限边界、沙箱、失败回退与可复现验证，服务锂电池充电与保护任务 · 记录 D04-new-004 |
| 关键参数/锚点 | 版本：2026-12 当前稳定 CLI 与模型系列；命令：claude --version；claude -p "任务"；claude --permission-mode plan；/init 生成…；计费口径：订阅与 API 按量并存… · 记录 D04-new-004 |
| 寄存器/事实/环境 | 许可：专有商业软件（Anthropic 服务条款），CLI 通过 npm 包 @anthropic-ai…；权限：默认逐次询问工具调用；--permission-mode plan 只读规划；settings.json…；上下文：上下文取决于所选 Claude 模型窗口（以模型文档为准）；/context 查看占用，… · 记录 D04-new-004 |
| 主验证命令 | `git diff --check && idf.py set-target esp32s3 && idf.py build` · 记录 D04-new-004 |
| 验收指标 | 逐项核对 Claude Code 的价格档位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱、版本与来源日期（D04-new-004） · 记录 D04-new-004 |
| 适用版本/核验日期 | 2026-12 当前稳定 CLI 与模型系列；核验日期：2026-12-16；核验日期：2026-12-16 · 记录 D04-new-004 |

## 本页事实清单（D04-new-004）

- **事实 1：** 工具身份：Claude Code 属于终端编码代理 / IDE 插件，厂商 Anthropic，适用版本 2026-12 当前稳定 CLI 与模型系列（D04-new-004）（补充：见「在锂电池充电与保护任务中核验 Claude Code 的hooks 自定义命令与门禁实战」）
- **事实 2：** 计费事实：订阅与 API 按量并存：Claude Pro 约 20 美元/月、Max 100/200 美元/月档，Team/Enterprise 按席位；API 按每百万输入/输出 token…（D04-new-004）（补充：见「在锂电池充电与保护任务中核验 Claude Code 的hooks 自定义命令与门禁实战」）
- **事实 3：** 许可事实：专有商业软件（Anthropic 服务条款），CLI 通过 npm 包 @anthropic-ai/claude-code 分发，非开源（D04-new-004）（补充：见「在锂电池充电与保护任务中核验 Claude Code 的hooks 自定义命令与门禁实战」）
- **事实 4：** 数据条款：订阅与 API 的留存/训练规则依 Anthropic Privacy Policy、Commercial Terms 与账户设置；企业需签 DPA 并限制未授权代码外发（D04-new-004）（补充：见「在锂电池充电与保护任务中核验 Claude Code 的hooks 自定义命令与门禁实战」）
- **事实 5：** 上下文限制：上下文取决于所选 Claude 模型窗口（以模型文档为准）；/context 查看占用，/compact 压缩，工具输出与对话共享窗口（D04-new-004）（补充：见「在锂电池充电与保护任务中核验 Claude Code 的hooks 自定义命令与门禁实战」）
- **事实 6：** 平台与模型：macOS、Linux、Windows（WSL 支持）；模型可走 Anthropic API、Amazon Bedrock、Google Vertex AI；VS Code…（D04-new-004）（补充：见「在锂电池充电与保护任务中核验 Claude Code 的hooks 自定义命令与门禁实战」）
- **事实 7：** 命令示例：`claude --version；claude -p "任务"；claude --permission-mode plan；/init 生成 CLAUDE.md；/compact…`（D04-new-004）（补充：见「在锂电池充电与保护任务中核验 Claude Code 的hooks 自定义命令与门禁实战」）
- **事实 8：** 权限与沙箱：默认逐次询问工具调用；--permission-mode plan 只读规划；settings.json permissions 支持白名单/拒绝规则，hooks 可拦截工具调用…（D04-new-004）（补充：见「在锂电池充电与保护任务中核验 Claude Code 的hooks 自定义命令与门禁实战」）
- **事实 9：** 补充配置事实：规则文件 CLAUDE.md 支持根目录与子目录；.claude/settings.json 配置 permissions、env、hooks，hooks 事件含 PreToolUse…；场景锂电池充电与保护：ADC 采样与阈值比较、I2C/SMBus 充电 IC 配置寄存器、CHG/FAULT 状态 GPIO；nRF52840 SAADC…（D04-new-004）（补充：见「在锂电池充电与保护任务中核验 Claude Code 的hooks 自定义命令与门禁实战」）
- **事实 10：** 官方来源：Claude Code 文档 https://docs.anthropic.com/en/docs/claude-code/overview；核验日期 2026-12-16（D04-new-004）（补充：见「在锂电池充电与保护任务中核验 Claude Code 的hooks 自定义命令与门禁实战」）

## 场景拆解与适用边界：在锂电池充电与保护任务中核验…（D04-new-004）

「在锂电池充电与保护任务中核验 Claude Code 的hooks 自定义命令与门禁实战」的讨论对象是 Claude Code（终端编码代理 / IDE 插件 · Anthropic），验收锚点为 `git diff --check && idf.py set-target esp32s3…`；本文把操作顺序、事实来源与反例放在同一页便于复核。

本页 tool-01-hooks-gates 强调证据层级：编译通过不等于测试通过，主机模型通过也不等于上板通过；涉及围绕 Claude Code 的hooks 自定义命令与门禁实战（工具调用前后检查… 的寄存器、时序或电气参数必须回到 Claude Code 文档核对并标注验证方式（D04-new-004）。

对 tool-01-hooks-gates 的后续维护：关注 Claude Code 文档的版本更新与条款变化，定期检查默认逐次询问工具调用；--permission-mode plan 只读规划… 相关反例是否仍能复现；若工具、模型或芯片变更，先更新本页事实表与来源日期，再同步模板（D04-new-004）。

## 实践要点速览（D04-new-004）

1. **范围与完成定义。** 在「在锂电池充电与保护任务中核验 Claude Code 的hooks 自定义命令与门禁实战」开始前固定范围：对象是 Claude Code（终端编码代理 / IDE 插件 · Anthropic），验收以「逐项核对 Claude Code 的价格档位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱、版本与来源日期…」为唯一完成定义，超出部分记录到后续清单。记录 D04-new-004 的对象为 Claude Code（终端编码代理 / IDE 插件 · Anthropic），范围为 Claude Code 的hooks 自定义命令与门禁实战与锂电池充电与保护项目落地。
2. **输入证据与上下文。** 整理「在锂电池充电与保护任务中核验 Claude Code 的hooks 自定义命令与门禁实战」输入时区分常驻规则、任务输入与按需证据三层：常驻层放许可：专有商业软件（Anthropic 服务条款），CLI 通过 npm 包 @anthropic-ai…；权限：默认逐次询问工具调用…，按需层只给与版本：2026-12 当前稳定 CLI 与模型系列；命令：claude --version；claude -p "任务"… 相关的片段，旧套餐截图、未标版本的二手评测、过期价格与未脱敏的固件或原理图全部排除。本页输入标识 tool-01-hooks-gates，来源锚点 Claude Code 文档，禁止噪声旧套餐截图、未标版本的二手评测、过期价格与未脱敏的固件或原理图。
3. **事实参数与口径。** 事实层先锁定版本前提（2026-12 当前稳定 CLI 与模型系列；核验日期：2026-12-16），再引用许可：专有商业软件（Anthropic 服务条款），CLI 通过 npm 包 @anthropic-ai…；权限：默认逐次询问工具调用… 与版本：2026-12 当前稳定 CLI 与模型系列；命令：claude --version；claude -p "任务"…；旧文章与当前官方文档冲突时以当前官方文档和可复现实验为准（补充：见「在锂电池充电与保护任务中核验 Claude Code 的hooks 自定义命令与门禁实战」）。核验口径 D04-new-004：参数版本：2026-12 当前稳定 CLI 与模型系列；命令：claude --version；claude -p "任务"…；手册依据 2026-12 当前稳定 CLI 与模型系列；核验日期：2026-12-16。
4. **执行步骤与复现。** 把复现命令写成脚本并固定顺序：`claude --version` 采集基线，修改后执行 `git diff --check && idf.py set-target esp32s3…` 比较修复前后输出，失败则回退到上一可复现点（补充：见「在锂电池充电与保护任务中核验 Claude Code 的hooks 自定义命令与门禁实战」）。步骤记录 D04-new-004：基线命令 claude --version，验证命令 git diff --check && idf.py set-target esp32s3…。
5. **验证方法与通过标准。** 「在锂电池充电与保护任务中核验 Claude Code 的hooks 自定义命令与门禁实战」的通过标准不是“能跑”，而是逐项核对 Claude Code 的价格档位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱、版本与来源日期… 可重复复现；涉及硬件时明确区分主机模型验证与上板验证，不得混写。通过标准（D04-new-004）：逐项核对 Claude Code 的价格档位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱、版本与来源日期…；证据形态官方文档访问记录、版本命令输出、配置/权限片段、外部任务验收日志（D04-new-004）（补充：见「在锂电池充电与保护任务中核验 Claude Code 的hooks 自定义命令与门禁实战」）。
6. **失败模式与纠偏。** 「在锂电池充电与保护任务中核验 Claude Code 的hooks 自定义命令与门禁实战」的风险清单至少包含默认逐次询问工具调用；--permission-mode plan 只读规划…；纠正方式是在最小复现中复现该风险、修复后补回归断言并保留失败日志。反例记录（D04-new-004）：默认逐次询问工具调用；--permission-mode plan 只读规划…；次级风险订阅与 API 的留存/训练规则依 Anthropic Privacy Policy……（补充：见「在锂电池充电与保护任务中核验 Claude Code 的hooks 自定义命令与门禁实战」）。
7. **权限数据与成本边界。** 成本口径按计费口径：订阅与 API 按量并存：Claude Pro 约 20 美元/月…；按任务记录调用量、返工与人工复核工时… 记录；调用量或工时超限时先压缩上下文、缩小任务或切换更小模型，而不是无上限重试（补充：见「在锂电池充电与保护任务中核验 Claude Code 的hooks 自定义命令与门禁实战」）。边界记录（D04-new-004）：订阅与 API 的留存/训练规则依 Anthropic Privacy Policy、Commercial……；成本口径计费口径：订阅与 API 按量并存：Claude Pro 约 20 美元/月…；按任务记录调用量、返工与人工复核工时…（补充：见「在锂电池充电与保护任务中核验 Claude Code 的hooks 自定义命令与门禁实战」）。
8. **归档复查与迁移。** 跨芯片、SDK、模型或工具版本迁移前，重跑 `git diff --check && idf.py set-target esp32s3…` 与关键边界样例，确认 Claude Code 事实卡九项字段（价格/许可/数据/限制/平台/命令/权限/版本/来源）落表并可复核… 未退化后再切换并保留回滚路径（补充：见「在锂电池充电与保护任务中核验 Claude Code 的hooks 自定义命令与门禁实战」）。复查安排（D04-new-004）：下次重跑 git diff --check && idf.py set-target esp32s3… 并更新 2026-12 当前稳定 CLI 与模型系列；核验日期：2026-12-16（补充：见「在锂电池充电与保护任务中核验 Claude Code 的hooks 自定义命令与门禁实战」）。

### hooks 自定义命令与门禁实战实操示例：Claude Code（D04-new-004）

```bash
# 记录 D04-new-004｜工具：Claude Code｜适用版本：2026-12 当前稳定 CLI 与模型系列
# 1) 核对版本与 hooks/自定义命令入口
claude --version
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
# 3) 记录角色/权限事实：默认逐次询问工具调用；--permission-mode plan 只读规划；settings.json permissions 支持白名单/拒绝规则，hooks 可拦截工具调用…
# 官方来源：https://docs.anthropic.com/en/docs/claude-code/overview（核验日期 2026-12-16）
```

### 选型判定矩阵（D04-new-004）

| 维度 | 「在锂电池充电与保护任务中核验 Claude…」核对内容 | 证据形式 |
| --- | --- | --- |
| 对象与版本 | Claude Code（终端编码代理 / IDE 插件 · Anthropic） | 适用版本 2026-12 当前稳定 CLI 与模型系列；记录 D04-new-004 |
| 权限与审批 | 默认逐次询问工具调用；--permission-mode plan 只读规划；settings.json… | 审批/配置/日志证据 |
| 成本与配额 | 订阅与 API 按量并存：Claude Pro 约 20 美元/月、Max 100/200 美元/月档，Team… | 账单或配额面板 + 人工工时 |
| 数据与合规 | 订阅与 API 的留存/训练规则依 Anthropic Privacy Policy、Commercial Terms… | 隐私条款/DPA/脱敏清单 |
| 退出与迁移 | 导出规则与命令，保留替代工具复跑路径（在锂电池充电与保护任务中核验 Claude…） | 迁移清单与回滚提交 |

## 证据与判定表：在锂电池充电与保护任务中核验…（D04-new-004）

| 检查维度 | 「在锂电池充电与保护任务中核验 Claude Code…」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D04-new-004） |
| 事实来源 | 是否标注 Claude Code 文档版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D04-new-004） |
| 执行复现 | `git diff --check && idf.py set-target esp32s3…` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D04-new-004） |
| 风险样例 | 是否覆盖默认逐次询问工具调用；--permission-mode plan… | 反例、日志或测试用例 | 记录 D04-new-004 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D04-new-004 |

## 反例与修正（D04-new-004）

1. **误区（D04-new-004）：** 在「在锂电池充电与保护任务中核验 Claude Code…」中把「围绕 Claude Code 的hooks 自定义命令与门禁实战…」当口号，没有写成可执行验收标准（D04-new-004）；**纠正：** 改写为运行 `git diff --check && idf.py set-target esp32s3 &&…` 并通过逐项核对 Claude Code 的价格档位、许可、数据条款、上下文限制、平台模型…，留档输出与未覆盖边界。
2. **误区（D04-new-004）：** 处理「在锂电池充电与保护任务中核验 Claude Code…」时忽略默认逐次询问工具调用；--permission-mode… 的触发条件，只按顺利路径测试（D04-new-004）；**纠正：** 为 D04-new-004 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D04-new-004）：** 撰写「在锂电池充电与保护任务中核验 Claude Code…」时引用未标版本的二手资料或模型自造参数，替代 Claude Code 文档（D04-new-004）；**纠正：** 回到 D04-new-004 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对。
4. **误区（D04-new-004）：** 推进「在锂电池充电与保护任务中核验 Claude Code…」时放任范围扩张、密钥进入上下文或无关文件被改写（D04-new-004）；**纠正：** 对 D04-new-004 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D04-new-004）：** 交付「在锂电池充电与保护任务中核验 Claude Code…」时只记录成功结果，不保存失败尝试、耗时与成本口径（D04-new-004）；**纠正：** 为 D04-new-004 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 交付前自查（D04-new-004）

- [ ] 已写明「在锂电池充电与保护任务中核验 Claude Code 的hooks…」的范围、禁止项与完成定义（D04-new-004）
- [ ] 已核对 Claude Code 文档的版本/章节并记录核验日期 2026-12-16（D04-new-004）（补充：见「在锂电池充电与保护任务中核验 Claude Code 的hooks 自定义命令与门禁实战」）
- [ ] 已确认关键参数版本：2026-12 当前稳定 CLI 与模型系列；命令：claude… 与 Claude Code（终端编码代理 / IDE 插件 ·… 实际版本一致（D04-new-004）（补充：见「在锂电池充电与保护任务中核验 Claude Code 的hooks 自定义命令与门禁实战」）
- [ ] 已运行 `git diff --check && idf.py set-target esp32s3 &&…` 并保存输出、退出码或波形/日志证据（D04-new-004）（补充：见「在锂电池充电与保护任务中核验 Claude Code 的hooks 自定义命令与门禁实战」）
- [ ] 已为默认逐次询问工具调用；--permission-mode… 准备失败注入或反例检查（D04-new-004）（补充：见「在锂电池充电与保护任务中核验 Claude Code 的hooks 自定义命令与门禁实战」）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D04-new-004）（补充：见「在锂电池充电与保护任务中核验 Claude Code 的hooks 自定义命令与门禁实战」）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D04-new-004）（补充：见「在锂电池充电与保护任务中核验 Claude Code 的hooks 自定义命令与门禁实战」）
- [ ] 已将本页与相关页面互链并在团队模板/记录中归档（D04-new-004）（补充：见「在锂电池充电与保护任务中核验 Claude Code 的hooks 自定义命令与门禁实战」）

## 相关页面（D04-new-004）

- 配套深化页：[r04-deepen-004-tool-01-hooks-gates-same-task-diff.md](r04-deepen-004-tool-01-hooks-gates-same-task-diff.md)
- 同模块关联：[r04-048-tool-10-noninteractive-multifile.md](r04-048-tool-10-noninteractive-multifile.md)（补充：见「在锂电池充电与保护任务中核验 Claude Code 的hooks 自定义命令与门禁实战」）
- 跨模块阅读 D07：[r04-001-diff-review-checklist.md](../d07-ai-code-review/r04-001-diff-review-checklist.md)（补充：见「在锂电池充电与保护任务中核验 Claude Code 的hooks 自定义命令与门禁实战」）
- 专栏入口：[index.mdx](../index.mdx)（补充：见「在锂电池充电与保护任务中核验 Claude Code 的hooks 自定义命令与门禁实战」）

## 来源与核验日期（D04-new-004）

以下来源用于「在锂电池充电与保护任务中核验 Claude Code…」口径核对（记录 D04-new-004），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- Claude Code 文档：[https://docs.anthropic.com/en/docs/claude-code/overview](https://docs.anthropic.com/en/docs/claude-code/overview)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-new-004）（补充：见「在锂电池充电与保护任务中核验 Claude Code 的hooks 自定义命令与门禁实战」）
- Anthropic 定价：[https://www.anthropic.com/pricing](https://www.anthropic.com/pricing)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-new-004）（补充：见「在锂电池充电与保护任务中核验 Claude Code 的hooks 自定义命令与门禁实战」）
- Model Context Protocol 规范：[https://modelcontextprotocol.io/specification](https://modelcontextprotocol.io/specification)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-new-004）（补充：见「在锂电池充电与保护任务中核验 Claude Code 的hooks 自定义命令与门禁实战」）

---

**上一篇**：[Claude Code 配置实录：非交互批量与多文件补丁实战（Buck 电源树）](./r04-003-tool-01-noninteractive-multifile.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[Claude Code 团队策略成本与退出实战拆分与验收：电量计均衡案例](./r04-005-tool-01-team-cost.md)
