---
title: "跨平台移植指南+验证清单外设/寄存器速查表：以太网 MAC / PHY（ESP32 ↔ STM32 / RP2040 ↔ STM32 / AVR ↔ 8051 / nRF ↔ STM32 / MCU ↔ Linux SBC / 同系列跨型号）"
description: "跨平台移植指南+验证清单外设/寄存器速查表：以太网 MAC / PHY；适用 ESP32 ↔ STM32 / RP2040 ↔ STM32 / AVR ↔ 8051 / nRF ↔ STM32 / MCU ↔ Linux SBC / 同系列跨型号与源/目标平台官方 SDK 与工具链 2026-12 核验版。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/外设/寄存器"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "外设/寄存器"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "跨平台移植指南+验证清单 / ESP32 ↔ STM32 / RP2040 ↔ STM32 / AVR ↔ 8051 / nRF ↔ STM32 / MCU ↔ Linux SBC / 同系列跨型号 / 源/目标平台官方 SDK 与工具链 2026-12 核验版"
sources:
  - "源平台与目标平台官方 Datasheet / Reference Manual / SDK Docs（2026-12 核验）"
  - "各平台 Migration Guide / Porting Guide（ESP-IDF / STM32 AN / Zephyr / pico-sdk）"
  - "各平台 Errata 与官方 Hardware Design Guide"
  - "跨平台移植指南+验证清单 Reference Manual / TRM 外设寄存器章节（2026-12 核验）"
---

# 跨平台移植指南+验证清单外设/寄存器速查表：以太网 MAC / PHY（ESP32 ↔ STM32 / RP2040 ↔ STM32 / AVR ↔ 8051 / nRF ↔ STM32 / MCU ↔ Linux SBC / 同系列跨型号）

> **适用型号/版本**：跨平台移植指南+验证清单（代表型号：ESP32 ↔ STM32 / RP2040 ↔ STM32 / AVR ↔ 8051 / nRF ↔ STM32 / MCU ↔ Linux SBC / 同系列跨型号）｜ **SDK/工具链**：源/目标平台官方 SDK 与工具链 2026-12 核验版 ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ESP32 ↔ STM32 / RP2040 ↔ STM32 / AVR ↔ 8051 / nRF ↔ STM32 / MCU ↔ Linux SBC / 同系列跨型号（跨平台移植指南+验证清单）
- 芯片/内核：源平台→目标平台迁移步骤、差异对照与验收清单
- 存储/SDK 版本：按平台；源/目标平台官方 SDK 与工具链 2026-12 核验版
- 文档版本：源平台与目标平台官方 Datasheet / Reference Manual / SDK Docs（2026-12 核验）
- 表型/平台组：外设/寄存器（cross-platform）
- 核验日期：2026-12-16

## 12 个核心要点

