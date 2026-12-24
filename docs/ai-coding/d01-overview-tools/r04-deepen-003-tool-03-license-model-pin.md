---
title: "深化：面向嵌入式硬件团队的 OpenAI Codex Cloud 许可与源码可得性核对——模型版本锁定"
description: "模型版本锁定：围绕 OpenAI Codex Cloud 在 Buck/LDO 电源树与纹波任务的选型补失败案例、跨工具对比、团队落地清单与可复现核验记录（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d01", "总览与工具选型", "工具事实卡", "buck-power"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
base_page: "d01-overview-tools/r04-003-tool-03-license.md"
fact_card: true
sources:
  - "Codex 文档 · https://developers.openai.com/codex/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "OpenAI Codex · https://openai.com/codex/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "OpenAI 提示工程指南 · https://platform.openai.com/docs/guides/prompt-engineering · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Anthropic 上下文工程 · https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# 面向嵌入式硬件团队的 OpenAI Codex Cloud 许可与源码可得性核对——模型版本锁定

面对「深化：面向嵌入式硬件团队的 OpenAI Codex Cloud 许可与源码可得性核对——模型版本锁定」，可靠做法是先固定对象、版本与证据，再讨论工具或模型选择；以下围绕「模型版本锁定：围绕 OpenAI Codex Cloud 在 Buck/LDO 电源树与纹波…」展开。本页记录 D01-deepen-003：验收命令 `idf.py set-target esp32s3 && idf.py build`，通过标准为「逐项核对 OpenAI Codex Cloud 的价格档位、许可、数据条款、上下文限制、平台模型、命令…」，核验日期 2026-12-16。

## 输入与约束锚点：深化：面向嵌入式硬件团队的…（D01-deepen-003）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | OpenAI Codex Cloud（云端异步编码代理 · OpenAI） · 记录 D01-deepen-003 |
| 主题焦点 | 模型版本锁定：围绕 OpenAI Codex Cloud 在 Buck/LDO 电源树与纹波任务的选型补失败案例、跨工具对比、团队落地清单与可复现核验记录 · 记录 D01-deepen-003 |
| 关键参数/锚点 | 版本：2026-12 当前在线版；命令：在任务框 @仓库发起，选择分支与环境变量；可在界面查看执行日志并提交 PR，无本地 CLI 命令。；计费口径：包含在 ChatGPT Plus/Pro/Business/Enterprise 的… · 记录 D01-deepen-003 |
| 寄存器/事实/环境 | 许可：专有云服务（OpenAI 条款），客户端与仓库连接器另受各自许可约束。；权限：云端容器隔离，按仓库权限与环境变量白名单执行；联网与安装包能力受环境配置控制，需审查任务产生的 diff。；上下文：每个任务在隔离容器中运行，上下文从仓库检出与任务说明构建；并行任务数受套餐配额限制。· 记录 D01-deepen-003 |
| 主验证命令 | `idf.py set-target esp32s3 && idf.py build` · 记录 D01-deepen-003 |
| 验收指标 | 逐项核对 OpenAI Codex Cloud 的价格档位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱、版本与来源日期（D01-deepen-003） · 记录 D01-deepen-003 |
| 适用版本/核验日期 | 2026-12 当前在线版；核验日期：2026-12-16；核验日期：2026-12-16 · 记录 D01-deepen-003 |

## 事实与参数记录（D01-deepen-003）

