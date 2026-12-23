---
title: "跨平台引脚复用与电气移植/验证速查表：从 RP2040 迁到 ESP32-S3：中断与定时器（ESP32-S3 / STM32 / RP2040 / nRF52 / AVR / 8051 / MSP430 / 树莓派 / RK3568）"
description: "跨平台引脚复用与电气移植/验证速查表：从 RP2040 迁到 ESP32-S3：中断与定时器；适用 ESP32-S3 / STM32 / RP2040 / nRF52 / AVR / 8051 / MSP430 / 树莓派 / RK3568 与各平台数据手册 Pin Definitions 章节。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/移植/验证"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "移植/验证"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "跨平台引脚复用与电气 / ESP32-S3 / STM32 / RP2040 / nRF52 / AVR / 8051 / MSP430 / 树莓派 / RK3568 / 各平台数据手册 Pin Definitions 章节"
sources:
  - "各平台 Datasheet Pin Definitions / Pinout 章节（2026-12 核验）"
  - "ESP32-S3 Datasheet v1.7 / STM32F4 DS8626 / RP2040 Datasheet"
  - "ATmega328P DS40002061B / STC89/STC8 Datasheet / MSP430G2x53 SLAS735J"
  - "源/目标平台官方 Migration Guide、Datasheet、Reference Manual 与 SDK 文档（2026-12 核验）"
---

# 跨平台引脚复用与电气移植/验证速查表：从 RP2040 迁到 ESP32-S3：中断与定时器（ESP32-S3 / STM32 / RP2040 / nRF52 / AVR / 8051 / MSP430 / 树莓派 / RK3568）

> **适用型号/版本**：跨平台引脚复用与电气（代表型号：ESP32-S3 / STM32 / RP2040 / nRF52 / AVR / 8051 / MSP430 / 树莓派 / RK3568）｜ **SDK/工具链**：各平台数据手册 Pin Definitions 章节 ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ESP32-S3 / STM32 / RP2040 / nRF52 / AVR / 8051 / MSP430 / 树莓派 / RK3568（跨平台引脚复用与电气）
- 芯片/内核：引脚复用、strapping、电平与驱动能力对照
- 存储/SDK 版本：按平台；各平台数据手册 Pin Definitions 章节
- 文档版本：各平台 Datasheet Pin Definitions / Pinout 章节（2026-12 核验）
- 表型/平台组：移植/验证（cross-platform）
- 核验日期：2026-12-16

## 12 个核心要点

