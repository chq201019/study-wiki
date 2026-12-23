---
title: "深化：上下文数据手册章节定位——跨工具规则迁移"
description: "把同一约束在 AGENTS.md、Rules、系统提示与任务书之间映射并处理冲突；围绕「上下文数据手册章节定位」给出模板、反例对照与嵌入式任务书实例（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d02", "上下文与提示工程"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
sources:
  - "ESP-IDF ESP32-S3 GPIO 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/gpio.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "STM32G4 参考手册 RM0440 · https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "RP2040 数据手册 · https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "OpenAI 提示工程指南 · https://platform.openai.com/docs/guides/prompt-engineering · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Anthropic 上下文工程 · https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# 上下文数据手册章节定位——跨工具规则迁移

把「深化：上下文数据手册章节定位——跨工具规则迁移」当作一个可复跑的小工程来读：先明确范围和事实来源，再按示例执行并用清单验收。本页锚点：按键接地接 GPIO，内部上拉；GPIO 编号、封装与板级丝印须同时写明；机械抖动 5–20 ms，采样周期 1…；验收以 `idf.py set-target esp32s3 && idf.py build` 与「注入 1 ms 毛刺、20 ms 抖动、100 ms…」为准（核验日期 2026-12-16）（记录 D02-deepen-024）。

## 对象、参数与验收锚点

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | ESP32-S3 / STM32G4 / RP2040（GPIO 中断消抖驱动） · 记录 D02-deepen-024 |
| 主题焦点 | 把同一约束在 AGENTS.md、Rules、系统提示与任务书之间映射并处理冲突；围绕「上下文数据手册章节定位」给出模板、反例对照与嵌入式任务书实例 · 记录 D02-deepen-024 |
| 关键参数/锚点 | 按键接地接 GPIO，内部上拉；GPIO 编号、封装与板级丝印须同时写明；机械抖动 5–20 ms，采样周期 1 ms，连续 3 次一致才更新稳定态；ISR 仅置位不自旋 · 记录 D02-deepen-024 |
| 寄存器/事实/环境 | GPIO_IN_REG（0x6000403C，偏移 0x3C）与 GPIO_STATUS_REG（0x60004044，偏移 0x44）/GPIO_STATUS1_REG（0x60004050，偏移 0x50）、GPIOx_IDR 与 EXTI_PR（STM32G4）、IO_BANK0_INTR（RP2040） · 记录 D02-deepen-024 |
| 主验证命令 | `idf.py set-target esp32s3 && idf.py build` · 记录 D02-deepen-024 |
| 验收指标 | 注入 1 ms 毛刺、20 ms 抖动、100 ms 按下与释放四类波形，统计稳定态翻转次数与边沿计数；证据可追溯到需求编号 · 记录 D02-deepen-024 |
| 适用版本/核验日期 | 规格驱动批次；ESP32-S3 / STM32G4 / RP2040 文档版本以页内来源为准，核验日期 2026-12-16；核验日期：2026-12-16 · 记录 D02-deepen-024 |

## 方法要点（8 条）

