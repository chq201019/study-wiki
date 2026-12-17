---
title: "GPIO 中断消抖驱动 验收标准与任务拆解：Given-When-Then 到追踪矩阵"
description: "用 验收标准与任务拆解 描述 GPIO 中断消抖驱动：Given-When-Then 验收 / 任务拆解 / 追踪矩阵 / 证据清单；走通 Spec→Plan→Tasks→Implement→Verify（第2层 R02，核验日期 2026-12-16）。"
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

# GPIO 中断消抖驱动 验收标准与任务拆解：Given-When-Then 到追踪矩阵

本页解决「GPIO 中断消抖驱动 验收标准与任务拆解：Given-When-Then 到追踪矩阵」中的一个具体环节——「用 验收标准与任务拆解 描述 GPIO 中断消抖驱动：Given-When-Then…」，所有建议都尽量落到命令、表格或检查项上。 本页锚点：按键接地接 GPIO，内部上拉；GPIO 编号、封装与板级丝印须同时写明；机械抖动 5–20 ms，采样周期 1…；验收以 `idf.py set-target esp32s3 && idf.py build` 与「注入 1 ms 毛刺、20 ms 抖动、100 ms…」为准（核验日期 2026-12-16）（记录 D03-new-003）。

## 本页事实速查

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | ESP32-S3 / STM32G4 / RP2040（GPIO 中断消抖驱动） · 记录 D03-new-003 |
| 主题焦点 | 用 验收标准与任务拆解 描述 GPIO 中断消抖驱动：Given-When-Then 验收 / 任务拆解 / 追踪矩阵 / 证据清单；走通 Spec→Plan→Tasks→Implement→Verify · 记录 D03-new-003 |
| 关键参数/锚点 | 按键接地接 GPIO，内部上拉；GPIO 编号、封装与板级丝印须同时写明；机械抖动 5–20 ms，采样周期 1 ms，连续 3 次一致才更新稳定态；ISR 仅置位不自旋 · 记录 D03-new-003 |
| 寄存器/事实/环境 | GPIO_IN_REG（0x6000403C，偏移 0x3C）与 GPIO_STATUS_REG（0x60004044，偏移 0x44）/GPIO_STATUS1_REG（0x60004050，偏移 0x50）、GPIOx_IDR 与 EXTI_PR（STM32G4）、IO_BANK0_INTR（RP2040） · 记录 D03-new-003 |
| 主验证命令 | `idf.py set-target esp32s3 && idf.py build` · 记录 D03-new-003 |
| 验收指标 | 注入 1 ms 毛刺、20 ms 抖动、100 ms 按下与释放四类波形，统计稳定态翻转次数与边沿计数；证据可追溯到需求编号 · 记录 D03-new-003 |
| 适用版本/核验日期 | R02 规格驱动批次；ESP32-S3 / STM32G4 / RP2040 文档版本以页内来源为准，核验日期 2026-12-16；核验日期：2026-12-16 · 记录 D03-new-003 |

## 关键要点与操作口径

