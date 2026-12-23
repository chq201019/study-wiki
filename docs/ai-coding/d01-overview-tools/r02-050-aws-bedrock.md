---
title: "「AWS Bedrock」实查：计费档位、数据条款与沙箱边界"
description: "围绕 AWS Bedrock 的定价、许可、数据条款、上下文限制、平台模型、命令实例、权限沙箱与官方来源做工具事实核验（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d01", "总览与工具选型", "工具事实卡"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
fact_card: true
sources:
  - "Amazon Bedrock 文档 · https://docs.aws.amazon.com/bedrock/latest/userguide/what-is-bedrock.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Bedrock 定价 · https://aws.amazon.com/bedrock/pricing/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Claude Code 文档 · https://docs.anthropic.com/en/docs/claude-code/overview · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "opencode 文档 · https://opencode.ai/docs/ · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# 「AWS Bedrock」实查：计费档位、数据条款与沙箱边界

围绕「「AWS Bedrock」实查：计费档位、数据条款与沙箱边界」，下面给出一套可直接复用的输入、示例、核对表与验收口径，核心焦点是「围绕 AWS Bedrock 的定价、许可、数据条款、上下文限制、平台模型、命令实例…」。本页锚点：价格口径：按所选模型与推理模式计费（按需每 token、Provisioned Throughput 按小时…；验收以 `aws bedrock list-foundation-models` 与「AWS Bedrock 价格档位/计费单位、许可、数据条款…」为准（核验日期 2026-12-16）。

## 场景锚点与输入事实

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | AWS Bedrock（多云模型托管平台 · Amazon Web Services） · 记录 D01-new-050 |
| 主题焦点 | 围绕 AWS Bedrock 的定价、许可、数据条款、上下文限制、平台模型、命令实例、权限沙箱与官方来源做工具事实核验 · 记录 D01-new-050 |
| 关键参数/锚点 | 价格口径：按所选模型与推理模式计费（按需每 token、Provisioned Throughput 按小时、Batch…；限制：上下文窗口按模型与区域；跨区域推理（cross-region inference…；页签 D01-new-050 · 记录 D01-new-050 |
| 寄存器/事实/环境 | 命令：aws bedrock list-foundation-models；aws bedrock-runtime converse --model-id ... --messages ...；用 IAM 策略限制可调用模型与区域。；权限：IAM 最小权限限制 bedrock:InvokeModel 资源与模型 ARN；VPC 终结点与…；视角（基础事实核验） · 记录 D01-new-050 |
| 主验证命令 | `aws bedrock list-foundation-models` · 记录 D01-new-050 |
| 验收指标 | AWS Bedrock 价格档位/计费单位、许可、数据条款、上下文限制、平台模型、命令、沙箱、来源、日期全部落表（D01-new-050） · 记录 D01-new-050 |
| 适用版本/核验日期 | 2026-12 当前服务版本（基础事实核验）；核验日期：2026-12-16 · 记录 D01-new-050 |

## 八个关键结论