- **事实 1：** 工具身份：OpenAI Codex Cloud 属于云端异步编码代理，厂商 OpenAI，适用版本 2026-12 当前在线版（D01-deepen-003）（补充：见「深化：面向嵌入式硬件团队的 OpenAI Codex Cloud 许可与源码可得性核对——模型版本锁定」）
- **事实 2：** 计费事实：包含在 ChatGPT Plus/Pro/Business/Enterprise 的 Codex 用量中，按任务与代码库规模消耗额度；超额或 API 模式按官网计费（D01-deepen-003）（补充：见「深化：面向嵌入式硬件团队的 OpenAI Codex Cloud 许可与源码可得性核对——模型版本锁定」）
- **事实 3：** 许可事实：专有云服务（OpenAI 条款），客户端与仓库连接器另受各自许可约束（D01-deepen-003）（补充：见「深化：面向嵌入式硬件团队的 OpenAI Codex Cloud 许可与源码可得性核对——模型版本锁定」）
- **事实 4：** 数据条款：代码在 OpenAI 云端沙箱克隆并执行；数据留存、训练与区域选项由组织设置和 OpenAI 企业隐私条款决定，私有仓库需显式授权（D01-deepen-003）（补充：见「深化：面向嵌入式硬件团队的 OpenAI Codex Cloud 许可与源码可得性核对——模型版本锁定」）
- **事实 5：** 上下文限制：每个任务在隔离容器中运行，上下文从仓库检出与任务说明构建；并行任务数受套餐配额限制（D01-deepen-003）（补充：见「深化：面向嵌入式硬件团队的 OpenAI Codex Cloud 许可与源码可得性核对——模型版本锁定」）
- **事实 6：** 平台与模型：Web 与 ChatGPT 侧入口，可连接 GitHub 仓库；任务以分支/PR 形式返回，支持解释与测试输出（D01-deepen-003）（补充：见「深化：面向嵌入式硬件团队的 OpenAI Codex Cloud 许可与源码可得性核对——模型版本锁定」）
- **事实 7：** 命令示例：`在任务框 @仓库 发起，选择分支与环境变量；可在界面查看执行日志并提交 PR，无本地 CLI 命令`（D01-deepen-003）（补充：见「深化：面向嵌入式硬件团队的 OpenAI Codex Cloud 许可与源码可得性核对——模型版本锁定」）
- **事实 8：** 权限与沙箱：云端容器隔离，按仓库权限与环境变量白名单执行；联网与安装包能力受环境配置控制，需审查任务产生的 diff（D01-deepen-003）（补充：见「深化：面向嵌入式硬件团队的 OpenAI Codex Cloud 许可与源码可得性核对——模型版本锁定」）
- **事实 9：** 补充配置事实：支持环境配置（setup 脚本、环境变量）与并行任务；适合把明确的小任务异步分派后人工审 PR；场景 Buck/LDO 电源树与纹波：STM32G4 PWR_CR1/PWR_SCR 与 RCC_CR/PLLCFGR；ESP-IDF 电源管理配置；RP2040 PLL_SYS…（D01-deepen-003）（补充：见「深化：面向嵌入式硬件团队的 OpenAI Codex Cloud 许可与源码可得性核对——模型版本锁定」）
- **事实 10：** 官方来源：Codex 文档 https://developers.openai.com/codex/；核验日期 2026-12-16（D01-deepen-003）（补充：见「深化：面向嵌入式硬件团队的 OpenAI Codex Cloud 许可与源码可得性核对——模型版本锁定」）

## 场景拆解与适用边界：深化：面向嵌入式硬件团队的…（D01-deepen-003）

「深化：面向嵌入式硬件团队的 OpenAI Codex Cloud…」不假设读者已记住手册细节，因此把对象 OpenAI Codex Cloud（云端异步编码代理 · OpenAI） 的关键寄存器/命令、来源版本与失败样例都写在本页。

团队复用时，把 tool-03-license-model-pin 对应的任务书、反例与检查清单放入模板库，并在设计评审或合并前核对云端容器隔离，按仓库权限与环境变量白名单执行；联网与安装包能力受环境配置控制，需审查任务产生的…、代码在 OpenAI 云端沙箱克隆并执行；数据留存、训练与区域选项由组织设置和 OpenAI…… 与成本口径计费口径：包含在 ChatGPT Plus/Pro/Business…；按任务记录调用量、返工与人工复核工时…，避免同类问题在 OpenAI Codex Cloud（云端异步编码代理 · OpenAI） 上重复出现。

