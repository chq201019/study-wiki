---
title: "深化：在电机编码器与速度环任务中核验 OpenAI Codex CLI 的hooks 自定义命令与门禁实战——沙箱逃逸检查"
description: "沙箱逃逸检查：对象 OpenAI Codex CLI 的hooks 自定义命令与门禁实战，补权限实测、失败回退、成本耗时与选型清单（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d04", "编辑器与 CLI 代理实战", "工具事实卡", "motor-encoder"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
base_page: "d04-editor-cli-agents/r04-009-tool-02-hooks-gates.md"
fact_card: true
sources:
  - "Codex CLI 文档 · https://developers.openai.com/codex/cli/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "OpenAI 定价 · https://openai.com/api/pricing/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Model Context Protocol 规范 · https://modelcontextprotocol.io/specification · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Claude Code 文档 · https://docs.anthropic.com/en/docs/claude-code/overview · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# 在电机编码器与速度环任务中核验 OpenAI Codex CLI 的hooks 自定义命令与门禁实战——沙箱逃逸检查

「深化：在电机编码器与速度环任务中核验 OpenAI Codex CLI 的hooks 自定义命令与门禁实战——沙箱逃逸检查」的讨论对象是 OpenAI Codex CLI（终端编码代理 · OpenAI），验收锚点为 `git diff --check && idf.py set-target esp32s3 &&…`；本文把操作顺序、事实来源与反例放在同一页便于复核。本页记录 D04-deepen-009：验收命令 `git diff --check && idf.py set-target esp32s3 && idf.py build`，通过标准为「逐项核对 OpenAI Codex CLI 的价格档位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱…」，核验日期 2026-12-16。

## 本页信息卡：深化：在电机编码器与速度环任务中核验…（D04-deepen-009）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | OpenAI Codex CLI（终端编码代理 · OpenAI） · 记录 D04-deepen-009 |
| 主题焦点 | 沙箱逃逸检查：对象 OpenAI Codex CLI 的hooks 自定义命令与门禁实战，补权限实测、失败回退、成本耗时与选型清单 · 记录 D04-deepen-009 |
| 关键参数/锚点 | 版本：2026-12 当前稳定 CLI；命令：codex --version；codex "修复失败测试"；codex --ask-for-approval on-request；/model 切换模型…；计费口径：随 ChatGPT… · 记录 D04-deepen-009 |
| 寄存器/事实/环境 | 许可：开源 Rust 实现（Apache-2.0，仓库 LICENSE 为准），官方签名二进制与 npm 包分发…；权限：approval 模式含 suggest/auto-edit/full-auto 语义，默认在工作目录内运行沙箱；可配置…；上下文：上下文受所选 GPT/Codex 模型窗口限制；会话自动压缩长历史，… · 记录 D04-deepen-009 |
| 主验证命令 | `git diff --check && idf.py set-target esp32s3 && idf.py build` · 记录 D04-deepen-009 |
| 验收指标 | 逐项核对 OpenAI Codex CLI 的价格档位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱、版本与来源日期（D04-deepen-009） · 记录 D04-deepen-009 |
| 适用版本/核验日期 | 2026-12 当前稳定 CLI；核验日期：2026-12-16；核验日期：2026-12-16 · 记录 D04-deepen-009 |

## 可核验事实清单（10 项）（D04-deepen-009）

