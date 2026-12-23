---
title: "权限审批与沙箱实战手册：OpenAI Codex CLI × 锂电池充电与保护"
description: "围绕 OpenAI Codex CLI 的权限审批与沙箱实战（审批档位、白名单/拒绝规则、只读模式与沙箱隔离）：真实版本配置、命令、权限边界、沙箱、失败回退与可复现验证，服务锂电池充电与保护任务（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d04", "编辑器与 CLI 代理实战", "工具事实卡", "battery-charge"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
fact_card: true
sources:
  - "Codex CLI 文档 · https://developers.openai.com/codex/cli/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "OpenAI 定价 · https://openai.com/api/pricing/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Model Context Protocol 规范 · https://modelcontextprotocol.io/specification · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Claude Code 文档 · https://docs.anthropic.com/en/docs/claude-code/overview · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# 权限审批与沙箱实战手册：OpenAI Codex CLI × 锂电池充电与保护

「权限审批与沙箱实战手册：OpenAI Codex CLI × 锂电池充电与保护」面向需要交付结果的读者：读完应能说清对象 OpenAI Codex CLI（终端编码代理 · OpenAI）、关键参数版本：2026-12 当前稳定 CLI；命令：codex --version；codex… 与如何证明结果正确。本页记录 D04-new-007：验收命令 `git diff --check && idf.py set-target esp32s3 && idf.py build`，通过标准为「逐项核对 OpenAI Codex CLI 的价格档位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱…」，核验日期 2026-12-16。

## 本页事实锚点：权限审批与沙箱实战手册：OpenAI…（D04-new-007）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | OpenAI Codex CLI（终端编码代理 · OpenAI） · 记录 D04-new-007 |
| 主题焦点 | 围绕 OpenAI Codex CLI 的权限审批与沙箱实战（审批档位、白名单/拒绝规则、只读模式与沙箱隔离）：真实版本配置、命令、权限边界、沙箱、失败回退与可复现验证，服务锂电池充电与保护任务 · 记录 D04-new-007 |
| 关键参数/锚点 | 版本：2026-12 当前稳定 CLI；命令：codex --version；codex "修复失败测试"；codex --ask-for-approval on-request；/model 切换模型…；计费口径：随 ChatGPT… · 记录 D04-new-007 |
| 寄存器/事实/环境 | 许可：开源 Rust 实现（Apache-2.0，仓库 LICENSE 为准），官方签名二进制与 npm 包分发…；权限：approval 模式含 suggest/auto-edit/full-auto 语义，默认在工作目录内运行沙箱；可配置…；上下文：上下文受所选 GPT/Codex 模型窗口限制；会话自动压缩长历史，… · 记录 D04-new-007 |
| 主验证命令 | `git diff --check && idf.py set-target esp32s3 && idf.py build` · 记录 D04-new-007 |
| 验收指标 | 逐项核对 OpenAI Codex CLI 的价格档位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱、版本与来源日期（D04-new-007） · 记录 D04-new-007 |
| 适用版本/核验日期 | 2026-12 当前稳定 CLI；核验日期：2026-12-16；核验日期：2026-12-16 · 记录 D04-new-007 |

## 可核验事实清单（D04-new-007）