页面 D01-deepen-003 的算例只用于说明口径：本页算例（示例条件，非实测）：12 位原始码 1313/4095、Vref 3300 mV → 1058 mV；周期 2313 tick、占空比 612‰ → 比较值 1416；1513 mA 经 23 mΩ 检流 → 347 mV；输入 2213 token、输出 613 token 按 0.30/1.20 美元每百万 token 估算 \$0.0014。；涉及硬件实测值时需补充仪器型号、量程、环境与原始波形，不得把示例计算冒充台架实测（补充：见「深化：面向嵌入式硬件团队的 OpenAI Codex Cloud 许可与源码可得性核对——模型版本锁定」）。

## 操作要点（8 条）（D01-deepen-003）

1. **范围与完成定义。** 在「深化：面向嵌入式硬件团队的 OpenAI Codex Cloud…」开始前固定范围：对象是 OpenAI Codex Cloud（云端异步编码代理 · OpenAI），验收以「逐项核对 OpenAI Codex Cloud 的价格档位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱…」为唯一完成定义，超出部分记录到后续清单。记录 D01-deepen-003 的对象为 OpenAI Codex Cloud（云端异步编码代理 · OpenAI），范围为 OpenAI Codex Cloud 的模型版本锁定与 Buck/LDO 电源树与纹波…。
2. **输入证据与上下文。** 整理「深化：面向嵌入式硬件团队的 OpenAI Codex Cloud…」输入时区分常驻规则、任务输入与按需证据三层：常驻层放许可：专有云服务（OpenAI 条款），客户端与仓库连接器另受各自许可约束。；权限：云端容器隔离，按仓库权限与环境变量白名单执行；联网与安装包能力受环境配置控制…，按需层只给与版本：2026-12 当前在线版；命令：在任务框 @仓库发起，选择分支与环境变量；可在界面查看执行日志并提交 PR，无本地… 相关的片段，旧套餐截图、未标版本的二手评测、过期价格与未脱敏的固件或原理图全部排除。本页输入标识 tool-03-license-model-pin，来源锚点 Codex 文档，禁止噪声旧套餐截图、未标版本的二手评测、过期价格与未脱敏的固件或原理图。
3. **事实参数与口径。** 「深化：面向嵌入式硬件团队的 OpenAI Codex Cloud…」涉及的核心事实包括版本：2026-12 当前在线版；命令：在任务框 @仓库发起，选择分支与环境变量；可在界面查看执行日志并提交 PR，无本地… 与许可：专有云服务（OpenAI 条款），客户端与仓库连接器另受各自许可约束。；权限：云端容器隔离，按仓库权限与环境变量白名单执行；联网与安装包能力受环境配置控制…；引用官方手册时保留版本、章节、URL 与核验日期 2026-12-16，无法核验的标为待上板/待手册核对。核验口径 D01-deepen-003：参数版本：2026-12 当前在线版；命令：在任务框 @仓库发起，选择分支与环境变量；可在界面查看执行日志并提交 PR，无本地…；手册依据 2026-12 当前在线版；核验日期：2026-12-16。
4. **执行步骤与复现。** 执行按小步推进：先运行 `在任务框 @仓库 发起，选择分支与环境变量` 记录基线，再实施与模型版本锁定：围绕 OpenAI Codex Cloud 在 Buck/LDO 电源树与纹波… 相关的最小改动，每步运行 `idf.py set-target esp32s3 && idf.py build` 并保存退出码、输出摘要与耗时。步骤记录 D01-deepen-003：基线命令在任务框 @仓库发起，选择分支与环境变量，验证命令 idf.py set-target esp32s3 && idf.py build。
5. **验证方法与通过标准。** 验证证据必须覆盖逐项核对 OpenAI Codex Cloud 的价格档位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱…：保留官方文档访问记录、版本命令输出、配置/权限片段、外部任务验收日志（D01-deepen-003），口头“应该可以”不算通过；命令输出、测试计数、寄存器读回或波形才是验收依据。通过标准（D01-deepen-003）：逐项核对 OpenAI Codex Cloud 的价格档位、许可、数据条款、上下文限制、平台模型、命令、权限沙箱…；证据形态官方文档访问记录、版本命令输出、配置/权限片段、外部任务验收日志（D01-deepen-003）（补充：见「深化：面向嵌入式硬件团队的 OpenAI Codex Cloud 许可与源码可得性核对——模型版本锁定」）。
6. **失败模式与纠偏。** 「深化：面向嵌入式硬件团队的 OpenAI Codex Cloud…」的风险清单至少包含云端容器隔离，按仓库权限与环境变量白名单执行；联网与安装包能力受环境配置控制，需审查任务产生的…；纠正方式是在最小复现中复现该风险、修复后补回归断言并保留失败日志。反例记录（D01-deepen-003）：云端容器隔离，按仓库权限与环境变量白名单执行；联网与安装包能力受环境配置控制，需审查任务产生的…；次级风险代码在 OpenAI 云端沙箱克隆并执行；数据留存、训练与区域选项由组织设置和 OpenAI……（补充：见「深化：面向嵌入式硬件团队的 OpenAI Codex Cloud 许可与源码可得性核对——模型版本锁定」）。
7. **权限数据与成本边界。** 把权限、脱敏与预算检查写入任务书与 hooks 门禁；不可逆操作（eFuse、量产烧录、写保护、签名密钥使用）必须人工确认并留痕（补充：见「深化：面向嵌入式硬件团队的 OpenAI Codex Cloud 许可与源码可得性核对——模型版本锁定」）。边界记录（D01-deepen-003）：代码在 OpenAI 云端沙箱克隆并执行；数据留存、训练与区域选项由组织设置和 OpenAI…；固件镜像…；成本口径计费口径：包含在 ChatGPT Plus/Pro/Business…；按任务记录调用量、返工与人工复核工时…（补充：见「深化：面向嵌入式硬件团队的 OpenAI Codex Cloud 许可与源码可得性核对——模型版本锁定」）。
8. **归档复查与迁移。** 把官方文档访问记录、版本命令输出、配置/权限片段、外部任务验收日志（D01-deepen-003） 归档到约定目录，字段含命令、版本、日期、结论与遗留项；下次任务开始前先读上次记录避免重复踩坑（补充：见「深化：面向嵌入式硬件团队的 OpenAI Codex Cloud 许可与源码可得性核对——模型版本锁定」）。复查安排（D01-deepen-003）：下次重跑 idf.py set-target esp32s3 && idf.py build 并更新 2026-12 当前在线版；核验日期：2026-12-16（补充：见「深化：面向嵌入式硬件团队的 OpenAI Codex Cloud 许可与源码可得性核对——模型版本锁定」）。