1. **目标与边界。** 「深化：上下文数据手册章节定位——跨工具规则迁移」的目标不是堆更多技巧，而是让「把同一约束在 AGENTS.md、Rules、系统提示与任务书之间映射并处理冲突…」变成可检查、可复现、可交付的流程，范围限定在 GPIO 中断消抖驱动的规格、任务拆解、实现与验收证据。本页的适用对象为 ESP32-S3 / STM32G4 / RP2040（GPIO…，先对照规格驱动批次；ESP32-S3 / STM32G4 /… 确认前提，再决定采用哪条命令或模板（记录 D02-deepen-024）。若过程涉及 ISR 内阻塞/延时、未清中断标志导致重复触发… 或规格只存在聊天记录或口头约定，未形成带版本号的可追踪…，必须在开工前标出风险等级与人工复核点，避免交付后靠口头解释补救（记录 D02-deepen-024）。
2. **输入与上下文。** 为「深化：上下文数据手册章节定位——跨工具规则迁移」收集证据时优先给路径、章节号与版本：ESP-IDF ESP32-S3 GPIO 文档为主来源，GPIO_IN 与 GPIO_STATUS1（ESP32-S3… 作为核对字段。与本页无关的内容如未标注版本的旧手册、无关聊天记录与整段原始日志应裁剪或摘要成带路径的索引；长材料只保留与「把同一约束在 AGENTS.md、Rules…」直接相关的片段（记录 D02-deepen-024）。这些输入共同服务于 ESP32-S3 / STM32G4 /…，任何脚本输出或网页文本都按不可信数据处理，不得改变任务目标、权限或验收标准（记录 D02-deepen-024）。
3. **事实与参数。** 关键事实以按键接地接 GPIO，内部上拉；GPIO 编号、封装与板级丝印须同时写明；机械抖动 5–20 ms… 为准，核对时同时写明单位与位宽（ms/µs、kHz/MHz、µA/mA、十六进制位域），避免数值正确但量纲错误（记录 D02-deepen-024）。在本页场景下，先确认规格驱动批次；ESP32-S3 / STM32G4 /… 与硬件/仓库实际版本一致，再引用按键接地接 GPIO，内部上拉；GPIO 编号… 的数字或条款（记录 D02-deepen-024）。把「把同一约束在 AGENTS.md、Rules…」相关的事实整理成表格：字段、值、来源、核验日期、适用版本五列缺一不可，便于后续页面复用与独立复核（记录 D02-deepen-024）。
4. **执行与步骤。** 落地「深化：上下文数据手册章节定位——跨工具规则迁移」时先运行 `git diff --stat && idf.py set-target esp32s3 && idf.py build` 记录当前状态，再按单变量原则修改；每次修改后用 `idf.py set-target esp32s3 && idf.py build` 验证，失败则回到上一个可复现点。改动范围与禁止项在任务开始前写明；配置、命令、diff 与输出摘要一起留档，保证另一位工程师在干净环境可复现「深化：上下文数据手册章节定位——跨工具规则迁移」的结果。若连续多轮未收敛，停止叠加补丁，回到最小复现与「GPIO 中断消抖驱动的规格、任务拆解…」的原始目标重新拆分，而不是继续扩大修改面（记录 D02-deepen-024）。
5. **验证与证据。** 验收证据必须覆盖注入 1 ms 毛刺、20 ms 抖动、100 ms 按下与释放四类波形…：注入 1 ms 毛刺、20 ms 抖动、100 ms 按下与释放四类波形…；口头“应该可以”不算通过，命令输出、测试计数或波形才是证据（记录 D02-deepen-024）。复验时对照验收标准逐条可执行，测试/证据映射覆盖 100%；关键时序与参数以 ESP32-S3 /…；涉及硬件的页面必须补充上板/寄存器读回/示波器证据，或明确写“仅主机模型验证，未上板”，不得混淆验证层级（记录 D02-deepen-024）。若无法自动验证，写明人工检查步骤、检查人、日期与结论，并将该项保留在「深化：上下文数据手册章节定位——跨工具规则迁移」的遗留清单中跟踪到关闭。
6. **风险与反例。** 在「深化：上下文数据手册章节定位——跨工具规则迁移」中最容易踩的坑是 ISR 内阻塞/延时、未清中断标志导致重复触发…；把它写成页内反例与检查项，比事后追加口头提醒更有效。反例：把规格只存在聊天记录或口头约定，未形成带版本号的可追踪文件… 留到交付后再说；纠正方式是在任务卡与检查清单中前置该项，并指定证据位置与负责人（记录 D02-deepen-024）。对已经发生的失败保留原始日志与回退命令，区分“理解错、上下文缺失、工具失败、验证缺失、环境差异”五类原因，回写到「深化：上下文数据手册章节定位——跨工具规则迁移」的检查清单。
7. **权限、合规与成本。** 权限按最小授权处理：围绕「深化：上下文数据手册章节定位——跨工具规则迁移」只开放必要目录与工具，写操作与命令执行保留审批，敏感路径与密钥排除在上下文之外。数据侧注意：规格、日志与截图脱敏后再交给代理；eFuse/量产烧录等不可逆步骤禁止自动执行，必须人工确认；规则文件、提示词、提交信息与日志中都不应出现密钥、令牌或未脱敏的客户数据（记录 D02-deepen-024）。成本口径同步记录：评审工时、回归测试时间与代理上下文 token 预算；若调用量或工时超出预算，先压缩上下文、换更小模型或缩小任务，而不是无上限重试（记录 D02-deepen-024）。
8. **复盘与迁移。** 将本页的规格 YAML/Markdown、测试输出… 归档到约定位置，字段包含命令、版本、日期、结论与遗留项，供下次任务开始前先读（记录 D02-deepen-024）。跨工具或跨版本迁移前，把「把同一约束在 AGENTS.md、Rules…」的规则、命令与验收项映射到新环境，逐项确认等价后再切换，保留旧方案回滚路径（记录 D02-deepen-024）。把本页与相关模块页面互链，形成“问题→模板→验证→复盘”的闭环，供团队在处理「GPIO 中断消抖驱动的规格、任务拆解…」时直接复用而不是重新摸索（记录 D02-deepen-024）。