1. **烧录与调试**：源（RP2040）RP2040：`git clone https://github.com/raspberrypi/pico-sdk.git && cd pico-sdk && git submodule update --init`；目标（ESP32-S3）ESP32-S3：`idf.py set-target esp32s3`；迁移动作/验收：替换烧录器/调试探针/命令；确认目标供电、共地、SWD/ISP/UART 线序与驱动权限；保留恢复手段。
2. **中断与定时器** — RP2040 侧：RP2040：双核 Cortex-M0+ 133 MHz 的中断/定时器体系；ESP32-S3 侧：ESP32-S3：Xtensa LX7 双核 240 MHz，向量指令 PIE 的中断/定时器体系；从 RP2040 迁到 ESP32-S3 时执行并验收：重排向量表/优先级/清除标志方式；重配 Timer/PWM；中断服务保持短小，RTOS 下使用 FromISR/同步原语。
3. **引脚复用表与原理图核对**：源（RP2040）RP2040 引脚示例：GP0、GP1、GP2；目标（ESP32-S3）ESP32-S3 引脚示例：GPIO0、GPIO1、GPIO2；迁移动作/验收：在原理图/引脚分配表逐脚标注目标复用功能、默认电平、上下拉与占用外设；交叉检查 strapping/BOOT/Flash/调试脚；评审后再改板/焊接。
4. **低功耗与唤醒** — RP2040 侧：RP2040：3.3V 逻辑（GPIO 非 5V 容忍）；VSYS 1.8–5.5V，按 SDK 低功耗模式配置；ESP32-S3 侧：ESP32-S3：3.3V 逻辑，GPIO 非 5V 容忍；VDD33 3.0–3.6V；USB D-/D+ 为 GPIO19/GPIO20，按 SDK 低功耗模式配置；从 RP2040 迁到 ESP32-S3 时执行并验收：列出 Sleep/Stop/Standby 或 LPM/dormant/System OFF 的时钟域、内存保持与唤醒源差异；实测 µA 电流与唤醒时间。
5. **DMA 通道与缓存一致性**：源（RP2040）RP2040 存储/DMA：264 KB SRAM + 2 MB QSPI Flash（Pico）；无内部 Flash；目标（ESP32-S3）ESP32-S3 存储/DMA：8 MB Flash / 8 MB Octal PSRAM（N16R8）；N8R2 为 8 MB Flash / 2 MB Quad PSRAM；迁移动作/验收：核对 DMA 通道/请求/触发源、缓冲区地址对齐与可访问区域；有 Cache 的目标做 clean/invalidate；用轮询/中断结果对比 DMA 数据。
6. **电气与逻辑电平** — RP2040 侧：RP2040：3.3V 逻辑（GPIO 非 5V 容忍）；VSYS 1.8–5.5V；ESP32-S3 侧：ESP32-S3：3.3V 逻辑，GPIO 非 5V 容忍；VDD33 3.0–3.6V；USB D-/D+ 为 GPIO19/GPIO20；从 RP2040 迁到 ESP32-S3 时执行并验收：列出 3.3V/5V、5V 容忍（FT）、开漏/上下拉与最大驱动电流差异；需要时加电平转换/分压/驱动管并共地。
7. **RTC/低功耗时钟**：源（RP2040）RP2040：双核 Cortex-M0+ 133 MHz；目标（ESP32-S3）ESP32-S3：Xtensa LX7 双核 240 MHz，向量指令 PIE；迁移动作/验收：迁移 32.768kHz/高速晶振负载电容与起振等待；核对 RTC 备份域/电池、日历格式、唤醒周期与时钟故障标志；实测睡眠电流与唤醒时间。
8. **GPIO 与外设 API** — RP2040 侧：Pico SDK：Pico SDK: gpio_init(pin); gpio_set_dir(pin, GPIO_OUT); gpio_put(pin, 1)；ESP32-S3 侧：Arduino-ESP32：Arduino: pinMode(pin, OUTPUT); digitalWrite(pin, HIGH)；从 RP2040 迁到 ESP32-S3 时执行并验收：先把 GPIO/UART/I2C/SPI 抽成板级接口，再逐项替换为 Arduino-ESP32 实现；保留统一超时/错误码。
9. **ADC/PWM/定时器精度**：源（RP2040）RP2040：3.3V 逻辑（GPIO 非 5V 容忍）；VSYS 1.8–5.5V；目标（ESP32-S3）ESP32-S3：12-bit SAR ADC1(10 通道)/ADC2(10 通道)，无 DAC；USB OTG 1.1；迁移动作/验收：核对 ADC 位数/通道/参考电压/采样时间与 PWM 时钟/分辨率/极性；用已知电压/占空比和示波器测量验收；更新换算公式与校准。
10. **时钟与主频** — RP2040 侧：RP2040：双核 Cortex-M0+ 133 MHz；ESP32-S3 侧：ESP32-S3：Xtensa LX7 双核 240 MHz，向量指令 PIE；从 RP2040 迁到 ESP32-S3 时执行并验收：按目标时钟树重配 PLL/分频/Flash latency；重算 UART 波特率、PWM 周期、定时器 tick 与软件延时。
11. **错误码与诊断**：源（RP2040）RP2040 示例：UF2 file not recognized / 拖入后无反应；目标（ESP32-S3）ESP32-S3 示例：A fatal error occurred: Failed to connect to ESP32: No serial data received；迁移动作/验收：建立错误码/现象对照表与诊断命令；先查供电/时钟/复位/引脚复用，再查协议与上层应用。
12. **引脚/排针映射** — RP2040 侧：源 RP2040 代表引脚：GP0、GP1、GP2；ESP32-S3 侧：目标 ESP32-S3 代表引脚：GPIO0、GPIO1、GPIO2；从 RP2040 迁到 ESP32-S3 时执行并验收：建立逐脚映射表：电源/地/复位/BOOT/调试脚先锁定，再映射通用 IO；目标复用选择按数据手册 Pin Definitions 与 Espressif ESP32-S3 Technical Reference Manual v1.8, Ch.4 GPIO / Ch.5 LEDC / Ch.7 RMT 复核。

## 对照表

