---
title: "跨平台引脚复用与电气外设/寄存器速查表：音频 / I2S / PDM（ESP32-S3 / STM32 / RP2040 / nRF52 / AVR / 8051 / MSP430 / 树莓派 / RK3568）"
description: "跨平台引脚复用与电气外设/寄存器速查表：音频 / I2S / PDM；适用 ESP32-S3 / STM32 / RP2040 / nRF52 / AVR / 8051 / MSP430 / 树莓派 / RK3568 与各平台数据手册 Pin Definitions 章节。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/外设/寄存器"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "外设/寄存器"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "跨平台引脚复用与电气 / ESP32-S3 / STM32 / RP2040 / nRF52 / AVR / 8051 / MSP430 / 树莓派 / RK3568 / 各平台数据手册 Pin Definitions 章节"
sources:
  - "各平台 Datasheet Pin Definitions / Pinout 章节（2026-12 核验）"
  - "ESP32-S3 Datasheet v1.7 / STM32F4 DS8626 / RP2040 Datasheet"
  - "ATmega328P DS40002061B / STC89/STC8 Datasheet / MSP430G2x53 SLAS735J"
  - "跨平台引脚复用与电气 Reference Manual / TRM 外设寄存器章节（2026-12 核验）"
---

# 跨平台引脚复用与电气外设/寄存器速查表：音频 / I2S / PDM（ESP32-S3 / STM32 / RP2040 / nRF52 / AVR / 8051 / MSP430 / 树莓派 / RK3568）

> **适用型号/版本**：跨平台引脚复用与电气（代表型号：ESP32-S3 / STM32 / RP2040 / nRF52 / AVR / 8051 / MSP430 / 树莓派 / RK3568）｜ **SDK/工具链**：各平台数据手册 Pin Definitions 章节 ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ESP32-S3 / STM32 / RP2040 / nRF52 / AVR / 8051 / MSP430 / 树莓派 / RK3568（跨平台引脚复用与电气）
- 芯片/内核：引脚复用、strapping、电平与驱动能力对照
- 存储/SDK 版本：按平台；各平台数据手册 Pin Definitions 章节
- 文档版本：各平台 Datasheet Pin Definitions / Pinout 章节（2026-12 核验）
- 表型/平台组：外设/寄存器（cross-platform）
- 核验日期：2026-12-16

## 12 个核心要点

