---
title: "nRF54 移植/验证速查表：从 nRF52 迁到 nRF54：中断与定时器（nRF54H20）"
description: "nRF54 移植/验证速查表：从 nRF52 迁到 nRF54：中断与定时器；适用 nRF54H20 与 nRF Connect SDK v3.0.x / Zephyr 4.x。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/移植/验证"
category: "硬件速查表"
platform: "nrf"
sheet_type: "移植/验证"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "nRF54 / nRF54H20 / nRF Connect SDK v3.0.x / Zephyr 4.x"
sources:
  - "Nordic nRF54L15 Product Specification v1.0, GPIO / UARTE / SPIM / TWIM / SAADC / RADIO"
  - "Nordic nRF54H20 Product Specification v1.x; nRF54L15-DK Hardware Guide"
  - "Nordic nRF Connect SDK v3.0.x nRF54L/nRF54H Documentation"
  - "源/目标平台官方 Migration Guide、Datasheet、Reference Manual 与 SDK 文档（2026-12 核验）"
---

# nRF54 移植/验证速查表：从 nRF52 迁到 nRF54：中断与定时器（nRF54H20）

> **适用型号/版本**：nRF54（代表型号：nRF54H20）｜ **SDK/工具链**：nRF Connect SDK v3.0.x / Zephyr 4.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：nRF54H20（nRF54）
- 芯片/内核：Cortex-M33 128 MHz（nRF54H20 多核）
- 存储/SDK 版本：nRF54L15：1.5 MB NVM / 256 KB RAM；nRF54H20：2 MB Flash / 1 MB RAM；nRF Connect SDK v3.0.x / Zephyr 4.x
- 文档版本：Nordic nRF54L15 Product Specification v1.0, GPIO / UARTE / SPIM / TWIM / SAADC / RADIO
- 表型/平台组：移植/验证（nrf）
- 核验日期：2026-12-16

## 12 个核心要点