1. **以太网 MAC / PHY**：关键寄存器/接口 ESP32 无内置 Ethernet（部分模组/外部 PHY）；STM32 ETH MAC（部分系列）；RP2040 无（PIO/SPI ENC28J60/W5500）；nRF 无（外接）；AVR/8051 外接 W5100/W5500；MSP430 无；Linux 原生以太网 PHY；配置与用法：高速接口差异大：RMII/MII/SPI；PHY 时钟/复位/中断；易错/边界：PCB 差分走线/RJ45 变压器；PHY 地址/MDIO；链路自协商；SPI 以太网吞吐受限。
2. **跨平台 I2C 配置** 寄存器组：ESP32 i2c_master_bus_config/i2c_master_transmit；STM32 HAL_I2C_Mem_Read/Write；RP2040 i2c_write_blocking；nRF TWIM；AVR TWI 状态机；8051 软件 I2C；MSP430 UCB I2C；Linux /dev/i2c-N；使用要点：上拉电阻 1.8k–10k 到 3.3V；时钟 100k/400k；从机地址 7-bit 左移；限制条件：I2C 挂死需 9 时钟恢复；地址冲突；SMBus 与 I2C 差异；上拉电压不能超过主控耐压；初始化前先确认外设时钟/引脚复用与复位值。
3. **USB 控制器** — 配置入口 ESP32-S2/S3 OTG + C3/C6/S3 Serial-JTAG；STM32 USB FS/HS（按系列）；RP2040 USB 1.1 FS；nRF52840/5340 USB FS；AVR ATmega32U4 USB；8051 STC8H USB（部分）；MSP430F5529 USB；Linux USB 主/设备控制器；统一使用 TinyUSB/设备栈或厂商库；注意时钟/端点/描述符/枚举；边界条件：D+/D- 差分走线/ESD/供电；USB 时钟精度；不同芯片控制器版本/端点数量不同；使用 USB 时相关 GPIO 被占用；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
4. **跨平台电气/模块接线**：关键寄存器/接口见各平台模块接线表：电平/上拉/限流/共地/驱动电流；配置与用法：3.3V 与 5V 平台混用时优先电平转换；感性负载加续流；易错/边界：共地缺失/上拉缺失/驱动不足/5V 倒灌；用万用表/示波器验证。
5. **比较器 / 运放 / 模拟前端** 寄存器组：ESP32 无独立运放/比较器（部分型号）；STM32 COMP/OPAMP/PGA（部分）；RP2040 无（ADC 外部）；nRF COMP/LPCOMP；AVR ACSR；8051 部分 STC 比较器；MSP430 COMP_E/OA；Linux 外置模拟前端；使用要点：用于阈值检测/过零检测/传感器放大/低功耗唤醒；限制条件：输入共模范围/滞回/失调；电源噪声；低功耗比较器唤醒；配置寄存器按手册；初始化前先确认外设时钟/引脚复用与复位值。
6. **跨平台 Flash/NVS** — 配置入口 ESP32 NVS/partition/OTA；STM32 Flash/EEPROM 模拟；RP2040 QSPI Flash/LittleFS；nRF NVS/settings；AVR EEPROM；STC IAP/EEPROM；MSP430 FRAM/Flash；Linux 文件系统；擦除粒度、写寿命、掉电保护与容量规划；推荐带版本/CRC 的数据结构；边界条件：写 Flash 时阻塞/掉电丢数据；FRAM/EEPROM 寿命；双分区/日志式存储；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
7. **时钟源 / 晶振 / RC**：关键寄存器/接口 ESP32 40MHz 晶振 + 32.768k（可选）；STM32 HSE 4–26MHz + LSE 32.768k；RP2040 12MHz XOSC；nRF 32MHz + 32.768k；AVR 16MHz/内部 RC；8051 11.0592/12MHz/IRC；MSP430 32.768k + DCO；Linux 晶振/SoC PMIC；配置与用法：时钟精度影响 UART/CAN/USB/RF；低功耗用低频时钟；易错/边界：负载电容 CL 匹配/ESR/起振时间；晶振脚不可作 GPIO 或需配置；内部 RC 精度有限。
8. **显示 / 摄像头接口** 寄存器组：ESP32-S3 LCD_CAM/SPI RGB；ESP32-P4 MIPI-DSI/CSI；STM32 LTDC/DCMI（部分）；RP2040 PIO DVI/SPI TFT；nRF SPIM TFT；AVR/8051 SPI/并口屏；MSP430 SPI/段码 LCD；Linux DRM/KMS/DSI/CSI；使用要点：显示/摄像头带宽高，需 DMA/PSRAM 与内存布局规划；限制条件：引脚多/PCB 走线复杂；SPI 屏刷新率受限；MIPI 差分阻抗/等长；摄像头时钟/供电/驱动；初始化前先确认外设时钟/引脚复用与复位值。
9. **硬件加密 / 随机数** — 配置入口 ESP32 AES/SHA/RSA/HMAC/RNG + eFuse；STM32 RNG/CRYP/HASH/PKA（按系列）；RP2040 无硬件加密（RP2350 有 SHA256/OTP/安全启动）；nRF Cryptocell/AAR/CCM/RNG（按型号）；AVR/8051/MSP430 无/软件；Linux 内核 crypto/TPM/ATECC 外置；安全启动/固件签名/密钥存储方案需整体设计；边界条件：不要自创加密算法；密钥不能硬编码明文；TRNG 需健康测试/熵源；安全启动会改变烧录/调试流程；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
10. **跨平台 ADC/PWM**：关键寄存器/接口 ESP32 ADC oneshot/continuous + LEDC；STM32 ADC+DMA + TIM PWM；RP2040 ADC/DMA + PWM；nRF SAADC + PWM；AVR ADC + Timer PWM；STC ADC/PWM；MSP430 ADC10/12 + Timer；Linux IIO + pwmchip；配置与用法：ADC 参考电压/输入范围/分辨率不同；PWM 频率=时钟/(分频*(ARR/TOP+1))；易错/边界：输入限幅与阻抗匹配；PWM 引脚映射；低端平台无 DAC 时用 PWM+RC 或外置 DAC。
11. **低功耗定时 / RTC 唤醒** 寄存器组：ESP32 RTC timer/GPIO wake；STM32 RTC wakeup/Stop；RP2040 RTC alarm；nRF RTC/PPI；AVR WDT/Timer2 async；8051 STC WDT/掉电；MSP430 RTC/LPM；Linux rtcwake；使用要点：低功耗定时器需独立时钟域（32.768kHz）与唤醒源；限制条件：RTC 晶振负载电容/起振；RTC 寄存器写保护/BCD；唤醒后时钟恢复；测 µA 电流；初始化前先确认外设时钟/引脚复用与复位值。
12. **跨平台 UART 配置** — 配置入口 ESP32 uart_param_config；STM32 HAL_UART_Init/USART_BRR；RP2040 uart_init；nRF UARTE PSEL/BAUDRATE；AVR UBRR/UCSR；8051 SCON/TMOD/TH1；MSP430 UCAxBRW/MCTL；Linux termios；波特率计算依赖时钟树；数据位/校验/停止位/流控默认 8N1；边界条件：波特率误差大先查时钟源；3.3V/5V TTL 电平；TX/RX 交叉 + 共地；调试时先用最小寄存器读回/状态寄存器确认外设就绪。

