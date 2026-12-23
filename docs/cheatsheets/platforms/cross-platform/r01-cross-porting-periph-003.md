---
title: "跨平台移植指南+验证清单外设/寄存器速查表：触摸 / 电容传感（ESP32 ↔ STM32 / RP2040 ↔ STM32 / AVR ↔ 8051 / nRF ↔ STM32 / MCU ↔ Linux SBC / 同系列跨型号）"
description: "跨平台移植指南+验证清单外设/寄存器速查表：触摸 / 电容传感；适用 ESP32 ↔ STM32 / RP2040 ↔ STM32 / AVR ↔ 8051 / nRF ↔ STM32 / MCU ↔ Linux SBC / 同系列跨型号与源/目标平台官方 SDK 与工具链 2026-12 核验版。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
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

# 跨平台移植指南+验证清单外设/寄存器速查表：触摸 / 电容传感（ESP32 ↔ STM32 / RP2040 ↔ STM32 / AVR ↔ 8051 / nRF ↔ STM32 / MCU ↔ Linux SBC / 同系列跨型号）

> **适用型号/版本**：跨平台移植指南+验证清单（代表型号：ESP32 ↔ STM32 / RP2040 ↔ STM32 / AVR ↔ 8051 / nRF ↔ STM32 / MCU ↔ Linux SBC / 同系列跨型号）｜ **SDK/工具链**：源/目标平台官方 SDK 与工具链 2026-12 核验版 ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ESP32 ↔ STM32 / RP2040 ↔ STM32 / AVR ↔ 8051 / nRF ↔ STM32 / MCU ↔ Linux SBC / 同系列跨型号（跨平台移植指南+验证清单）
- 芯片/内核：源平台→目标平台迁移步骤、差异对照与验收清单
- 存储/SDK 版本：按平台；源/目标平台官方 SDK 与工具链 2026-12 核验版
- 文档版本：源平台与目标平台官方 Datasheet / Reference Manual / SDK Docs（2026-12 核验）
- 表型/平台组：外设/寄存器（cross-platform）
- 核验日期：2026-12-16

## 12 个核心要点

