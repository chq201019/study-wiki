---
title: "深化：权限审批与沙箱实战手册：OpenAI Codex CLI × 锂电池充电与保护——hooks 故障注入"
description: "hooks 故障注入：对象 OpenAI Codex CLI 的权限审批与沙箱实战，补权限实测、失败回退、成本耗时与选型清单（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d04", "编辑器与 CLI 代理实战", "工具事实卡", "battery-charge"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
base_page: "d04-editor-cli-agents/r04-007-tool-02-permission-sandbox.md"
fact_card: true
sources:
  - "Codex CLI 文档 · https://developers.openai.com/codex/cli/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "OpenAI 定价 · https://openai.com/api/pricing/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Model Context Protocol 规范 · https://modelcontextprotocol.io/specification · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Claude Code 文档 · https://docs.anthropic.com/en/docs/claude-code/overview · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# 权限审批与沙箱实战手册：OpenAI Codex CLI × 锂电池充电与保护——hooks 故障注入

「深化：权限审批与沙箱实战手册：OpenAI Codex CLI × 锂电池充电与保护——hooks 故障注入」不假设读者已记住手册细节，因此把对象 OpenAI Codex CLI（终端编码代理 · OpenAI） 的关键寄存器/命令、来源版本与失败样例都写在本页。本页记录 D04-deepen-007：验收命令 `git diff --check && idf.py set-target esp32s3 && idf.py build`，通过标准为「逐项核对 OpenAI Codex CLI 的价格档位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱…」，核验日期 2026-12-16。

## 场景锚点与输入事实：深化：权限审批与沙箱实战手册…（D04-deepen-007）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | OpenAI Codex CLI（终端编码代理 · OpenAI） · 记录 D04-deepen-007 |
| 主题焦点 | hooks 故障注入：对象 OpenAI Codex CLI 的权限审批与沙箱实战，补权限实测、失败回退、成本耗时与选型清单 · 记录 D04-deepen-007 |
| 关键参数/锚点 | 版本：2026-12 当前稳定 CLI；命令：codex --version；codex "修复失败测试"；codex --ask-for-approval on-request；/model 切换模型…；计费口径：随 ChatGPT… · 记录 D04-deepen-007 |
| 寄存器/事实/环境 | 许可：开源 Rust 实现（Apache-2.0，仓库 LICENSE 为准），官方签名二进制与 npm 包分发…；权限：approval 模式含 suggest/auto-edit/full-auto 语义，默认在工作目录内运行沙箱；可配置…；上下文：上下文受所选 GPT/Codex 模型窗口限制；会话自动压缩长历史，… · 记录 D04-deepen-007 |
| 主验证命令 | `git diff --check && idf.py set-target esp32s3 && idf.py build` · 记录 D04-deepen-007 |
| 验收指标 | 逐项核对 OpenAI Codex CLI 的价格档位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱、版本与来源日期（D04-deepen-007） · 记录 D04-deepen-007 |
| 适用版本/核验日期 | 2026-12 当前稳定 CLI；核验日期：2026-12-16；核验日期：2026-12-16 · 记录 D04-deepen-007 |

## 具体事实（10 项）（D04-deepen-007）