## 对照表

| 外设/寄存器组 | 关键寄存器/地址/位域 | 配置/用法要点 | 易错与边界 |
| --- | --- | --- | --- |
| 以太网 MAC / PHY | ESP32 无内置 Ethernet（部分模组/外部 PHY）；STM32 ETH MAC（部分系列）；RP2040 无（PIO/SPI ENC28J60/W5500）；nRF 无（外接）；AVR/8051 外接 W5100/W5500；MSP430 无；Linux 原生以太网 PHY | 高速接口差异大：RMII/MII/SPI；PHY 时钟/复位/中断 | PCB 差分走线/RJ45 变压器；PHY 地址/MDIO；链路自协商；SPI 以太网吞吐受限 |
| 跨平台 I2C 配置 | ESP32 i2c_master_bus_config/i2c_master_transmit；STM32 HAL_I2C_Mem_Read/Write；RP2040 i2c_write_blocking；nRF TWIM；AVR TWI 状态机；8051 软件 I2C；MSP430 UCB I2C；Linux /dev/i2c-N | 上拉电阻 1.8k–10k 到 3.3V；时钟 100k/400k；从机地址 7-bit 左移 | I2C 挂死需 9 时钟恢复；地址冲突；SMBus 与 I2C 差异；上拉电压不能超过主控耐压 |
| USB 控制器 | ESP32-S2/S3 OTG + C3/C6/S3 Serial-JTAG；STM32 USB FS/HS（按系列）；RP2040 USB 1.1 FS；nRF52840/5340 USB FS；AVR ATmega32U4 USB；8051 STC8H USB（部分）；MSP430F5529 USB；Linux USB 主/设备控制器 | 统一使用 TinyUSB/设备栈或厂商库；注意时钟/端点/描述符/枚举 | D+/D- 差分走线/ESD/供电；USB 时钟精度；不同芯片控制器版本/端点数量不同；使用 USB 时相关 GPIO 被占用 |
| 跨平台电气/模块接线 | 见各平台模块接线表：电平/上拉/限流/共地/驱动电流 | 3.3V 与 5V 平台混用时优先电平转换；感性负载加续流 | 共地缺失/上拉缺失/驱动不足/5V 倒灌；用万用表/示波器验证 |
| 比较器 / 运放 / 模拟前端 | ESP32 无独立运放/比较器（部分型号）；STM32 COMP/OPAMP/PGA（部分）；RP2040 无（ADC 外部）；nRF COMP/LPCOMP；AVR ACSR；8051 部分 STC 比较器；MSP430 COMP_E/OA；Linux 外置模拟前端 | 用于阈值检测/过零检测/传感器放大/低功耗唤醒 | 输入共模范围/滞回/失调；电源噪声；低功耗比较器唤醒；配置寄存器按手册 |
| 跨平台 Flash/NVS | ESP32 NVS/partition/OTA；STM32 Flash/EEPROM 模拟；RP2040 QSPI Flash/LittleFS；nRF NVS/settings；AVR EEPROM；STC IAP/EEPROM；MSP430 FRAM/Flash；Linux 文件系统 | 擦除粒度、写寿命、掉电保护与容量规划；推荐带版本/CRC 的数据结构 | 写 Flash 时阻塞/掉电丢数据；FRAM/EEPROM 寿命；双分区/日志式存储 |

