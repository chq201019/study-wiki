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
2. **低功耗定时 / RTC 唤醒** 寄存器组：ESP32 RTC timer/GPIO wake；STM32 RTC wakeup/Stop；RP2040 RTC alarm；nRF RTC/PPI；AVR WDT/Timer2 async；8051 STC WDT/掉电；MSP430 RTC/LPM；Linux rtcwake；使用要点：低功耗定时器需独立时钟域（32.768kHz）与唤醒源；限制条件：RTC 晶振负载电容/起振；RTC 寄存器写保护/BCD；唤醒后时钟恢复；测 µA 电流；初始化前先确认外设时钟/引脚复用与复位值。
3. **跨平台低功耗** — 配置入口 ESP32 deep/light sleep；STM32 Sleep/Stop/Standby；RP2040 dormant；nRF System ON idle/System OFF；AVR power-down；STC 空闲/掉电；MSP430 LPM0–4.5；Linux suspend；各模式关闭的时钟域/唤醒源不同；外设漏电需单独优化；边界条件：实测 µA 电流；拆除调试器/LED/上拉；唤醒后重配时钟与外设；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
4. **CAN / CAN-FD 控制器**：关键寄存器/接口 ESP32 TWAI（CAN 2.0）；STM32 bxCAN/FDCAN；RP2040 无内置 CAN（需 SPI MCP2515/2518）；nRF 无内置 CAN（需 SPI）；AVR/8051/MSP430 无内置 CAN（SPI 扩展）；Linux SocketCAN；配置与用法：统一上层 CAN 帧接口；确认是否支持 CAN-FD/过滤器数量/仲裁；易错/边界：需外部收发器（3.3V/5V）与 120Ω 终端；总线共地/隔离；波特率时钟计算；bus-off 恢复。
5. **跨平台 DMA** 寄存器组：ESP32 GDMA；STM32 DMA/DMAMUX；RP2040 DMA；nRF EasyDMA；AVR/8051 无 DMA；MSP430 DMA；Linux dmaengine；使用要点：无 DMA 平台用中断/环形缓冲；有 DMA 注意 Cache 一致性与通道映射；限制条件：迁移时去掉对 DMA 的硬依赖；测吞吐与 CPU 占用；缓冲区对齐；初始化前先确认外设时钟/引脚复用与复位值。
6. **跨平台 Flash/NVS** — 配置入口 ESP32 NVS/partition/OTA；STM32 Flash/EEPROM 模拟；RP2040 QSPI Flash/LittleFS；nRF NVS/settings；AVR EEPROM；STC IAP/EEPROM；MSP430 FRAM/Flash；Linux 文件系统；擦除粒度、写寿命、掉电保护与容量规划；推荐带版本/CRC 的数据结构；边界条件：写 Flash 时阻塞/掉电丢数据；FRAM/EEPROM 寿命；双分区/日志式存储；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
7. **电源域 / 上电时序**：关键寄存器/接口 ESP32 3.3V/1.8V 多电源域；STM32 VDD/VDDA/VBAT/VCAP；RP2040 3.3V/1.1V core（内部稳压）；nRF VDD/DC-DC；AVR VCC/AVCC；8051 VCC；MSP430 1.8–3.6V；Linux 多路 PMIC/DDR；配置与用法：按电源域设计去耦/上电时序/复位；模拟与数字电源隔离；易错/边界：VCAP/内核电压引脚电容缺失会异常；VDDA/VREF 噪声影响 ADC；上电浪涌/掉电顺序/复位保持时间。
8. **跨平台工具链命令** 寄存器组：见各分支工具链命令表：idf.py / STM32CubeIDE / cmake+picotool / west / avrdude / Keil C51 / CCS / Linux shell；使用要点：构建产物（.bin/.hex/.elf/.uf2）与烧录地址/工具匹配；限制条件：地址错/工具选错/权限不足；统一 CI 脚本与版本记录；初始化前先确认外设时钟/引脚复用与复位值。
9. **USB 控制器** — 配置入口 ESP32-S2/S3 OTG + C3/C6/S3 Serial-JTAG；STM32 USB FS/HS（按系列）；RP2040 USB 1.1 FS；nRF52840/5340 USB FS；AVR ATmega32U4 USB；8051 STC8H USB（部分）；MSP430F5529 USB；Linux USB 主/设备控制器；统一使用 TinyUSB/设备栈或厂商库；注意时钟/端点/描述符/枚举；边界条件：D+/D- 差分走线/ESD/供电；USB 时钟精度；不同芯片控制器版本/端点数量不同；使用 USB 时相关 GPIO 被占用；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
10. **DAC / 模拟输出**：关键寄存器/接口 ESP32 classic/S2 DAC 8-bit；STM32 DAC 12-bit（部分）；RP2040 无 DAC（PWM+RC/PIO）；nRF 无 DAC；AVR 无 DAC；8051 外接 DAC；MSP430 无 DAC（PWM/比较器）；Linux 外接 I2C/SPI DAC 或 PWM；配置与用法：无 DAC 平台用 PWM+RC/I2S/I2C DAC 替代；注意分辨率/带宽/带载；易错/边界：DAC 输出带载能力弱需运放缓冲；PWM RC 滤波截止频率/纹波；DAC 引脚复用与参考电压。
11. **看门狗 / 复位源** 寄存器组：ESP32 TWDT/RTC WDT；STM32 IWDG/WWDG；RP2040 WATCHDOG；nRF WDT；AVR WDT；8051 STC WDT；MSP430 WDT+；Linux watchdog；使用要点：上电默认状态不同；复位源寄存器用于诊断；限制条件：MSP430/AVR 上电默认 WDT 开启；IWDG 不可关闭；调试暂停冻结；喂狗策略不要掩盖死锁；初始化前先确认外设时钟/引脚复用与复位值。
12. **跨平台调试/烧录** — 配置入口 ESP32 USB-UART/JTAG/OpenOCD；STM32 ST-LINK/SWD；RP2040 SWD+UF2；nRF J-Link/nrfjprog；AVR ISP；8051 UART ISP；MSP430 SBW；Linux SSH/串口；调试接口/工具链不同；保留恢复/擦除手段（Maskrom/BOOT/BOOT0/BSL）；边界条件：驱动/权限/线序/目标供电；APPROTECT/RDP/熔丝锁死风险；调试器与逻辑分析仪共地；调试时先用最小寄存器读回/状态寄存器确认外设就绪。