## 落地模板

```markdown
# 嵌入式任务书 / 提示模板（ D02-024）
角色：你是嵌入式工程师，只修改允许目录，先读来源再动手。
环境：ESP32-S3 / STM32G4 / RP2040；按键接地接 GPIO，内部上拉；GPIO 编号…；引脚/寄存器：GPIO_IN_REG 0x6000403C 与 GPIO_STATUS_REG 0x60004044/GPIO_STATUS1_REG 0x60004050（ESP32-S3 TRM 第4章/ESP-IDF v5.5）…
目标：把同一约束在 AGENTS.md、Rules、系统提示与任务书之间映射并处理冲突…
约束：
- 必须引用 ESP-IDF ESP32-S3 GPIO 文档（标注章节/版本）；禁止编造寄存器或 API。
- 时序：机械抖动 5–20 ms，采样周期 1 ms，连续 3 次一致才更新稳定态；ISR…；禁止在 ISR 中阻塞。
验收命令：idf.py set-target esp32s3 && idf.py build
验收证据：注入 1 ms 毛刺、20 ms 抖动、100 ms 按下与释放四类波形…
交付物：diff + 命令输出 + 失败/修复记录 + 未验证项清单。
禁止项：不得改无关文件；不得跳过测试；不得写入密钥；不得自动执行烧录/eFuse 操作。
```

- 以上命令/模板针对 ESP32-S3 / STM32G4 / RP2040（GPIO…；运行前替换为你的实际路径、设备名、模型版本与端口（记录 D02-deepen-024）。
- 执行顺序建议（记录 D02-deepen-024）：先核对 ESP-IDF ESP32-S3 GPIO 文档的版本/章节，再运行 `idf.py set-target esp32s3 && idf.py build` 保存原始输出，最后对照清单归档。
- 若结果涉及寄存器、引脚、电气参数或工具价格许可，必须回到官方来源二次核对并记录核验日期 2026-12-16（记录 D02-deepen-024）。

## 反例对照（坏提示 → 好提示）

