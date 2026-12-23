---
title: "跨平台错误码对照外设/寄存器速查表：硬件加密 / 随机数（ESP32 / STM32 / RP2040 / nRF52 / AVR / 8051 / MSP430 / Linux SBC）"
description: "跨平台错误码对照外设/寄存器速查表：硬件加密 / 随机数；适用 ESP32 / STM32 / RP2040 / nRF52 / AVR / 8051 / MSP430 / Linux SBC 与各平台官方工具链与 SDK 文档 2026-12 核验版。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/外设/寄存器"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "外设/寄存器"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "跨平台错误码对照 / ESP32 / STM32 / RP2040 / nRF52 / AVR / 8051 / MSP430 / Linux SBC / 各平台官方工具链与 SDK 文档 2026-12 核验版"
sources:
  - "各平台官方文档错误码 / Troubleshooting 章节（2026-12 核验）"
  - "ESP-IDF Troubleshooting / STM32CubeProgrammer UM2237 / pico-sdk FAQ"
  - "nRF Connect SDK Troubleshooting / avrdude 8.0 Manual / Keil C51 & SDCC Errors"
  - "跨平台错误码对照 Reference Manual / TRM 外设寄存器章节（2026-12 核验）"
---

# 跨平台错误码对照外设/寄存器速查表：硬件加密 / 随机数（ESP32 / STM32 / RP2040 / nRF52 / AVR / 8051 / MSP430 / Linux SBC）

> **适用型号/版本**：跨平台错误码对照（代表型号：ESP32 / STM32 / RP2040 / nRF52 / AVR / 8051 / MSP430 / Linux SBC）｜ **SDK/工具链**：各平台官方工具链与 SDK 文档 2026-12 核验版 ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ESP32 / STM32 / RP2040 / nRF52 / AVR / 8051 / MSP430 / Linux SBC（跨平台错误码对照）
- 芯片/内核：编译、烧录、启动、外设、总线、网络错误映射
- 存储/SDK 版本：按平台；各平台官方工具链与 SDK 文档 2026-12 核验版
- 文档版本：各平台官方文档错误码 / Troubleshooting 章节（2026-12 核验）
- 表型/平台组：外设/寄存器（cross-platform）
- 核验日期：2026-12-16

## 12 个核心要点

