---
title: "深化：OpenRouter 事实卡：平台兼容与 WSL/容器的版本、价格与边界——官方来源复核"
description: "官方来源复核：围绕 OpenRouter 在电量计与电池均衡任务的选型补失败案例、跨工具对比、团队落地清单与可复现核验记录（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d01", "总览与工具选型", "工具事实卡", "bms-gauge"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
base_page: "d01-overview-tools/r04-025-tool-35-platform-compat.md"
fact_card: true
sources:
  - "OpenRouter 文档 · https://openrouter.ai/docs · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "OpenRouter 定价 · https://openrouter.ai/pricing · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "OpenAI 提示工程指南 · https://platform.openai.com/docs/guides/prompt-engineering · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Anthropic 上下文工程 · https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# OpenRouter 事实卡：平台兼容与 WSL/容器的版本、价格与边界——官方来源复核

面对「深化：OpenRouter 事实卡：平台兼容与 WSL/容器的版本、价格与边界——官方来源复核」，可靠做法是先固定对象、版本与证据，再讨论工具或模型选择；以下围绕「官方来源复核：围绕 OpenRouter 在电量计与电池均衡任务的选型补失败案例、跨工具对比…」展开。本页记录 D01-deepen-025：验收命令 `idf.py set-target esp32s3 && idf.py build`，通过标准为「逐项核对 OpenRouter 的价格档位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱…」，核验日期 2026-12-16。

## 工程锚点表：深化：OpenRouter 事实卡…（D01-deepen-025）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | OpenRouter（多模型 API 聚合网关 · OpenRouter） · 记录 D01-deepen-025 |
| 主题焦点 | 官方来源复核：围绕 OpenRouter 在电量计与电池均衡任务的选型补失败案例、跨工具对比、团队落地清单与可复现核验记录 · 记录 D01-deepen-025 |
| 关键参数/锚点 | 版本：2026-12 当前在线版本；命令：export OPENROUTER_API_KEY=...；在代码中设置 base_url=https://openrouter.ai/api/v1 …；计费口径：按模型 token… · 记录 D01-deepen-025 |
| 寄存器/事实/环境 | 许可：专有平台服务（OpenRouter 条款）；所路由的开源模型权重保留各自许可证，闭源模型受供应商条款约束。；权限：API key 可设置额度上限、模型白名单与 provider 限制；平台侧不执行代码，代码执行权限由调用方工具自行沙箱控制…；上下文：上下文窗口由所选模型决定，路由页面标明各模型最大上下文与最大输出；可显式指定… · 记录 D01-deepen-025 |
| 主验证命令 | `idf.py set-target esp32s3 && idf.py build` · 记录 D01-deepen-025 |
| 验收指标 | 逐项核对 OpenRouter 的价格档位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱、版本与来源日期（D01-deepen-025） · 记录 D01-deepen-025 |
| 适用版本/核验日期 | 2026-12 当前在线版本；核验日期：2026-12-16；核验日期：2026-12-16 · 记录 D01-deepen-025 |

## 核验事实列表（D01-deepen-025）

