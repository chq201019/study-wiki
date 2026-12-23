---
title: "nRF52 移植/验证速查表：从 nRF5340 迁到 nRF54：调试/日志与错误码（nRF52840 Dongle (PCA10059)）"
description: "nRF52 移植/验证速查表：从 nRF5340 迁到 nRF54：调试/日志与错误码；适用 nRF52840 Dongle (PCA10059) 与 nRF Connect SDK v3.0.x / nRF5 SDK v17.1.0 / Zephyr 4.x。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/移植/验证"
category: "硬件速查表"
platform: "nrf"
sheet_type: "移植/验证"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "nRF52 / nRF52840 Dongle (PCA10059) / nRF Connect SDK v3.0.x / nRF5 SDK v17.1.0 / Zephyr 4.x"
sources:
  - "Nordic nRF52840 Product Specification v1.11, GPIO / UARTE / SPIM / TWIM / SAADC / RADIO"
  - "Nordic nRF52832 Product Specification v1.4; nRF52840 Errata v3.x"
  - "Nordic nRF Connect SDK v3.0.x Documentation (Zephyr 4.x)"
  - "源/目标平台官方 Migration Guide、Datasheet、Reference Manual 与 SDK 文档（2026-12 核验）"
---

# nRF52 移植/验证速查表：从 nRF5340 迁到 nRF54：调试/日志与错误码（nRF52840 Dongle (PCA10059)）

> **适用型号/版本**：nRF52（代表型号：nRF52840 Dongle (PCA10059)）｜ **SDK/工具链**：nRF Connect SDK v3.0.x / nRF5 SDK v17.1.0 / Zephyr 4.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：nRF52840 Dongle (PCA10059)（nRF52）
- 芯片/内核：Cortex-M4F 64 MHz
- 存储/SDK 版本：nRF52840：1 MB Flash / 256 KB RAM；nRF52832：512 KB / 64 KB；nRF Connect SDK v3.0.x / nRF5 SDK v17.1.0 / Zephyr 4.x
- 文档版本：Nordic nRF52840 Product Specification v1.11, GPIO / UARTE / SPIM / TWIM / SAADC / RADIO
- 表型/平台组：移植/验证（nrf）
- 核验日期：2026-12-16

## 12 个核心要点