## 对照表

| 外设/寄存器组 | 关键寄存器/地址/位域 | 配置/用法要点 | 易错与边界 |
| --- | --- | --- | --- |
| 音频 / I2S / PDM | ESP32 I2S/PDM（按型号）；STM32 I2S/SAI（部分）；RP2040 PIO I2S/PDM；nRF I2S/PDM（按型号）；AVR/8051 无（PWM/外部 DAC）；MSP430 无（PWM/定时）；Linux ALSA/I2S | 音频需要稳定时钟（MCLK/BCLK/LRCLK）与缓冲/DMA | I2S 时钟/格式（Philips/左对齐）、主从配置；功放电源/爆音；PDM 需抽取滤波 |
| 低功耗定时 / RTC 唤醒 | ESP32 RTC timer/GPIO wake；STM32 RTC wakeup/Stop；RP2040 RTC alarm；nRF RTC/PPI；AVR WDT/Timer2 async；8051 STC WDT/掉电；MSP430 RTC/LPM；Linux rtcwake | 低功耗定时器需独立时钟域（32.768kHz）与唤醒源 | RTC 晶振负载电容/起振；RTC 寄存器写保护/BCD；唤醒后时钟恢复；测 µA 电流 |
| 跨平台低功耗 | ESP32 deep/light sleep；STM32 Sleep/Stop/Standby；RP2040 dormant；nRF System ON idle/System OFF；AVR power-down；STC 空闲/掉电；MSP430 LPM0–4.5；Linux suspend | 各模式关闭的时钟域/唤醒源不同；外设漏电需单独优化 | 实测 µA 电流；拆除调试器/LED/上拉；唤醒后重配时钟与外设 |
| CAN / CAN-FD 控制器 | ESP32 TWAI（CAN 2.0）；STM32 bxCAN/FDCAN；RP2040 无内置 CAN（需 SPI MCP2515/2518）；nRF 无内置 CAN（需 SPI）；AVR/8051/MSP430 无内置 CAN（SPI 扩展）；Linux SocketCAN | 统一上层 CAN 帧接口；确认是否支持 CAN-FD/过滤器数量/仲裁 | 需外部收发器（3.3V/5V）与 120Ω 终端；总线共地/隔离；波特率时钟计算；bus-off 恢复 |
| 跨平台 DMA | ESP32 GDMA；STM32 DMA/DMAMUX；RP2040 DMA；nRF EasyDMA；AVR/8051 无 DMA；MSP430 DMA；Linux dmaengine | 无 DMA 平台用中断/环形缓冲；有 DMA 注意 Cache 一致性与通道映射 | 迁移时去掉对 DMA 的硬依赖；测吞吐与 CPU 占用；缓冲区对齐 |
| 跨平台 Flash/NVS | ESP32 NVS/partition/OTA；STM32 Flash/EEPROM 模拟；RP2040 QSPI Flash/LittleFS；nRF NVS/settings；AVR EEPROM；STC IAP/EEPROM；MSP430 FRAM/Flash；Linux 文件系统 | 擦除粒度、写寿命、掉电保护与容量规划；推荐带版本/CRC 的数据结构 | 写 Flash 时阻塞/掉电丢数据；FRAM/EEPROM 寿命；双分区/日志式存储 |

## 命令 / 代码片段

```bash
# 跨平台检查片段：跨平台引脚复用与电气
# 先确认平台 A 与平台 B 的引脚/电平/工具链版本，再按本表对照
# 备注：音频 / I2S / PDM
printf '%s\n' "对照本表逐项验证：引脚复用 -> 电平/上拉 -> 时钟 -> 外设寄存器 -> 工具链命令" 
```

## 使用与核验建议

阅读顺序建议：先看 12 个核心要点建立跨平台引脚复用与电气「音频 / I2S / PDM」边界，再查对照表定位引脚/寄存器/命令，最后按命令片段在 ESP32-S3 / STM32 / RP2040 / nRF52 / AVR / 8051 / MSP430 / 树莓派 / RK3568 上小步验证并记录版本与日期。

## 易错点与边界条件

- 易错点：I2S 时钟/格式（Philips/左对齐）、主从配置；功放电源/爆音；PDM 需抽取滤波。
- 边界条件：RTC 晶振负载电容/起振；RTC 寄存器写保护/BCD；唤醒后时钟恢复；测 µA 电流。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以跨平台引脚复用与电气对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 RP2040 迁到 ESP32-S3 时：先核对目标平台 Pin Definitions/设备树中与「音频 / I2S / PDM」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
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
- [相关速查表：外设/寄存器 / r01-cross-pin-periph-001](./r01-cross-pin-periph-001.md)

---

**上一篇**：[跨平台引脚复用与电气外设/寄存器速查表：CAN / CAN-FD 控制器（ESP32-S3 /](./r01-cross-pin-periph-003.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[跨平台引脚复用与电气外设/寄存器速查表：Boot 配置 / Strapping 引脚（ESP3](./r01-cross-pin-periph-005.md)