- **事实 1：** 工具身份：OpenRouter 属于多模型 API 聚合网关，厂商 OpenRouter，适用版本 2026-12 当前在线版本（D01-deepen-025）（补充：见「深化：OpenRouter 事实卡：平台兼容与 WSL/容器的版本、价格与边界——官方来源复核」）
- **事实 2：** 计费事实：按模型 token 用量计费并附平台费（默认约 5.5% 信用费，BYOK 费率不同），部分模型有免费档但限流；价格以各模型页与账单为准（D01-deepen-025）（补充：见「深化：OpenRouter 事实卡：平台兼容与 WSL/容器的版本、价格与边界——官方来源复核」）
- **事实 3：** 许可事实：专有平台服务（OpenRouter 条款）；所路由的开源模型权重保留各自许可证，闭源模型受供应商条款约束（D01-deepen-025）（补充：见「深化：OpenRouter 事实卡：平台兼容与 WSL/容器的版本、价格与边界——官方来源复核」）
- **事实 4：** 数据条款：请求经 OpenRouter 转发至模型供应商；默认不用于训练，但可配置数据收集策略/零留存路由；不同供应商留存规则需逐一核对（D01-deepen-025）（补充：见「深化：OpenRouter 事实卡：平台兼容与 WSL/容器的版本、价格与边界——官方来源复核」）
- **事实 5：** 上下文限制：上下文窗口由所选模型决定，路由页面标明各模型最大上下文与最大输出；可显式指定 provider 顺序与 fallback（D01-deepen-025）（补充：见「深化：OpenRouter 事实卡：平台兼容与 WSL/容器的版本、价格与边界——官方来源复核」）
- **事实 6：** 平台与模型：统一 OpenAI 兼容 API 与 Web 聊天；支持数百个模型（数量与上架状态变化，以模型列表为准）；可 BYOK（D01-deepen-025）（补充：见「深化：OpenRouter 事实卡：平台兼容与 WSL/容器的版本、价格与边界——官方来源复核」）
- **事实 7：** 命令示例：`export OPENROUTER_API_KEY=...；在代码中设置 base_url=https://openrouter.ai/api/v1；模型名如 vendor…`（D01-deepen-025）（补充：见「深化：OpenRouter 事实卡：平台兼容与 WSL/容器的版本、价格与边界——官方来源复核」）
- **事实 8：** 权限与沙箱：API key 可设置额度上限、模型白名单与 provider 限制；平台侧不执行代码，代码执行权限由调用方工具自行沙箱控制（D01-deepen-025）（补充：见「深化：OpenRouter 事实卡：平台兼容与 WSL/容器的版本、价格与边界——官方来源复核」）
- **事实 9：** 补充配置事实：支持模型路由、fallback、BYOK 与用量统计；适合做多模型回退与成本对比，但需固定模型版本并核对 provider 数据策略；场景电量计与电池均衡：SAADC 通道与增益配置、ADC 序列、库仑计中断/计数、均衡 GPIO 掩码与温度采样通道（D01-deepen-025）（补充：见「深化：OpenRouter 事实卡：平台兼容与 WSL/容器的版本、价格与边界——官方来源复核」）
- **事实 10：** 官方来源：OpenRouter 文档 https://openrouter.ai/docs；核验日期 2026-12-16（D01-deepen-025）（补充：见「深化：OpenRouter 事实卡：平台兼容与 WSL/容器的版本、价格与边界——官方来源复核」）

## 场景拆解与适用边界：深化：OpenRouter 事实卡…（D01-deepen-025）

本页从工程落地角度拆解「深化：OpenRouter 事实卡：平台兼容与 WSL/容器的版本…」，把「官方来源复核：围绕 OpenRouter 在电量计与电池均衡任务的选型补失败案例…」转成可执行的输入、动作、产物与证据，覆盖 OpenRouter（多模型 API 聚合网关 · OpenRouter）。

本页 tool-35-platform-compat-source-recheck 强调证据层级：编译通过不等于测试通过，主机模型通过也不等于上板通过；涉及官方来源复核：围绕 OpenRouter 在电量计与电池均衡任务的选型补失败案例… 的寄存器、时序或电气参数必须回到 OpenRouter 文档核对并标注验证方式（D01-deepen-025）。

对 tool-35-platform-compat-source-recheck 的后续维护：关注 OpenRouter 文档的版本更新与条款变化，定期检查 API key 可设置额度上限、模型白名单与 provider 限制；平台侧不执行代码…… 相关反例是否仍能复现；若工具、模型或芯片变更，先更新本页事实表与来源日期，再同步模板（D01-deepen-025）。

## 交付要点（8 条）（D01-deepen-025）