1. **中断与定时器**：源（nRF5340）nRF5340：应用核 Cortex-M33 128 MHz + 网络核 Cortex-M33 64 MHz 的中断/定时器体系；目标（nRF54）nRF54：Cortex-M33 128 MHz（nRF54H20 多核） 的中断/定时器体系；迁移动作/验收：重排向量表/优先级/清除标志方式；重配 Timer/PWM；中断服务保持短小，RTOS 下使用 FromISR/同步原语。
2. **回归验证与验收** — nRF5340 侧：源平台基线：nRF5340；nRF54 侧：目标平台：nRF54；从 nRF5340 迁到 nRF54 时执行并验收：按清单验收：点灯→串口→时钟→定时器→I2C/SPI/UART→ADC/PWM→DMA/低功耗→存储→OTA/恢复；每项给出可观测信号。
3. **DMA 通道与缓存一致性**：源（nRF5340）nRF5340 存储/DMA：应用核 1 MB Flash / 512 KB RAM；网络核 256 KB Flash / 64 KB RAM；目标（nRF54）nRF54 存储/DMA：nRF54L15：1.5 MB NVM / 256 KB RAM；nRF54H20：2 MB Flash / 1 MB RAM；迁移动作/验收：核对 DMA 通道/请求/触发源、缓冲区地址对齐与可访问区域；有 Cache 的目标做 clean/invalidate；用轮询/中断结果对比 DMA 数据。
4. **串口与总线引脚** — nRF5340 侧：nRF5340：I2C P0.26/P0.27，SPI P1.04/P1.06，UART P0.06/P0.08；nRF54 侧：nRF54：I2C P1.06/P1.07，SPI P1.08/P1.10，UART P1.04/P1.05；从 nRF5340 迁到 nRF54 时执行并验收：逐条总线先做回环/地址扫描验证；检查上拉 4.7kΩ、共地、3.3V 电平与引脚复用，确认无 strapping/Flash 占用冲突。
5. **错误码与诊断**：源（nRF5340）nRF5340 示例：west: error: board 'nrf52840dk' not found / board target 错误；目标（nRF54）nRF54 示例：west: error: board 'nrf52840dk' not found / board target 错误；迁移动作/验收：建立错误码/现象对照表与诊断命令；先查供电/时钟/复位/引脚复用，再查协议与上层应用。
6. **工具链构建** — nRF5340 侧：nRF5340：`west --version && nrfutil version && arm-none-eabi-gcc --version`；nRF54 侧：nRF54：`west --version && nrfutil version && arm-none-eabi-gcc --version`；从 nRF5340 迁到 nRF54 时执行并验收：固定 SDK/工具链版本；重建工程/CMake/Makefile/板级配置；CI 保存构建产物与 size 报告。
7. **引脚/排针映射**：源（nRF5340）源 nRF5340 代表引脚：P0.00–P0.07、P0.06、P0.08；目标（nRF54）目标 nRF54 代表引脚：P1.00–P1.07、P1.04 / P1.05、P1.06 / P1.07；迁移动作/验收：建立逐脚映射表：电源/地/复位/BOOT/调试脚先锁定，再映射通用 IO；目标复用选择按数据手册 Pin Definitions 与 Nordic nRF54L15 Product Specification v1.0, GPIO / UARTE / SPIM / TWIM / SAADC / RADIO 复核。
8. **RTC/低功耗时钟** — nRF5340 侧：nRF5340：应用核 Cortex-M33 128 MHz + 网络核 Cortex-M33 64 MHz；nRF54 侧：nRF54：Cortex-M33 128 MHz（nRF54H20 多核）；从 nRF5340 迁到 nRF54 时执行并验收：迁移 32.768kHz/高速晶振负载电容与起振等待；核对 RTC 备份域/电池、日历格式、唤醒周期与时钟故障标志；实测睡眠电流与唤醒时间。
9. **低功耗与唤醒**：源（nRF5340）nRF5340：1.7–5.5V 供电；GPIO 3.3V 逻辑非 5V 容忍，按 SDK 低功耗模式配置；目标（nRF54）nRF54：1.8–3.6V（按型号）；GPIO 3.3V 逻辑非 5V 容忍，按 SDK 低功耗模式配置；迁移动作/验收：列出 Sleep/Stop/Standby 或 LPM/dormant/System OFF 的时钟域、内存保持与唤醒源差异；实测 µA 电流与唤醒时间。
10. **GPIO 与外设 API** — nRF5340 侧：nRF5 SDK：nRF5 SDK: nrf_gpio_cfg_output(pin); nrf_gpio_pin_set/clear/toggle(pin)；nRF54 侧：nRF5 SDK：nRF5 SDK: nrf_gpio_cfg_output(pin); nrf_gpio_pin_set/clear/toggle(pin)；从 nRF5340 迁到 nRF54 时执行并验收：先把 GPIO/UART/I2C/SPI 抽成板级接口，再逐项替换为 nRF5 SDK 实现；保留统一超时/错误码。
11. **ADC/PWM/定时器精度**：源（nRF5340）nRF5340：1.7–5.5V 供电；GPIO 3.3V 逻辑非 5V 容忍；目标（nRF54）nRF54：1.8–3.6V（按型号）；GPIO 3.3V 逻辑非 5V 容忍；迁移动作/验收：核对 ADC 位数/通道/参考电压/采样时间与 PWM 时钟/分辨率/极性；用已知电压/占空比和示波器测量验收；更新换算公式与校准。
12. **串口日志与可观测性** — nRF5340 侧：nRF5340：nRF Connect SDK v3.0.x / Zephyr 4.x；nRF54 侧：nRF54：nRF Connect SDK v3.0.x / Zephyr 4.x；从 nRF5340 迁到 nRF54 时执行并验收：统一日志级别/时间戳/后端（UART/RTT/USB）；保留启动日志；HardFault/panic 输出回溯与复位原因。

## 对照表