- **事实 1：** 工具身份：OpenAI Codex CLI 属于终端编码代理，厂商 OpenAI，适用版本 2026-12 当前稳定 CLI（D04-deepen-009）（补充：见「深化：在电机编码器与速度环任务中核验 OpenAI Codex CLI 的hooks 自定义命令与门禁实战——沙箱逃逸检查」）
- **事实 2：** 计费事实：随 ChatGPT 付费档提供额度（Plus 约 20 美元/月、Pro 约 200 美元/月、Business/Enterprise 按席位），也可用 OpenAI API key…（D04-deepen-009）（补充：见「深化：在电机编码器与速度环任务中核验 OpenAI Codex CLI 的hooks 自定义命令与门禁实战——沙箱逃逸检查」）
- **事实 3：** 许可事实：开源 Rust 实现（Apache-2.0，仓库 LICENSE 为准），官方签名二进制与 npm 包分发；模型为专有 API（D04-deepen-009）（补充：见「深化：在电机编码器与速度环任务中核验 OpenAI Codex CLI 的hooks 自定义命令与门禁实战——沙箱逃逸检查」）
- **事实 4：** 数据条款：登录 ChatGPT 账户时按 OpenAI 数据条款；API 调用默认不用于训练但受 API 数据政策与组织设置约束，企业可用零留存选项（D04-deepen-009）（补充：见「深化：在电机编码器与速度环任务中核验 OpenAI Codex CLI 的hooks 自定义命令与门禁实战——沙箱逃逸检查」）
- **事实 5：** 上下文限制：上下文受所选 GPT/Codex 模型窗口限制；会话自动压缩长历史，/status 查看 token 用量与当前配置（D04-deepen-009）（补充：见「深化：在电机编码器与速度环任务中核验 OpenAI Codex CLI 的hooks 自定义命令与门禁实战——沙箱逃逸检查」）
- **事实 6：** 平台与模型：macOS、Linux、Windows；支持订阅登录或 OPENAI_API_KEY；可在 IDE 扩展与云端 Codex 之间切换（D04-deepen-009）（补充：见「深化：在电机编码器与速度环任务中核验 OpenAI Codex CLI 的hooks 自定义命令与门禁实战——沙箱逃逸检查」）
- **事实 7：** 命令示例：`codex --version；codex "修复失败测试"；codex --ask-for-approval on-request；/model 切换模型；/status…`（D04-deepen-009）（补充：见「深化：在电机编码器与速度环任务中核验 OpenAI Codex CLI 的hooks 自定义命令与门禁实战——沙箱逃逸检查」）
- **事实 8：** 权限与沙箱：approval 模式含 suggest/auto-edit/full-auto 语义，默认在工作目录内运行沙箱；可配置 sandbox_mode 与 writable_roots…（D04-deepen-009）（补充：见「深化：在电机编码器与速度环任务中核验 OpenAI Codex CLI 的hooks 自定义命令与门禁实战——沙箱逃逸检查」）
- **事实 9：** 补充配置事实：配置位于 ~/.codex/config.toml；sandbox_mode 可选 read-only/workspace-write/danger-full-access；支持…；场景电机编码器与速度环：STM32G4 TIM2_CCMR/CCER/CNT/ARR 编码器模式；ESP32-S3 PCNT 计数与限值；RP2040 PIO…（D04-deepen-009）（补充：见「深化：在电机编码器与速度环任务中核验 OpenAI Codex CLI 的hooks 自定义命令与门禁实战——沙箱逃逸检查」）
- **事实 10：** 官方来源：Codex CLI 文档 https://developers.openai.com/codex/cli/；核验日期 2026-12-16（D04-deepen-009）（补充：见「深化：在电机编码器与速度环任务中核验 OpenAI Codex CLI 的hooks 自定义命令与门禁实战——沙箱逃逸检查」）

## 场景拆解与适用边界：深化：在电机编码器与速度环任务中核验…（D04-deepen-009）

「深化：在电机编码器与速度环任务中核验 OpenAI Codex CLI 的hooks…」面向需要交付结果的读者：读完应能说清对象 OpenAI Codex CLI（终端编码代理 · OpenAI）、关键参数版本：2026-12 当前稳定 CLI；命令：codex --version；codex "修复失败测试"；codex… 与如何证明结果正确。