1. **范围与完成定义。** 面向「深化：OpenRouter 事实卡：平台兼容与 WSL/容器的版本…」，先签任务卡再动手：完成条件为逐项核对 OpenRouter 的价格档位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱、版本与来源日期…，禁止修改与 OpenRouter 的官方来源复核与电量计与电池均衡项目落地无关的文件、配置与依赖。记录 D01-deepen-025 的对象为 OpenRouter（多模型 API 聚合网关 · OpenRouter），范围为 OpenRouter 的官方来源复核与电量计与电池均衡项目落地。
2. **输入证据与上下文。** 输入上下文先给路径、章节与版本：主来源 OpenRouter 文档，并附许可：专有平台服务（OpenRouter 条款）；所路由的开源模型权重保留各自许可证，闭源模型受供应商条款约束。；权限：API key 可设置额度上限、模型白名单与… 的最小事实集；缺失字段先补来源，不让模型凭记忆猜测。本页输入标识 tool-35-platform-compat-source-recheck，来源锚点 OpenRouter 文档，禁止噪声旧套餐截图、未标版本的二手评测、过期价格与未脱敏的固件或原理图。
3. **事实参数与口径。** 事实层先锁定版本前提（2026-12 当前在线版本；核验日期：2026-12-16），再引用许可：专有平台服务（OpenRouter 条款）；所路由的开源模型权重保留各自许可证，闭源模型受供应商条款约束。；权限：API key 可设置额度上限、模型白名单与… 与版本：2026-12 当前在线版本；命令：export OPENROUTER_API_KEY=...；在代码中设置…；旧文章与当前官方文档冲突时以当前官方文档和可复现实验为准。核验口径 D01-deepen-025：参数版本：2026-12 当前在线版本；命令：export OPENROUTER_API_KEY=...；在代码中设置…；手册依据 2026-12 当前在线版本；核验日期：2026-12-16。
4. **执行步骤与复现。** 执行按小步推进：先运行 `export OPENROUTER_API_KEY=...` 记录基线，再实施与官方来源复核：围绕 OpenRouter 在电量计与电池均衡任务的选型补失败案例… 相关的最小改动，每步运行 `idf.py set-target esp32s3 && idf.py build` 并保存退出码、输出摘要与耗时。步骤记录 D01-deepen-025：基线命令 export OPENROUTER_API_KEY=...，验证命令 idf.py set-target esp32s3 && idf.py build。
5. **验证方法与通过标准。** 「深化：OpenRouter 事实卡：平台兼容与 WSL/容器的版本…」的通过标准不是“能跑”，而是逐项核对 OpenRouter 的价格档位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱、版本与来源日期… 可重复复现；涉及硬件时明确区分主机模型验证与上板验证，不得混写。通过标准（D01-deepen-025）：逐项核对 OpenRouter 的价格档位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱、版本与来源日期…；证据形态官方文档访问记录、版本命令输出、配置/权限片段、外部任务验收日志（D01-deepen-025）（补充：见「深化：OpenRouter 事实卡：平台兼容与 WSL/容器的版本、价格与边界——官方来源复核」）。
6. **失败模式与纠偏。** 重点检查 API key 可设置额度上限、模型白名单与 provider 限制；平台侧不执行代码…… 与请求经 OpenRouter 转发至模型供应商；默认不用于训练，但可配置数据收集策略…：前者影响功能正确性，后者影响可追溯性与验收有效性，两者都应有对应检查项或测试用例。反例记录（D01-deepen-025）：API key 可设置额度上限、模型白名单与 provider 限制；平台侧不执行代码……；次级风险请求经 OpenRouter 转发至模型供应商；默认不用于训练，但可配置数据收集策略…（补充：见「深化：OpenRouter 事实卡：平台兼容与 WSL/容器的版本、价格与边界——官方来源复核」）。
7. **权限数据与成本边界。** 把权限、脱敏与预算检查写入任务书与 hooks 门禁；不可逆操作（eFuse、量产烧录、写保护、签名密钥使用）必须人工确认并留痕（补充：见「深化：OpenRouter 事实卡：平台兼容与 WSL/容器的版本、价格与边界——官方来源复核」）。边界记录（D01-deepen-025）：请求经 OpenRouter 转发至模型供应商；默认不用于训练，但可配置数据收集策略/零留存路由…；固件镜像…；成本口径计费口径：按模型 token 用量计费并附平台费（默认约 5.5% 信用费…；按任务记录调用量、返工与人工复核工时…（补充：见「深化：OpenRouter 事实卡：平台兼容与 WSL/容器的版本、价格与边界——官方来源复核」）。
8. **归档复查与迁移。** 把官方文档访问记录、版本命令输出、配置/权限片段、外部任务验收日志（D01-deepen-025） 归档到约定目录，字段含命令、版本、日期、结论与遗留项；下次任务开始前先读上次记录避免重复踩坑（补充：见「深化：OpenRouter 事实卡：平台兼容与 WSL/容器的版本、价格与边界——官方来源复核」）。复查安排（D01-deepen-025）：下次重跑 idf.py set-target esp32s3 && idf.py build 并更新 2026-12 当前在线版本；核验日期：2026-12-16（补充：见「深化：OpenRouter 事实卡：平台兼容与 WSL/容器的版本、价格与边界——官方来源复核」）。

### 选型核验命令：OpenRouter（D01-deepen-025）

