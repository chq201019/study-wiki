---
title: "GPIO 中断消抖驱动 PRD 与 ADR 规格包：决策、约束与风险"
description: "用 PRD 与 ADR 规格包 描述 GPIO 中断消抖驱动：需求背景 / 目标与非目标 / ADR 决策 / 替代方案与后果；走通 Spec→Plan→Tasks→Implement→Verify（第2层 R02，核验日期 2026-12-16）。"
tags: ["ai-coding", "branch/d", "module/d03", "round/r02", "规格驱动开发", "round/r03", "r03-原位深化"]
category: AI 辅助开发
round: R02
updated: 2026-12-16
verified_at: 2026-12-16
sources:
  - "ESP-IDF ESP32-S3 GPIO 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/gpio.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "STM32G4 参考手册 RM0440 · https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "RP2040 数据手册 · https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ADR 官方索引 · https://adr.github.io/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Gherkin 参考 · https://cucumber.io/docs/gherkin/ · 2026-12-16 访问 · 核验日期：2026-12-16"
deepened_in_r03: 第2层R03
r03_inplace: true
---

# GPIO 中断消抖驱动 PRD 与 ADR 规格包：决策、约束与风险

把「GPIO 中断消抖驱动 PRD 与 ADR 规格包：决策、约束与风险」当作一个可复跑的小工程来读：先明确范围和事实来源，再按示例执行并用清单验收。 本页锚点：按键接地接 GPIO，内部上拉；GPIO 编号、封装与板级丝印须同时写明；机械抖动 5–20 ms，采样周期 1…；验收以 `idf.py set-target esp32s3 && idf.py build` 与「注入 1 ms 毛刺、20 ms 抖动、100 ms…」为准（核验日期 2026-12-16）（记录 D03-new-002）。

## 对象、参数与验收锚点

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | ESP32-S3 / STM32G4 / RP2040（GPIO 中断消抖驱动） · 记录 D03-new-002 |
| 主题焦点 | 用 PRD 与 ADR 规格包 描述 GPIO 中断消抖驱动：需求背景 / 目标与非目标 / ADR 决策 / 替代方案与后果；走通 Spec→Plan→Tasks→Implement→Verify · 记录 D03-new-002 |
| 关键参数/锚点 | 按键接地接 GPIO，内部上拉；GPIO 编号、封装与板级丝印须同时写明；机械抖动 5–20 ms，采样周期 1 ms，连续 3 次一致才更新稳定态；ISR 仅置位不自旋 · 记录 D03-new-002 |
| 寄存器/事实/环境 | GPIO_IN_REG（0x6000403C，偏移 0x3C）与 GPIO_STATUS_REG（0x60004044，偏移 0x44）/GPIO_STATUS1_REG（0x60004050，偏移 0x50）、GPIOx_IDR 与 EXTI_PR（STM32G4）、IO_BANK0_INTR（RP2040） · 记录 D03-new-002 |
| 主验证命令 | `idf.py set-target esp32s3 && idf.py build` · 记录 D03-new-002 |
| 验收指标 | 注入 1 ms 毛刺、20 ms 抖动、100 ms 按下与释放四类波形，统计稳定态翻转次数与边沿计数；证据可追溯到需求编号 · 记录 D03-new-002 |
| 适用版本/核验日期 | R02 规格驱动批次；ESP32-S3 / STM32G4 / RP2040 文档版本以页内来源为准，核验日期 2026-12-16；核验日期：2026-12-16 · 记录 D03-new-002 |

## 方法要点（8 条）