| 迁移项 | 源平台：nRF5340 | 目标平台：nRF54 | 迁移动作/验收 |
| --- | --- | --- | --- |
| 中断与定时器 | nRF5340：应用核 Cortex-M33 128 MHz + 网络核 Cortex-M33 64 MHz 的中断/定时器体系 | nRF54：Cortex-M33 128 MHz（nRF54H20 多核） 的中断/定时器体系 | 重排向量表/优先级/清除标志方式；重配 Timer/PWM；中断服务保持短小，RTOS 下使用 FromISR/同步原语 |
| 回归验证与验收 | 源平台基线：nRF5340 | 目标平台：nRF54 | 按清单验收：点灯→串口→时钟→定时器→I2C/SPI/UART→ADC/PWM→DMA/低功耗→存储→OTA/恢复；每项给出可观测信号 |
| DMA 通道与缓存一致性 | nRF5340 存储/DMA：应用核 1 MB Flash / 512 KB RAM；网络核 256 KB Flash / 64 KB RAM | nRF54 存储/DMA：nRF54L15：1.5 MB NVM / 256 KB RAM；nRF54H20：2 MB Flash / 1 MB RAM | 核对 DMA 通道/请求/触发源、缓冲区地址对齐与可访问区域；有 Cache 的目标做 clean/invalidate；用轮询/中断结果对比 DMA 数据 |
| 串口与总线引脚 | nRF5340：I2C P0.26/P0.27，SPI P1.04/P1.06，UART P0.06/P0.08 | nRF54：I2C P1.06/P1.07，SPI P1.08/P1.10，UART P1.04/P1.05 | 逐条总线先做回环/地址扫描验证；检查上拉 4.7kΩ、共地、3.3V 电平与引脚复用，确认无 strapping/Flash 占用冲突 |
| 错误码与诊断 | nRF5340 示例：west: error: board 'nrf52840dk' not found / board target 错误 | nRF54 示例：west: error: board 'nrf52840dk' not found / board target 错误 | 建立错误码/现象对照表与诊断命令；先查供电/时钟/复位/引脚复用，再查协议与上层应用 |
| 工具链构建 | nRF5340：'west --version && nrfutil version && arm-none-eabi-gcc --version' | nRF54：'west --version && nrfutil version && arm-none-eabi-gcc --version' | 固定 SDK/工具链版本；重建工程/CMake/Makefile/板级配置；CI 保存构建产物与 size 报告 |

## 命令 / 代码片段

```bash
# 目标平台 bring-up / 迁移验证命令：nRF54
# 主题：从 nRF5340 迁到 nRF54：调试/日志与错误码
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

在 nRF52840 Dongle (PCA10059) 上落实「从 nRF5340 迁到 nRF54：调试/日志与错误码」时，建议先跑最小例程验证时钟与串口，再接入本表列出的外设/命令；遇到异常按「供电→时钟→复位/BOOT→引脚复用→电平→协议」顺序排除。

## 易错点与边界条件

- 易错点：**中断与定时器**：源（nRF5340）nRF5340：应用核 Cortex-M33 128 MHz + 网络核 Cortex-M33 64 MHz 的中断/定时器体系；目标（nRF54）nRF54：Cortex-M33 128 MHz（nRF54H20 多核） 的中断/定时器体系；迁移动作/验收：重排向量表/优先级。
- 迁移边界：跨平台时先验证最小系统、时钟/电平/引脚复用与错误处理，再逐项搬外设；不要直接复制寄存器地址与位定义。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 nRF52 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移步骤（从 nRF5340 迁到 nRF54）

- 从 nRF5340 迁到 nRF54 的步骤 1：冻结源工程与测试基线，备份源固件、配置、所有引脚/时钟/外设表与当前可复现构建命令。
- 从 nRF5340 迁到 nRF54 的步骤 2：做目标平台最小系统 bring-up（供电、复位、时钟、调试/串口），先跑通点灯与串口日志。
- 从 nRF5340 迁到 nRF54 的步骤 3：按迁移对照表逐项替换引脚复用、时钟树、GPIO/总线/中断/定时器/DMA 与存储驱动，每改一项立即上板验证。
- 从 nRF5340 迁到 nRF54 的步骤 4：重跑外设与边界测试（满负载/低功耗/掉电/错误注入），对比源平台指标并记录差异。
- 从 nRF5340 迁到 nRF54 的步骤 5：锁定工具链/固件版本与下载恢复路径，评审迁移清单后归档回归报告。

## 来源与口径

- Nordic nRF52840 Product Specification v1.11, GPIO / UARTE / SPIM / TWIM / SAADC / RADIO
- Nordic nRF52832 Product Specification v1.4; nRF52840 Errata v3.x
- Nordic nRF Connect SDK v3.0.x Documentation (Zephyr 4.x)
- 源/目标平台官方 Migration Guide、Datasheet、Reference Manual 与 SDK 文档（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：移植/验证 / r01-nrf52-porting-001](./r01-nrf52-porting-001.md)

---

**上一篇**：[nRF52 移植/验证速查表：从 nRF52 迁到 STM32F4：工具链与烧录（nRF5284](./r01-nrf52-porting-009.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[nRF52 移植/验证速查表：从 nRF52 迁到 nRF5340：回归验证清单（nRF52-D](./r01-nrf52-porting-011.md)