### 选型核验命令：OpenAI Codex Cloud（D01-deepen-003）

```bash
# 记录 D01-deepen-003｜工具：OpenAI Codex Cloud｜适用版本：2026-12 当前在线版
# 1) 只读确认版本，记录官方来源核验日期 2026-12-16
在任务框 @仓库 发起，选择分支与环境变量
# 2) 核对计费、许可、数据条款与上下文限制（事实必须回到官方页面）
#    计费：包含在 ChatGPT Plus/Pro/Business/Enterprise 的 Codex 用量中，按任务与代码库规模消耗额度；超额或 API 模式按官网计费。
#    许可：专有云服务（OpenAI 条款），客户端与仓库连接器另受各自许可约束。
#    数据：代码在 OpenAI 云端沙箱克隆并执行；数据留存、训练与区域选项由组织设置和 OpenAI 企业隐私条款决定，私有仓库需显式授权。
# 3) 在 Buck/LDO 电源树与纹波 样例仓库运行固定验证，对比耗时与预算口径
pwd && git status --short && git diff --stat
idf.py set-target esp32s3 && idf.py build 2>&1 | tee /tmp/r04_D01-deepen-003.log
# 4) 记录选型结论、替代方案与下一次复查日期
# 官方来源：https://developers.openai.com/codex/
```

### 选型判定矩阵（D01-deepen-003）