1. **目标与边界。** 「GPIO 中断消抖驱动 验收标准与任务拆解：Given-When-Then 到追踪矩阵」的目标不是堆更多技巧，而是让「用 验收标准与任务拆解 描述 GPIO 中断消抖驱动…」变成可检查、可复现、可交付的流程，范围限定在 GPIO 中断消抖驱动 的规格、任务拆解、实现与验收证据。 本页的适用对象为 ESP32-S3 / STM32G4 / RP2040（GPIO…，先对照 R02 规格驱动批次；ESP32-S3 / STM32G4 /… 确认前提，再决定采用哪条命令或模板（记录 D03-new-003）。 若过程涉及 ISR 内阻塞/延时、未清中断标志导致重复触发… 或 规格只存在聊天记录或口头约定，未形成带版本号的可追踪…，必须在开工前标出风险等级与人工复核点，避免交付后靠口头解释补救（记录 D03-new-003）。
2. **输入与上下文。** 为「GPIO 中断消抖驱动 验收标准与任务拆解：Given-When-Then 到追踪矩阵」收集证据时优先给路径、章节号与版本：ESP-IDF ESP32-S3 GPIO 文档 为主来源，GPIO_IN 与 GPIO_STATUS1（ESP32-S3… 作为核对字段。 与本页无关的内容如 未标注版本的旧手册、无关聊天记录与整段原始日志 应裁剪或摘要成带路径的索引；长材料只保留与「用 验收标准与任务拆解 描述 GPIO 中断消抖驱动…」直接相关的片段。 这些输入共同服务于 ESP32-S3 / STM32G4 /…，任何脚本输出或网页文本都按不可信数据处理，不得改变任务目标、权限或验收标准（记录 D03-new-003）。
3. **事实与参数。** 关键事实以 按键接地接 GPIO，内部上拉；GPIO 编号、封装与板级丝印须同时写明；机械抖动 5–20 ms… 为准，核对时同时写明单位与位宽（ms/µs、kHz/MHz、µA/mA、十六进制位域），避免数值正确但量纲错误（记录 D03-new-003）。 在本页场景下，先确认 R02 规格驱动批次；ESP32-S3 / STM32G4 /… 与硬件/仓库实际版本一致，再引用 按键接地接 GPIO，内部上拉；GPIO 编号… 的数字或条款（记录 D03-new-003）。 把「用 验收标准与任务拆解 描述 GPIO 中断消抖驱动…」相关的事实整理成表格：字段、值、来源、核验日期、适用版本五列缺一不可，便于后续页面复用与独立复核。
4. **执行与步骤。** 落地「GPIO 中断消抖驱动 验收标准与任务拆解：Given-When-Then 到追踪矩阵」时先运行 `git diff --stat && idf.py set-target esp32s3 && idf.py build` 记录当前状态，再按单变量原则修改；每次修改后用 `idf.py set-target esp32s3 && idf.py build` 验证，失败则回到上一个可复现点。 改动范围与禁止项在任务开始前写明；配置、命令、diff 与输出摘要一起留档，保证另一位工程师在干净环境可复现「GPIO 中断消抖驱动 验收标准与任务拆解：Given-When-Then 到追踪矩阵」的结果。 若连续多轮未收敛，停止叠加补丁，回到最小复现与「GPIO 中断消抖驱动 的规格、任务拆解…」的原始目标重新拆分，而不是继续扩大修改面（记录 D03-new-003）。
5. **验证与证据。** 验收证据必须覆盖 注入 1 ms 毛刺、20 ms 抖动、100 ms 按下与释放四类波形…：注入 1 ms 毛刺、20 ms 抖动、100 ms 按下与释放四类波形…；口头“应该可以”不算通过，命令输出、测试计数或波形才是证据（记录 D03-new-003）。 复验时对照 验收标准逐条可执行，测试/证据映射覆盖 100%；关键时序与参数以 ESP32-S3 /…；涉及硬件的页面必须补充上板/寄存器读回/示波器证据，或明确写“仅主机模型验证，未上板”，不得混淆验证层级（记录 D03-new-003）。 若无法自动验证，写明人工检查步骤、检查人、日期与结论，并将该项保留在「GPIO 中断消抖驱动 验收标准与任务拆解：Given-When-Then 到追踪矩阵」的遗留清单中跟踪到关闭。
6. **风险与反例。** 在「GPIO 中断消抖驱动 验收标准与任务拆解：Given-When-Then 到追踪矩阵」中最容易踩的坑是 ISR 内阻塞/延时、未清中断标志导致重复触发…；把它写成页内反例与检查项，比事后追加口头提醒更有效。 反例：把 规格只存在聊天记录或口头约定，未形成带版本号的可追踪文件… 留到交付后再说；纠正方式是在任务卡与检查清单中前置该项，并指定证据位置与负责人（记录 D03-new-003）。 对已经发生的失败保留原始日志与回退命令，区分“理解错、上下文缺失、工具失败、验证缺失、环境差异”五类原因，回写到「GPIO 中断消抖驱动 验收标准与任务拆解：Given-When-Then 到追踪矩阵」的检查清单。
7. **权限、合规与成本。** 权限按最小授权处理：围绕「GPIO 中断消抖驱动 验收标准与任务拆解：Given-When-Then 到追踪矩阵」只开放必要目录与工具，写操作与命令执行保留审批，敏感路径与密钥排除在上下文之外。 数据侧注意：规格、日志与截图脱敏后再交给代理；eFuse/量产烧录等不可逆步骤禁止自动执行，必须人工确认；规则文件、提示词、提交信息与日志中都不应出现密钥、令牌或未脱敏的客户数据（记录 D03-new-003）。 成本口径同步记录：评审工时、回归测试时间与代理上下文 token 预算；若调用量或工时超出预算，先压缩上下文、换更小模型或缩小任务，而不是无上限重试（记录 D03-new-003）。
8. **复盘与迁移。** 将本页的 规格 YAML/Markdown、测试输出… 归档到约定位置，字段包含命令、版本、日期、结论与遗留项，供下次任务开始前先读（记录 D03-new-003）。 跨工具或跨版本迁移前，把「用 验收标准与任务拆解 描述 GPIO 中断消抖驱动…」的规则、命令与验收项映射到新环境，逐项确认等价后再切换，保留旧方案回滚路径。 把本页与相关模块页面互链，形成“问题→模板→验证→复盘”的闭环，供团队在处理「GPIO 中断消抖驱动 的规格、任务拆解…」时直接复用而不是重新摸索（记录 D03-new-003）。

## Spec→Plan→Tasks→Implement→Verify 对照

| 阶段 | 「GPIO 中断消抖驱动 验收标准与任务拆解…」产物 |
| --- | --- |
| Spec | 规格对象：GPIO 中断消抖驱动（ESP32-S3 / STM32G4 / RP2040） |
| Plan | 先核对 GPIO_IN_REG 0x6000403C 与 GPIO_STATUS_REG 0x60004044/GPIO_STATUS1_REG 0x60004050（ESP32-S3 TRM 第4章/ESP-IDF v5.5）… 与来源版本 |
| Tasks | 拆成接线/寄存器/时序/测试 4 类小任务，逐项给验收命令 idf.py set-target esp32s3 && idf.py build |
| Implement | 仅改允许目录，保留 diff 与失败日志 |
| Verify | 注入 1 ms 毛刺、20 ms 抖动、100 ms 按下与释放四类波形…；人工复核 ISR 内阻塞/延时、未清中断标志导致重复触… |