交付证据应包括命令、版本、diff、失败日志与复核日期（补充：见「深化：在电机编码器与速度环任务中核验 OpenAI Codex CLI 的hooks 自定义命令与门禁实战——沙箱逃逸检查」）。对 OpenAI Codex CLI（终端编码代理 · OpenAI） 而言，特别要检查 approval 模式含 suggest/auto-edit/full-auto 语义…… 与登录 ChatGPT 账户时按 OpenAI 数据条款；API 调用默认不用于训练但受 API…… 是否已有对应检查项；无法自动验证的部分写明人工步骤与责任人（D04-deepen-009）。

场景补充（tool-02-hooks-gates-sandbox-escape）：对象为 OpenAI Codex CLI（终端编码代理 · OpenAI），当前核验版本与日期是 2026-12 当前稳定 CLI；核验日期：2026-12-16。执行时只开放必要目录与工具，敏感数据先脱敏，预算按计费口径：随 ChatGPT 付费档提供额度（Plus 约 20 美元/月、Pro…；按任务记录调用量… 记录（D04-deepen-009）（补充：见「深化：在电机编码器与速度环任务中核验 OpenAI Codex CLI 的hooks 自定义命令与门禁实战——沙箱逃逸检查」）。

## 关键结论与口径（D04-deepen-009）

1. **范围与完成定义。** 处理「深化：在电机编码器与速度环任务中核验 OpenAI Codex CLI 的hooks…」时先把完成定义落成可执行条件：逐项核对 OpenAI Codex CLI 的价格档位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱…；改动范围限定在 OpenAI Codex CLI 的hooks 自定义命令与门禁实战与电机编码器与速度环…，不顺手重构无关模块。记录 D04-deepen-009 的对象为 OpenAI Codex CLI（终端编码代理 · OpenAI），范围为 OpenAI Codex CLI 的hooks 自定义命令与门禁实战与电机编码器与速度环…。
2. **输入证据与上下文。** 为「深化：在电机编码器与速度环任务中核验 OpenAI Codex CLI 的hooks…」准备证据索引时，先列 Codex CLI 文档的版本/章节/日期与本地仓库路径，再把版本：2026-12 当前稳定 CLI；命令：codex --version；codex "修复失败测试"；codex… 作为必带事实，避免整本手册倾倒进上下文。本页输入标识 tool-02-hooks-gates-sandbox-escape，来源锚点 Codex CLI 文档，禁止噪声旧套餐截图、未标版本的二手评测、过期价格与未脱敏的固件或原理图。
3. **事实参数与口径。** 核对参数时同时记录数值、单位与测试条件：版本：2026-12 当前稳定 CLI；命令：codex --version；codex "修复失败测试"；codex…；寄存器/配置项按许可：开源 Rust 实现（Apache-2.0，仓库 LICENSE 为准），官方签名二进制与 npm 包分发…；权限：approval 模式含 suggest… 逐位确认复位值、只读属性与写 1 清除语义（补充：见「深化：在电机编码器与速度环任务中核验 OpenAI Codex CLI 的hooks 自定义命令与门禁实战——沙箱逃逸检查」）。核验口径 D04-deepen-009：参数版本：2026-12 当前稳定 CLI；命令：codex --version；codex "修复失败测试"；codex…；手册依据 2026-12 当前稳定 CLI；核验日期：2026-12-16。
4. **执行步骤与复现。** 执行按小步推进：先运行 `codex --version` 记录基线，再实施与沙箱逃逸检查：对象 OpenAI Codex CLI 的hooks 自定义命令与门禁实战… 相关的最小改动，每步运行 `git diff --check && idf.py set-target esp32s3…` 并保存退出码、输出摘要与耗时。步骤记录 D04-deepen-009：基线命令 codex --version，验证命令 git diff --check && idf.py set-target esp32s3…。
5. **验证方法与通过标准。** 「深化：在电机编码器与速度环任务中核验 OpenAI Codex CLI 的hooks…」的通过标准不是“能跑”，而是逐项核对 OpenAI Codex CLI 的价格档位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱… 可重复复现；涉及硬件时明确区分主机模型验证与上板验证，不得混写。通过标准（D04-deepen-009）：逐项核对 OpenAI Codex CLI 的价格档位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱…；证据形态官方文档访问记录、版本命令输出、配置/权限片段、外部任务验收日志（D04-deepen-009）（补充：见「深化：在电机编码器与速度环任务中核验 OpenAI Codex CLI 的hooks 自定义命令与门禁实战——沙箱逃逸检查」）。
6. **失败模式与纠偏。** 反例排查从登录 ChatGPT 账户时按 OpenAI 数据条款；API 调用默认不用于训练但受 API…… 开始：若只保留成功日志、删测试或关闭警告换取“变绿”，立即恢复现场并回到 Codex CLI 文档核对版本（补充：见「深化：在电机编码器与速度环任务中核验 OpenAI Codex CLI 的hooks 自定义命令与门禁实战——沙箱逃逸检查」）。反例记录（D04-deepen-009）：approval 模式含 suggest/auto-edit/full-auto 语义……；次级风险登录 ChatGPT 账户时按 OpenAI 数据条款；API 调用默认不用于训练但受 API……（补充：见「深化：在电机编码器与速度环任务中核验 OpenAI Codex CLI 的hooks 自定义命令与门禁实战——沙箱逃逸检查」）。
7. **权限数据与成本边界。** 成本口径按计费口径：随 ChatGPT 付费档提供额度（Plus 约 20 美元/月、Pro…；按任务记录调用量… 记录；调用量或工时超限时先压缩上下文、缩小任务或切换更小模型，而不是无上限重试（补充：见「深化：在电机编码器与速度环任务中核验 OpenAI Codex CLI 的hooks 自定义命令与门禁实战——沙箱逃逸检查」）。边界记录（D04-deepen-009）：登录 ChatGPT 账户时按 OpenAI 数据条款；API 调用默认不用于训练但受 API…；固件镜像…；成本口径计费口径：随 ChatGPT 付费档提供额度（Plus 约 20 美元/月、Pro…；按任务记录调用量…（补充：见「深化：在电机编码器与速度环任务中核验 OpenAI Codex CLI 的hooks 自定义命令与门禁实战——沙箱逃逸检查」）。
8. **归档复查与迁移。** 复盘时保留成功路径、失败尝试与返工轮数，统计人工耗时与证据完整率，用趋势而非单次印象判断改进（补充：见「深化：在电机编码器与速度环任务中核验 OpenAI Codex CLI 的hooks 自定义命令与门禁实战——沙箱逃逸检查」）。复查安排（D04-deepen-009）：下次重跑 git diff --check && idf.py set-target esp32s3… 并更新 2026-12 当前稳定 CLI；核验日期：2026-12-16（补充：见「深化：在电机编码器与速度环任务中核验 OpenAI Codex CLI 的hooks 自定义命令与门禁实战——沙箱逃逸检查」）。