1. **硬件加密 / 随机数**：关键寄存器/接口 ESP32 AES/SHA/RSA/HMAC/RNG + eFuse；STM32 RNG/CRYP/HASH/PKA（按系列）；RP2040 无硬件加密（RP2350 有 SHA256/OTP/安全启动）；nRF Cryptocell/AAR/CCM/RNG（按型号）；AVR/8051/MSP430 无/软件；Linux 内核 crypto/TPM/ATECC 外置；配置与用法：安全启动/固件签名/密钥存储方案需整体设计；易错/边界：不要自创加密算法；密钥不能硬编码明文；TRNG 需健康测试/熵源；安全启动会改变烧录/调试流程。
2. **跨平台 Flash/NVS** 寄存器组：ESP32 NVS/partition/OTA；STM32 Flash/EEPROM 模拟；RP2040 QSPI Flash/LittleFS；nRF NVS/settings；AVR EEPROM；STC IAP/EEPROM；MSP430 FRAM/Flash；Linux 文件系统；使用要点：擦除粒度、写寿命、掉电保护与容量规划；推荐带版本/CRC 的数据结构；限制条件：写 Flash 时阻塞/掉电丢数据；FRAM/EEPROM 寿命；双分区/日志式存储；初始化前先确认外设时钟/引脚复用与复位值。
3. **低功耗定时 / RTC 唤醒** — 配置入口 ESP32 RTC timer/GPIO wake；STM32 RTC wakeup/Stop；RP2040 RTC alarm；nRF RTC/PPI；AVR WDT/Timer2 async；8051 STC WDT/掉电；MSP430 RTC/LPM；Linux rtcwake；低功耗定时器需独立时钟域（32.768kHz）与唤醒源；边界条件：RTC 晶振负载电容/起振；RTC 寄存器写保护/BCD；唤醒后时钟恢复；测 µA 电流；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
4. **CAN / CAN-FD 控制器**：关键寄存器/接口 ESP32 TWAI（CAN 2.0）；STM32 bxCAN/FDCAN；RP2040 无内置 CAN（需 SPI MCP2515/2518）；nRF 无内置 CAN（需 SPI）；AVR/8051/MSP430 无内置 CAN（SPI 扩展）；Linux SocketCAN；配置与用法：统一上层 CAN 帧接口；确认是否支持 CAN-FD/过滤器数量/仲裁；易错/边界：需外部收发器（3.3V/5V）与 120Ω 终端；总线共地/隔离；波特率时钟计算；bus-off 恢复。
5. **时钟树 / PLL / 分频** 寄存器组：ESP32: RTC_CNTL/PMU/PLL；STM32: RCC_CR/PLLCFGR/CFGR；RP2040: CLOCKS/PLL_SYS；nRF: CLOCK/POWER；AVR: CLKPR/OSCCAL；8051: STC AUXR/IRC；MSP430: UCS/BCSCTL；Linux: clk framework/设备树 assigned-clock；使用要点：统一记录：时钟源、PLL/倍频、总线分频、外设时钟门控、Flash/RAM 等待周期；限制条件：迁移时 UART/PWM/Timer 频率需按新时钟树重算；漏开外设时钟写寄存器无效；HSE/XOSC 起振失败先查晶振/负载电容；初始化前先确认外设时钟/引脚复用与复位值。
6. **以太网 MAC / PHY** — 配置入口 ESP32 无内置 Ethernet（部分模组/外部 PHY）；STM32 ETH MAC（部分系列）；RP2040 无（PIO/SPI ENC28J60/W5500）；nRF 无（外接）；AVR/8051 外接 W5100/W5500；MSP430 无；Linux 原生以太网 PHY；高速接口差异大：RMII/MII/SPI；PHY 时钟/复位/中断；边界条件：PCB 差分走线/RJ45 变压器；PHY 地址/MDIO；链路自协商；SPI 以太网吞吐受限；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
7. **比较器 / 运放 / 模拟前端**：关键寄存器/接口 ESP32 无独立运放/比较器（部分型号）；STM32 COMP/OPAMP/PGA（部分）；RP2040 无（ADC 外部）；nRF COMP/LPCOMP；AVR ACSR；8051 部分 STC 比较器；MSP430 COMP_E/OA；Linux 外置模拟前端；配置与用法：用于阈值检测/过零检测/传感器放大/低功耗唤醒；易错/边界：输入共模范围/滞回/失调；电源噪声；低功耗比较器唤醒；配置寄存器按手册。
8. **音频 / I2S / PDM** 寄存器组：ESP32 I2S/PDM（按型号）；STM32 I2S/SAI（部分）；RP2040 PIO I2S/PDM；nRF I2S/PDM（按型号）；AVR/8051 无（PWM/外部 DAC）；MSP430 无（PWM/定时）；Linux ALSA/I2S；使用要点：音频需要稳定时钟（MCLK/BCLK/LRCLK）与缓冲/DMA；限制条件：I2S 时钟/格式（Philips/左对齐）、主从配置；功放电源/爆音；PDM 需抽取滤波；初始化前先确认外设时钟/引脚复用与复位值。
9. **跨平台 Timer/中断** — 配置入口 ESP32 esp_timer/gptimer + GPIO ISR；STM32 TIM + NVIC；RP2040 add_repeating_timer + NVIC；nRF TIMER/RTC + PPI；AVR Timer + ISR；8051 Timer + interrupt；MSP430 Timer_A + LPM 唤醒；Linux timerfd/IRQ；统一考虑优先级、标志清除、共享资源与中断延迟；边界条件：中断中不做阻塞操作；8051 中断号与向量；RTOS 中 ISR 用 FromISR API；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
10. **引脚电气 / 上下拉 / 开漏**：关键寄存器/接口各平台 GPIO 推挽/开漏/上下拉/驱动强度/5V 容忍不同；I2C/1-Wire 开漏；配置与用法：建立引脚电气表：电平、方向、上下拉、最大电流、耐压；易错/边界：3.3V vs 5V、FT 仅部分引脚、开漏需上拉、感性负载需续流/MOSFET；GPIO 不直接驱动电机/继电器。
11. **跨平台调试/烧录** 寄存器组：ESP32 USB-UART/JTAG/OpenOCD；STM32 ST-LINK/SWD；RP2040 SWD+UF2；nRF J-Link/nrfjprog；AVR ISP；8051 UART ISP；MSP430 SBW；Linux SSH/串口；使用要点：调试接口/工具链不同；保留恢复/擦除手段（Maskrom/BOOT/BOOT0/BSL）；限制条件：驱动/权限/线序/目标供电；APPROTECT/RDP/熔丝锁死风险；调试器与逻辑分析仪共地；初始化前先确认外设时钟/引脚复用与复位值。
12. **调试 / Trace 接口** — 配置入口 ESP32 JTAG/USB-JTAG/OpenOCD；STM32 SWD/JTAG + SWO/ETM（部分）；RP2040 SWD + 2 针调试排针；nRF SWD + RTT/ETM；AVR ISP/JTAG/debugWIRE；8051 无硬件调试/Keil 模拟；MSP430 SBW/JTAG；Linux gdbserver/ftrace/perf；预留调试接口/测试点；量产可关闭/锁定调试口；边界条件：SWD 接线/电平/复位；APPROTECT/RDP/熔丝会锁调试；RTT 需 J-Link；Linux 调试需符号/内核配置；调试时先用最小寄存器读回/状态寄存器确认外设就绪。