1. **错误码与诊断**：源（nRF52）nRF52 示例：west: error: board 'nrf52840dk' not found / board target 错误；目标（nRF54）nRF54 示例：west: error: board 'nrf52840dk' not found / board target 错误；迁移动作/验收：建立错误码/现象对照表与诊断命令；先查供电/时钟/复位/引脚复用，再查协议与上层应用。
2. **回归验证与验收** — nRF52 侧：源平台基线：nRF52；nRF54 侧：目标平台：nRF54；从 nRF52 迁到 nRF54 时执行并验收：按清单验收：点灯→串口→时钟→定时器→I2C/SPI/UART→ADC/PWM→DMA/低功耗→存储→OTA/恢复；每项给出可观测信号。
3. **中断优先级与实时性**：源（nRF52）nRF52 中断/RTOS：nRF Connect SDK v3.0.x / nRF5 SDK v17.1.0 / Zephyr 4.x；目标（nRF54）nRF54 中断/RTOS：nRF Connect SDK v3.0.x / Zephyr 4.x；迁移动作/验收：重排中断优先级/向量表/分组；确认 ISR 时长与抖动；RTOS 下使用 FromISR/同步对象；测量最坏中断延迟与任务栈高水位。
4. **GPIO 与外设 API** — nRF52 侧：nRF5 SDK：nRF5 SDK: nrf_gpio_cfg_output(pin); nrf_gpio_pin_set/clear/toggle(pin)；nRF54 侧：nRF5 SDK：nRF5 SDK: nrf_gpio_cfg_output(pin); nrf_gpio_pin_set/clear/toggle(pin)；从 nRF52 迁到 nRF54 时执行并验收：先把 GPIO/UART/I2C/SPI 抽成板级接口，再逐项替换为 nRF5 SDK 实现；保留统一超时/错误码。
5. **串口与总线引脚**：源（nRF52）nRF52：I2C P0.26/P0.27，SPI P0.23/P0.19，UART P0.06/P0.08；目标（nRF54）nRF54：I2C P1.06/P1.07，SPI P1.08/P1.10，UART P1.04/P1.05；迁移动作/验收：逐条总线先做回环/地址扫描验证；检查上拉 4.7kΩ、共地、3.3V 电平与引脚复用，确认无 strapping/Flash 占用冲突。
6. **电气与逻辑电平** — nRF52 侧：nRF52：1.7–5.5V 供电（USB 5V 经稳压）；GPIO 3.3V 逻辑非 5V 容忍；nRF54 侧：nRF54：1.8–3.6V（按型号）；GPIO 3.3V 逻辑非 5V 容忍；从 nRF52 迁到 nRF54 时执行并验收：列出 3.3V/5V、5V 容忍（FT）、开漏/上下拉与最大驱动电流差异；需要时加电平转换/分压/驱动管并共地。
7. **串口日志与可观测性**：源（nRF52）nRF52：nRF Connect SDK v3.0.x / nRF5 SDK v17.1.0 / Zephyr 4.x；目标（nRF54）nRF54：nRF Connect SDK v3.0.x / Zephyr 4.x；迁移动作/验收：统一日志级别/时间戳/后端（UART/RTT/USB）；保留启动日志；HardFault/panic 输出回溯与复位原因。
8. **低功耗与唤醒** — nRF52 侧：nRF52：1.7–5.5V 供电（USB 5V 经稳压）；GPIO 3.3V 逻辑非 5V 容忍，按 SDK 低功耗模式配置；nRF54 侧：nRF54：1.8–3.6V（按型号）；GPIO 3.3V 逻辑非 5V 容忍，按 SDK 低功耗模式配置；从 nRF52 迁到 nRF54 时执行并验收：列出 Sleep/Stop/Standby 或 LPM/dormant/System OFF 的时钟域、内存保持与唤醒源差异；实测 µA 电流与唤醒时间。
9. **ADC/PWM/定时器精度**：源（nRF52）nRF52：1.7–5.5V 供电（USB 5V 经稳压）；GPIO 3.3V 逻辑非 5V 容忍；目标（nRF54）nRF54：1.8–3.6V（按型号）；GPIO 3.3V 逻辑非 5V 容忍；迁移动作/验收：核对 ADC 位数/通道/参考电压/采样时间与 PWM 时钟/分辨率/极性；用已知电压/占空比和示波器测量验收；更新换算公式与校准。
10. **烧录与调试** — nRF52 侧：nRF52：`west init -m https://github.com/nrfconnect/sdk-nrf --mr v3.0.0 ncs && cd ncs && west update`；nRF54 侧：nRF54：`west init -m https://github.com/nrfconnect/sdk-nrf --mr v3.0.0 ncs && cd ncs && west update`；从 nRF52 迁到 nRF54 时执行并验收：替换烧录器/调试探针/命令；确认目标供电、共地、SWD/ISP/UART 线序与驱动权限；保留恢复手段。
11. **安全/量产配置与回归归档**：源（nRF52）nRF52：nRF Connect SDK v3.0.x / nRF5 SDK v17.1.0 / Zephyr 4.x；目标（nRF54）nRF54：nRF Connect SDK v3.0.x / Zephyr 4.x；迁移动作/验收：对比读保护/调试锁定/安全启动/密钥/熔丝配置差异，明确量产开放与锁定状态；归档迁移差异表、测试记录、固件版本与恢复说明。
12. **量产与恢复路径** — nRF52 侧：源平台：nRF52；nRF54 侧：目标平台：nRF54；从 nRF52 迁到 nRF54 时执行并验收：锁定量产工具/固件版本/签名/读保护/熔丝/APPROTECT/RDP 配置；演练擦除/救砖/恢复与产线测试夹具。

## 对照表

| 迁移项 | 源平台：nRF52 | 目标平台：nRF54 | 迁移动作/验收 |
| --- | --- | --- | --- |
| 错误码与诊断 | nRF52 示例：west: error: board 'nrf52840dk' not found / board target 错误 | nRF54 示例：west: error: board 'nrf52840dk' not found / board target 错误 | 建立错误码/现象对照表与诊断命令；先查供电/时钟/复位/引脚复用，再查协议与上层应用 |
| 回归验证与验收 | 源平台基线：nRF52 | 目标平台：nRF54 | 按清单验收：点灯→串口→时钟→定时器→I2C/SPI/UART→ADC/PWM→DMA/低功耗→存储→OTA/恢复；每项给出可观测信号 |
| 中断优先级与实时性 | nRF52 中断/RTOS：nRF Connect SDK v3.0.x / nRF5 SDK v17.1.0 / Zephyr 4.x | nRF54 中断/RTOS：nRF Connect SDK v3.0.x / Zephyr 4.x | 重排中断优先级/向量表/分组；确认 ISR 时长与抖动；RTOS 下使用 FromISR/同步对象；测量最坏中断延迟与任务栈高水位 |
| GPIO 与外设 API | nRF5 SDK：nRF5 SDK: nrf_gpio_cfg_output(pin); nrf_gpio_pin_set/clear/toggle(pin) | nRF5 SDK：nRF5 SDK: nrf_gpio_cfg_output(pin); nrf_gpio_pin_set/clear/toggle(pin) | 先把 GPIO/UART/I2C/SPI 抽成板级接口，再逐项替换为 nRF5 SDK 实现；保留统一超时/错误码 |
| 串口与总线引脚 | nRF52：I2C P0.26/P0.27，SPI P0.23/P0.19，UART P0.06/P0.08 | nRF54：I2C P1.06/P1.07，SPI P1.08/P1.10，UART P1.04/P1.05 | 逐条总线先做回环/地址扫描验证；检查上拉 4.7kΩ、共地、3.3V 电平与引脚复用，确认无 strapping/Flash 占用冲突 |
| 电气与逻辑电平 | nRF52：1.7–5.5V 供电（USB 5V 经稳压）；GPIO 3.3V 逻辑非 5V 容忍 | nRF54：1.8–3.6V（按型号）；GPIO 3.3V 逻辑非 5V 容忍 | 列出 3.3V/5V、5V 容忍（FT）、开漏/上下拉与最大驱动电流差异；需要时加电平转换/分压/驱动管并共地 |