## 示例脚本与模板

```gherkin
Feature: GPIO 中断消抖驱动 验收标准与任务拆解：Given-When-Then 到追踪矩阵
  Scenario: 正常路径（AC-01）
    Given ESP32-S3 / STM32G4 / RP2040 已按 按键接地接 GPIO，内部上拉；GPIO 编号… 接线并记录版本
    When 运行 idf.py set-target esp32s3 && idf.py build 并触发 GPIO 中断消抖驱动 场景
    Then 注入 1 ms 毛刺、20 ms 抖动、100 ms 按下与释放四类波形…
    And 保存命令输出与退出码到证据目录
  Scenario: 边界与故障（AC-02）
    Given 注入 ISR 内阻塞/延时、未清中断标志导致重复触发…
    When 重复执行 50 次并记录时间戳
    Then 失败可复现且修复后回归通过
    And 需求 ID 与测试 ID 在追踪矩阵中双向可查
# 追踪矩阵：REQ-01→AC-01→TEST-01→提交哈希→证据文件
```

- 以上命令/模板针对 ESP32-S3 / STM32G4 / RP2040（GPIO…；运行前替换为你的实际路径、设备名、模型版本与端口（记录 D03-new-003）。
- 执行顺序建议（记录 D03-new-003）：先核对 ESP-IDF ESP32-S3 GPIO 文档 的版本/章节，再运行 `idf.py set-target esp32s3 && idf.py build` 保存原始输出，最后对照清单归档。
- 若结果涉及寄存器、引脚、电气参数或工具价格许可，必须回到官方来源二次核对并记录核验日期 2026-12-16（记录 D03-new-003）。

## 检查维度对照表

| 检查维度 | 「GPIO 中断消抖驱动 验收标准与任务拆解…」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核 |
| 事实来源 | 是否标注 ESP-IDF ESP32-S3 GPIO 文档 版本或访问日期 | 来源记录与 URL | 通过 / 需复核 |
| 执行复现 | `idf.py set-target esp32s3 && idf.py build` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核 |
| 风险样例 | 是否覆盖 ISR 内阻塞/延时、未清中断标志导致重复触… | 反例、日志或测试用例 | 通过 / 需复核 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 通过 / 需复核 |

## 反模式与修正

1. **误区：** 在「GPIO 中断消抖驱动 验收标准与任务拆解：Given-When-Then 到追踪矩阵」中把「用 验收标准与任务拆解 描述 GPIO 中断消抖驱动…」当成一句口号，没有写成可执行的验收标准；**纠正：** 改写为“运行 `idf.py set-target esp32s3 && idf.py build` 并通过 注入 1 ms 毛刺、20 ms 抖动、100 ms…”，同时留档输出与未覆盖边界。
2. **误区：** 处理「GPIO 中断消抖驱动 验收标准与任务拆解：Given-When-Then 到追踪矩阵」时忽略 ISR 内阻塞/延时、未清中断标志导致重复触发… 的触发条件，只按顺利路径测试；**纠正：** 为「GPIO 中断消抖驱动 验收标准与任务拆解：Given-When-Then 到追踪矩阵」补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区：** 撰写「GPIO 中断消抖驱动 验收标准与任务拆解：Given-When-Then 到追踪矩阵」时引用未标版本的二手资料或模型自造参数，替代 ESP-IDF ESP32-S3 GPIO 文档；**纠正：** 回到「GPIO 中断消抖驱动 验收标准与任务拆解：Given-When-Then 到追踪矩阵」所列官方来源核对版本/章节/日期，把不确定项标为需复核，不写成既成事实。
4. **误区：** 推进「GPIO 中断消抖驱动 验收标准与任务拆解：Given-When-Then 到追踪矩阵」时放任范围扩张、密钥进入上下文或无关文件被改写；**纠正：** 对「GPIO 中断消抖驱动 验收标准与任务拆解：Given-When-Then 到追踪矩阵」限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区：** 交付「GPIO 中断消抖驱动 验收标准与任务拆解：Given-When-Then 到追踪矩阵」时只记录成功结果，不保存失败尝试、耗时与成本口径（对象 ESP32-S3 / STM32G4 /…）；**纠正：** 为「GPIO 中断消抖驱动 验收标准与任务拆解：Given-When-Then 到追踪矩阵」用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 验收核对清单