## 对照表

| 外设/寄存器组 | 关键寄存器/地址/位域 | 配置/用法要点 | 易错与边界 |
| --- | --- | --- | --- |
| 硬件加密 / 随机数 | ESP32 AES/SHA/RSA/HMAC/RNG + eFuse；STM32 RNG/CRYP/HASH/PKA（按系列）；RP2040 无硬件加密（RP2350 有 SHA256/OTP/安全启动）；nRF Cryptocell/AAR/CCM/RNG（按型号）；AVR/8051/MSP430 无/软件；Linux 内核 crypto/TPM/ATECC 外置 | 安全启动/固件签名/密钥存储方案需整体设计 | 不要自创加密算法；密钥不能硬编码明文；TRNG 需健康测试/熵源；安全启动会改变烧录/调试流程 |
| 跨平台 Flash/NVS | ESP32 NVS/partition/OTA；STM32 Flash/EEPROM 模拟；RP2040 QSPI Flash/LittleFS；nRF NVS/settings；AVR EEPROM；STC IAP/EEPROM；MSP430 FRAM/Flash；Linux 文件系统 | 擦除粒度、写寿命、掉电保护与容量规划；推荐带版本/CRC 的数据结构 | 写 Flash 时阻塞/掉电丢数据；FRAM/EEPROM 寿命；双分区/日志式存储 |
| 低功耗定时 / RTC 唤醒 | ESP32 RTC timer/GPIO wake；STM32 RTC wakeup/Stop；RP2040 RTC alarm；nRF RTC/PPI；AVR WDT/Timer2 async；8051 STC WDT/掉电；MSP430 RTC/LPM；Linux rtcwake | 低功耗定时器需独立时钟域（32.768kHz）与唤醒源 | RTC 晶振负载电容/起振；RTC 寄存器写保护/BCD；唤醒后时钟恢复；测 µA 电流 |
| CAN / CAN-FD 控制器 | ESP32 TWAI（CAN 2.0）；STM32 bxCAN/FDCAN；RP2040 无内置 CAN（需 SPI MCP2515/2518）；nRF 无内置 CAN（需 SPI）；AVR/8051/MSP430 无内置 CAN（SPI 扩展）；Linux SocketCAN | 统一上层 CAN 帧接口；确认是否支持 CAN-FD/过滤器数量/仲裁 | 需外部收发器（3.3V/5V）与 120Ω 终端；总线共地/隔离；波特率时钟计算；bus-off 恢复 |
| 时钟树 / PLL / 分频 | ESP32: RTC_CNTL/PMU/PLL；STM32: RCC_CR/PLLCFGR/CFGR；RP2040: CLOCKS/PLL_SYS；nRF: CLOCK/POWER；AVR: CLKPR/OSCCAL；8051: STC AUXR/IRC；MSP430: UCS/BCSCTL；Linux: clk framework/设备树 assigned-clock | 统一记录：时钟源、PLL/倍频、总线分频、外设时钟门控、Flash/RAM 等待周期 | 迁移时 UART/PWM/Timer 频率需按新时钟树重算；漏开外设时钟写寄存器无效；HSE/XOSC 起振失败先查晶振/负载电容 |
| 以太网 MAC / PHY | ESP32 无内置 Ethernet（部分模组/外部 PHY）；STM32 ETH MAC（部分系列）；RP2040 无（PIO/SPI ENC28J60/W5500）；nRF 无（外接）；AVR/8051 外接 W5100/W5500；MSP430 无；Linux 原生以太网 PHY | 高速接口差异大：RMII/MII/SPI；PHY 时钟/复位/中断 | PCB 差分走线/RJ45 变压器；PHY 地址/MDIO；链路自协商；SPI 以太网吞吐受限 |