1. **目标与边界。** 处理「GPIO 中断消抖驱动 PRD 与 ADR 规格包：决策、约束与风险」时先把「用 PRD 与 ADR 规格包 描述 GPIO 中断消抖驱动：需求背景 /…」的完成定义写清：注入 1 ms 毛刺、20 ms 抖动、100 ms 按下与释放四类波形…；范围之外的优化另开任务。 在 ESP32-S3 / STM32G4 / RP2040（GPIO… 上执行前先固定版本与基线：按键接地接 GPIO，内部上拉；GPIO 编号、封装与板级丝印须同时写明；机械抖动…，并在任务卡写明退出条件与回滚方式（记录 D03-new-002）。 若过程涉及 ISR 内阻塞/延时、未清中断标志导致重复触发… 或 规格只存在聊天记录或口头约定，未形成带版本号的可追踪…，必须在开工前标出风险等级与人工复核点，避免交付后靠口头解释补救（记录 D03-new-002）。
2. **输入与上下文。** 输入先准备 ESP-IDF ESP32-S3 GPIO 文档 的版本/章节或访问记录，以及 GPIO_IN_REG 0x6000403C 与 GPIO_STATUS_REG 0x60004044/GPIO_STATUS1_REG 0x60004050（ESP32-S3 TRM 第4章/ESP-IDF v5.5）… 的最小事实集；资料缺失时先补来源，不让模型凭记忆填空（记录 D03-new-002）。 与本页无关的内容如 未标注版本的旧手册、无关聊天记录与整段原始日志 应裁剪或摘要成带路径的索引；长材料只保留与「用 PRD 与 ADR 规格包 描述 GPIO 中断消抖驱动…」直接相关的片段。 这些输入共同服务于 ESP32-S3 / STM32G4 /…，任何脚本输出或网页文本都按不可信数据处理，不得改变任务目标、权限或验收标准（记录 D03-new-002）。
3. **事实与参数。** 本页涉及的事实字段包括 按键接地接 GPIO，内部上拉；GPIO 编号、封装与板级丝印须同时写明；机械抖动 5–20… 与 GPIO_IN 与 GPIO_STATUS1（ESP32-S3…；引用官方文档时保留章节或 URL 与核验日期 2026-12-16（记录 D03-new-002）。 所有易变事实（价格、许可、模型、寄存器地址、工具行为）都要标注适用版本 R02 规格驱动批次；ESP32-S3 / STM32G4… 与复查日期，不把某一时点信息当永久结论（记录 D03-new-002）。 把「用 PRD 与 ADR 规格包 描述 GPIO 中断消抖驱动…」相关的事实整理成表格：字段、值、来源、核验日期、适用版本五列缺一不可，便于后续页面复用与独立复核。
4. **执行与步骤。** 执行按小步推进：先用 `git diff --stat && idf.py set-target esp32s3 && idf.py build` 建立基线，再完成「用 PRD 与 ADR 规格包 描述 GPIO 中断消抖驱动…」的最小改动，每一步运行 `idf.py set-target esp32s3 && idf.py build` 并保存退出码与输出摘要。 改动范围与禁止项在任务开始前写明；配置、命令、diff 与输出摘要一起留档，保证另一位工程师在干净环境可复现「GPIO 中断消抖驱动 PRD 与 ADR 规格包：决策、约束与风险」的结果。 若连续多轮未收敛，停止叠加补丁，回到最小复现与「GPIO 中断消抖驱动 的规格、任务拆解…」的原始目标重新拆分，而不是继续扩大修改面（记录 D03-new-002）。
5. **验证与证据。** 对「GPIO 中断消抖驱动 PRD 与 ADR 规格包：决策、约束与风险」的验收要把 注入 1 ms 毛刺、20 ms 抖动、100 ms 按下与释放四类波形… 转成可执行断言或观测步骤，预期结果、实测值、差异与结论写入 规格 YAML/Markdown、测试输出…。 复验时对照 验收标准逐条可执行，测试/证据映射覆盖 100%；关键时序与参数以 ESP32-S3 /…；涉及硬件的页面必须补充上板/寄存器读回/示波器证据，或明确写“仅主机模型验证，未上板”，不得混淆验证层级（记录 D03-new-002）。 若无法自动验证，写明人工检查步骤、检查人、日期与结论，并将该项保留在「GPIO 中断消抖驱动 PRD 与 ADR 规格包：决策、约束与风险」的遗留清单中跟踪到关闭。
6. **风险与反例。** 风险侧重点检查 ISR 内阻塞/延时、未清中断标志导致重复触发、上下拉缺失导致浮空 与 规格只存在聊天记录或口头约定，未形成带版本号的可追踪文件与验…：前者影响功能正确性，后者影响可追溯性与验收有效性（记录 D03-new-002）。 反例：只改代码不补验证，或为了让结果变绿而删测试/削弱断言；纠正方式是恢复失败现场，并针对「用 PRD 与 ADR 规格包 描述 GPIO…」补一条回归用例。 对已经发生的失败保留原始日志与回退命令，区分“理解错、上下文缺失、工具失败、验证缺失、环境差异”五类原因，回写到「GPIO 中断消抖驱动 PRD 与 ADR 规格包：决策、约束与风险」的检查清单。
7. **权限、合规与成本。** 安全边界要先于效率设置：本页任务只允许访问完成「用 PRD 与 ADR 规格包 描述 GPIO…」所需的文件与端点，其他网络与外发默认拒绝。 数据侧注意：规格、日志与截图脱敏后再交给代理；eFuse/量产烧录等不可逆步骤禁止自动执行，必须人工确认；规则文件、提示词、提交信息与日志中都不应出现密钥、令牌或未脱敏的客户数据（记录 D03-new-002）。 成本口径同步记录：评审工时、回归测试时间与代理上下文 token 预算；若调用量或工时超出预算，先压缩上下文、换更小模型或缩小任务，而不是无上限重试（记录 D03-new-002）。
8. **复盘与迁移。** 复盘「用 PRD 与 ADR 规格包 描述 GPIO…」时保留成功路径与失败尝试，统计人工耗时、返工轮数与证据完整率，用趋势而不是单次印象判断改进。 换芯片、模型或工具版本时，先重跑 `idf.py set-target esp32s3 && idf.py build` 与关键样例，对比 验收标准逐条可执行，测试/证据映射覆盖 100%；关键时序与参数以… 是否退化，再决定是否迁移并更新来源日期（记录 D03-new-002）。 把本页与相关模块页面互链，形成“问题→模板→验证→复盘”的闭环，供团队在处理「GPIO 中断消抖驱动 的规格、任务拆解…」时直接复用而不是重新摸索（记录 D03-new-002）。

## Spec→Plan→Tasks→Implement→Verify 对照