- **事实 1：** 工具身份：OpenAI Codex CLI 属于终端编码代理，厂商 OpenAI，适用版本 2026-12 当前稳定 CLI（D04-deepen-007）（补充：见「深化：权限审批与沙箱实战手册：OpenAI Codex CLI × 锂电池充电与保护——hooks 故障注入」）
- **事实 2：** 计费事实：随 ChatGPT 付费档提供额度（Plus 约 20 美元/月、Pro 约 200 美元/月、Business/Enterprise 按席位），也可用 OpenAI API key…（D04-deepen-007）（补充：见「深化：权限审批与沙箱实战手册：OpenAI Codex CLI × 锂电池充电与保护——hooks 故障注入」）
- **事实 3：** 许可事实：开源 Rust 实现（Apache-2.0，仓库 LICENSE 为准），官方签名二进制与 npm 包分发；模型为专有 API（D04-deepen-007）（补充：见「深化：权限审批与沙箱实战手册：OpenAI Codex CLI × 锂电池充电与保护——hooks 故障注入」）
- **事实 4：** 数据条款：登录 ChatGPT 账户时按 OpenAI 数据条款；API 调用默认不用于训练但受 API 数据政策与组织设置约束，企业可用零留存选项（D04-deepen-007）（补充：见「深化：权限审批与沙箱实战手册：OpenAI Codex CLI × 锂电池充电与保护——hooks 故障注入」）
- **事实 5：** 上下文限制：上下文受所选 GPT/Codex 模型窗口限制；会话自动压缩长历史，/status 查看 token 用量与当前配置（D04-deepen-007）（补充：见「深化：权限审批与沙箱实战手册：OpenAI Codex CLI × 锂电池充电与保护——hooks 故障注入」）
- **事实 6：** 平台与模型：macOS、Linux、Windows；支持订阅登录或 OPENAI_API_KEY；可在 IDE 扩展与云端 Codex 之间切换（D04-deepen-007）（补充：见「深化：权限审批与沙箱实战手册：OpenAI Codex CLI × 锂电池充电与保护——hooks 故障注入」）
- **事实 7：** 命令示例：`codex --version；codex "修复失败测试"；codex --ask-for-approval on-request；/model 切换模型；/status…`（D04-deepen-007）（补充：见「深化：权限审批与沙箱实战手册：OpenAI Codex CLI × 锂电池充电与保护——hooks 故障注入」）
- **事实 8：** 权限与沙箱：approval 模式含 suggest/auto-edit/full-auto 语义，默认在工作目录内运行沙箱；可配置 sandbox_mode 与 writable_roots…（D04-deepen-007）（补充：见「深化：权限审批与沙箱实战手册：OpenAI Codex CLI × 锂电池充电与保护——hooks 故障注入」）
- **事实 9：** 补充配置事实：配置位于 ~/.codex/config.toml；sandbox_mode 可选 read-only/workspace-write/danger-full-access；支持…；场景锂电池充电与保护：ADC 采样与阈值比较、I2C/SMBus 充电 IC 配置寄存器、CHG/FAULT 状态 GPIO；nRF52840 SAADC…（D04-deepen-007）（补充：见「深化：权限审批与沙箱实战手册：OpenAI Codex CLI × 锂电池充电与保护——hooks 故障注入」）
- **事实 10：** 官方来源：Codex CLI 文档 https://developers.openai.com/codex/cli/；核验日期 2026-12-16（D04-deepen-007）（补充：见「深化：权限审批与沙箱实战手册：OpenAI Codex CLI × 锂电池充电与保护——hooks 故障注入」）

## 场景拆解与适用边界：深化：权限审批与沙箱实战手册…（D04-deepen-007）

围绕「深化：权限审批与沙箱实战手册：OpenAI Codex CLI ×…」，下面给出可直接复制的示例、参数表、反例与验收口径，核心焦点是「hooks 故障注入：对象 OpenAI Codex CLI 的权限审批与沙箱实战…」。

若要把本页 tool-02-permission-sandbox-hooks-fault 迁移到新芯片、新 SDK 或新工具版本，先重跑 git diff --check && idf.py set-target esp32s3… 与关键边界样例，确认 approval 模式含 suggest/auto-edit/full-auto 语义…… 与登录 ChatGPT 账户时按 OpenAI 数据条款；API 调用默认不用于训练但受 API…… 的检查仍然有效，再更新来源日期与适用版本（D04-deepen-007）。

记录 D04-deepen-007 的复核提示：把 Codex CLI 文档的章节号、本地命令输出与失败样本放进同一证据目录；涉及 hooks 故障注入：对象 OpenAI Codex CLI 的权限审批与沙箱实战… 的判断写清输入、预期、实测和差异，便于另一位工程师复现 tool-02-permission-sandbox-hooks-fault。

## 关键要点（8 条）（D04-deepen-007）