```bash
# 记录 D01-deepen-025｜工具：OpenRouter｜适用版本：2026-12 当前在线版本
# 1) 只读确认版本，记录官方来源核验日期 2026-12-16
export OPENROUTER_API_KEY=...
# 2) 核对计费、许可、数据条款与上下文限制（事实必须回到官方页面）
#    计费：按模型 token 用量计费并附平台费（默认约 5.5% 信用费，BYOK 费率不同），部分模型有免费档但限流；价格以各模型页与账单为准。
#    许可：专有平台服务（OpenRouter 条款）；所路由的开源模型权重保留各自许可证，闭源模型受供应商条款约束。
#    数据：请求经 OpenRouter 转发至模型供应商；默认不用于训练，但可配置数据收集策略/零留存路由；不同供应商留存规则需逐一核对。
# 3) 在 电量计与电池均衡 样例仓库运行固定验证，对比耗时与预算口径
pwd && git status --short && git diff --stat
idf.py set-target esp32s3 && idf.py build 2>&1 | tee /tmp/r04_D01-deepen-025.log
# 4) 记录选型结论、替代方案与下一次复查日期
# 官方来源：https://openrouter.ai/docs
```

### 选型判定矩阵（D01-deepen-025）

| 维度 | 「深化：OpenRouter 事实卡：平台兼容与…」核对内容 | 证据形式 |
| --- | --- | --- |
| 对象与版本 | OpenRouter（多模型 API 聚合网关 · OpenRouter） | 适用版本 2026-12 当前在线版本；记录 D01-deepen-025 |
| 权限与审批 | API key 可设置额度上限、模型白名单与 provider 限制；平台侧不执行代码，代码执行权限由调用方工具自行沙箱控制… | 审批/配置/日志证据 |
| 成本与配额 | 按模型 token 用量计费并附平台费（默认约 5.5% 信用费，BYOK 费率不同），部分模型有免费档但限流… | 账单或配额面板 + 人工工时 |
| 数据与合规 | 请求经 OpenRouter 转发至模型供应商；默认不用于训练，但可配置数据收集策略/零留存路由… | 隐私条款/DPA/脱敏清单 |
| 退出与迁移 | 导出规则与命令，保留替代工具复跑路径（深化：OpenRouter 事实卡…） | 迁移清单与回滚提交 |

## 风险矩阵：深化：OpenRouter 事实卡…（D01-deepen-025）

| 检查维度 | 「深化：OpenRouter 事实卡：平台兼容与 WSL…」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D01-deepen-025） |
| 事实来源 | 是否标注 OpenRouter 文档版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D01-deepen-025） |
| 执行复现 | `idf.py set-target esp32s3 && idf.py build` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D01-deepen-025） |
| 风险样例 | 是否覆盖 API key 可设置额度上限、模型白名单与 provider 限制… | 反例、日志或测试用例 | 记录 D01-deepen-025 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D01-deepen-025 |

## 常见误区（D01-deepen-025）

1. **误区（D01-deepen-025）：** 在「深化：OpenRouter 事实卡：平台兼容与 WSL…」中把「官方来源复核：围绕 OpenRouter 在电量计与电池均衡…」当口号，没有写成可执行验收标准（D01-deepen-025）；**纠正：** 改写为运行 `idf.py set-target esp32s3 && idf.py build` 并通过逐项核对 OpenRouter 的价格档位、许可、数据条款、上下文限制、平台模型…，留档输出与未覆盖边界。
2. **误区（D01-deepen-025）：** 处理「深化：OpenRouter 事实卡：平台兼容与 WSL…」时忽略 API key 可设置额度上限、模型白名单与 provider… 的触发条件，只按顺利路径测试（D01-deepen-025）；**纠正：** 为 D01-deepen-025 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D01-deepen-025）：** 撰写「深化：OpenRouter 事实卡：平台兼容与 WSL…」时引用未标版本的二手资料或模型自造参数，替代 OpenRouter 文档（D01-deepen-025）；**纠正：** 回到 D01-deepen-025 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对。
4. **误区（D01-deepen-025）：** 推进「深化：OpenRouter 事实卡：平台兼容与 WSL…」时放任范围扩张、密钥进入上下文或无关文件被改写（D01-deepen-025）；**纠正：** 对 D01-deepen-025 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D01-deepen-025）：** 交付「深化：OpenRouter 事实卡：平台兼容与 WSL…」时只记录成功结果，不保存失败尝试、耗时与成本口径（D01-deepen-025）；**纠正：** 为 D01-deepen-025 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 验收检查清单（D01-deepen-025）