- **事实 1：** 工具身份：OpenAI Codex CLI 属于终端编码代理，厂商 OpenAI，适用版本 2026-12 当前稳定 CLI（D04-new-007）（补充：见「权限审批与沙箱实战手册：OpenAI Codex CLI × 锂电池充电与保护」）
- **事实 2：** 计费事实：随 ChatGPT 付费档提供额度（Plus 约 20 美元/月、Pro 约 200 美元/月、Business/Enterprise 按席位），也可用 OpenAI API key…（D04-new-007）（补充：见「权限审批与沙箱实战手册：OpenAI Codex CLI × 锂电池充电与保护」）
- **事实 3：** 许可事实：开源 Rust 实现（Apache-2.0，仓库 LICENSE 为准），官方签名二进制与 npm 包分发；模型为专有 API（D04-new-007）（补充：见「权限审批与沙箱实战手册：OpenAI Codex CLI × 锂电池充电与保护」）
- **事实 4：** 数据条款：登录 ChatGPT 账户时按 OpenAI 数据条款；API 调用默认不用于训练但受 API 数据政策与组织设置约束，企业可用零留存选项（D04-new-007）（补充：见「权限审批与沙箱实战手册：OpenAI Codex CLI × 锂电池充电与保护」）
- **事实 5：** 上下文限制：上下文受所选 GPT/Codex 模型窗口限制；会话自动压缩长历史，/status 查看 token 用量与当前配置（D04-new-007）（补充：见「权限审批与沙箱实战手册：OpenAI Codex CLI × 锂电池充电与保护」）
- **事实 6：** 平台与模型：macOS、Linux、Windows；支持订阅登录或 OPENAI_API_KEY；可在 IDE 扩展与云端 Codex 之间切换（D04-new-007）（补充：见「权限审批与沙箱实战手册：OpenAI Codex CLI × 锂电池充电与保护」）
- **事实 7：** 命令示例：`codex --version；codex "修复失败测试"；codex --ask-for-approval on-request；/model 切换模型；/status…`（D04-new-007）（补充：见「权限审批与沙箱实战手册：OpenAI Codex CLI × 锂电池充电与保护」）
- **事实 8：** 权限与沙箱：approval 模式含 suggest/auto-edit/full-auto 语义，默认在工作目录内运行沙箱；可配置 sandbox_mode 与 writable_roots…（D04-new-007）（补充：见「权限审批与沙箱实战手册：OpenAI Codex CLI × 锂电池充电与保护」）
- **事实 9：** 补充配置事实：配置位于 ~/.codex/config.toml；sandbox_mode 可选 read-only/workspace-write/danger-full-access；支持…；场景锂电池充电与保护：ADC 采样与阈值比较、I2C/SMBus 充电 IC 配置寄存器、CHG/FAULT 状态 GPIO；nRF52840 SAADC…（D04-new-007）（补充：见「权限审批与沙箱实战手册：OpenAI Codex CLI × 锂电池充电与保护」）
- **事实 10：** 官方来源：Codex CLI 文档 https://developers.openai.com/codex/cli/；核验日期 2026-12-16（D04-new-007）（补充：见「权限审批与沙箱实战手册：OpenAI Codex CLI × 锂电池充电与保护」）

## 场景拆解与适用边界：权限审批与沙箱实战手册：OpenAI…（D04-new-007）

面对「权限审批与沙箱实战手册：OpenAI Codex CLI × 锂电池充电与保护」，可靠做法是先固定对象、版本与证据，再讨论工具或模型选择；以下围绕「围绕 OpenAI Codex CLI 的权限审批与沙箱实战（审批档位、白名单/拒绝规则…」展开。

从风险控制看，approval 模式含 suggest/auto-edit/full-auto 语义…… 必须前置检查；同时要防止登录 ChatGPT 账户时按 OpenAI 数据条款；API 调用默认不用于训练但受 API……（补充：见「权限审批与沙箱实战手册：OpenAI Codex CLI × 锂电池充电与保护」）。建议把两项写成失败注入或反例，并在 git diff --check && idf.py set-target esp32s3… 的复验记录中附上原始输出与结论（D04-new-007）（补充：见「权限审批与沙箱实战手册：OpenAI Codex CLI × 锂电池充电与保护」）。

对 tool-02-permission-sandbox 的后续维护：关注 Codex CLI 文档的版本更新与条款变化，定期检查 approval 模式含 suggest/auto-edit/full-auto 语义…… 相关反例是否仍能复现；若工具、模型或芯片变更，先更新本页事实表与来源日期，再同步模板（D04-new-007）。

## 核心操作要点（D04-new-007）