1. **范围与完成定义。** 「深化：权限审批与沙箱实战手册：OpenAI Codex CLI ×…」的第一项约束是写清目标与禁止项：只围绕 hooks 故障注入：对象 OpenAI Codex CLI 的权限审批与沙箱实战… 交付可复查改动，任何范围外优化另开任务并留存基线。记录 D04-deepen-007 的对象为 OpenAI Codex CLI（终端编码代理 · OpenAI），范围为 OpenAI Codex CLI 的权限审批与沙箱实战与锂电池充电与保护项目落地。
2. **输入证据与上下文。** 输入上下文先给路径、章节与版本：主来源 Codex CLI 文档，并附许可：开源 Rust 实现（Apache-2.0，仓库 LICENSE 为准），官方签名二进制与 npm 包分发…；权限：approval 模式含 suggest… 的最小事实集；缺失字段先补来源，不让模型凭记忆猜测（补充：见「深化：权限审批与沙箱实战手册：OpenAI Codex CLI × 锂电池充电与保护——hooks 故障注入」）。本页输入标识 tool-02-permission-sandbox-hooks-fault，来源锚点 Codex CLI 文档，禁止噪声旧套餐截图、未标版本的二手评测、过期价格与未脱敏的固件或原理图。
3. **事实参数与口径。** 核对参数时同时记录数值、单位与测试条件：版本：2026-12 当前稳定 CLI；命令：codex --version；codex "修复失败测试"；codex…；寄存器/配置项按许可：开源 Rust 实现（Apache-2.0，仓库 LICENSE 为准），官方签名二进制与 npm 包分发…；权限：approval 模式含 suggest… 逐位确认复位值、只读属性与写 1 清除语义（补充：见「深化：权限审批与沙箱实战手册：OpenAI Codex CLI × 锂电池充电与保护——hooks 故障注入」）。核验口径 D04-deepen-007：参数版本：2026-12 当前稳定 CLI；命令：codex --version；codex "修复失败测试"；codex…；手册依据 2026-12 当前稳定 CLI；核验日期：2026-12-16。
4. **执行步骤与复现。** 用 `codex --version` 确认起始状态后，仅修改允许目录内文件；每次修改立即运行 `git diff --check && idf.py set-target esp32s3…` 并记录耗时与失败原因，连续两轮不收敛就回到最小复现。步骤记录 D04-deepen-007：基线命令 codex --version，验证命令 git diff --check && idf.py set-target esp32s3…。
5. **验证方法与通过标准。** 验收时先核对版本与基线，再复跑 `git diff --check && idf.py set-target esp32s3…`：证据需包含 OpenAI Codex CLI 事实卡九项字段（价格/许可/数据/限制/平台/命令/权限/版本/来源）落表并可复核…、失败日志原文与结论；无法自动验证的部分写明人工步骤、检查人与日期（补充：见「深化：权限审批与沙箱实战手册：OpenAI Codex CLI × 锂电池充电与保护——hooks 故障注入」）。通过标准（D04-deepen-007）：逐项核对 OpenAI Codex CLI 的价格档位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱…；证据形态官方文档访问记录、版本命令输出、配置/权限片段、外部任务验收日志（D04-deepen-007）（补充：见「深化：权限审批与沙箱实战手册：OpenAI Codex CLI × 锂电池充电与保护——hooks 故障注入」）。
6. **失败模式与纠偏。** 重点检查 approval 模式含 suggest/auto-edit/full-auto 语义…… 与登录 ChatGPT 账户时按 OpenAI 数据条款；API 调用默认不用于训练但受 API……：前者影响功能正确性，后者影响可追溯性与验收有效性，两者都应有对应检查项或测试用例（补充：见「深化：权限审批与沙箱实战手册：OpenAI Codex CLI × 锂电池充电与保护——hooks 故障注入」）。反例记录（D04-deepen-007）：approval 模式含 suggest/auto-edit/full-auto 语义……；次级风险登录 ChatGPT 账户时按 OpenAI 数据条款；API 调用默认不用于训练但受 API……（补充：见「深化：权限审批与沙箱实战手册：OpenAI Codex CLI × 锂电池充电与保护——hooks 故障注入」）。
7. **权限数据与成本边界。** 把权限、脱敏与预算检查写入任务书与 hooks 门禁；不可逆操作（eFuse、量产烧录、写保护、签名密钥使用）必须人工确认并留痕（补充：见「深化：权限审批与沙箱实战手册：OpenAI Codex CLI × 锂电池充电与保护——hooks 故障注入」）。边界记录（D04-deepen-007）：登录 ChatGPT 账户时按 OpenAI 数据条款；API 调用默认不用于训练但受 API…；固件镜像…；成本口径计费口径：随 ChatGPT 付费档提供额度（Plus 约 20 美元/月、Pro…；按任务记录调用量…（补充：见「深化：权限审批与沙箱实战手册：OpenAI Codex CLI × 锂电池充电与保护——hooks 故障注入」）。
8. **归档复查与迁移。** 跨芯片、SDK、模型或工具版本迁移前，重跑 `git diff --check && idf.py set-target esp32s3…` 与关键边界样例，确认 OpenAI Codex CLI 事实卡九项字段（价格/许可/数据/限制/平台/命令/权限/版本/来源）落表并可复核… 未退化后再切换并保留回滚路径（补充：见「深化：权限审批与沙箱实战手册：OpenAI Codex CLI × 锂电池充电与保护——hooks 故障注入」）。复查安排（D04-deepen-007）：下次重跑 git diff --check && idf.py set-target esp32s3… 并更新 2026-12 当前稳定 CLI；核验日期：2026-12-16（补充：见「深化：权限审批与沙箱实战手册：OpenAI Codex CLI × 锂电池充电与保护——hooks 故障注入」）。