- [ ] 已写明「深化：OpenRouter 事实卡：平台兼容与 WSL/容器的版本…」的范围、禁止项与完成定义（D01-deepen-025）
- [ ] 已核对 OpenRouter 文档的版本/章节并记录核验日期 2026-12-16（D01-deepen-025）（补充：见「深化：OpenRouter 事实卡：平台兼容与 WSL/容器的版本、价格与边界——官方来源复核」）
- [ ] 已确认关键参数版本：2026-12 当前在线版本；命令：export… 与 OpenRouter（多模型 API 聚合网关 ·… 实际版本一致（D01-deepen-025）（补充：见「深化：OpenRouter 事实卡：平台兼容与 WSL/容器的版本、价格与边界——官方来源复核」）
- [ ] 已运行 `idf.py set-target esp32s3 && idf.py build` 并保存输出、退出码或波形/日志证据（D01-deepen-025）（补充：见「深化：OpenRouter 事实卡：平台兼容与 WSL/容器的版本、价格与边界——官方来源复核」）
- [ ] 已为 API key 可设置额度上限、模型白名单与 provider… 准备失败注入或反例检查（D01-deepen-025）（补充：见「深化：OpenRouter 事实卡：平台兼容与 WSL/容器的版本、价格与边界——官方来源复核」）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D01-deepen-025）（补充：见「深化：OpenRouter 事实卡：平台兼容与 WSL/容器的版本、价格与边界——官方来源复核」）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D01-deepen-025）（补充：见「深化：OpenRouter 事实卡：平台兼容与 WSL/容器的版本、价格与边界——官方来源复核」）
- [ ] 已将本页与相关页面互链并在团队模板/记录中归档（D01-deepen-025）（补充：见「深化：OpenRouter 事实卡：平台兼容与 WSL/容器的版本、价格与边界——官方来源复核」）

## 参考与互链（D01-deepen-025）

- 基础页：[r04-025-tool-35-platform-compat.md](r04-025-tool-35-platform-compat.md)
- 同模块关联：[r04-deepen-023-tool-23-version-change-cost-anomaly.md](r04-deepen-023-tool-23-version-change-cost-anomaly.md)（补充：见「深化：OpenRouter 事实卡：平台兼容与 WSL/容器的版本、价格与边界——官方来源复核」）
- 跨模块阅读 D04：[r04-001-tool-01-config-rule.md](../d04-editor-cli-agents/r04-001-tool-01-config-rule.md)（补充：见「深化：OpenRouter 事实卡：平台兼容与 WSL/容器的版本、价格与边界——官方来源复核」）
- 专栏入口：[index.mdx](../index.mdx)（补充：见「深化：OpenRouter 事实卡：平台兼容与 WSL/容器的版本、价格与边界——官方来源复核」）

## 来源与核验日期（D01-deepen-025）

以下来源用于「深化：OpenRouter 事实卡：平台兼容与 WSL…」口径核对（记录 D01-deepen-025），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- OpenRouter 文档：[https://openrouter.ai/docs](https://openrouter.ai/docs)（2026-12-16 访问；核验日期：2026-12-16；记录 D01-deepen-025）（补充：见「深化：OpenRouter 事实卡：平台兼容与 WSL/容器的版本、价格与边界——官方来源复核」）
- OpenRouter 定价：[https://openrouter.ai/pricing](https://openrouter.ai/pricing)（2026-12-16 访问；核验日期：2026-12-16；记录 D01-deepen-025）（补充：见「深化：OpenRouter 事实卡：平台兼容与 WSL/容器的版本、价格与边界——官方来源复核」）
- OpenAI 提示工程指南：[https://platform.openai.com/docs/guides/prompt-engineering](https://platform.openai.com/docs/guides/prompt-engineering)（2026-12-16 访问；核验日期：2026-12-16；记录 D01-deepen-025）（补充：见「深化：OpenRouter 事实卡：平台兼容与 WSL/容器的版本、价格与边界——官方来源复核」）
- Anthropic 上下文工程：[https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)（2026-12-16 访问；核验日期：2026-12-16；记录 D01-deepen-025）（补充：见「深化：OpenRouter 事实卡：平台兼容与 WSL/容器的版本、价格与边界——官方来源复核」）

---

**上一篇**：[面向嵌入式硬件团队的 Neovim AI 插件（avante.nvim / CodeCom](./r04-deepen-024-tool-24-plugin-ext-training-exam.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[Ollama 在电源与电机项目中的中文任务与术语一致性要点——版本兼容矩阵](./r04-deepen-026-tool-36-chinese-terms-compat-matrix.md)