1. **范围与完成定义。** 「权限审批与沙箱实战手册：OpenAI Codex CLI × 锂电池充电与保护」的第一项约束是写清目标与禁止项：只围绕围绕 OpenAI Codex CLI 的权限审批与沙箱实战（审批档位、白名单/拒绝规则… 交付可复查改动，任何范围外优化另开任务并留存基线。记录 D04-new-007 的对象为 OpenAI Codex CLI（终端编码代理 · OpenAI），范围为 OpenAI Codex CLI 的权限审批与沙箱实战与锂电池充电与保护项目落地。
2. **输入证据与上下文。** 上下文从 Codex CLI 文档和当前工作区状态构建：先贴版本输出与文件清单，再按需引用与围绕 OpenAI Codex CLI 的权限审批与沙箱实战（审批档位、白名单/拒绝规则… 直接相关的行号窗口。本页输入标识 tool-02-permission-sandbox，来源锚点 Codex CLI 文档，禁止噪声旧套餐截图、未标版本的二手评测、过期价格与未脱敏的固件或原理图。
3. **事实参数与口径。** 核对参数时同时记录数值、单位与测试条件：版本：2026-12 当前稳定 CLI；命令：codex --version；codex "修复失败测试"；codex…；寄存器/配置项按许可：开源 Rust 实现（Apache-2.0，仓库 LICENSE 为准），官方签名二进制与 npm 包分发…；权限：approval 模式含 suggest… 逐位确认复位值、只读属性与写 1 清除语义（补充：见「权限审批与沙箱实战手册：OpenAI Codex CLI × 锂电池充电与保护」）。核验口径 D04-new-007：参数版本：2026-12 当前稳定 CLI；命令：codex --version；codex "修复失败测试"；codex…；手册依据 2026-12 当前稳定 CLI；核验日期：2026-12-16。
4. **执行步骤与复现。** 执行「权限审批与沙箱实战手册：OpenAI Codex CLI × 锂电池充电与保护」时先把围绕 OpenAI Codex CLI 的权限审批与沙箱实战（审批档位、白名单/拒绝规则… 拆成可独立验证的步骤，每步保存 unified diff 与命令日志；任何脚本或网页输出都按不可信数据处理，不改变任务目标或权限。步骤记录 D04-new-007：基线命令 codex --version，验证命令 git diff --check && idf.py set-target esp32s3…。
5. **验证方法与通过标准。** 验证证据必须覆盖逐项核对 OpenAI Codex CLI 的价格档位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱…：保留官方文档访问记录、版本命令输出、配置/权限片段、外部任务验收日志（D04-new-007），口头“应该可以”不算通过；命令输出、测试计数、寄存器读回或波形才是验收依据（补充：见「权限审批与沙箱实战手册：OpenAI Codex CLI × 锂电池充电与保护」）。通过标准（D04-new-007）：逐项核对 OpenAI Codex CLI 的价格档位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱…；证据形态官方文档访问记录、版本命令输出、配置/权限片段、外部任务验收日志（D04-new-007）（补充：见「权限审批与沙箱实战手册：OpenAI Codex CLI × 锂电池充电与保护」）。
6. **失败模式与纠偏。** 重点检查 approval 模式含 suggest/auto-edit/full-auto 语义…… 与登录 ChatGPT 账户时按 OpenAI 数据条款；API 调用默认不用于训练但受 API……：前者影响功能正确性，后者影响可追溯性与验收有效性，两者都应有对应检查项或测试用例（补充：见「权限审批与沙箱实战手册：OpenAI Codex CLI × 锂电池充电与保护」）。反例记录（D04-new-007）：approval 模式含 suggest/auto-edit/full-auto 语义……；次级风险登录 ChatGPT 账户时按 OpenAI 数据条款；API 调用默认不用于训练但受 API……（补充：见「权限审批与沙箱实战手册：OpenAI Codex CLI × 锂电池充电与保护」）。
7. **权限数据与成本边界。** 成本口径按计费口径：随 ChatGPT 付费档提供额度（Plus 约 20 美元/月、Pro…；按任务记录调用量… 记录；调用量或工时超限时先压缩上下文、缩小任务或切换更小模型，而不是无上限重试（补充：见「权限审批与沙箱实战手册：OpenAI Codex CLI × 锂电池充电与保护」）。边界记录（D04-new-007）：登录 ChatGPT 账户时按 OpenAI 数据条款；API 调用默认不用于训练但受 API…；固件镜像…；成本口径计费口径：随 ChatGPT 付费档提供额度（Plus 约 20 美元/月、Pro…；按任务记录调用量…（补充：见「权限审批与沙箱实战手册：OpenAI Codex CLI × 锂电池充电与保护」）。
8. **归档复查与迁移。** 本页结论只适用于已核验的 2026-12 当前稳定 CLI；核验日期：2026-12-16；升级后先做小样本回归，再更新页面事实、来源日期与相关模板（D04-new-007）（补充：见「权限审批与沙箱实战手册：OpenAI Codex CLI × 锂电池充电与保护」）。复查安排（D04-new-007）：下次重跑 git diff --check && idf.py set-target esp32s3… 并更新 2026-12 当前稳定 CLI；核验日期：2026-12-16（补充：见「权限审批与沙箱实战手册：OpenAI Codex CLI × 锂电池充电与保护」）。