### hooks 自定义命令与门禁实战实操示例：OpenAI Codex CLI（D04-deepen-009）

```bash
# 记录 D04-deepen-009｜工具：OpenAI Codex CLI｜适用版本：2026-12 当前稳定 CLI
# 1) 核对版本与 hooks/自定义命令入口
codex --version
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
# 3) 记录角色/权限事实：approval 模式含 suggest/auto-edit/full-auto 语义，默认在工作目录内运行沙箱；可配置 sandbox_mode 与 writable_roots 限制写路径…
# 官方来源：https://developers.openai.com/codex/cli/（核验日期 2026-12-16）
```

### 选型判定矩阵（D04-deepen-009）

| 维度 | 「深化：在电机编码器与速度环任务中核验…」核对内容 | 证据形式 |
| --- | --- | --- |
| 对象与版本 | OpenAI Codex CLI（终端编码代理 · OpenAI） | 适用版本 2026-12 当前稳定 CLI；记录 D04-deepen-009 |
| 权限与审批 | approval 模式含 suggest/auto-edit/full-auto 语义，默认在工作目录内运行沙箱；可配置… | 审批/配置/日志证据 |
| 成本与配额 | 随 ChatGPT 付费档提供额度（Plus 约 20 美元/月、Pro 约 200 美元/月、Business… | 账单或配额面板 + 人工工时 |
| 数据与合规 | 登录 ChatGPT 账户时按 OpenAI 数据条款；API 调用默认不用于训练但受 API 数据政策与组织设置约束… | 隐私条款/DPA/脱敏清单 |
| 退出与迁移 | 导出规则与命令，保留替代工具复跑路径（深化：在电机编码器与速度环任务中核验…） | 迁移清单与回滚提交 |