1. **触摸 / 电容传感**：关键寄存器/接口 ESP32 classic/S2/S3 Touch；STM32 TSC（部分）；RP2040 可用 PIO/ADC 电容检测；nRF 无专用；AVR 可用 ADC 电容感应库；8051 STC 部分电容触摸；MSP430 CapTIvate（部分 FR）；Linux 触摸屏/触摸控制器 I2C；配置与用法：电容触摸受湿度/地平面/覆盖层/走线影响；易错/边界：需基线校准/防误触/EMC；专用控制器比软件 ADC 方案稳定；低功耗唤醒配置。
2. **跨平台 SPI 配置** 寄存器组：ESP32 spi_bus_initialize/spi_device_transmit；STM32 HAL_SPI_Transmit；RP2040 spi_write_blocking；nRF SPIM；AVR SPCR/SPDR；8051 软件/STC8 SPCTL；MSP430 UCB SPI；Linux /dev/spidev；使用要点：CPOL/CPHA 模式、位宽 8/16-bit、片选软件/硬件、最高频率；限制条件：模式不匹配导致数据错位；CS 上拉防误选；长线降频；回环 MOSI-MISO 测试；初始化前先确认外设时钟/引脚复用与复位值。
3. **跨平台调试/烧录** — 配置入口 ESP32 USB-UART/JTAG/OpenOCD；STM32 ST-LINK/SWD；RP2040 SWD+UF2；nRF J-Link/nrfjprog；AVR ISP；8051 UART ISP；MSP430 SBW；Linux SSH/串口；调试接口/工具链不同；保留恢复/擦除手段（Maskrom/BOOT/BOOT0/BSL）；边界条件：驱动/权限/线序/目标供电；APPROTECT/RDP/熔丝锁死风险；调试器与逻辑分析仪共地；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
4. **内存架构 / DMA 可达性**：关键寄存器/接口 ESP32 SRAM/PSRAM（DMA 能力受限）；STM32 SRAM/CCM/TCM（DMA 可达性不同）；RP2040 SRAM（统一）；nRF RAM（EasyDMA 区域）；AVR SRAM 小；8051 DATA/XDATA/CODE 分离；MSP430 RAM 小；Linux 系统内存/CMA；配置与用法：明确 DMA 可访问的内存区域、对齐、缓存一致性与生命周期；易错/边界：把 PSRAM/CCM 缓冲交给 DMA 会失败或变慢；Cache 一致性需 clean/invalidate；栈/堆大小与溢出。
5. **跨平台 GPIO 寄存器/API 对照** 寄存器组：ESP32 GPIO_OUT/ENABLE；STM32 MODER/ODR/BSRR；RP2040 SIO_GPIO_OUT/OE；nRF OUT/DIR；AVR PORT/DDR；8051 P0–P3；MSP430 PxDIR/PxOUT；Linux libgpiod；使用要点：统一抽象为 pin_mode/pin_write/pin_read；注意上电默认态与上下拉；限制条件：跨平台移植不要直接照抄寄存器；先建引脚映射表与默认态表，再写板级适配层；初始化前先确认外设时钟/引脚复用与复位值。
6. **引脚电气 / 上下拉 / 开漏** — 配置入口各平台 GPIO 推挽/开漏/上下拉/驱动强度/5V 容忍不同；I2C/1-Wire 开漏；建立引脚电气表：电平、方向、上下拉、最大电流、耐压；边界条件：3.3V vs 5V、FT 仅部分引脚、开漏需上拉、感性负载需续流/MOSFET；GPIO 不直接驱动电机/继电器；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
7. **GPIO 矩阵 / 复用功能（AF）**：关键寄存器/接口 ESP32 IO_MUX+GPIO 矩阵；STM32 MODER+AFR（F1 AFIO_MAPR）；RP2040 GPIO_CTRL F0–F8；nRF PSEL/设备树 pinctrl；AVR 固定引脚功能；8051 固定端口+STC 模式寄存器；MSP430 PxSEL；Linux pinctrl/设备树；配置与用法：迁移前建立引脚→功能映射表；确认复用功能是否可任意映射还是固定引脚；易错/边界：很多外设只在特定引脚组可用；复用冲突/strapping 冲突先查表；面包板接线前核对目标板丝印。
8. **跨平台 Flash/NVS** 寄存器组：ESP32 NVS/partition/OTA；STM32 Flash/EEPROM 模拟；RP2040 QSPI Flash/LittleFS；nRF NVS/settings；AVR EEPROM；STC IAP/EEPROM；MSP430 FRAM/Flash；Linux 文件系统；使用要点：擦除粒度、写寿命、掉电保护与容量规划；推荐带版本/CRC 的数据结构；限制条件：写 Flash 时阻塞/掉电丢数据；FRAM/EEPROM 寿命；双分区/日志式存储；初始化前先确认外设时钟/引脚复用与复位值。
9. **CAN / CAN-FD 控制器** — 配置入口 ESP32 TWAI（CAN 2.0）；STM32 bxCAN/FDCAN；RP2040 无内置 CAN（需 SPI MCP2515/2518）；nRF 无内置 CAN（需 SPI）；AVR/8051/MSP430 无内置 CAN（SPI 扩展）；Linux SocketCAN；统一上层 CAN 帧接口；确认是否支持 CAN-FD/过滤器数量/仲裁；边界条件：需外部收发器（3.3V/5V）与 120Ω 终端；总线共地/隔离；波特率时钟计算；bus-off 恢复；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
10. **Boot 配置 / Strapping 引脚**：关键寄存器/接口 ESP32 strapping（GPIO0/2/12/15 等）；STM32 BOOT0/BOOT1；RP2040 BOOTSEL/Flash CS；nRF 复位/UICR/APPROTECT；AVR RESET/fuse；8051 EA/RST/选项；MSP430 RST/SBW；Linux boot medium/JTAG straps；配置与用法：上电瞬间外部电路不得改变 strapping/BOOT 电平；易错/边界：外接模块/上拉下拉冲突会导致启动模式错误/无法下载；保留按键/测试点。
11. **USB 控制器** 寄存器组：ESP32-S2/S3 OTG + C3/C6/S3 Serial-JTAG；STM32 USB FS/HS（按系列）；RP2040 USB 1.1 FS；nRF52840/5340 USB FS；AVR ATmega32U4 USB；8051 STC8H USB（部分）；MSP430F5529 USB；Linux USB 主/设备控制器；使用要点：统一使用 TinyUSB/设备栈或厂商库；注意时钟/端点/描述符/枚举；限制条件：D+/D- 差分走线/ESD/供电；USB 时钟精度；不同芯片控制器版本/端点数量不同；使用 USB 时相关 GPIO 被占用；初始化前先确认外设时钟/引脚复用与复位值。
12. **显示 / 摄像头接口** — 配置入口 ESP32-S3 LCD_CAM/SPI RGB；ESP32-P4 MIPI-DSI/CSI；STM32 LTDC/DCMI（部分）；RP2040 PIO DVI/SPI TFT；nRF SPIM TFT；AVR/8051 SPI/并口屏；MSP430 SPI/段码 LCD；Linux DRM/KMS/DSI/CSI；显示/摄像头带宽高，需 DMA/PSRAM 与内存布局规划；边界条件：引脚多/PCB 走线复杂；SPI 屏刷新率受限；MIPI 差分阻抗/等长；摄像头时钟/供电/驱动；调试时先用最小寄存器读回/状态寄存器确认外设就绪。

## 对照表