1. **音频 / I2S / PDM**：关键寄存器/接口 ESP32 I2S/PDM（按型号）；STM32 I2S/SAI（部分）；RP2040 PIO I2S/PDM；nRF I2S/PDM（按型号）；AVR/8051 无（PWM/外部 DAC）；MSP430 无（PWM/定时）；Linux ALSA/I2S；配置与用法：音频需要稳定时钟（MCLK/BCLK/LRCLK）与缓冲/DMA；易错/边界：I2S 时钟/格式（Philips/左对齐）、主从配置；功放电源/爆音；PDM 需抽取滤波。
2. **引脚电气 / 上下拉 / 开漏** 寄存器组：各平台 GPIO 推挽/开漏/上下拉/驱动强度/5V 容忍不同；I2C/1-Wire 开漏；使用要点：建立引脚电气表：电平、方向、上下拉、最大电流、耐压；限制条件：3.3V vs 5V、FT 仅部分引脚、开漏需上拉、感性负载需续流/MOSFET；GPIO 不直接驱动电机/继电器；初始化前先确认外设时钟/引脚复用与复位值。
3. **DAC / 模拟输出** — 配置入口 ESP32 classic/S2 DAC 8-bit；STM32 DAC 12-bit（部分）；RP2040 无 DAC（PWM+RC/PIO）；nRF 无 DAC；AVR 无 DAC；8051 外接 DAC；MSP430 无 DAC（PWM/比较器）；Linux 外接 I2C/SPI DAC 或 PWM；无 DAC 平台用 PWM+RC/I2S/I2C DAC 替代；注意分辨率/带宽/带载；边界条件：DAC 输出带载能力弱需运放缓冲；PWM RC 滤波截止频率/纹波；DAC 引脚复用与参考电压；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
4. **中断控制器 / 优先级**：关键寄存器/接口 ESP32 Xtensa/PLIC + GPIO 中断分配；STM32 NVIC（分组/优先级）；RP2040 NVIC（M0+ 简化/ M33）；nRF NVIC + EGU；AVR 固定向量/PCINT；8051 固定向量/2级（STC 4级）；MSP430 向量/可屏蔽优先级；Linux IRQ/中断线程化；配置与用法：统一抽象中断入口；区分硬件优先级与 RTOS 临界区；易错/边界：向量表地址/中断号；共享中断源清标志；ISR 中不能阻塞；RTOS 优先级限制/FromISR。
5. **跨平台电气/模块接线** 寄存器组：见各平台模块接线表：电平/上拉/限流/共地/驱动电流；使用要点：3.3V 与 5V 平台混用时优先电平转换；感性负载加续流；限制条件：共地缺失/上拉缺失/驱动不足/5V 倒灌；用万用表/示波器验证；初始化前先确认外设时钟/引脚复用与复位值。
6. **触摸 / 电容传感** — 配置入口 ESP32 classic/S2/S3 Touch；STM32 TSC（部分）；RP2040 可用 PIO/ADC 电容检测；nRF 无专用；AVR 可用 ADC 电容感应库；8051 STC 部分电容触摸；MSP430 CapTIvate（部分 FR）；Linux 触摸屏/触摸控制器 I2C；电容触摸受湿度/地平面/覆盖层/走线影响；边界条件：需基线校准/防误触/EMC；专用控制器比软件 ADC 方案稳定；低功耗唤醒配置；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
7. **跨平台 Flash/NVS**：关键寄存器/接口 ESP32 NVS/partition/OTA；STM32 Flash/EEPROM 模拟；RP2040 QSPI Flash/LittleFS；nRF NVS/settings；AVR EEPROM；STC IAP/EEPROM；MSP430 FRAM/Flash；Linux 文件系统；配置与用法：擦除粒度、写寿命、掉电保护与容量规划；推荐带版本/CRC 的数据结构；易错/边界：写 Flash 时阻塞/掉电丢数据；FRAM/EEPROM 寿命；双分区/日志式存储。
8. **CAN / CAN-FD 控制器** 寄存器组：ESP32 TWAI（CAN 2.0）；STM32 bxCAN/FDCAN；RP2040 无内置 CAN（需 SPI MCP2515/2518）；nRF 无内置 CAN（需 SPI）；AVR/8051/MSP430 无内置 CAN（SPI 扩展）；Linux SocketCAN；使用要点：统一上层 CAN 帧接口；确认是否支持 CAN-FD/过滤器数量/仲裁；限制条件：需外部收发器（3.3V/5V）与 120Ω 终端；总线共地/隔离；波特率时钟计算；bus-off 恢复；初始化前先确认外设时钟/引脚复用与复位值。
9. **比较器 / 运放 / 模拟前端** — 配置入口 ESP32 无独立运放/比较器（部分型号）；STM32 COMP/OPAMP/PGA（部分）；RP2040 无（ADC 外部）；nRF COMP/LPCOMP；AVR ACSR；8051 部分 STC 比较器；MSP430 COMP_E/OA；Linux 外置模拟前端；用于阈值检测/过零检测/传感器放大/低功耗唤醒；边界条件：输入共模范围/滞回/失调；电源噪声；低功耗比较器唤醒；配置寄存器按手册；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
10. **跨平台 GPIO 寄存器/API 对照**：关键寄存器/接口 ESP32 GPIO_OUT/ENABLE；STM32 MODER/ODR/BSRR；RP2040 SIO_GPIO_OUT/OE；nRF OUT/DIR；AVR PORT/DDR；8051 P0–P3；MSP430 PxDIR/PxOUT；Linux libgpiod；配置与用法：统一抽象为 pin_mode/pin_write/pin_read；注意上电默认态与上下拉；易错/边界：跨平台移植不要直接照抄寄存器；先建引脚映射表与默认态表，再写板级适配层。
11. **跨平台低功耗** 寄存器组：ESP32 deep/light sleep；STM32 Sleep/Stop/Standby；RP2040 dormant；nRF System ON idle/System OFF；AVR power-down；STC 空闲/掉电；MSP430 LPM0–4.5；Linux suspend；使用要点：各模式关闭的时钟域/唤醒源不同；外设漏电需单独优化；限制条件：实测 µA 电流；拆除调试器/LED/上拉；唤醒后重配时钟与外设；初始化前先确认外设时钟/引脚复用与复位值。
12. **跨平台调试/烧录** — 配置入口 ESP32 USB-UART/JTAG/OpenOCD；STM32 ST-LINK/SWD；RP2040 SWD+UF2；nRF J-Link/nrfjprog；AVR ISP；8051 UART ISP；MSP430 SBW；Linux SSH/串口；调试接口/工具链不同；保留恢复/擦除手段（Maskrom/BOOT/BOOT0/BSL）；边界条件：驱动/权限/线序/目标供电；APPROTECT/RDP/熔丝锁死风险；调试器与逻辑分析仪共地；调试时先用最小寄存器读回/状态寄存器确认外设就绪。

## 对照表