| 维度 | 「深化：面向嵌入式硬件团队的 OpenAI…」核对内容 | 证据形式 |
| --- | --- | --- |
| 对象与版本 | OpenAI Codex Cloud（云端异步编码代理 · OpenAI） | 适用版本 2026-12 当前在线版；记录 D01-deepen-003 |
| 权限与审批 | 云端容器隔离，按仓库权限与环境变量白名单执行；联网与安装包能力受环境配置控制，需审查任务产生的 diff。| 审批/配置/日志证据 |
| 成本与配额 | 包含在 ChatGPT Plus/Pro/Business/Enterprise 的 Codex 用量中… | 账单或配额面板 + 人工工时 |
| 数据与合规 | 代码在 OpenAI 云端沙箱克隆并执行；数据留存、训练与区域选项由组织设置和 OpenAI 企业隐私条款决定… | 隐私条款/DPA/脱敏清单 |
| 退出与迁移 | 导出规则与命令，保留替代工具复跑路径（深化：面向嵌入式硬件团队的 OpenAI…） | 迁移清单与回滚提交 |

## 记录与判定表：深化：面向嵌入式硬件团队的…（D01-deepen-003）

| 检查维度 | 「深化：面向嵌入式硬件团队的 OpenAI Codex…」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D01-deepen-003） |
| 事实来源 | 是否标注 Codex 文档版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D01-deepen-003） |
| 执行复现 | `idf.py set-target esp32s3 && idf.py build` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D01-deepen-003） |
| 风险样例 | 是否覆盖云端容器隔离，按仓库权限与环境变量白名单执行… | 反例、日志或测试用例 | 记录 D01-deepen-003 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D01-deepen-003 |

## 易错点对照（D01-deepen-003）

1. **误区（D01-deepen-003）：** 在「深化：面向嵌入式硬件团队的 OpenAI Codex Cloud…」中把「模型版本锁定：围绕 OpenAI Codex Cloud 在 Buck…」当口号，没有写成可执行验收标准（D01-deepen-003）；**纠正：** 改写为运行 `idf.py set-target esp32s3 && idf.py build` 并通过逐项核对 OpenAI Codex Cloud 的价格档位、许可、数据条款…，留档输出与未覆盖边界。
2. **误区（D01-deepen-003）：** 处理「深化：面向嵌入式硬件团队的 OpenAI Codex Cloud…」时忽略云端容器隔离，按仓库权限与环境变量白名单执行… 的触发条件，只按顺利路径测试（D01-deepen-003）；**纠正：** 为 D01-deepen-003 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D01-deepen-003）：** 撰写「深化：面向嵌入式硬件团队的 OpenAI Codex Cloud…」时引用未标版本的二手资料或模型自造参数，替代 Codex 文档（D01-deepen-003）；**纠正：** 回到 D01-deepen-003 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对。
4. **误区（D01-deepen-003）：** 推进「深化：面向嵌入式硬件团队的 OpenAI Codex Cloud…」时放任范围扩张、密钥进入上下文或无关文件被改写（D01-deepen-003）；**纠正：** 对 D01-deepen-003 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D01-deepen-003）：** 交付「深化：面向嵌入式硬件团队的 OpenAI Codex Cloud…」时只记录成功结果，不保存失败尝试、耗时与成本口径（D01-deepen-003）；**纠正：** 为 D01-deepen-003 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 交付前自查（D01-deepen-003）