### 权限审批与沙箱实战实操示例：OpenAI Codex CLI（D04-deepen-007）

```bash
# 记录 D04-deepen-007｜工具：OpenAI Codex CLI｜适用版本：2026-12 当前稳定 CLI
# 1) 只读确认版本与当前生效配置层级
codex --version
# 2) 记录权限/沙箱事实：approval 模式含 suggest/auto-edit/full-auto 语义，默认在工作目录内运行沙箱；可配置 sandbox_mode 与 writable_roots 限制写路径。
# 3) 在干净临时分支核对可写目录与危险命令拦截
git switch -c r04-d04-007-perm
git status --short && git diff --stat
# 4) 保存审批与越界检查结果，再执行目标验证命令
grep -n -I -E '(sk-|ghp_|AKIA|BEGIN .*PRIVATE KEY)' -r . --exclude-dir=.git || true
git diff --check && idf.py set-target esp32s3 && idf.py build 2>&1 | tee /tmp/r04_D04-deepen-007.log
# 官方来源：https://developers.openai.com/codex/cli/（核验日期 2026-12-16）
```

### 选型判定矩阵（D04-deepen-007）

| 维度 | 「深化：权限审批与沙箱实战手册：OpenAI…」核对内容 | 证据形式 |
| --- | --- | --- |
| 对象与版本 | OpenAI Codex CLI（终端编码代理 · OpenAI） | 适用版本 2026-12 当前稳定 CLI；记录 D04-deepen-007 |
| 权限与审批 | approval 模式含 suggest/auto-edit/full-auto 语义，默认在工作目录内运行沙箱；可配置… | 审批/配置/日志证据 |
| 成本与配额 | 随 ChatGPT 付费档提供额度（Plus 约 20 美元/月、Pro 约 200 美元/月、Business… | 账单或配额面板 + 人工工时 |
| 数据与合规 | 登录 ChatGPT 账户时按 OpenAI 数据条款；API 调用默认不用于训练但受 API 数据政策与组织设置约束… | 隐私条款/DPA/脱敏清单 |
| 退出与迁移 | 导出规则与命令，保留替代工具复跑路径（深化：权限审批与沙箱实战手册：OpenAI…） | 迁移清单与回滚提交 |

## 核对矩阵：深化：权限审批与沙箱实战手册…（D04-deepen-007）

| 检查维度 | 「深化：权限审批与沙箱实战手册：OpenAI Codex…」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D04-deepen-007） |
| 事实来源 | 是否标注 Codex CLI 文档版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D04-deepen-007） |
| 执行复现 | `git diff --check && idf.py set-target esp32s3…` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D04-deepen-007） |
| 风险样例 | 是否覆盖 approval 模式含 suggest/auto-edit… | 反例、日志或测试用例 | 记录 D04-deepen-007 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D04-deepen-007 |

## 反模式提醒（D04-deepen-007）

1. **误区（D04-deepen-007）：** 在「深化：权限审批与沙箱实战手册：OpenAI Codex CLI…」中把「hooks 故障注入：对象 OpenAI Codex CLI…」当口号，没有写成可执行验收标准（D04-deepen-007）；**纠正：** 改写为运行 `git diff --check && idf.py set-target esp32s3 &&…` 并通过逐项核对 OpenAI Codex CLI 的价格档位、许可、数据条款、上下文限制…，留档输出与未覆盖边界。
2. **误区（D04-deepen-007）：** 处理「深化：权限审批与沙箱实战手册：OpenAI Codex CLI…」时忽略 approval 模式含 suggest/auto-edit… 的触发条件，只按顺利路径测试（D04-deepen-007）；**纠正：** 为 D04-deepen-007 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D04-deepen-007）：** 撰写「深化：权限审批与沙箱实战手册：OpenAI Codex CLI…」时引用未标版本的二手资料或模型自造参数，替代 Codex CLI 文档（D04-deepen-007）；**纠正：** 回到 D04-deepen-007 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对。
4. **误区（D04-deepen-007）：** 推进「深化：权限审批与沙箱实战手册：OpenAI Codex CLI…」时放任范围扩张、密钥进入上下文或无关文件被改写（D04-deepen-007）；**纠正：** 对 D04-deepen-007 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D04-deepen-007）：** 交付「深化：权限审批与沙箱实战手册：OpenAI Codex CLI…」时只记录成功结果，不保存失败尝试、耗时与成本口径（D04-deepen-007）；**纠正：** 为 D04-deepen-007 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 签字清单（D04-deepen-007）