## 检查维度对照：深化：在电机编码器与速度环任务中核验…（D04-deepen-009）

| 检查维度 | 「深化：在电机编码器与速度环任务中核验 OpenAI…」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D04-deepen-009） |
| 事实来源 | 是否标注 Codex CLI 文档版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D04-deepen-009） |
| 执行复现 | `git diff --check && idf.py set-target esp32s3…` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D04-deepen-009） |
| 风险样例 | 是否覆盖 approval 模式含 suggest/auto-edit… | 反例、日志或测试用例 | 记录 D04-deepen-009 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D04-deepen-009 |

## 常见误区（D04-deepen-009）

1. **误区（D04-deepen-009）：** 在「深化：在电机编码器与速度环任务中核验 OpenAI Codex…」中把「沙箱逃逸检查：对象 OpenAI Codex CLI 的hooks…」当口号，没有写成可执行验收标准（D04-deepen-009）；**纠正：** 改写为运行 `git diff --check && idf.py set-target esp32s3 &&…` 并通过逐项核对 OpenAI Codex CLI 的价格档位、许可、数据条款、上下文限制…，留档输出与未覆盖边界。
2. **误区（D04-deepen-009）：** 处理「深化：在电机编码器与速度环任务中核验 OpenAI Codex…」时忽略 approval 模式含 suggest/auto-edit… 的触发条件，只按顺利路径测试（D04-deepen-009）；**纠正：** 为 D04-deepen-009 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D04-deepen-009）：** 撰写「深化：在电机编码器与速度环任务中核验 OpenAI Codex…」时引用未标版本的二手资料或模型自造参数，替代 Codex CLI 文档（D04-deepen-009）；**纠正：** 回到 D04-deepen-009 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对。
4. **误区（D04-deepen-009）：** 推进「深化：在电机编码器与速度环任务中核验 OpenAI Codex…」时放任范围扩张、密钥进入上下文或无关文件被改写（D04-deepen-009）；**纠正：** 对 D04-deepen-009 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D04-deepen-009）：** 交付「深化：在电机编码器与速度环任务中核验 OpenAI Codex…」时只记录成功结果，不保存失败尝试、耗时与成本口径（D04-deepen-009）；**纠正：** 为 D04-deepen-009 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 交付前自查（D04-deepen-009）

- [ ] 已写明「深化：在电机编码器与速度环任务中核验 OpenAI Codex CLI…」的范围、禁止项与完成定义（D04-deepen-009）
- [ ] 已核对 Codex CLI 文档的版本/章节并记录核验日期 2026-12-16（D04-deepen-009）（补充：见「深化：在电机编码器与速度环任务中核验 OpenAI Codex CLI 的hooks 自定义命令与门禁实战——沙箱逃逸检查」）
- [ ] 已确认关键参数版本：2026-12 当前稳定 CLI；命令：codex --version… 与 OpenAI Codex CLI（终端编码代理 ·… 实际版本一致（D04-deepen-009）（补充：见「深化：在电机编码器与速度环任务中核验 OpenAI Codex CLI 的hooks 自定义命令与门禁实战——沙箱逃逸检查」）
- [ ] 已运行 `git diff --check && idf.py set-target esp32s3 &&…` 并保存输出、退出码或波形/日志证据（D04-deepen-009）（补充：见「深化：在电机编码器与速度环任务中核验 OpenAI Codex CLI 的hooks 自定义命令与门禁实战——沙箱逃逸检查」）
- [ ] 已为 approval 模式含 suggest/auto-edit… 准备失败注入或反例检查（D04-deepen-009）（补充：见「深化：在电机编码器与速度环任务中核验 OpenAI Codex CLI 的hooks 自定义命令与门禁实战——沙箱逃逸检查」）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D04-deepen-009）（补充：见「深化：在电机编码器与速度环任务中核验 OpenAI Codex CLI 的hooks 自定义命令与门禁实战——沙箱逃逸检查」）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D04-deepen-009）（补充：见「深化：在电机编码器与速度环任务中核验 OpenAI Codex CLI 的hooks 自定义命令与门禁实战——沙箱逃逸检查」）
- [ ] 已将本页与相关页面互链并在团队模板/记录中归档（D04-deepen-009）（补充：见「深化：在电机编码器与速度环任务中核验 OpenAI Codex CLI 的hooks 自定义命令与门禁实战——沙箱逃逸检查」）