## 命令 / 代码片段

```bash
# 目标平台 bring-up / 迁移验证命令：nRF54
# 主题：从 nRF52 迁到 nRF54：中断与定时器
# 环境检查（nRF Connect SDK v3.0.x / nRF Util 8.x）
west --version && nrfutil version && arm-none-eabi-gcc --version
# 初始化 NCS 工作区（nRF Connect SDK v3.0.x）
west init -m https://github.com/nrfconnect/sdk-nrf --mr v3.0.0 ncs && cd ncs && west update
# 构建（board target）（nRF Connect SDK v3.0.x / Zephyr 4.x）
west build -b nrf54l15dk/nrf54l15/cpuapp --pristine app
# 网络核构建（nRF5340）（nRF Connect SDK v3.0.x）
west build -b nrf5340dk/nrf5340/cpunet app -- -DCONF_FILE=prj.conf
```

## 使用与核验建议

阅读顺序建议：先看 12 个核心要点建立 nRF54「从 nRF52 迁到 nRF54：中断与定时器」边界，再查对照表定位引脚/寄存器/命令，最后按命令片段在 nRF54H20 上小步验证并记录版本与日期。

## 易错点与边界条件

- 易错点：**错误码与诊断**：源（nRF52）nRF52 示例：west: error: board 'nrf52840dk' not found / board target 错误；目标（nRF54）nRF54 示例：west: error: board 'nrf52840dk' not found / board targ。
- 迁移边界：跨平台时先验证最小系统、时钟/电平/引脚复用与错误处理，再逐项搬外设；不要直接复制寄存器地址与位定义。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 nRF54 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移步骤（从 nRF52 迁到 nRF54）

- 从 nRF52 迁到 nRF54 的步骤 1：冻结源工程与测试基线，备份源固件、配置、所有引脚/时钟/外设表与当前可复现构建命令。
- 从 nRF52 迁到 nRF54 的步骤 2：做目标平台最小系统 bring-up（供电、复位、时钟、调试/串口），先跑通点灯与串口日志。
- 从 nRF52 迁到 nRF54 的步骤 3：按迁移对照表逐项替换引脚复用、时钟树、GPIO/总线/中断/定时器/DMA 与存储驱动，每改一项立即上板验证。
- 从 nRF52 迁到 nRF54 的步骤 4：重跑外设与边界测试（满负载/低功耗/掉电/错误注入），对比源平台指标并记录差异。
- 从 nRF52 迁到 nRF54 的步骤 5：锁定工具链/固件版本与下载恢复路径，评审迁移清单后归档回归报告。

## 来源与口径

- Nordic nRF54L15 Product Specification v1.0, GPIO / UARTE / SPIM / TWIM / SAADC / RADIO
- Nordic nRF54H20 Product Specification v1.x; nRF54L15-DK Hardware Guide
- Nordic nRF Connect SDK v3.0.x nRF54L/nRF54H Documentation
- 源/目标平台官方 Migration Guide、Datasheet、Reference Manual 与 SDK 文档（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：移植/验证 / r01-nrf54-porting-001](./r01-nrf54-porting-001.md)

---

**上一篇**：[nRF54 移植/验证速查表：从 nRF52 迁到 nRF54：UART/I2C/SPI 外设（](./r01-nrf54-porting-003.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[nRF54 工具链命令速查表：烧录（nRF54L15-DK (PCA10156)](./r01-nrf54-toolchain-001.md)