- [ ] 已写明「深化：权限审批与沙箱实战手册：OpenAI Codex CLI ×…」的范围、禁止项与完成定义（D04-deepen-007）
- [ ] 已核对 Codex CLI 文档的版本/章节并记录核验日期 2026-12-16（D04-deepen-007）（补充：见「深化：权限审批与沙箱实战手册：OpenAI Codex CLI × 锂电池充电与保护——hooks 故障注入」）
- [ ] 已确认关键参数版本：2026-12 当前稳定 CLI；命令：codex --version… 与 OpenAI Codex CLI（终端编码代理 ·… 实际版本一致（D04-deepen-007）（补充：见「深化：权限审批与沙箱实战手册：OpenAI Codex CLI × 锂电池充电与保护——hooks 故障注入」）
- [ ] 已运行 `git diff --check && idf.py set-target esp32s3 &&…` 并保存输出、退出码或波形/日志证据（D04-deepen-007）（补充：见「深化：权限审批与沙箱实战手册：OpenAI Codex CLI × 锂电池充电与保护——hooks 故障注入」）
- [ ] 已为 approval 模式含 suggest/auto-edit… 准备失败注入或反例检查（D04-deepen-007）（补充：见「深化：权限审批与沙箱实战手册：OpenAI Codex CLI × 锂电池充电与保护——hooks 故障注入」）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D04-deepen-007）（补充：见「深化：权限审批与沙箱实战手册：OpenAI Codex CLI × 锂电池充电与保护——hooks 故障注入」）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D04-deepen-007）（补充：见「深化：权限审批与沙箱实战手册：OpenAI Codex CLI × 锂电池充电与保护——hooks 故障注入」）
- [ ] 已将本页与相关页面互链并在团队模板/记录中归档（D04-deepen-007）（补充：见「深化：权限审批与沙箱实战手册：OpenAI Codex CLI × 锂电池充电与保护——hooks 故障注入」）

## 延伸阅读（D04-deepen-007）

- 基础页：[r04-007-tool-02-permission-sandbox.md](r04-007-tool-02-permission-sandbox.md)
- 同模块关联：[r04-deepen-042-tool-09-permission-sandbox-config-conflict.md](r04-deepen-042-tool-09-permission-sandbox-config-conflict.md)（补充：见「深化：权限审批与沙箱实战手册：OpenAI Codex CLI × 锂电池充电与保护——hooks 故障注入」）
- 跨模块阅读 D07：[r04-001-diff-review-checklist.md](../d07-ai-code-review/r04-001-diff-review-checklist.md)（补充：见「深化：权限审批与沙箱实战手册：OpenAI Codex CLI × 锂电池充电与保护——hooks 故障注入」）
- 专栏入口：[index.mdx](../index.mdx)（补充：见「深化：权限审批与沙箱实战手册：OpenAI Codex CLI × 锂电池充电与保护——hooks 故障注入」）

## 来源与核验日期（D04-deepen-007）

以下来源用于「深化：权限审批与沙箱实战手册：OpenAI Codex…」口径核对（记录 D04-deepen-007），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- Codex CLI 文档：[https://developers.openai.com/codex/cli/](https://developers.openai.com/codex/cli/)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-deepen-007）（补充：见「深化：权限审批与沙箱实战手册：OpenAI Codex CLI × 锂电池充电与保护——hooks 故障注入」）
- OpenAI 定价：[https://openai.com/api/pricing/](https://openai.com/api/pricing/)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-deepen-007）（补充：见「深化：权限审批与沙箱实战手册：OpenAI Codex CLI × 锂电池充电与保护——hooks 故障注入」）
- Model Context Protocol 规范：[https://modelcontextprotocol.io/specification](https://modelcontextprotocol.io/specification)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-deepen-007）（补充：见「深化：权限审批与沙箱实战手册：OpenAI Codex CLI × 锂电池充电与保护——hooks 故障注入」）
- Claude Code 文档：[https://docs.anthropic.com/en/docs/claude-code/overview](https://docs.anthropic.com/en/docs/claude-code/overview)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-deepen-007）（补充：见「深化：权限审批与沙箱实战手册：OpenAI Codex CLI × 锂电池充电与保护——hooks 故障注入」）

---

**上一篇**：[OpenAI Codex CLI 配置与规则文件实战：Buck 电源树项目落地——配置优先](./r04-deepen-006-tool-02-config-rule-config-conflict.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[OpenAI Codex CLI 配置实录：非交互批量与多文件补丁实战（电量计均衡）——多](./r04-deepen-008-tool-02-noninteractive-multifile-multifile-conflict.md)