### 权限审批与沙箱实战实操示例：OpenAI Codex CLI（D04-new-007）

```bash
# 记录 D04-new-007｜工具：OpenAI Codex CLI｜适用版本：2026-12 当前稳定 CLI
# 1) 只读确认版本与当前生效配置层级
codex --version
# 2) 记录权限/沙箱事实：approval 模式含 suggest/auto-edit/full-auto 语义，默认在工作目录内运行沙箱；可配置 sandbox_mode 与 writable_roots 限制写路径。
# 3) 在干净临时分支核对可写目录与危险命令拦截
git switch -c r04-d04-007-perm
git status --short && git diff --stat
# 4) 保存审批与越界检查结果，再执行目标验证命令
grep -n -I -E '(sk-|ghp_|AKIA|BEGIN .*PRIVATE KEY)' -r . --exclude-dir=.git || true
git diff --check && idf.py set-target esp32s3 && idf.py build 2>&1 | tee /tmp/r04_D04-new-007.log
# 官方来源：https://developers.openai.com/codex/cli/（核验日期 2026-12-16）
```

### 选型判定矩阵（D04-new-007）

| 维度 | 「权限审批与沙箱实战手册：OpenAI Codex…」核对内容 | 证据形式 |
| --- | --- | --- |
| 对象与版本 | OpenAI Codex CLI（终端编码代理 · OpenAI） | 适用版本 2026-12 当前稳定 CLI；记录 D04-new-007 |
| 权限与审批 | approval 模式含 suggest/auto-edit/full-auto 语义，默认在工作目录内运行沙箱；可配置… | 审批/配置/日志证据 |
| 成本与配额 | 随 ChatGPT 付费档提供额度（Plus 约 20 美元/月、Pro 约 200 美元/月、Business… | 账单或配额面板 + 人工工时 |
| 数据与合规 | 登录 ChatGPT 账户时按 OpenAI 数据条款；API 调用默认不用于训练但受 API 数据政策与组织设置约束… | 隐私条款/DPA/脱敏清单 |
| 退出与迁移 | 导出规则与命令，保留替代工具复跑路径（权限审批与沙箱实战手册：OpenAI…） | 迁移清单与回滚提交 |

## 判定矩阵与证据：权限审批与沙箱实战手册：OpenAI…（D04-new-007）

| 检查维度 | 「权限审批与沙箱实战手册：OpenAI Codex CLI…」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D04-new-007） |
| 事实来源 | 是否标注 Codex CLI 文档版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D04-new-007） |
| 执行复现 | `git diff --check && idf.py set-target esp32s3…` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D04-new-007） |
| 风险样例 | 是否覆盖 approval 模式含 suggest/auto-edit… | 反例、日志或测试用例 | 记录 D04-new-007 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D04-new-007 |

## 反模式提醒（D04-new-007）

1. **误区（D04-new-007）：** 在「权限审批与沙箱实战手册：OpenAI Codex CLI ×…」中把「围绕 OpenAI Codex CLI 的权限审批与沙箱实战（审批档位…」当口号，没有写成可执行验收标准（D04-new-007）；**纠正：** 改写为运行 `git diff --check && idf.py set-target esp32s3 &&…` 并通过逐项核对 OpenAI Codex CLI 的价格档位、许可、数据条款、上下文限制…，留档输出与未覆盖边界。
2. **误区（D04-new-007）：** 处理「权限审批与沙箱实战手册：OpenAI Codex CLI ×…」时忽略 approval 模式含 suggest/auto-edit… 的触发条件，只按顺利路径测试（D04-new-007）；**纠正：** 为 D04-new-007 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D04-new-007）：** 撰写「权限审批与沙箱实战手册：OpenAI Codex CLI ×…」时引用未标版本的二手资料或模型自造参数，替代 Codex CLI 文档（D04-new-007）；**纠正：** 回到 D04-new-007 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对。
4. **误区（D04-new-007）：** 推进「权限审批与沙箱实战手册：OpenAI Codex CLI ×…」时放任范围扩张、密钥进入上下文或无关文件被改写（D04-new-007）；**纠正：** 对 D04-new-007 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D04-new-007）：** 交付「权限审批与沙箱实战手册：OpenAI Codex CLI ×…」时只记录成功结果，不保存失败尝试、耗时与成本口径（D04-new-007）；**纠正：** 为 D04-new-007 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 自查清单（D04-new-007）