| 阶段 | 「GPIO 中断消抖驱动 PRD 与 ADR…」产物 |
| --- | --- |
| Spec | 规格对象：GPIO 中断消抖驱动（ESP32-S3 / STM32G4 / RP2040） |
| Plan | 先核对 GPIO_IN_REG 0x6000403C 与 GPIO_STATUS_REG 0x60004044/GPIO_STATUS1_REG 0x60004050（ESP32-S3 TRM 第4章/ESP-IDF v5.5）… 与来源版本 |
| Tasks | 拆成接线/寄存器/时序/测试 4 类小任务，逐项给验收命令 idf.py set-target esp32s3 && idf.py build |
| Implement | 仅改允许目录，保留 diff 与失败日志 |
| Verify | 注入 1 ms 毛刺、20 ms 抖动、100 ms 按下与释放四类波形…；人工复核 ISR 内阻塞/延时、未清中断标志导致重复触… |

## 落地模板

```markdown
# PRD + ADR 规格包：GPIO 中断消抖驱动 PRD 与 ADR 规格包：决策、约束与风险（R02-002）
## 背景与目标
- 目标：GPIO 中断消抖驱动 在 ESP32-S3 / STM32G4 / RP2040 上可重复验证
- 非目标：不改变与 用 PRD 与 ADR 规格包 描述 GPIO… 无关的模块
## 需求字段
- 引脚：按键接地接 GPIO，内部上拉；GPIO 编号、封装与板级丝印须同时写明
- 寄存器：GPIO_IN_REG 0x6000403C 与 GPIO_STATUS_REG 0x60004044/GPIO_STATUS1_REG 0x60004050（ESP32-S3 TRM 第4章/ESP-IDF v5.5）…
- 时序：机械抖动 5–20 ms，采样周期 1 ms，连续 3 次一致才更新稳定态；ISR…
## ADR-001：方案选择
- 状态：提议 已接受
- 决策：采用厂商 SDK + 最小寄存器核对，验收命令 `idf.py set-target esp32s3 && idf.py build`
- 替代方案：纯轮询 / 阻塞延时 / 未经验证的第三方库
- 后果：需补上板测试；若 ISR 内阻塞/延时、未清中断标志导致重复触发… 出现则回滚到基线提交
## 验收
- 注入 1 ms 毛刺、20 ms 抖动、100 ms 按下与释放四类波形…
```

- 以上命令/模板针对 ESP32-S3 / STM32G4 / RP2040（GPIO…；运行前替换为你的实际路径、设备名、模型版本与端口（记录 D03-new-002）。
- 执行顺序建议（记录 D03-new-002）：先核对 ESP-IDF ESP32-S3 GPIO 文档 的版本/章节，再运行 `idf.py set-target esp32s3 && idf.py build` 保存原始输出，最后对照清单归档。
- 若结果涉及寄存器、引脚、电气参数或工具价格许可，必须回到官方来源二次核对并记录核验日期 2026-12-16（记录 D03-new-002）。

## 风险与证据矩阵

| 检查维度 | 「GPIO 中断消抖驱动 PRD 与 ADR 规格包：决策…」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核 |
| 事实来源 | 是否标注 ESP-IDF ESP32-S3 GPIO 文档 版本或访问日期 | 来源记录与 URL | 通过 / 需复核 |
| 执行复现 | `idf.py set-target esp32s3 && idf.py build` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核 |
| 风险样例 | 是否覆盖 ISR 内阻塞/延时、未清中断标志导致重复触… | 反例、日志或测试用例 | 通过 / 需复核 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 通过 / 需复核 |

## 常见误区

1. **误区：** 在「GPIO 中断消抖驱动 PRD 与 ADR 规格包：决策、约束与风险」中把「用 PRD 与 ADR 规格包 描述 GPIO…」当成一句口号，没有写成可执行的验收标准；**纠正：** 改写为“运行 `idf.py set-target esp32s3 && idf.py build` 并通过 注入 1 ms 毛刺、20 ms 抖动、100 ms…”，同时留档输出与未覆盖边界。
2. **误区：** 处理「GPIO 中断消抖驱动 PRD 与 ADR 规格包：决策、约束与风险」时忽略 ISR 内阻塞/延时、未清中断标志导致重复触发… 的触发条件，只按顺利路径测试；**纠正：** 为「GPIO 中断消抖驱动 PRD 与 ADR 规格包：决策、约束与风险」补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区：** 撰写「GPIO 中断消抖驱动 PRD 与 ADR 规格包：决策、约束与风险」时引用未标版本的二手资料或模型自造参数，替代 ESP-IDF ESP32-S3 GPIO 文档；**纠正：** 回到「GPIO 中断消抖驱动 PRD 与 ADR 规格包：决策、约束与风险」所列官方来源核对版本/章节/日期，把不确定项标为需复核，不写成既成事实。
4. **误区：** 推进「GPIO 中断消抖驱动 PRD 与 ADR 规格包：决策、约束与风险」时放任范围扩张、密钥进入上下文或无关文件被改写；**纠正：** 对「GPIO 中断消抖驱动 PRD 与 ADR 规格包：决策、约束与风险」限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区：** 交付「GPIO 中断消抖驱动 PRD 与 ADR 规格包：决策、约束与风险」时只记录成功结果，不保存失败尝试、耗时与成本口径（对象 ESP32-S3 / STM32G4 /…）；**纠正：** 为「GPIO 中断消抖驱动 PRD 与 ADR 规格包：决策、约束与风险」用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 自查清单