- [ ] 已写明「GPIO 中断消抖驱动 验收标准与任务拆解：Given-When-Then 到追踪矩阵」的范围、禁止项与完成定义
- [ ] 已核对「GPIO 中断消抖驱动 验收标准与任务拆解：Given-When-Then 到追踪矩阵」所用 ESP-IDF ESP32-S3 GPIO 文档 的版本/日期并记录核验日期 2026-12-16
- [ ] 已确认「GPIO 中断消抖驱动 验收标准与任务拆解：Given-When-Then 到追踪矩阵」关键参数 按键接地接 GPIO，内部上拉；GPIO 编号… 与 ESP32-S3 / STM32G4 / RP2040（GPIO 中断消抖驱动） 实际版本一致
- [ ] 已运行「GPIO 中断消抖驱动 验收标准与任务拆解：Given-When-Then 到追踪矩阵」的 `idf.py set-target esp32s3 && idf.py build` 并保存输出、退出码或波形/日志证据
- [ ] 已为「GPIO 中断消抖驱动 验收标准与任务拆解：Given-When-Then 到追踪矩阵」的 ISR 内阻塞/延时、未清中断标志导致重复触… 准备失败注入或反例检查
- [ ] 已确认「GPIO 中断消抖驱动 验收标准与任务拆解：Given-When-Then 到追踪矩阵」工具权限为最小授权、敏感数据已脱敏、未泄露密钥
- [ ] 已记录「GPIO 中断消抖驱动 验收标准与任务拆解：Given-When-Then 到追踪矩阵」的人工耗时/调用次数等成本口径与未解决遗留项
- [ ] 已将「GPIO 中断消抖驱动 验收标准与任务拆解：Given-When-Then 到追踪矩阵」与相关 R02 页面互链并在团队模板/记录中归档

## 相关页面与深化

- R02 配套深化页：[r02-deepen-003-gpio-debounce-acceptance-evidence.md](r02-deepen-003-gpio-debounce-acceptance-evidence.md)
- 同模块关联：[r02-088-bootloader-jump-contract.md](r02-088-bootloader-jump-contract.md)
- 跨模块阅读 D05：[r02-001-min-repro.md](../d05-ai-debugging/r02-001-min-repro.md)（记录 D03-new-003）
- 专栏入口：[index.mdx](../index.mdx)（记录 D03-new-003）

## 来源核验