| 外设/寄存器组 | 关键寄存器/地址/位域 | 配置/用法要点 | 易错与边界 |
| --- | --- | --- | --- |
| 音频 / I2S / PDM | ESP32 I2S/PDM（按型号）；STM32 I2S/SAI（部分）；RP2040 PIO I2S/PDM；nRF I2S/PDM（按型号）；AVR/8051 无（PWM/外部 DAC）；MSP430 无（PWM/定时）；Linux ALSA/I2S | 音频需要稳定时钟（MCLK/BCLK/LRCLK）与缓冲/DMA | I2S 时钟/格式（Philips/左对齐）、主从配置；功放电源/爆音；PDM 需抽取滤波 |
| 引脚电气 / 上下拉 / 开漏 | 各平台 GPIO 推挽/开漏/上下拉/驱动强度/5V 容忍不同；I2C/1-Wire 开漏 | 建立引脚电气表：电平、方向、上下拉、最大电流、耐压 | 3.3V vs 5V、FT 仅部分引脚、开漏需上拉、感性负载需续流/MOSFET；GPIO 不直接驱动电机/继电器 |
| DAC / 模拟输出 | ESP32 classic/S2 DAC 8-bit；STM32 DAC 12-bit（部分）；RP2040 无 DAC（PWM+RC/PIO）；nRF 无 DAC；AVR 无 DAC；8051 外接 DAC；MSP430 无 DAC（PWM/比较器）；Linux 外接 I2C/SPI DAC 或 PWM | 无 DAC 平台用 PWM+RC/I2S/I2C DAC 替代；注意分辨率/带宽/带载 | DAC 输出带载能力弱需运放缓冲；PWM RC 滤波截止频率/纹波；DAC 引脚复用与参考电压 |
| 中断控制器 / 优先级 | ESP32 Xtensa/PLIC + GPIO 中断分配；STM32 NVIC（分组/优先级）；RP2040 NVIC（M0+ 简化/ M33）；nRF NVIC + EGU；AVR 固定向量/PCINT；8051 固定向量/2级（STC 4级）；MSP430 向量/可屏蔽优先级；Linux IRQ/中断线程化 | 统一抽象中断入口；区分硬件优先级与 RTOS 临界区 | 向量表地址/中断号；共享中断源清标志；ISR 中不能阻塞；RTOS 优先级限制/FromISR |
| 跨平台电气/模块接线 | 见各平台模块接线表：电平/上拉/限流/共地/驱动电流 | 3.3V 与 5V 平台混用时优先电平转换；感性负载加续流 | 共地缺失/上拉缺失/驱动不足/5V 倒灌；用万用表/示波器验证 |
| 触摸 / 电容传感 | ESP32 classic/S2/S3 Touch；STM32 TSC（部分）；RP2040 可用 PIO/ADC 电容检测；nRF 无专用；AVR 可用 ADC 电容感应库；8051 STC 部分电容触摸；MSP430 CapTIvate（部分 FR）；Linux 触摸屏/触摸控制器 I2C | 电容触摸受湿度/地平面/覆盖层/走线影响 | 需基线校准/防误触/EMC；专用控制器比软件 ADC 方案稳定；低功耗唤醒配置 |

## 命令 / 代码片段

```bash
# 跨平台检查片段：跨平台引脚复用与电气
# 先确认平台 A 与平台 B 的引脚/电平/工具链版本，再按本表对照
# 备注：音频 / I2S / PDM
printf '%s\n' "对照本表逐项验证：引脚复用 -> 电平/上拉 -> 时钟 -> 外设寄存器 -> 工具链命令" 
```

## 使用与核验建议

本表用于跨平台引脚复用与电气的「音频 / I2S / PDM」核对：先确认供电/共地与 ESP32-S3 / STM32 / RP2040 / nRF52 / AVR / 8051 / MSP430 / 树莓派 / RK3568 的默认引脚状态，再按 12 个要点逐项打勾；每改一项只引入一个变量并记录测量结果。

## 易错点与边界条件

- 易错点：I2S 时钟/格式（Philips/左对齐）、主从配置；功放电源/爆音；PDM 需抽取滤波。
- 边界条件：3.3V vs 5V、FT 仅部分引脚、开漏需上拉、感性负载需续流/MOSFET；GPIO 不直接驱动电机/继电器。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以跨平台引脚复用与电气对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 STM32F4 迁到 nRF52 时：先核对目标平台 Pin Definitions/设备树中与「音频 / I2S / PDM」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「音频 / I2S / PDM」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

## 来源与口径

- 各平台 Datasheet Pin Definitions / Pinout 章节（2026-12 核验）
- ESP32-S3 Datasheet v1.7 / STM32F4 DS8626 / RP2040 Datasheet
- ATmega328P DS40002061B / STC89/STC8 Datasheet / MSP430G2x53 SLAS735J
- 跨平台引脚复用与电气 Reference Manual / TRM 外设寄存器章节（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：外设/寄存器 / r01-cross-pin-periph-005](./r01-cross-pin-periph-005.md)

---

**上一篇**：[跨平台引脚复用与电气外设/寄存器速查表：Boot 配置 / Strapping 引脚（ESP3](./r01-cross-pin-periph-005.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[跨平台引脚复用与电气外设/寄存器速查表：跨平台 DMA（ESP32-S3 / STM32 /](./r01-cross-pin-periph-007.md)