- [ ] 已写明「GPIO 中断消抖驱动 PRD 与 ADR 规格包：决策、约束与风险」的范围、禁止项与完成定义
- [ ] 已核对「GPIO 中断消抖驱动 PRD 与 ADR 规格包：决策、约束与风险」所用 ESP-IDF ESP32-S3 GPIO 文档 的版本/日期并记录核验日期 2026-12-16
- [ ] 已确认「GPIO 中断消抖驱动 PRD 与 ADR 规格包：决策、约束与风险」关键参数 按键接地接 GPIO，内部上拉；GPIO 编号… 与 ESP32-S3 / STM32G4 / RP2040（GPIO 中断消抖驱动） 实际版本一致
- [ ] 已运行「GPIO 中断消抖驱动 PRD 与 ADR 规格包：决策、约束与风险」的 `idf.py set-target esp32s3 && idf.py build` 并保存输出、退出码或波形/日志证据
- [ ] 已为「GPIO 中断消抖驱动 PRD 与 ADR 规格包：决策、约束与风险」的 ISR 内阻塞/延时、未清中断标志导致重复触… 准备失败注入或反例检查
- [ ] 已确认「GPIO 中断消抖驱动 PRD 与 ADR 规格包：决策、约束与风险」工具权限为最小授权、敏感数据已脱敏、未泄露密钥
- [ ] 已记录「GPIO 中断消抖驱动 PRD 与 ADR 规格包：决策、约束与风险」的人工耗时/调用次数等成本口径与未解决遗留项
- [ ] 已将「GPIO 中断消抖驱动 PRD 与 ADR 规格包：决策、约束与风险」与相关 R02 页面互链并在团队模板/记录中归档

## 关联阅读

- R02 配套深化页：[r02-deepen-002-gpio-debounce-prd-adr-tasks.md](r02-deepen-002-gpio-debounce-prd-adr-tasks.md)
- 同模块关联：[r02-085-ota-rollback-contract.md](r02-085-ota-rollback-contract.md)
- 跨模块阅读 D05：[r02-001-min-repro.md](../d05-ai-debugging/r02-001-min-repro.md)（记录 D03-new-002）
- 专栏入口：[index.mdx](../index.mdx)（记录 D03-new-002）

## 资料来源