- [ ] 已写明「深化：面向嵌入式硬件团队的 OpenAI Codex Cloud…」的范围、禁止项与完成定义（D01-deepen-003）
- [ ] 已核对 Codex 文档的版本/章节并记录核验日期 2026-12-16（D01-deepen-003）（补充：见「深化：面向嵌入式硬件团队的 OpenAI Codex Cloud 许可与源码可得性核对——模型版本锁定」）
- [ ] 已确认关键参数版本：2026-12 当前在线版；命令：在任务框 @仓库发起，选择分支与环境变量… 与 OpenAI Codex Cloud（云端异步编码代理 ·… 实际版本一致（D01-deepen-003）（补充：见「深化：面向嵌入式硬件团队的 OpenAI Codex Cloud 许可与源码可得性核对——模型版本锁定」）
- [ ] 已运行 `idf.py set-target esp32s3 && idf.py build` 并保存输出、退出码或波形/日志证据（D01-deepen-003）（补充：见「深化：面向嵌入式硬件团队的 OpenAI Codex Cloud 许可与源码可得性核对——模型版本锁定」）
- [ ] 已为云端容器隔离，按仓库权限与环境变量白名单执行… 准备失败注入或反例检查（D01-deepen-003）（补充：见「深化：面向嵌入式硬件团队的 OpenAI Codex Cloud 许可与源码可得性核对——模型版本锁定」）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D01-deepen-003）（补充：见「深化：面向嵌入式硬件团队的 OpenAI Codex Cloud 许可与源码可得性核对——模型版本锁定」）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D01-deepen-003）（补充：见「深化：面向嵌入式硬件团队的 OpenAI Codex Cloud 许可与源码可得性核对——模型版本锁定」）
- [ ] 已将本页与相关页面互链并在团队模板/记录中归档（D01-deepen-003）（补充：见「深化：面向嵌入式硬件团队的 OpenAI Codex Cloud 许可与源码可得性核对——模型版本锁定」）

## 相关条目（D01-deepen-003）

- 基础页：[r04-003-tool-03-license.md](r04-003-tool-03-license.md)
- 同模块关联：[r04-deepen-010-tool-10-rules-file-exit-drill.md](r04-deepen-010-tool-10-rules-file-exit-drill.md)（补充：见「深化：面向嵌入式硬件团队的 OpenAI Codex Cloud 许可与源码可得性核对——模型版本锁定」）
- 跨模块阅读 D04：[r04-001-tool-01-config-rule.md](../d04-editor-cli-agents/r04-001-tool-01-config-rule.md)（补充：见「深化：面向嵌入式硬件团队的 OpenAI Codex Cloud 许可与源码可得性核对——模型版本锁定」）
- 专栏入口：[index.mdx](../index.mdx)（补充：见「深化：面向嵌入式硬件团队的 OpenAI Codex Cloud 许可与源码可得性核对——模型版本锁定」）

## 来源与核验日期（D01-deepen-003）

以下来源用于「深化：面向嵌入式硬件团队的 OpenAI Codex…」口径核对（记录 D01-deepen-003），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- Codex 文档：[https://developers.openai.com/codex/](https://developers.openai.com/codex/)（2026-12-16 访问；核验日期：2026-12-16；记录 D01-deepen-003）（补充：见「深化：面向嵌入式硬件团队的 OpenAI Codex Cloud 许可与源码可得性核对——模型版本锁定」）
- OpenAI Codex：[https://openai.com/codex/](https://openai.com/codex/)（2026-12-16 访问；核验日期：2026-12-16；记录 D01-deepen-003）
- OpenAI 提示工程指南：[https://platform.openai.com/docs/guides/prompt-engineering](https://platform.openai.com/docs/guides/prompt-engineering)（2026-12-16 访问；核验日期：2026-12-16；记录 D01-deepen-003）（补充：见「深化：面向嵌入式硬件团队的 OpenAI Codex Cloud 许可与源码可得性核对——模型版本锁定」）
- Anthropic 上下文工程：[https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)（2026-12-16 访问；核验日期：2026-12-16；记录 D01-deepen-003）（补充：见「深化：面向嵌入式硬件团队的 OpenAI Codex Cloud 许可与源码可得性核对——模型版本锁定」）

---

**上一篇**：[OpenAI Codex CLI 计费口径与预算上限评估：模拟与电源项目选型——权限边界实](./r04-deepen-002-tool-02-pricing-perm-boundary.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[Gemini CLI 事实卡：数据留存与训练条款的版本、价格与边界——数据条款变更应对](./r04-deepen-004-tool-04-data-terms-terms-change.md)