以下来源用于「GPIO 中断消抖驱动 验收标准与任务拆解…」口径核对（记录 D03-new-003），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- ESP-IDF ESP32-S3 GPIO 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/gpio.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/gpio.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-new-003）
- STM32G4 参考手册 RM0440：[https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf](https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-new-003）
- RP2040 数据手册：[https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf](https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-new-003）
- ADR 官方索引：[https://adr.github.io/](https://adr.github.io/)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-new-003）
- Gherkin 参考：[https://cucumber.io/docs/gherkin/](https://cucumber.io/docs/gherkin/)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-new-003）

---

## 第 2 层 R03 寄存器核对修复记录（2026-12-16，d03-spec-driven/r02-003-gpio-debounce-acceptance.md）

依据 ESP32-S3 Technical Reference Manual（最新版，2026-12-16 访问，第 4 章 IO MUX and GPIO Matrix 及 GPIO 寄存器汇总）与 ESP-IDF v5.5 官方头文件 `components/soc/esp32s3/register/soc/reg_base.h`（DR_REG_GPIO_BASE = 0x60004000）及 `gpio_reg.h`（GPIO_IN_REG = base + 0x3C、GPIO_STATUS_REG = base + 0x44、GPIO_STATUS1_REG = base + 0x50），对页面 d03-spec-driven/r02-003-gpio-debounce-acceptance.md 中涉及的 ESP32-S3 GPIO 寄存器地址逐条复核并修正：

| 核对项 | 修复前（R02） | 修复后（官方核对值） | 官方依据（章节/版本/日期） |
| --- | --- | --- | --- |
| GPIO 输入寄存器 | GPIO_IN（原错误地址，无来源） | GPIO_IN_REG = 0x6000403C（偏移 0x3C，只读输入采样） | ESP32-S3 TRM 第 4 章 IO MUX and GPIO Matrix；ESP-IDF v5.5 gpio_reg.h 第 165 行 |
| GPIO 状态/中断寄存器 | GPIO_STATUS1（原错误地址，无来源） | GPIO_STATUS_REG = 0x60004044（偏移 0x44，R/W 中断状态）；GPIO_STATUS1_REG = 0x60004050（偏移 0x50，GPIO32 以上状态） | ESP32-S3 TRM 第 4 章；ESP-IDF v5.5 gpio_reg.h 第 181/205 行 |
| 基址 | 未写基址 | DR_REG_GPIO_BASE = 0x60004000 | ESP-IDF v5.5 reg_base.h 第 9 行 |
| 官方来源链接 | 仅 ESP-IDF GPIO API 页 | [ESP-IDF v5.5 gpio_reg.h](https://github.com/espressif/esp-idf/blob/v5.5/components/soc/esp32s3/register/soc/gpio_reg.h) 与 [ESP-IDF v5.5 reg_base.h](https://github.com/espressif/esp-idf/blob/v5.5/components/soc/esp32s3/register/soc/reg_base.h)、[ESP32-S3 TRM](https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf) | 2026-12-16 访问核对 |

> 修复说明（d03-spec-driven/r02-003-gpio-debounce-acceptance.md）：原「错误基址偏移（3fc8/3fc4 附近）」两个地址无官方依据且与 ESP32-S3 实际映射不符，已按 TRM 与 ESP-IDF v5.5 头文件更正为 0x6000403C / 0x60004044 / 0x60004050；本页 URL、标题与其余正文保持不变。GPIO 消抖行为仍需上板抓取中断与波形确认，本修复只纠正寄存器事实地址。


---

## 第 2 层 R03 深化说明（规格驱动开发 · D03-inplace-003）

> **第 2 层 R03 原位深化说明（核验日期：2026-12-16）**：本区块为「GPIO 中断消抖驱动 验收标准与任务拆解：Given-When-Then 到追踪矩阵」的 R03 原位补充，保留上方 R01/R02 全部正文与原 URL 不变；围绕「为 CAN 验收过滤器与接收队列（STM32G4 FDCAN / ESP32-S3 TWAI /…」追加 8 条新要点、模块化模板、反例与检查清单，并与 [R03 对应页](r03-025-can-filter-contract.md) 双向互链。

把「GPIO 中断消抖驱动 验收标准与任务拆解：Given-When-Then 到追踪矩阵」当作一个可复跑的小工程来读：先明确范围和事实来源，再按示例执行并用清单验收。 本页锚点：CANH/CANL 经 120 Ω 终端与收发器（TJA1050/SN65HVD230）接 MCU…；500 kbit/s，采样点…；验收以 `idf.py set-target esp32s3 && idf.py build` 与「两节点环回与 CAN 分析仪握手，发送多个 ID 验证掩码/列表过滤、FIFO 满溢出与水印中断…」为准（核验日期 2026-12-16，记录 D03-inplace-003）。

### 输入与约束锚点（D03-inplace-003）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | STM32G4 FDCAN / ESP32-S3 TWAI / RP2040+外部控制器（CAN 验收过滤器与接收队列） · 记录 D03-inplace-003 |
| 主题焦点 | 为 CAN 验收过滤器与接收队列（STM32G4 FDCAN / ESP32-S3 TWAI / RP2040+外部控制器）编写 接口契约规格：接口契约、寄存器/引脚映射、错误码与超时契约、schema；寄存器/引脚… · 记录 D03-inplace-003 |
| 关键参数/锚点 | CANH/CANL 经 120 Ω 终端与收发器（TJA1050/SN65HVD230）接 MCU…；500 kbit/s，采样点 75–87.5%，接收队列深度 ≥16，溢出计数可读，过滤器配置后仅收目标…；记录… · 记录 D03-inplace-003 |
| 寄存器/事实/环境 | STM32G4 FDCAN_RXGFC/RXESC/XIDAM/EXTIDAM；ESP32-S3 TWAI 基址 0x6002B000（寄存器以 ESP-IDF v5.5 twai_reg.h 为准）；MCP2515…；手册依据：ESP32-S3 TRM TWAI 章节与 ESP-IDF v5.5 twai_reg.h；STM32G4… · 记录 D03-inplace-003 |
| 主验证命令 | `idf.py set-target esp32s3 && idf.py build` · 记录 D03-inplace-003 |
| 验收指标 | 两节点环回与 CAN 分析仪握手，发送多个 ID 验证掩码/列表过滤、FIFO 满溢出与水印中断，不丢目标帧；证据可追溯到需求编号与官方手册章节（D03-inplace-003） · 记录 D03-inplace-003 |
| 适用版本/核验日期 | ESP32-S3 TRM TWAI 章节与 ESP-IDF v5.5 twai_reg.h；STM32G4 RM0440 FDCAN 章节；MCP2515 数据手册与 ISO 11898-1；核验日期 2026-12-16…；核验日期：2026-12-16 · 记录 D03-inplace-003 |

### 场景拆解与适用边界（D03-inplace-003）

以 r02-003-gpio-debounce-acceptance 为检索标识的这篇 R03 页面聚焦「GPIO 中断消抖驱动 验收标准与任务拆解：Given-When-Then 到追踪矩阵」。读者应先看对象 STM32G4 FDCAN / ESP32-S3 TWAI / RP2040+外部控制器… 与验收命令 idf.py set-target esp32s3 && idf.py build，再按 为 CAN 验收过滤器与接收队列（STM32G4 FDCAN / ESP32-S3 TWAI /… 组织上下文，把每一步输出与官方文档章节一起归档（记录 D03-inplace-003）。

团队复用时，把 r02-003-gpio-debounce-acceptance 对应的任务书、反例与检查清单放入模板库，并在设计评审或合并前核对 掩码写反导致接收全部或全拒、两端终端电阻重复或缺失、队列溢出未统计、未处理总线关闭恢复、规格/寄存器/时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件 与成本口径 评审工时、回归测试时间与代理上下文 token 预算（D03-inplace-003），避免同类问题在 STM32G4 FDCAN / ESP32-S3 TWAI / RP2040+外部控制器… 上重复出现。

记录 D03-inplace-003 的复核提示：把 ESP-IDF ESP32-S3 TWAI(CAN) 文档 的章节号、本地命令输出与失败样本放在同一证据目录；涉及 为 CAN 验收过滤器与接收队列（STM32G4 FDCAN / ESP32-S3 TWAI /… 的判断要写清输入、预期、实测和差异，便于另一位工程师在干净环境复现 r02-003-gpio-debounce-acceptance。

### R03 要点（8 条，D03-inplace-003）

1. **目标与边界。** 「GPIO 中断消抖驱动 验收标准与任务拆解：Given-When-Then 到追踪矩阵」的目标不是堆叠术语，而是把「为 CAN 验收过滤器与接收队列（STM32G4 FDCAN / ESP32-S3 TWAI /…」变成可复跑的动作、参数与证据，默认只改允许目录。 本页的适用对象为 STM32G4 FDCAN / ESP32-S3 TWAI / RP2040+外部控制器（CAN…，先对照 ESP32-S3 TRM TWAI 章节与 ESP-IDF v5.5 twai_reg.h；STM32G4 RM0440 FDCAN 章节；MCP2515 数据手册与 ISO… 确认前提，再决定采用哪条命令、模板或规格（记录 D03-inplace-003）。 围绕 D03-inplace-003 的交付物需同时包含范围、命令、输出、风险与回滚五类字段，便于后续跨页复用与迁移。
2. **输入与上下文。** 上下文从 ESP-IDF ESP32-S3 TWAI(CAN) 文档 与本地仓库/日志窗口构建，先给出事实索引、文件路径与版本号，避免把整份手册或整段会话倾倒进去（记录 D03-inplace-003）。 长材料只保留与「为 CAN 验收过滤器与接收队列（STM32G4 FDCAN / ESP32-S3 TWAI /…」直接相关的窗口，其他内容做成可检索索引；未标注版本的旧手册、无关聊天记录、整段原始日志与未脱敏的客户数据 不进入主提示词（记录 D03-inplace-003）。 对于 D03-inplace-003，请把对象、参数、证据与遗留项写在同一张记录表里，并在交付前由未参与实现的人对照清单复核（记录 D03-inplace-003）。
3. **事实与参数。** 参数侧先记录 CANH/CANL 经 120 Ω 终端与收发器（TJA1050/SN65HVD230）接 MCU…；500 kbit/s，采样点 75–87.5%…；涉及寄存器或配置字段时按 STM32G4 FDCAN_RXGFC/RXESC/XIDAM/EXTIDAM；ESP32-S3 TWAI 基址 0x6002B000（寄存器以 ESP-IDF v5.5 twai_reg.h 为准）… 逐项核对复位值、写值、只读/写 1 清除属性与副作用（记录 D03-inplace-003）。 涉及 STM32G4 FDCAN / ESP32-S3 TWAI / RP2040+外部控制器（CAN… 的运行环境与版本前提（ESP32-S3 TRM TWAI 章节与 ESP-IDF v5.5 twai_reg.h；STM32G4 RM0440 FDCAN 章节；MCP2515 数据手册与 ISO…）要在页内显式写出；与旧文章冲突时以当前官方文档和实测结果为准（记录 D03-inplace-003）。 对于 D03-inplace-003，请把对象、参数、证据与遗留项写在同一张记录表里，并在交付前由未参与实现的人对照清单复核（记录 D03-inplace-003）。
4. **执行与步骤。** 落地「GPIO 中断消抖驱动 验收标准与任务拆解：Given-When-Then 到追踪矩阵」时先运行 `git diff --stat && idf.py set-target esp32s3 && idf.py build` 记录当前状态，再按单变量原则修改；每次修改后用 `idf.py set-target esp32s3 && idf.py build` 验证，失败则回到上一个可复现点。 执行记录必须包含提交哈希、命令、退出码、失败日志与修复 diff；任何脚本输出或网页文本都按不可信数据处理，不得改变任务目标、权限或验收标准（记录 D03-inplace-003）。 对于 D03-inplace-003，请把对象、参数、证据与遗留项写在同一张记录表里，并在交付前由未参与实现的人对照清单复核（记录 D03-inplace-003）。
5. **验证与证据。** 对「GPIO 中断消抖驱动 验收标准与任务拆解：Given-When-Then 到追踪矩阵」的验收要把 两节点环回与 CAN 分析仪握手，发送多个 ID 验证掩码/列表过滤、FIFO 满溢出与水印中断，不丢目标帧 转成可执行断言或观测步骤，预期结果、实测值、差异与结论写入 规格 YAML/Markdown、命令输出、测试计数、上板日志或波形（CAN 验收过滤器与接收队列）。 验证结论按“通过/需复核/驳回”三态记录，附原始命令与日期；任何一步失败都不得用删除测试或关闭警告的方式变绿（记录 D03-inplace-003）。 本页记录 D03-inplace-003 要求把「GPIO 中断消抖驱动 验收标准与任务拆解：Given-When-Then 到追踪矩阵」的每项结论都对应到可执行命令或来源日期，而不是停留在口头判断。
6. **风险与反例。** 最常见失误是把 掩码写反导致接收全部或全拒、两端终端电阻重复或缺失、队列溢出未统计、未处理总线关闭恢复 当成小问题跳过，结果在 STM32G4 FDCAN / ESP32-S3 TWAI / RP2040+外部控制器（CAN… 上表现为间歇性故障、重复返工或无法复现的回归（记录 D03-inplace-003）。 反例：把 规格/寄存器/时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件 留到交付后再说；纠正方式是在任务卡与检查清单中前置该项，并指定证据位置与负责人（记录 D03-inplace-003）。 对于 D03-inplace-003，请把对象、参数、证据与遗留项写在同一张记录表里，并在交付前由未参与实现的人对照清单复核（记录 D03-inplace-003）。
7. **权限、合规与成本。** 执行「为 CAN 验收过滤器与接收队列（STM32G4 FDCAN / ESP32-S3 TWAI /…」时先确认工具权限档位、沙箱与可写范围；不确定的命令先只读/干跑，再决定是否放行。 把权限、脱敏与预算检查写入任务书和 hooks 门禁，任何一项未记录时不得进入自动执行阶段（记录 D03-inplace-003）。 对于 D03-inplace-003，请把对象、参数、证据与遗留项写在同一张记录表里，并在交付前由未参与实现的人对照清单复核（记录 D03-inplace-003）。
8. **复盘与迁移。** 复盘「为 CAN 验收过滤器与接收队列（STM32G4 FDCAN / ESP32-S3 TWAI /…」时保留成功路径与失败尝试，统计人工耗时、返工轮数与证据完整率，用趋势而不是单次印象判断改进。 本页结论只适用于已核验的 ESP32-S3 TRM TWAI 章节与 ESP-IDF v5.5 twai_reg.h；STM32G4 RM0440 FDCAN 章节；MCP2515 数据手册与 ISO…；升级后先做小样本回归，再更新页面中的事实、来源与适用版本（记录 D03-inplace-003）。 在 D03-inplace-003 的评审中，先看证据是否来自当前版本与当前硬件，再看措辞是否准确，避免把推测写成既成事实。

### 规格模板（D03-inplace-003）

```gherkin
Feature: GPIO 中断消抖驱动 验收标准与任务拆解：Given-When-Then 到追踪矩阵（记录 D03-inplace-003）
  Scenario: 正常路径（AC-01）
    Given STM32G4 FDCAN / ESP32-S3 TWAI / RP2040+外部控制器 已按 CANH/CANL 经 120 Ω 终端与收发器（TJA1050… 接线并记录 SDK/手册版本
    When 运行 idf.py set-target esp32s3 && idf.py build 并触发 CAN 验收过滤器与接收队列 场景
    Then 两节点环回与 CAN 分析仪握手，发送多个 ID 验证掩码/列表过滤、FIFO 满溢出与水印中断…
    And 保存命令输出、退出码与证据文件到记录 D03-inplace-003 对应目录
  Scenario: 边界与故障（AC-02）
    Given 注入 掩码写反导致接收全部或全拒、两端终端电阻重复或缺失、队列溢出未统计…
    When 重复执行 50 次并记录时间戳
    Then 失败可复现且修复后回归通过
    And 需求 ID 与测试 ID 在追踪矩阵中双向可查
# 追踪矩阵：REQ-003→AC-003→TEST-003→提交哈希→证据文件（D03-inplace-003）
```

### Spec→Plan→Tasks→Implement→Verify 与手册核对（D03-inplace-003）

| 阶段 | 「GPIO 中断消抖驱动 验收标准与任务拆解…」产物 | 记录 |
| --- | --- | --- |
| Spec | 规格对象：CAN 验收过滤器与接收队列（STM32G4 FDCAN / ESP32-S3 TWAI / RP2040+外部控制器），手册：ESP32-S3 TRM TWAI 章节与 ESP-IDF v5.5 twai_reg.h；STM32G4 RM0440… | 记录 D03-inplace-003 |
| Plan | 先核对 STM32G4 FDCAN_RXGFC/RXESC/XIDAM/EXTIDAM；ESP32-S3 TWAI 基址… 与官方章节/版本，无法核验标待上板/待手册核对 | 记录 D03-inplace-003 |
| Tasks | 拆成接线/寄存器/时序/测试 4 类小任务，验收命令 `idf.py set-target esp32s3 && idf.py build` | 记录 D03-inplace-003 |
| Implement | 仅改允许目录，保留 diff、失败日志与版本说明 | 记录 D03-inplace-003 |
| Verify | 两节点环回与 CAN 分析仪握手，发送多个 ID 验证掩码/列表过滤、FIFO 满溢出与水印中断…；人工复核 掩码写反导致接收全部或全拒、两端终端电阻重复或缺失… | 记录 D03-inplace-003 |

| 寄存器/引脚/时序项 | 官方手册章节与版本（2026-12-16 核对） |
| --- | --- |
| 引脚与复用 | CANH/CANL 经 120 Ω 终端与收发器（TJA1050/SN65HVD230）接 MCU TX/RX，共地（D03-inplace-003） |
| 寄存器/地址/位域 | STM32G4 FDCAN_RXGFC/RXESC/XIDAM/EXTIDAM；ESP32-S3 TWAI 基址 0x6002B000（寄存器以 ESP-IDF v5.5 twai_reg.h 为准）；MCP2515 RXFnSIDH…（D03-inplace-003） |
| 时序约束 | 500 kbit/s，采样点 75–87.5%，接收队列深度 ≥16，溢出计数可读，过滤器配置后仅收目标 ID（D03-inplace-003） |
| 手册依据与版本 | ESP32-S3 TRM TWAI 章节与 ESP-IDF v5.5 twai_reg.h；STM32G4 RM0440 FDCAN 章节；MCP2515 数据手册与 ISO 11898-1（D03-inplace-003） |
| 上板验证状态 | 主机模型/静态核对不等于上板；上板波形、寄存器读回与电气参数需在目标板复核并归档（D03-inplace-003） |

### 误区对照（D03-inplace-003）

1. **误区（D03-inplace-003）：** 在「GPIO 中断消抖驱动 验收标准与任务拆解：Given-When-T…」中把「为 CAN 验收过滤器与接收队列（STM32G4 FDCAN /…」当成口号，没有写成可执行验收标准（D03-inplace-003）；**纠正：** 改写为运行 `idf.py set-target esp32s3 && idf.py build` 并通过 两节点环回与 CAN 分析仪握手，发送多个 ID 验证掩码/列表过滤、FIFO…，留档输出与未覆盖边界。
2. **误区（D03-inplace-003）：** 处理「GPIO 中断消抖驱动 验收标准与任务拆解：Given-When-T…」时忽略 掩码写反导致接收全部或全拒、两端终端电阻重复或缺失、队列溢出未统计… 的触发条件，只按顺利路径测试（D03-inplace-003）；**纠正：** 为 D03-inplace-003 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D03-inplace-003）：** 撰写「GPIO 中断消抖驱动 验收标准与任务拆解：Given-When-T…」时引用未标版本的二手资料或模型自造参数，替代 ESP-IDF ESP32-S3 TWAI(CAN) 文档（D03-inplace-003）；**纠正：** 回到 D03-inplace-003 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对，不写成既成事实。
4. **误区（D03-inplace-003）：** 推进「GPIO 中断消抖驱动 验收标准与任务拆解：Given-When-T…」时放任范围扩张、密钥进入上下文或无关文件被改写（D03-inplace-003）；**纠正：** 对 D03-inplace-003 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D03-inplace-003）：** 交付「GPIO 中断消抖驱动 验收标准与任务拆解：Given-When-T…」时只记录成功结果，不保存失败尝试、耗时与成本口径（D03-inplace-003）；**纠正：** 为 D03-inplace-003 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

### 清单（D03-inplace-003）

- [ ] 已写明「GPIO 中断消抖驱动 验收标准与任务拆解：Given-When-Then…」的范围、禁止项与完成定义（D03-inplace-003）
- [ ] 已核对 ESP-IDF ESP32-S3 TWAI(CAN) 文档 的版本/章节并记录核验日期 2026-12-16（D03-inplace-003）
- [ ] 已确认关键参数 CANH/CANL 经 120 Ω 终端与收发器（TJA1050/SN65HVD230… 与 STM32G4 FDCAN / ESP32-S3 TWAI /… 实际版本一致（D03-inplace-003）
- [ ] 已运行 `idf.py set-target esp32s3 && idf.py build` 并保存输出、退出码或波形/日志证据（D03-inplace-003）
- [ ] 已为 掩码写反导致接收全部或全拒、两端终端电阻重复或缺失、队列溢出未统计… 准备失败注入或反例检查（D03-inplace-003）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D03-inplace-003）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D03-inplace-003）
- [ ] 已将本页与相关 R03 页面互链并在团队模板/记录中归档（D03-inplace-003）

### 延伸阅读（D03-inplace-003）

- 专栏入口：[AI 辅助开发导读](../index.mdx)（记录 D03-inplace-003）

### 来源（D03-inplace-003）

以下来源用于「GPIO 中断消抖驱动 验收标准与任务拆解…」R03 原位补充的口径核对（记录 D03-inplace-003），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- ESP-IDF ESP32-S3 TWAI(CAN) 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/twai.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/twai.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-inplace-003）
- ESP32-S3 Technical Reference Manual：[https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf](https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-inplace-003）
- STM32G4 参考手册 RM0440：[https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf](https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-inplace-003）
- CAN 规范（ISO 11898）：[https://www.iso.org/standard/63648.html](https://www.iso.org/standard/63648.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-inplace-003）
- ADR 官方索引：[https://adr.github.io/](https://adr.github.io/)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-inplace-003）
- Gherkin 参考：[https://cucumber.io/docs/gherkin/](https://cucumber.io/docs/gherkin/)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-inplace-003）