## 命令 / 代码片段

```bash
# 跨平台检查片段：跨平台移植指南+验证清单
# 先确认平台 A 与平台 B 的引脚/电平/工具链版本，再按本表对照
# 备注：以太网 MAC / PHY
printf '%s\n' "对照本表逐项验证：引脚复用 -> 电平/上拉 -> 时钟 -> 外设寄存器 -> 工具链命令" 
```

## 使用与核验建议

把本表与相邻的引脚映射/外设/错误码表配合使用：跨平台移植指南+验证清单的「以太网 MAC / PHY」往往牵涉时钟、复用与电平三处约束，ESP32 ↔ STM32 / RP2040 ↔ STM32 / AVR ↔ 8051 / nRF ↔ STM32 / MCU ↔ Linux SBC / 同系列跨型号上板前请逐项核对并保存测量截图/日志摘要。

## 易错点与边界条件

- 易错点：PCB 差分走线/RJ45 变压器；PHY 地址/MDIO；链路自协商；SPI 以太网吞吐受限。
- 边界条件：I2C 挂死需 9 时钟恢复；地址冲突；SMBus 与 I2C 差异；上拉电压不能超过主控耐压。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以跨平台移植指南+验证清单对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 RP2040 迁到 STM32F4 时：先核对目标平台 Pin Definitions/设备树中与「以太网 MAC / PHY」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「以太网 MAC / PHY」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

## 来源与口径

- 源平台与目标平台官方 Datasheet / Reference Manual / SDK Docs（2026-12 核验）
- 各平台 Migration Guide / Porting Guide（ESP-IDF / STM32 AN / Zephyr / pico-sdk）
- 各平台 Errata 与官方 Hardware Design Guide
- 跨平台移植指南+验证清单 Reference Manual / TRM 外设寄存器章节（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：外设/寄存器 / r01-cross-porting-periph-006](./r01-cross-porting-periph-006.md)

---

**上一篇**：[跨平台移植指南+验证清单错误码速查表：跨平台移植后外设不工作（高频根因）（ESP32 ↔ ST](./r01-cross-porting-error-009.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[跨平台移植指南+验证清单外设/寄存器速查表：DAC / 模拟输出（ESP32 ↔ STM32](./r01-cross-porting-periph-002.md)