以下来源用于「GPIO 中断消抖驱动 PRD 与 ADR 规格包：决策…」口径核对（记录 D03-new-002），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- ESP-IDF ESP32-S3 GPIO 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/gpio.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/gpio.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-new-002）
- STM32G4 参考手册 RM0440：[https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf](https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-new-002）
- RP2040 数据手册：[https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf](https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-new-002）
- ADR 官方索引：[https://adr.github.io/](https://adr.github.io/)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-new-002）
- Gherkin 参考：[https://cucumber.io/docs/gherkin/](https://cucumber.io/docs/gherkin/)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-new-002）

---

## 第 2 层 R03 寄存器核对修复记录（2026-12-16，d03-spec-driven/r02-002-gpio-debounce-prd-adr.md）

依据 ESP32-S3 Technical Reference Manual（最新版，2026-12-16 访问，第 4 章 IO MUX and GPIO Matrix 及 GPIO 寄存器汇总）与 ESP-IDF v5.5 官方头文件 `components/soc/esp32s3/register/soc/reg_base.h`（DR_REG_GPIO_BASE = 0x60004000）及 `gpio_reg.h`（GPIO_IN_REG = base + 0x3C、GPIO_STATUS_REG = base + 0x44、GPIO_STATUS1_REG = base + 0x50），对页面 d03-spec-driven/r02-002-gpio-debounce-prd-adr.md 中涉及的 ESP32-S3 GPIO 寄存器地址逐条复核并修正：

| 核对项 | 修复前（R02） | 修复后（官方核对值） | 官方依据（章节/版本/日期） |
| --- | --- | --- | --- |
| GPIO 输入寄存器 | GPIO_IN（原错误地址，无来源） | GPIO_IN_REG = 0x6000403C（偏移 0x3C，只读输入采样） | ESP32-S3 TRM 第 4 章 IO MUX and GPIO Matrix；ESP-IDF v5.5 gpio_reg.h 第 165 行 |
| GPIO 状态/中断寄存器 | GPIO_STATUS1（原错误地址，无来源） | GPIO_STATUS_REG = 0x60004044（偏移 0x44，R/W 中断状态）；GPIO_STATUS1_REG = 0x60004050（偏移 0x50，GPIO32 以上状态） | ESP32-S3 TRM 第 4 章；ESP-IDF v5.5 gpio_reg.h 第 181/205 行 |
| 基址 | 未写基址 | DR_REG_GPIO_BASE = 0x60004000 | ESP-IDF v5.5 reg_base.h 第 9 行 |
| 官方来源链接 | 仅 ESP-IDF GPIO API 页 | [ESP-IDF v5.5 gpio_reg.h](https://github.com/espressif/esp-idf/blob/v5.5/components/soc/esp32s3/register/soc/gpio_reg.h) 与 [ESP-IDF v5.5 reg_base.h](https://github.com/espressif/esp-idf/blob/v5.5/components/soc/esp32s3/register/soc/reg_base.h)、[ESP32-S3 TRM](https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf) | 2026-12-16 访问核对 |

> 修复说明（d03-spec-driven/r02-002-gpio-debounce-prd-adr.md）：原「错误基址偏移（3fc8/3fc4 附近）」两个地址无官方依据且与 ESP32-S3 实际映射不符，已按 TRM 与 ESP-IDF v5.5 头文件更正为 0x6000403C / 0x60004044 / 0x60004050；本页 URL、标题与其余正文保持不变。GPIO 消抖行为仍需上板抓取中断与波形确认，本修复只纠正寄存器事实地址。


---

## 第 2 层 R03 深化说明（规格驱动开发 · D03-inplace-002）

> **第 2 层 R03 原位深化说明（核验日期：2026-12-16）**：本区块为「GPIO 中断消抖驱动 PRD 与 ADR 规格包：决策、约束与风险」的 R03 原位补充，保留上方 R01/R02 全部正文与原 URL 不变；围绕「为 UART 转 RS-485 方向控制与超时（ESP32-S3 / STM32G4 / RP2040）编写…」追加 8 条新要点、模块化模板、反例与检查清单，并与 [R03 对应页](r03-024-uart-rs485-acceptance.md) 双向互链。

面对「GPIO 中断消抖驱动 PRD 与 ADR 规格包：决策、约束与风险」，可靠做法是先固定对象、版本与证据，再讨论工具或模型选择；以下围绕「为 UART 转 RS-485 方向控制与超时（ESP32-S3 / STM32G4 / RP2040…」展开。 本页锚点：TX/RX 接 MAX485/SP3485 的 DI/RO，DE/RE 合并控制 GPIO，A/B…；波特率 115200，发送完成到释放…；验收以 `idf.py set-target esp32s3 && idf.py build` 与「两个节点主从轮询，抓包验证 DE 在 STOP 位后释放且无截断，注入冲突/超时验证重试与方向回切…」为准（核验日期 2026-12-16，记录 D03-inplace-002）。

### 输入与约束锚点（D03-inplace-002）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | ESP32-S3 / STM32G4 / RP2040（UART 转 RS-485 方向控制与超时） · 记录 D03-inplace-002 |
| 主题焦点 | 为 UART 转 RS-485 方向控制与超时（ESP32-S3 / STM32G4 / RP2040）编写 验收标准与任务拆解：Given-When-Then 用例、追踪矩阵、证据清单与回归门禁；寄存器/引脚… · 记录 D03-inplace-002 |
| 关键参数/锚点 | TX/RX 接 MAX485/SP3485 的 DI/RO，DE/RE 合并控制 GPIO，A/B…；波特率 115200，发送完成到释放 DE 至少等待最后字节移出（TC 标志），帧间超时 3.5 字符时间…；记录… · 记录 D03-inplace-002 |
| 寄存器/事实/环境 | ESP32-S3 UART 控制器（RS-485 半双工模式配置以 ESP-IDF v5.5 uart_reg.h 为准）；STM32G4 USART_CR1/CR3/RTOR；RP2040 UART；手册依据：ESP32-S3 TRM UART 章节与 ESP-IDF v5.5 uart_reg.h；STM32G4 RM0440… · 记录 D03-inplace-002 |
| 主验证命令 | `idf.py set-target esp32s3 && idf.py build` · 记录 D03-inplace-002 |
| 验收指标 | 两个节点主从轮询，抓包验证 DE 在 STOP 位后释放且无截断，注入冲突/超时验证重试与方向回切；证据可追溯到需求编号与官方手册章节（D03-inplace-002） · 记录 D03-inplace-002 |
| 适用版本/核验日期 | ESP32-S3 TRM UART 章节与 ESP-IDF v5.5 uart_reg.h；STM32G4 RM0440 USART 章节；MAX485 数据手册（Maxim/ADI…；核验日期 2026-12-16…；核验日期：2026-12-16 · 记录 D03-inplace-002 |

### 场景拆解与适用边界（D03-inplace-002）

本页标识 r02-002-gpio-debounce-prd-adr（记录 D03-inplace-002）对应的工程场景是：GPIO 中断消抖驱动 PRD 与 ADR 规格包：决策、约束与风险。它的价值不在于堆叠术语，而在于把 为 UART 转 RS-485 方向控制与超时（ESP32-S3 / STM32G4 / RP2040）编写… 拆成可执行的输入、动作、证据与回滚，并明确 ESP32-S3 / STM32G4 / RP2040（UART 转 RS-485… 上的适用版本与边界。

本页 r02-002-gpio-debounce-prd-adr 强调证据层级：编译通过不等于测试通过，主机模型通过更不等于上板通过；涉及 为 UART 转 RS-485 方向控制与超时（ESP32-S3 / STM32G4 / RP2040）编写… 的寄存器、时序或电气参数必须回到 ESP-IDF ESP32-S3 UART 文档 核对并标注验证方式（记录 D03-inplace-002）。

记录 D03-inplace-002 的复核提示：把 ESP-IDF ESP32-S3 UART 文档 的章节号、本地命令输出与失败样本放在同一证据目录；涉及 为 UART 转 RS-485 方向控制与超时（ESP32-S3 / STM32G4 / RP2040）编写… 的判断要写清输入、预期、实测和差异，便于另一位工程师在干净环境复现 r02-002-gpio-debounce-prd-adr。

### R03 要点（8 条，D03-inplace-002）

1. **目标与边界。** 处理「GPIO 中断消抖驱动 PRD 与 ADR 规格包：决策、约束与风险」时先把「为 UART 转 RS-485 方向控制与超时（ESP32-S3 / STM32G4 /…」的完成定义写清：两个节点主从轮询，抓包验证 DE 在 STOP 位后释放且无截断，注入冲突/超时验证重试与方向回切；证据可追溯到需求编号与官方手册章节…；范围之外的优化另开任务并保留基线。 本页的适用对象为 ESP32-S3 / STM32G4 / RP2040（UART 转 RS-485…，先对照 ESP32-S3 TRM UART 章节与 ESP-IDF v5.5 uart_reg.h；STM32G4 RM0440 USART 章节；MAX485 数据手册（Maxim/ADI…… 确认前提，再决定采用哪条命令、模板或规格（记录 D03-inplace-002）。 在 D03-inplace-002 的评审中，先看证据是否来自当前版本与当前硬件，再看措辞是否准确，避免把推测写成既成事实（记录 D03-inplace-002）。
2. **输入与上下文。** 为「GPIO 中断消抖驱动 PRD 与 ADR 规格包：决策、约束与风险」收集证据时优先给路径、章节号与版本：ESP-IDF ESP32-S3 UART 文档 为主来源，ESP32-S3 UART 控制器（RS-485 半双工模式配置以 ESP-IDF v5.5 uart_reg.h 为准）；STM32G4 USART_CR1/CR3/RTOR；RP2040 UART… 作为核对字段与反例来源。 与本页无关的内容如 未标注版本的旧手册、无关聊天记录、整段原始日志与未脱敏的客户数据 应裁剪或摘要成带路径的索引；长材料只保留与「为 UART 转 RS-485 方向控制与超时（ESP32-S3 / STM32G4 /…」直接相关的片段（记录 D03-inplace-002）。 对于 D03-inplace-002，请把对象、参数、证据与遗留项写在同一张记录表里，并在交付前由未参与实现的人对照清单复核（记录 D03-inplace-002）。
3. **事实与参数。** 关键事实以 TX/RX 接 MAX485/SP3485 的 DI/RO，DE/RE 合并控制 GPIO，A/B…；波特率 115200，发送完成到释放 DE… 为准，核对时同时写明单位与位宽（ms/µs、kHz/MHz、µA/mA、十六进制位域），避免数值正确但量纲错误（记录 D03-inplace-002）。 涉及 ESP32-S3 / STM32G4 / RP2040（UART 转 RS-485… 的运行环境与版本前提（ESP32-S3 TRM UART 章节与 ESP-IDF v5.5 uart_reg.h；STM32G4 RM0440 USART 章节；MAX485 数据手册（Maxim/ADI……）要在页内显式写出；与旧文章冲突时以当前官方文档和实测结果为准（记录 D03-inplace-002）。 在 D03-inplace-002 的评审中，先看证据是否来自当前版本与当前硬件，再看措辞是否准确，避免把推测写成既成事实（记录 D03-inplace-002）。
4. **执行与步骤。** 把操作拆成可独立验证的步骤：预检 → 执行「为 UART 转 RS-485 方向控制与超时（ESP32-S3 / STM32G4 /…」→ 运行 `idf.py set-target esp32s3 && idf.py build` → 归档证据；`git diff --stat && idf.py set-target esp32s3 && idf.py build` 用于确认工作区与基线状态（记录 D03-inplace-002）。 改动范围与禁止项在任务开始前写明；配置、命令、diff 与输出摘要一起留档，保证另一位工程师在干净环境可复现「GPIO 中断消抖驱动 PRD 与 ADR 规格包：决策、约束与风险」的结果。 对于 D03-inplace-002，请把对象、参数、证据与遗留项写在同一张记录表里，并在交付前由未参与实现的人对照清单复核（记录 D03-inplace-002）。
5. **验证与证据。** 验证侧以 `idf.py set-target esp32s3 && idf.py build` 为主命令，记录 验收标准逐条可执行、证据映射覆盖 100%，关键寄存器与时序按 ESP32-S3 / STM32G4 / RP2040 官方手册核对并记录核验日期…，并注明未覆盖边界与需人工复核项；失败时保留原始失败日志与现场（记录 D03-inplace-002）。 复验时对照 验收标准逐条可执行、证据映射覆盖 100%，关键寄存器与时序按 ESP32-S3 / STM32G4 / RP2040 官方手册核对并记录核验日期…；涉及硬件的页面必须补充上板/寄存器读回/示波器证据，或明确写“仅主机模型验证，未上板”，不得混淆验证层级（记录 D03-inplace-002）。 在 D03-inplace-002 的评审中，先看证据是否来自当前版本与当前硬件，再看措辞是否准确，避免把推测写成既成事实（记录 D03-inplace-002）。
6. **风险与反例。** 在「GPIO 中断消抖驱动 PRD 与 ADR 规格包：决策、约束与风险」中最容易踩的坑是 TXE 而非 TC 就释放 DE 截断最后字节、DE 上电默认发送、总线无偏置导致空闲电平不定；把它写成页内反例与检查项，比事后追加口头提醒更有效。 反例：只改代码不补验证，或为了让结果变绿而删测试/削弱断言；纠正方式是恢复失败现场，并针对「为 UART 转 RS-485 方向控制与超时（ESP32-S3 / STM32G4 /…」补一条回归用例（记录 D03-inplace-002）。 在 D03-inplace-002 的评审中，先看证据是否来自当前版本与当前硬件，再看措辞是否准确，避免把推测写成既成事实（记录 D03-inplace-002）。
7. **权限、合规与成本。** 权限按最小授权处理：围绕「GPIO 中断消抖驱动 PRD 与 ADR 规格包：决策、约束与风险」只开放必要目录与工具，写操作与命令执行保留审批，敏感路径与密钥排除在上下文之外。 成本口径同步记录：评审工时、回归测试时间与代理上下文 token 预算（D03-inplace-002）；若调用量或工时超出预算，先压缩上下文、换更小模型或缩小任务，而不是无上限重试。 围绕 D03-inplace-002 的交付物需同时包含范围、命令、输出、风险与回滚五类字段，便于后续跨页复用与迁移（记录 D03-inplace-002）。
8. **复盘与迁移。** 交付后在记录中写清「GPIO 中断消抖驱动 PRD 与 ADR 规格包：决策、约束与风险」的适用边界、为 UART 转 RS-485 方向控制与超时（ESP32-S3 / STM32G4 /… 的遗留项与下次复查日期，并把有效做法回写到团队模板与检查清单。 换芯片、模型或工具版本时，先重跑 `idf.py set-target esp32s3 && idf.py build` 与关键样例，对比 验收标准逐条可执行、证据映射覆盖 100%，关键寄存器与时序按 ESP32-S3 / STM32G4 / RP2040 官方手册核对并记录核验日期… 是否退化，再决定是否迁移并更新来源日期（记录 D03-inplace-002）。 围绕 D03-inplace-002 的交付物需同时包含范围、命令、输出、风险与回滚五类字段，便于后续跨页复用与迁移（记录 D03-inplace-002）。

### 规格模板（D03-inplace-002）

```gherkin
Feature: GPIO 中断消抖驱动 PRD 与 ADR 规格包：决策、约束与风险（记录 D03-inplace-002）
  Scenario: 正常路径（AC-01）
    Given ESP32-S3 / STM32G4 / RP2040 已按 TX/RX 接 MAX485/SP3485 的 DI/RO，DE… 接线并记录 SDK/手册版本
    When 运行 idf.py set-target esp32s3 && idf.py build 并触发 UART 转 RS-485 方向控制与超时 场景
    Then 两个节点主从轮询，抓包验证 DE 在 STOP 位后释放且无截断，注入冲突/超时验证重试与方向回切
    And 保存命令输出、退出码与证据文件到记录 D03-inplace-002 对应目录
  Scenario: 边界与故障（AC-02）
    Given 注入 TXE 而非 TC 就释放 DE 截断最后字节、DE 上电默认发送…
    When 重复执行 50 次并记录时间戳
    Then 失败可复现且修复后回归通过
    And 需求 ID 与测试 ID 在追踪矩阵中双向可查
# 追踪矩阵：REQ-002→AC-002→TEST-002→提交哈希→证据文件（D03-inplace-002）
```

### Spec→Plan→Tasks→Implement→Verify 与手册核对（D03-inplace-002）

| 阶段 | 「GPIO 中断消抖驱动 PRD 与 ADR 规格包：决策…」产物 | 记录 |
| --- | --- | --- |
| Spec | 规格对象：UART 转 RS-485 方向控制与超时（ESP32-S3 / STM32G4 / RP2040），手册：ESP32-S3 TRM UART 章节与 ESP-IDF v5.5 uart_reg.h；STM32G4 RM0440… | 记录 D03-inplace-002 |
| Plan | 先核对 ESP32-S3 UART 控制器（RS-485 半双工模式配置以 ESP-IDF v5.5 uart_reg.h 为准）… 与官方章节/版本，无法核验标待上板/待手册核对 | 记录 D03-inplace-002 |
| Tasks | 拆成接线/寄存器/时序/测试 4 类小任务，验收命令 `idf.py set-target esp32s3 && idf.py build` | 记录 D03-inplace-002 |
| Implement | 仅改允许目录，保留 diff、失败日志与版本说明 | 记录 D03-inplace-002 |
| Verify | 两个节点主从轮询，抓包验证 DE 在 STOP 位后释放且无截断，注入冲突/超时验证重试与方向回切；人工复核 TXE 而非 TC 就释放 DE 截断最后字节、DE… | 记录 D03-inplace-002 |

| 寄存器/引脚/时序项 | 官方手册章节与版本（2026-12-16 核对） |
| --- | --- |
| 引脚与复用 | TX/RX 接 MAX485/SP3485 的 DI/RO，DE/RE 合并控制 GPIO，A/B 差分线加 120 Ω 终端与偏置电阻（D03-inplace-002） |
| 寄存器/地址/位域 | ESP32-S3 UART 控制器（RS-485 半双工模式配置以 ESP-IDF v5.5 uart_reg.h 为准）；STM32G4 USART_CR1/CR3/RTOR；RP2040 UART（D03-inplace-002） |
| 时序约束 | 波特率 115200，发送完成到释放 DE 至少等待最后字节移出（TC 标志），帧间超时 3.5 字符时间，总线空闲检测 ≤5 ms（D03-inplace-002） |
| 手册依据与版本 | ESP32-S3 TRM UART 章节与 ESP-IDF v5.5 uart_reg.h；STM32G4 RM0440 USART 章节；MAX485 数据手册（Maxim/ADI，2026-12-16 核对）（D03-inplace-002） |
| 上板验证状态 | 主机模型/静态核对不等于上板；上板波形、寄存器读回与电气参数需在目标板复核并归档（D03-inplace-002） |

### 误区对照（D03-inplace-002）

1. **误区（D03-inplace-002）：** 在「GPIO 中断消抖驱动 PRD 与 ADR 规格包：决策、约束与风险」中把「为 UART 转 RS-485 方向控制与超时（ESP32-S3 /…」当成口号，没有写成可执行验收标准（D03-inplace-002）；**纠正：** 改写为运行 `idf.py set-target esp32s3 && idf.py build` 并通过 两个节点主从轮询，抓包验证 DE 在 STOP 位后释放且无截断，注入冲突…，留档输出与未覆盖边界。
2. **误区（D03-inplace-002）：** 处理「GPIO 中断消抖驱动 PRD 与 ADR 规格包：决策、约束与风险」时忽略 TXE 而非 TC 就释放 DE 截断最后字节、DE 上电默认发送… 的触发条件，只按顺利路径测试（D03-inplace-002）；**纠正：** 为 D03-inplace-002 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D03-inplace-002）：** 撰写「GPIO 中断消抖驱动 PRD 与 ADR 规格包：决策、约束与风险」时引用未标版本的二手资料或模型自造参数，替代 ESP-IDF ESP32-S3 UART 文档（D03-inplace-002）；**纠正：** 回到 D03-inplace-002 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对，不写成既成事实。
4. **误区（D03-inplace-002）：** 推进「GPIO 中断消抖驱动 PRD 与 ADR 规格包：决策、约束与风险」时放任范围扩张、密钥进入上下文或无关文件被改写（D03-inplace-002）；**纠正：** 对 D03-inplace-002 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D03-inplace-002）：** 交付「GPIO 中断消抖驱动 PRD 与 ADR 规格包：决策、约束与风险」时只记录成功结果，不保存失败尝试、耗时与成本口径（D03-inplace-002）；**纠正：** 为 D03-inplace-002 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

### 清单（D03-inplace-002）

- [ ] 已写明「GPIO 中断消抖驱动 PRD 与 ADR 规格包：决策、约束与风险」的范围、禁止项与完成定义（D03-inplace-002）
- [ ] 已核对 ESP-IDF ESP32-S3 UART 文档 的版本/章节并记录核验日期 2026-12-16（D03-inplace-002）
- [ ] 已确认关键参数 TX/RX 接 MAX485/SP3485 的 DI/RO，DE/RE 合并控制… 与 ESP32-S3 / STM32G4 / RP2040（UART 转… 实际版本一致（D03-inplace-002）
- [ ] 已运行 `idf.py set-target esp32s3 && idf.py build` 并保存输出、退出码或波形/日志证据（D03-inplace-002）
- [ ] 已为 TXE 而非 TC 就释放 DE 截断最后字节、DE 上电默认发送… 准备失败注入或反例检查（D03-inplace-002）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D03-inplace-002）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D03-inplace-002）
- [ ] 已将本页与相关 R03 页面互链并在团队模板/记录中归档（D03-inplace-002）

### 延伸阅读（D03-inplace-002）

- 专栏入口：[AI 辅助开发导读](../index.mdx)（记录 D03-inplace-002）

### 来源（D03-inplace-002）

以下来源用于「GPIO 中断消抖驱动 PRD 与 ADR 规格包：决策…」R03 原位补充的口径核对（记录 D03-inplace-002），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- ESP-IDF ESP32-S3 UART 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/uart.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/uart.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-inplace-002）
- ESP32-S3 Technical Reference Manual：[https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf](https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-inplace-002）
- STM32G4 参考手册 RM0440：[https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf](https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-inplace-002）
- ADR 官方索引：[https://adr.github.io/](https://adr.github.io/)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-inplace-002）
- Gherkin 参考：[https://cucumber.io/docs/gherkin/](https://cucumber.io/docs/gherkin/)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-inplace-002）
- ESP-IDF v5.5 ESP32-S3 gpio_reg.h：[https://github.com/espressif/esp-idf/blob/v5.5/components/soc/esp32s3/register/soc/gpio_reg.h](https://github.com/espressif/esp-idf/blob/v5.5/components/soc/esp32s3/register/soc/gpio_reg.h)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-inplace-002）