| 外设/寄存器组 | 关键寄存器/地址/位域 | 配置/用法要点 | 易错与边界 |
| --- | --- | --- | --- |
| 触摸 / 电容传感 | ESP32 classic/S2/S3 Touch；STM32 TSC（部分）；RP2040 可用 PIO/ADC 电容检测；nRF 无专用；AVR 可用 ADC 电容感应库；8051 STC 部分电容触摸；MSP430 CapTIvate（部分 FR）；Linux 触摸屏/触摸控制器 I2C | 电容触摸受湿度/地平面/覆盖层/走线影响 | 需基线校准/防误触/EMC；专用控制器比软件 ADC 方案稳定；低功耗唤醒配置 |
| 跨平台 SPI 配置 | ESP32 spi_bus_initialize/spi_device_transmit；STM32 HAL_SPI_Transmit；RP2040 spi_write_blocking；nRF SPIM；AVR SPCR/SPDR；8051 软件/STC8 SPCTL；MSP430 UCB SPI；Linux /dev/spidev | CPOL/CPHA 模式、位宽 8/16-bit、片选软件/硬件、最高频率 | 模式不匹配导致数据错位；CS 上拉防误选；长线降频；回环 MOSI-MISO 测试 |
| 跨平台调试/烧录 | ESP32 USB-UART/JTAG/OpenOCD；STM32 ST-LINK/SWD；RP2040 SWD+UF2；nRF J-Link/nrfjprog；AVR ISP；8051 UART ISP；MSP430 SBW；Linux SSH/串口 | 调试接口/工具链不同；保留恢复/擦除手段（Maskrom/BOOT/BOOT0/BSL） | 驱动/权限/线序/目标供电；APPROTECT/RDP/熔丝锁死风险；调试器与逻辑分析仪共地 |
| 内存架构 / DMA 可达性 | ESP32 SRAM/PSRAM（DMA 能力受限）；STM32 SRAM/CCM/TCM（DMA 可达性不同）；RP2040 SRAM（统一）；nRF RAM（EasyDMA 区域）；AVR SRAM 小；8051 DATA/XDATA/CODE 分离；MSP430 RAM 小；Linux 系统内存/CMA | 明确 DMA 可访问的内存区域、对齐、缓存一致性与生命周期 | 把 PSRAM/CCM 缓冲交给 DMA 会失败或变慢；Cache 一致性需 clean/invalidate；栈/堆大小与溢出 |
| 跨平台 GPIO 寄存器/API 对照 | ESP32 GPIO_OUT/ENABLE；STM32 MODER/ODR/BSRR；RP2040 SIO_GPIO_OUT/OE；nRF OUT/DIR；AVR PORT/DDR；8051 P0–P3；MSP430 PxDIR/PxOUT；Linux libgpiod | 统一抽象为 pin_mode/pin_write/pin_read；注意上电默认态与上下拉 | 跨平台移植不要直接照抄寄存器；先建引脚映射表与默认态表，再写板级适配层 |
| 引脚电气 / 上下拉 / 开漏 | 各平台 GPIO 推挽/开漏/上下拉/驱动强度/5V 容忍不同；I2C/1-Wire 开漏 | 建立引脚电气表：电平、方向、上下拉、最大电流、耐压 | 3.3V vs 5V、FT 仅部分引脚、开漏需上拉、感性负载需续流/MOSFET；GPIO 不直接驱动电机/继电器 |

## 命令 / 代码片段

```bash
# 跨平台检查片段：跨平台移植指南+验证清单
# 先确认平台 A 与平台 B 的引脚/电平/工具链版本，再按本表对照
# 备注：触摸 / 电容传感
printf '%s\n' "对照本表逐项验证：引脚复用 -> 电平/上拉 -> 时钟 -> 外设寄存器 -> 工具链命令" 
```

## 使用与核验建议

把本表当作跨平台移植指南+验证清单的「触摸 / 电容传感」检查单：硬件上先查 ESP32 ↔ STM32 / RP2040 ↔ STM32 / AVR ↔ 8051 / nRF ↔ STM32 / MCU ↔ Linux SBC / 同系列跨型号的引脚复用/电平与去耦，软件上再核对时钟、初始化顺序与错误处理，最后用逻辑分析仪或示波器复测。

## 易错点与边界条件

- 易错点：需基线校准/防误触/EMC；专用控制器比软件 ADC 方案稳定；低功耗唤醒配置。
- 边界条件：模式不匹配导致数据错位；CS 上拉防误选；长线降频；回环 MOSI-MISO 测试。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以跨平台移植指南+验证清单对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 ESP32-S3 迁到 RP2040 时：先核对目标平台 Pin Definitions/设备树中与「触摸 / 电容传感」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「触摸 / 电容传感」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：外设/寄存器 / r01-cross-porting-periph-001](./r01-cross-porting-periph-001.md)

---

**上一篇**：[跨平台移植指南+验证清单外设/寄存器速查表：DAC / 模拟输出（ESP32 ↔ STM32](./r01-cross-porting-periph-002.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[跨平台移植指南+验证清单外设/寄存器速查表：调试 / Trace 接口（ESP32 ↔ STM](./r01-cross-porting-periph-004.md)