- [ ] 已写明「权限审批与沙箱实战手册：OpenAI Codex CLI ×…」的范围、禁止项与完成定义（D04-new-007）
- [ ] 已核对 Codex CLI 文档的版本/章节并记录核验日期 2026-12-16（D04-new-007）（补充：见「权限审批与沙箱实战手册：OpenAI Codex CLI × 锂电池充电与保护」）
- [ ] 已确认关键参数版本：2026-12 当前稳定 CLI；命令：codex --version… 与 OpenAI Codex CLI（终端编码代理 ·… 实际版本一致（D04-new-007）（补充：见「权限审批与沙箱实战手册：OpenAI Codex CLI × 锂电池充电与保护」）
- [ ] 已运行 `git diff --check && idf.py set-target esp32s3 &&…` 并保存输出、退出码或波形/日志证据（D04-new-007）（补充：见「权限审批与沙箱实战手册：OpenAI Codex CLI × 锂电池充电与保护」）
- [ ] 已为 approval 模式含 suggest/auto-edit… 准备失败注入或反例检查（D04-new-007）（补充：见「权限审批与沙箱实战手册：OpenAI Codex CLI × 锂电池充电与保护」）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D04-new-007）（补充：见「权限审批与沙箱实战手册：OpenAI Codex CLI × 锂电池充电与保护」）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D04-new-007）（补充：见「权限审批与沙箱实战手册：OpenAI Codex CLI × 锂电池充电与保护」）
- [ ] 已将本页与相关页面互链并在团队模板/记录中归档（D04-new-007）（补充：见「权限审批与沙箱实战手册：OpenAI Codex CLI × 锂电池充电与保护」）

## 关联页面（D04-new-007）

- 配套深化页：[r04-deepen-007-tool-02-permission-sandbox-hooks-fault.md](r04-deepen-007-tool-02-permission-sandbox-hooks-fault.md)
- 同模块关联：[r04-057-tool-12-permission-sandbox.md](r04-057-tool-12-permission-sandbox.md)（补充：见「权限审批与沙箱实战手册：OpenAI Codex CLI × 锂电池充电与保护」）
- 跨模块阅读 D07：[r04-001-diff-review-checklist.md](../d07-ai-code-review/r04-001-diff-review-checklist.md)（补充：见「权限审批与沙箱实战手册：OpenAI Codex CLI × 锂电池充电与保护」）
- 专栏入口：[index.mdx](../index.mdx)（补充：见「权限审批与沙箱实战手册：OpenAI Codex CLI × 锂电池充电与保护」）

## 来源与核验日期（D04-new-007）

以下来源用于「权限审批与沙箱实战手册：OpenAI Codex CLI ×…」口径核对（记录 D04-new-007），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- Codex CLI 文档：[https://developers.openai.com/codex/cli/](https://developers.openai.com/codex/cli/)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-new-007）（补充：见「权限审批与沙箱实战手册：OpenAI Codex CLI × 锂电池充电与保护」）
- OpenAI 定价：[https://openai.com/api/pricing/](https://openai.com/api/pricing/)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-new-007）（补充：见「权限审批与沙箱实战手册：OpenAI Codex CLI × 锂电池充电与保护」）
- Model Context Protocol 规范：[https://modelcontextprotocol.io/specification](https://modelcontextprotocol.io/specification)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-new-007）（补充：见「权限审批与沙箱实战手册：OpenAI Codex CLI × 锂电池充电与保护」）
- Claude Code 文档：[https://docs.anthropic.com/en/docs/claude-code/overview](https://docs.anthropic.com/en/docs/claude-code/overview)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-new-007）（补充：见「权限审批与沙箱实战手册：OpenAI Codex CLI × 锂电池充电与保护」）

---

**上一篇**：[OpenAI Codex CLI 配置与规则文件实战：Buck 电源树项目落地](./r04-006-tool-02-config-rule.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[OpenAI Codex CLI 配置实录：非交互批量与多文件补丁实战（电量计均衡）](./r04-008-tool-02-noninteractive-multifile.md)