## 深化与延伸（D04-deepen-009）

- 基础页：[r04-009-tool-02-hooks-gates.md](r04-009-tool-02-hooks-gates.md)
- 同模块关联：[r04-deepen-048-tool-10-noninteractive-multifile-data-terms-recheck.md](r04-deepen-048-tool-10-noninteractive-multifile-data-terms-recheck.md)（补充：见「深化：在电机编码器与速度环任务中核验 OpenAI Codex CLI 的hooks 自定义命令与门禁实战——沙箱逃逸检查」）
- 跨模块阅读 D07：[r04-001-diff-review-checklist.md](../d07-ai-code-review/r04-001-diff-review-checklist.md)（补充：见「深化：在电机编码器与速度环任务中核验 OpenAI Codex CLI 的hooks 自定义命令与门禁实战——沙箱逃逸检查」）
- 专栏入口：[index.mdx](../index.mdx)（补充：见「深化：在电机编码器与速度环任务中核验 OpenAI Codex CLI 的hooks 自定义命令与门禁实战——沙箱逃逸检查」）

## 来源与核验日期（D04-deepen-009）

以下来源用于「深化：在电机编码器与速度环任务中核验 OpenAI…」口径核对（记录 D04-deepen-009），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- Codex CLI 文档：[https://developers.openai.com/codex/cli/](https://developers.openai.com/codex/cli/)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-deepen-009）（补充：见「深化：在电机编码器与速度环任务中核验 OpenAI Codex CLI 的hooks 自定义命令与门禁实战——沙箱逃逸检查」）
- OpenAI 定价：[https://openai.com/api/pricing/](https://openai.com/api/pricing/)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-deepen-009）（补充：见「深化：在电机编码器与速度环任务中核验 OpenAI Codex CLI 的hooks 自定义命令与门禁实战——沙箱逃逸检查」）
- Model Context Protocol 规范：[https://modelcontextprotocol.io/specification](https://modelcontextprotocol.io/specification)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-deepen-009）（补充：见「深化：在电机编码器与速度环任务中核验 OpenAI Codex CLI 的hooks 自定义命令与门禁实战——沙箱逃逸检查」）
- Claude Code 文档：[https://docs.anthropic.com/en/docs/claude-code/overview](https://docs.anthropic.com/en/docs/claude-code/overview)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-deepen-009）（补充：见「深化：在电机编码器与速度环任务中核验 OpenAI Codex CLI 的hooks 自定义命令与门禁实战——沙箱逃逸检查」）

---

**上一篇**：[OpenAI Codex CLI 配置实录：非交互批量与多文件补丁实战（电量计均衡）——多](./r04-deepen-008-tool-02-noninteractive-multifile-multifile-conflict.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[OpenAI Codex CLI 团队策略成本与退出实战拆分与验收：模拟前端案例——迁移退](./r04-deepen-010-tool-02-team-cost-migration-drill.md)