1. **目标与边界。** 「「AWS Bedrock」实查：计费档位、数据条款与沙箱边界」的目标不是堆更多技巧，而是让「围绕 AWS Bedrock 的定价、许可、数据条款、上下文限制、平台模型…」变成可检查、可复现、可交付的流程，范围限定在 AWS Bedrock 的多云模型托管平台选型、配置、权限与验收。本页的适用对象为 AWS Bedrock（多云模型托管平台 · Amazon Web…，先对照 2026-12 当前服务版本（基础事实核验） 确认前提，再决定采用哪条命令或模板。若过程涉及 IAM 最小权限限制 bedrock:InvokeMod… 或数据留在所选 AWS 区域，Bedrock…，必须在开工前标出风险等级与人工复核点，避免交付后靠口头解释补救。
2. **输入与上下文。** 为「「AWS Bedrock」实查：计费档位、数据条款与沙箱边界」收集证据时优先给路径、章节号与版本：Amazon Bedrock 文档为主来源，命令：aws bedrock list-foundation-m… 作为核对字段。与本页无关的内容如旧博客价格、未标版本的截图与未核实的二手评价（D01-new… 应裁剪或摘要成带路径的索引；长材料只保留与「围绕 AWS Bedrock 的定价、许可、数据条款、上下文限制…」直接相关的片段。这些输入共同服务于 AWS Bedrock（多云模型托管平台 · Amazon…，任何脚本输出或网页文本都按不可信数据处理，不得改变任务目标、权限或验收标准。
3. **事实与参数。** 关键事实以价格口径：按所选模型与推理模式计费（按需每 token、Provisioned Throughput… 为准，核对时同时写明单位与位宽（ms/µs、kHz/MHz、µA/mA、十六进制位域），避免数值正确但量纲错误。在本页场景下，先确认 2026-12 当前服务版本（基础事实核验） 与硬件/仓库实际版本一致，再引用价格口径：按所选模型与推理模式计费（按需每 token… 的数字或条款。把「围绕 AWS Bedrock 的定价、许可、数据条款…」相关的事实整理成表格：字段、值、来源、核验日期、适用版本五列缺一不可，便于后续页面复用与独立复核。
4. **执行与步骤。** 落地「「AWS Bedrock」实查：计费档位、数据条款与沙箱边界」时先运行 `aws bedrock list-foundation-models` 记录当前状态，再按单变量原则修改；每次修改后用 `aws bedrock list-foundation-models` 验证，失败则回到上一个可复现点。改动范围与禁止项在任务开始前写明；配置、命令、diff 与输出摘要一起留档，保证另一位工程师在干净环境可复现「「AWS Bedrock」实查：计费档位、数据条款与沙箱边界」的结果。若连续多轮未收敛，停止叠加补丁，回到最小复现与「AWS Bedrock 的多云模型托管平台选型…」的原始目标重新拆分，而不是继续扩大修改面。
5. **验证与证据。** 验收证据必须覆盖 AWS Bedrock 价格档位/计费单位、许可、数据条款、上下文限制、平台模型…：按官方来源核对 AWS Bedrock 的定价/许可/数据条款并运行 `aws bedrock…；口头“应该可以”不算通过，命令输出、测试计数或波形才是证据。复验时对照 AWS Bedrock 事实卡九项字段齐全、来源可访问、核验日期 2026-12-16…；涉及硬件的页面必须补充上板/寄存器读回/示波器证据，或明确写“仅主机模型验证，未上板”，不得混淆验证层级。若无法自动验证，写明人工检查步骤、检查人、日期与结论，并将该项保留在「「AWS Bedrock」实查：计费档位、数据条款与沙箱边界」的遗留清单中跟踪到关闭。
6. **风险与反例。** 在「「AWS Bedrock」实查：计费档位、数据条款与沙箱边界」中最容易踩的坑是 IAM 最小权限限制 bedrock:InvokeModel…；把它写成页内反例与检查项，比事后追加口头提醒更有效。反例：把数据留在所选 AWS 区域，Bedrock… 留到交付后再说；纠正方式是在任务卡与检查清单中前置该项，并指定证据位置与负责人。对已经发生的失败保留原始日志与回退命令，区分“理解错、上下文缺失、工具失败、验证缺失、环境差异”五类原因，回写到「「AWS Bedrock」实查：计费档位、数据条款与沙箱边界」的检查清单。
7. **权限、合规与成本。** 权限按最小授权处理：围绕「「AWS Bedrock」实查：计费档位、数据条款与沙箱边界」只开放必要目录与工具，写操作与命令执行保留审批，敏感路径与密钥排除在上下文之外。数据侧注意：数据留在所选 AWS 区域，Bedrock 不将客户提示用于训练基础模型；支持 VPC 私有连接、KMS…；规则文件、提示词、提交信息与日志中都不应出现密钥、令牌或未脱敏的客户数据。成本口径同步记录：预算记录口径：按所选模型与推理模式计费（按需每 token…；若调用量或工时超出预算，先压缩上下文、换更小模型或缩小任务，而不是无上限重试。
8. **复盘与迁移。** 将本页的官方文档访问记录、命令输出、权限配置片段与核验记… 归档到约定位置，字段包含命令、版本、日期、结论与遗留项，供下次任务开始前先读（记录 D01-new-050）。跨工具或跨版本迁移前，把「围绕 AWS Bedrock 的定价、许可、数据条款…」的规则、命令与验收项映射到新环境，逐项确认等价后再切换，保留旧方案回滚路径。把本页与相关模块页面互链，形成“问题→模板→验证→复盘”的闭环，供团队在处理「AWS Bedrock 的多云模型托管平台选型…」时直接复用而不是重新摸索。

## 工具事实核验表

| 核验字段 | 核验事实（2026-12-16） |
| --- | --- |
| 核验对象与类别 | AWS Bedrock · 多云模型托管平台 · Amazon Web Services · （D01-new-050） |
| 定价档位与计费单位 | 按所选模型与推理模式计费（按需每 token、Provisioned Throughput 按小时、Batch 折扣），不同模型供应商价格不同，以 Bedrock 定价页为准。（D01-new-050） |
| 许可与分发 | 专有云服务（AWS 服务条款）；托管模型包括 Anthropic、Meta、Mistral、Amazon 等，各自许可/使用条款适用。（D01-new-050） |
| 数据留存/训练条款 | 数据留在所选 AWS 区域，Bedrock 不将客户提示用于训练基础模型；支持 VPC 私有连接、KMS 加密与 CloudTrail 审计，第三方模型数据条款仍需核对。（D01-new-050） |
| 上下文窗口与限制 | 上下文窗口按模型与区域；跨区域推理（cross-region inference profile）会改变可用模型与计费，需确认数据驻留要求。（D01-new-050） |
| 可用平台与模型 | AWS SDK/CLI、Converse API 统一多模型接口；支持 Guardrails、Knowledge Bases、Agents 与模型评测。（D01-new-050） |
| CLI/配置命令或快捷键实例 | `aws bedrock list-foundation-models；aws bedrock-runtime converse --model-id ... --messages ...；用 IAM 策略限制可调用模型与区域。`（D01-new-050） |
| 权限/沙箱能力 | IAM 最小权限限制 bedrock:InvokeModel 资源与模型 ARN；VPC 终结点与 KMS 加密保护数据；Guardrails 可拦截敏感输入输出，代码执行需独立沙箱。（D01-new-050） |
| 补充事实与适用版本 | Converse API 让多模型切换少改代码；需关注区域模型上市差异、跨区推理合规与 provisioned 容量成本，适合已有 AWS 合规体系的企业。适用版本：2026-12 当前服务版本（D01-new-050） |
| 官方来源 URL 与核验日期 | [Amazon Bedrock 文档](https://docs.aws.amazon.com/bedrock/latest/userguide/what-is-bedrock.html)；[Bedrock 定价](https://aws.amazon.com/bedrock/pricing/)；核验日期：2026-12-16（核验日期 2026-12-16；价格、配额与模型清单属易变信息，以官网当前结算/发布页为准。）（D01-new-050） |

## 可执行示例与命令模板

```bash
# 工具事实卡核验脚本（D01 ；核验日期：2026-12-16）
# 对象：AWS Bedrock（多云模型托管平台 / Amazon Web Services）
# 适用版本：2026-12 当前服务版本
aws bedrock list-foundation-models；aws bedrock-runtime converse --model-id ... --messages ...；用 IAM 策略限制可调用模型与区域。
# 权限/沙箱核对：IAM 最小权限限制 bedrock:InvokeModel 资源与模型 ARN；VPC 终结点与 KMS 加密保护数据；Guardrails 可拦截敏感输入输出…
# 数据条款核对：数据留在所选 AWS 区域，Bedrock 不将客户提示用于训练基础模型；支持 VPC 私有连接、KMS 加密与 CloudTrail 审计，第三方模型数据条款仍需核对。
# 官方来源：https://docs.aws.amazon.com/bedrock/latest/userguide/what-is-bedrock.html ； https://aws.amazon.com/bedrock/pricing/
# 记录：价格口径=按所选模型与推理模式计费（按需每 token、Provisioned Throughput 按小时…；限制=上下文窗口按模型与区域；跨区域推理（cross-region inference…
```

- 以上命令/模板针对 AWS Bedrock（多云模型托管平台 · Amazon Web…；运行前替换为你的实际路径、设备名、模型版本与端口（记录 D01-new-050）。
- 执行顺序建议（记录 D01-new-050）：先核对 Amazon Bedrock 文档的版本/章节，再运行 `aws bedrock list-foundation-models` 保存原始输出，最后对照清单归档。
- 若结果涉及寄存器、引脚、电气参数或工具价格许可，必须回到官方来源二次核对并记录核验日期 2026-12-16（记录 D01-new-050）。

## 判定矩阵

| 检查维度 | 「「AWS Bedrock」实查：计费档位、数据条款与沙箱边界」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核 |
| 事实来源 | 是否标注 Amazon Bedrock 文档版本或访问日期 | 来源记录与 URL | 通过 / 需复核 |
| 执行复现 | `aws bedrock list-foundation-models` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核 |
| 风险样例 | 是否覆盖 IAM 最小权限限制 bedrock:Inv… | 反例、日志或测试用例 | 通过 / 需复核 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 通过 / 需复核 |

## 反例与纠偏

1. **误区：** 在「「AWS Bedrock」实查：计费档位、数据条款与沙箱边界」中把「围绕 AWS Bedrock 的定价、许可、数据条款…」当成一句口号，没有写成可执行的验收标准；**纠正：** 改写为“运行 `aws bedrock list-foundation-models` 并通过 AWS Bedrock 价格档位/计费单位、许可、数据条款…”，同时留档输出与未覆盖边界。
2. **误区：** 处理「「AWS Bedrock」实查：计费档位、数据条款与沙箱边界」时忽略 IAM 最小权限限制 bedrock:InvokeM… 的触发条件，只按顺利路径测试；**纠正：** 为「「AWS Bedrock」实查：计费档位、数据条款与沙箱边界」补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区：** 撰写「「AWS Bedrock」实查：计费档位、数据条款与沙箱边界」时引用未标版本的二手资料或模型自造参数，替代 Amazon Bedrock 文档；**纠正：** 回到「「AWS Bedrock」实查：计费档位、数据条款与沙箱边界」所列官方来源核对版本/章节/日期，把不确定项标为需复核，不写成既成事实。
4. **误区：** 推进「「AWS Bedrock」实查：计费档位、数据条款与沙箱边界」时放任范围扩张、密钥进入上下文或无关文件被改写；**纠正：** 对「「AWS Bedrock」实查：计费档位、数据条款与沙箱边界」限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区：** 交付「「AWS Bedrock」实查：计费档位、数据条款与沙箱边界」时只记录成功结果，不保存失败尝试、耗时与成本口径（对象 AWS Bedrock（多云模型托管平台 ·…）；**纠正：** 为「「AWS Bedrock」实查：计费档位、数据条款与沙箱边界」用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 验收清单

- [ ] 已写明「「AWS Bedrock」实查：计费档位、数据条款与沙箱边界」的范围、禁止项与完成定义
- [ ] 已核对「「AWS Bedrock」实查：计费档位、数据条款与沙箱边界」所用 Amazon Bedrock 文档的版本/日期并记录核验日期 2026-12-16
- [ ] 已确认「「AWS Bedrock」实查：计费档位、数据条款与沙箱边界」关键参数价格口径：按所选模型与推理模式计费（按需每… 与 AWS Bedrock（多云模型托管平台 · Amazon Web Services） 实际版本一致
- [ ] 已运行「「AWS Bedrock」实查：计费档位、数据条款与沙箱边界」的 `aws bedrock list-foundation-models` 并保存输出、退出码或波形/日志证据
- [ ] 已为「「AWS Bedrock」实查：计费档位、数据条款与沙箱边界」的 IAM 最小权限限制 bedrock:Inv… 准备失败注入或反例检查
- [ ] 已确认「「AWS Bedrock」实查：计费档位、数据条款与沙箱边界」工具权限为最小授权、敏感数据已脱敏、未泄露密钥
- [ ] 已记录「「AWS Bedrock」实查：计费档位、数据条款与沙箱边界」的人工耗时/调用次数等成本口径与未解决遗留项
- [ ] 已将「「AWS Bedrock」实查：计费档位、数据条款与沙箱边界」与相关页面互链并在团队模板/记录中归档

## 相关页面

- 同模块关联：[r02-030-kiro.md](r02-030-kiro.md)
- 跨模块阅读 D03：[r02-001-gpio-debounce-contract.md](../d03-spec-driven/r02-001-gpio-debounce-contract.md)（记录 D01-new-050）
- 专栏入口：[index.mdx](../index.mdx)（记录 D01-new-050）

## 来源与核验日期

以下来源用于「「AWS Bedrock」实查：计费档位、数据条款与沙箱边界」口径核对（记录 D01-new-050），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- Amazon Bedrock 文档：[https://docs.aws.amazon.com/bedrock/latest/userguide/what-is-bedrock.html](https://docs.aws.amazon.com/bedrock/latest/userguide/what-is-bedrock.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D01-new-050）
- Bedrock 定价：[https://aws.amazon.com/bedrock/pricing/](https://aws.amazon.com/bedrock/pricing/)（2026-12-16 访问；核验日期：2026-12-16；记录 D01-new-050）
- Claude Code 文档：[https://docs.anthropic.com/en/docs/claude-code/overview](https://docs.anthropic.com/en/docs/claude-code/overview)（2026-12-16 访问；核验日期：2026-12-16；记录 D01-new-050）
- opencode 文档：[https://opencode.ai/docs/](https://opencode.ai/docs/)（2026-12-16 访问；核验日期：2026-12-16；记录 D01-new-050）

---

**上一篇**：[「Azure OpenAI」工具事实卡：定价、许可、命令与权限核验](./r02-049-azure-openai.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[Google Vertex AI 2026 工具核验：订阅/API、限制与 CLI 实操](./r02-051-google-vertex-ai.md)