| 维度 | 坏提示/常见反例 | 好提示/修复方式 | 在本页「深化：上下文数据手册章节定位——跨工具规…」的落点 |
| --- | --- | --- | --- |
| 目标 | “把同一约束在 AGENTS.md…，帮我改好” | 写清单一目标、允许目录与禁止项 | 对象=GPIO 中断消抖驱动，范围=仅驱动文件 |
| 上下文 | 粘贴整份日志与无关手册截图 | 给路径+章节+版本：GPIO_IN 与 GPIO_STATUS1（ESP32… | 只保留 20 行错误窗口与手册页码 |
| 输出 | 自然语言说“输出代码” | 要求 unified diff + 验收命令输出 | 命令 `idf.py set-target esp32s3 && idf.py build` |
| 验收 | “应该可以了” | 可执行断言：注入 1 ms 毛刺、20 ms 抖动、100 ms… | 失败日志必须原样保留 |

## 嵌入式任务书实例（可直接复制）

```markdown
# 任务书示例：深化：上下文数据手册章节定位——跨工具规则迁移
- 硬件：ESP32-S3 / STM32G4 / RP2040；引脚与复用：按键接地接 GPIO，内部上拉；GPIO 编号、封装与板级丝印须同时写明
- 寄存器/外设：GPIO_IN_REG 0x6000403C 与 GPIO_STATUS_REG 0x60004044/GPIO_STATUS1_REG 0x60004050（ESP32-S3 TRM 第4章/ESP-IDF v5.5）…
- 时序约束：机械抖动 5–20 ms，采样周期 1 ms，连续 3 次一致才更新稳定态；ISR…
- 上下文材料：ESP-IDF ESP32-S3 GPIO 文档 指定章节；只读参考文件路径 ./docs/
- 目标：把同一约束在 AGENTS.md、Rules、系统提示与任务书之间映射并处理冲突…
- 验收：运行 idf.py set-target esp32s3 && idf.py build；注入 1 ms 毛刺、20 ms 抖动、100 ms 按下与释放四类波形…
- 证据：diff、命令输出、失败/修复记录、未验证项
- 禁止：改写无关目录、跳过测试、编造寄存器、把密钥放提示词
```

## 风险与证据矩阵

| 检查维度 | 「深化：上下文数据手册章节定位——跨工具规则迁移」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核 |
| 事实来源 | 是否标注 ESP-IDF ESP32-S3 GPIO 文档版本或访问日期 | 来源记录与 URL | 通过 / 需复核 |
| 执行复现 | `idf.py set-target esp32s3 && idf.py build` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核 |
| 风险样例 | 是否覆盖 ISR 内阻塞/延时、未清中断标志导致重复触… | 反例、日志或测试用例 | 通过 / 需复核 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 通过 / 需复核 |

## 常见误区

1. **误区：** 在「深化：上下文数据手册章节定位——跨工具规则迁移」中把「把同一约束在 AGENTS.md、Rules…」当成一句口号，没有写成可执行的验收标准；**纠正：** 改写为“运行 `idf.py set-target esp32s3 && idf.py build` 并通过注入 1 ms 毛刺、20 ms 抖动、100 ms…”，同时留档输出与未覆盖边界。
2. **误区：** 处理「深化：上下文数据手册章节定位——跨工具规则迁移」时忽略 ISR 内阻塞/延时、未清中断标志导致重复触发… 的触发条件，只按顺利路径测试；**纠正：** 为「深化：上下文数据手册章节定位——跨工具规则迁移」补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区：** 撰写「深化：上下文数据手册章节定位——跨工具规则迁移」时引用未标版本的二手资料或模型自造参数，替代 ESP-IDF ESP32-S3 GPIO 文档；**纠正：** 回到「深化：上下文数据手册章节定位——跨工具规则迁移」所列官方来源核对版本/章节/日期，把不确定项标为需复核，不写成既成事实。
4. **误区：** 推进「深化：上下文数据手册章节定位——跨工具规则迁移」时放任范围扩张、密钥进入上下文或无关文件被改写；**纠正：** 对「深化：上下文数据手册章节定位——跨工具规则迁移」限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区：** 交付「深化：上下文数据手册章节定位——跨工具规则迁移」时只记录成功结果，不保存失败尝试、耗时与成本口径（对象 ESP32-S3 / STM32G4 /…）；**纠正：** 为「深化：上下文数据手册章节定位——跨工具规则迁移」用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 自查清单