| 迁移项 | 源平台：RP2040 | 目标平台：ESP32-S3 | 迁移动作/验收 |
| --- | --- | --- | --- |
| 烧录与调试 | RP2040：'git clone https://github.com/raspberrypi/pico-sdk.git && cd pico-sdk && git submodule update --init' | ESP32-S3：'idf.py set-target esp32s3' | 替换烧录器/调试探针/命令；确认目标供电、共地、SWD/ISP/UART 线序与驱动权限；保留恢复手段 |
| 中断与定时器 | RP2040：双核 Cortex-M0+ 133 MHz 的中断/定时器体系 | ESP32-S3：Xtensa LX7 双核 240 MHz，向量指令 PIE 的中断/定时器体系 | 重排向量表/优先级/清除标志方式；重配 Timer/PWM；中断服务保持短小，RTOS 下使用 FromISR/同步原语 |
| 引脚复用表与原理图核对 | RP2040 引脚示例：GP0、GP1、GP2 | ESP32-S3 引脚示例：GPIO0、GPIO1、GPIO2 | 在原理图/引脚分配表逐脚标注目标复用功能、默认电平、上下拉与占用外设；交叉检查 strapping/BOOT/Flash/调试脚；评审后再改板/焊接 |
| 低功耗与唤醒 | RP2040：3.3V 逻辑（GPIO 非 5V 容忍）；VSYS 1.8–5.5V，按 SDK 低功耗模式配置 | ESP32-S3：3.3V 逻辑，GPIO 非 5V 容忍；VDD33 3.0–3.6V；USB D-/D+ 为 GPIO19/GPIO20，按 SDK 低功耗模式配置 | 列出 Sleep/Stop/Standby 或 LPM/dormant/System OFF 的时钟域、内存保持与唤醒源差异；实测 µA 电流与唤醒时间 |
| DMA 通道与缓存一致性 | RP2040 存储/DMA：264 KB SRAM + 2 MB QSPI Flash（Pico）；无内部 Flash | ESP32-S3 存储/DMA：8 MB Flash / 8 MB Octal PSRAM（N16R8）；N8R2 为 8 MB Flash / 2 MB Quad PSRAM | 核对 DMA 通道/请求/触发源、缓冲区地址对齐与可访问区域；有 Cache 的目标做 clean/invalidate；用轮询/中断结果对比 DMA 数据 |
| 电气与逻辑电平 | RP2040：3.3V 逻辑（GPIO 非 5V 容忍）；VSYS 1.8–5.5V | ESP32-S3：3.3V 逻辑，GPIO 非 5V 容忍；VDD33 3.0–3.6V；USB D-/D+ 为 GPIO19/GPIO20 | 列出 3.3V/5V、5V 容忍（FT）、开漏/上下拉与最大驱动电流差异；需要时加电平转换/分压/驱动管并共地 |

## 命令 / 代码片段

```bash
# 目标平台 bring-up / 迁移验证命令：ESP32-S3
# 主题：从 RP2040 迁到 ESP32-S3：中断与定时器
# 安装/版本检查（ESP-IDF v5.5.x）
idf.py --version && python3 --version
# 设置目标芯片（ESP-IDF v5.5.x）
idf.py set-target esp32s3
# 工程配置（ESP-IDF v5.5.x）
idf.py menuconfig
# 配置另存/对比（ESP-IDF v5.5.x）
idf.py save-defconfig && idf.py menuconfig
```

## 使用与核验建议

排查跨平台引脚复用与电气的「从 RP2040 迁到 ESP32-S3：中断与定时器」问题时，先对照本表确认 ESP32-S3 / STM32 / RP2040 / nRF52 / AVR / 8051 / MSP430 / 树莓派 / RK3568 的默认态与硬件连接，再验证软件配置；不要一次修改多个寄存器/接线，修复后补一条回归测试防止复发。

## 易错点与边界条件

- 易错点：**烧录与调试**：源（RP2040）RP2040：`git clone https://github.com/raspberrypi/pico-sdk.git && cd pico-sdk && git submodule update --init`；目标（ESP32-S3）ESP32-S3：`idf.py set。
- 迁移边界：跨平台时先验证最小系统、时钟/电平/引脚复用与错误处理，再逐项搬外设；不要直接复制寄存器地址与位定义。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以跨平台引脚复用与电气对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移步骤（从 RP2040 迁到 ESP32-S3）

- 从 RP2040 迁到 ESP32-S3 的步骤 1：冻结源工程与测试基线，备份源固件、配置、所有引脚/时钟/外设表与当前可复现构建命令。
- 从 RP2040 迁到 ESP32-S3 的步骤 2：做目标平台最小系统 bring-up（供电、复位、时钟、调试/串口），先跑通点灯与串口日志。
- 从 RP2040 迁到 ESP32-S3 的步骤 3：按迁移对照表逐项替换引脚复用、时钟树、GPIO/总线/中断/定时器/DMA 与存储驱动，每改一项立即上板验证。
- 从 RP2040 迁到 ESP32-S3 的步骤 4：重跑外设与边界测试（满负载/低功耗/掉电/错误注入），对比源平台指标并记录差异。
- 从 RP2040 迁到 ESP32-S3 的步骤 5：锁定工具链/固件版本与下载恢复路径，评审迁移清单后归档回归报告。

## 来源与口径

- 各平台 Datasheet Pin Definitions / Pinout 章节（2026-12 核验）
- ESP32-S3 Datasheet v1.7 / STM32F4 DS8626 / RP2040 Datasheet
- ATmega328P DS40002061B / STC89/STC8 Datasheet / MSP430G2x53 SLAS735J
- 源/目标平台官方 Migration Guide、Datasheet、Reference Manual 与 SDK 文档（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：移植/验证 / r01-cross-pin-porting-002](./r01-cross-pin-porting-002.md)

---

**上一篇**：[跨平台引脚复用与电气移植/验证速查表：从 ESP32-S3 迁到 RP2040：UART/I2](./r01-cross-pin-porting-003.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[跨平台引脚复用与电气移植/验证速查表：从 nRF52 迁到 STM32F4：ADC/PWM 模](./r01-cross-pin-porting-005.md)