## 命令 / 代码片段

```bash
# 跨平台检查片段：跨平台错误码对照
# 先确认平台 A 与平台 B 的引脚/电平/工具链版本，再按本表对照
# 备注：硬件加密 / 随机数
printf '%s\n' "对照本表逐项验证：引脚复用 -> 电平/上拉 -> 时钟 -> 外设寄存器 -> 工具链命令" 
```

## 使用与核验建议

在 ESP32 / STM32 / RP2040 / nRF52 / AVR / 8051 / MSP430 / Linux SBC 上落实「硬件加密 / 随机数」时，建议先跑最小例程验证时钟与串口，再接入本表列出的外设/命令；遇到异常按「供电→时钟→复位/BOOT→引脚复用→电平→协议」顺序排除。

## 易错点与边界条件

- 易错点：不要自创加密算法；密钥不能硬编码明文；TRNG 需健康测试/熵源；安全启动会改变烧录/调试流程。
- 边界条件：写 Flash 时阻塞/掉电丢数据；FRAM/EEPROM 寿命；双分区/日志式存储。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以跨平台错误码对照对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 nRF52 迁到 STM32F4 时：先核对目标平台 Pin Definitions/设备树中与「硬件加密 / 随机数」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「硬件加密 / 随机数」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

## 来源与口径

- 各平台官方文档错误码 / Troubleshooting 章节（2026-12 核验）
- ESP-IDF Troubleshooting / STM32CubeProgrammer UM2237 / pico-sdk FAQ
- nRF Connect SDK Troubleshooting / avrdude 8.0 Manual / Keil C51 & SDCC Errors
- 跨平台错误码对照 Reference Manual / TRM 外设寄存器章节（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：外设/寄存器 / r01-cross-error-periph-001](./r01-cross-error-periph-001.md)

---

**上一篇**：[跨平台错误码对照外设/寄存器速查表：跨平台工具链命令（ESP32 / STM32 / RP20](./r01-cross-error-periph-004.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[跨平台错误码对照外设/寄存器速查表：电源域 / 上电时序（ESP32 / STM32 / RP](./r01-cross-error-periph-006.md)