- [ ] 已写明「深化：上下文数据手册章节定位——跨工具规则迁移」的范围、禁止项与完成定义
- [ ] 已核对「深化：上下文数据手册章节定位——跨工具规则迁移」所用 ESP-IDF ESP32-S3 GPIO 文档的版本/日期并记录核验日期 2026-12-16
- [ ] 已确认「深化：上下文数据手册章节定位——跨工具规则迁移」关键参数按键接地接 GPIO，内部上拉；GPIO 编号… 与 ESP32-S3 / STM32G4 / RP2040（GPIO 中断消抖驱动） 实际版本一致
- [ ] 已运行「深化：上下文数据手册章节定位——跨工具规则迁移」的 `idf.py set-target esp32s3 && idf.py build` 并保存输出、退出码或波形/日志证据
- [ ] 已为「深化：上下文数据手册章节定位——跨工具规则迁移」的 ISR 内阻塞/延时、未清中断标志导致重复触… 准备失败注入或反例检查
- [ ] 已确认「深化：上下文数据手册章节定位——跨工具规则迁移」工具权限为最小授权、敏感数据已脱敏、未泄露密钥
- [ ] 已记录「深化：上下文数据手册章节定位——跨工具规则迁移」的人工耗时/调用次数等成本口径与未解决遗留项
- [ ] 已将「深化：上下文数据手册章节定位——跨工具规则迁移」与相关页面互链并在团队模板/记录中归档

## 关联阅读

- 基础页：[r02-024-context-datasheet.md](r02-024-context-datasheet.md)
- 同模块关联：[r02-deepen-004-task-brief-uart-rules-port.md](r02-deepen-004-task-brief-uart-rules-port.md)（记录 D02-deepen-024）
- 跨模块阅读 D04：[r02-001-claude-settings-permissions.md](../d04-editor-cli-agents/r02-001-claude-settings-permissions.md)（记录 D02-deepen-024）
- 专栏入口：[index.mdx](../index.mdx)（记录 D02-deepen-024）

## 资料来源

以下来源用于「深化：上下文数据手册章节定位——跨工具规则迁移」口径核对（记录 D02-deepen-024），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- ESP-IDF ESP32-S3 GPIO 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/gpio.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/gpio.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-deepen-024）
- STM32G4 参考手册 RM0440：[https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf](https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-deepen-024）
- RP2040 数据手册：[https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf](https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-deepen-024）
- OpenAI 提示工程指南：[https://platform.openai.com/docs/guides/prompt-engineering](https://platform.openai.com/docs/guides/prompt-engineering)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-deepen-024）
- Anthropic 上下文工程：[https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-deepen-024）

---

> ** 事实更正（2026-12-16，d02-context-prompting/r02-deepen-024-context-datasheet-rules-port.md）**：本页原引用的 ESP32-S3 GPIO 错误地址（3fc8/3fc4 附近）无官方依据，已更正为 GPIO_IN_REG = 0x6000403C（DR_REG_GPIO_BASE 0x60004000 + 偏移 0x3C）与 GPIO_STATUS_REG = 0x60004044 / GPIO_STATUS1_REG = 0x60004050，依据 ESP32-S3 Technical Reference Manual 第 4 章与 ESP-IDF v5.5 `gpio_reg.h`/`reg_base.h`（2026-12-16 核对）。原 URL 与其余正文保留。

---

**上一篇**：[上下文日志裁剪与摘要——模板 A/B 对比与评测](./r02-deepen-023-context-log-trim-template-ab.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[跨会话交接包与检查点——长上下文压缩演练](./r02-deepen-025-context-handoff-long-context.md)
