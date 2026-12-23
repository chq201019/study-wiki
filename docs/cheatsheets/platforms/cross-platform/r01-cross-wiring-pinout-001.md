---
title: "跨平台模块接线引脚映射速查表：STM32 BOOT0（ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / MSP430 / 树莓派）"
description: "跨平台模块接线引脚映射速查表：STM32 BOOT0；适用 ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / MSP430 / 树莓派与各平台 SDK I2C/SPI/UART/ADC API。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/引脚映射"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "引脚映射"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "跨平台模块接线 / ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / MSP430 / 树莓派 / 各平台 SDK I2C/SPI/UART/ADC API"
sources:
  - "模块数据手册（SSD1306 / BME280 / MPU6050 / ST7789 / SX1278 等）"
  - "各平台官方 I2C/SPI/UART/GPIO 文档（2026-12 核验）"
  - "SparkFun / Adafruit 模块 Hookup Guide 与开源硬件原理图"
  - "跨平台模块接线 Datasheet Pin Definitions / TRM GPIO 章节（2026-12 核验）"
---

# 跨平台模块接线引脚映射速查表：STM32 BOOT0（ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / MSP430 / 树莓派）

> **适用型号/版本**：跨平台模块接线（代表型号：ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / MSP430 / 树莓派）｜ **SDK/工具链**：各平台 SDK I2C/SPI/UART/ADC API ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / MSP430 / 树莓派（跨平台模块接线）
- 芯片/内核：常见模块在多个平台上的接线与电平对照
- 存储/SDK 版本：按平台；各平台 SDK I2C/SPI/UART/ADC API
- 文档版本：模块数据手册（SSD1306 / BME280 / MPU6050 / ST7789 / SX1278 等）
- 表型/平台组：引脚映射（cross-platform）
- 核验日期：2026-12-16

## 12 个核心要点

1. **STM32 BOOT0**：复用/功能为 BOOT0 高电平进入 System Memory bootloader，低电平从主 Flash 启动；电气与使用约束：BOOT0 10k 下拉；需要串口/USB DFU 时再拉高；F1 还有 BOOT1 复用。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
2. **RS485/CAN 终端与共地**（RS485 A/B、CAN CANH/CANL 双绞线；总线两端各 120Ω 终端）：收发器逻辑电平匹配（3.3V 用 MAX3485/SN65HVD230）；隔离/共地/偏置；无终端/星形拓扑/长支线会反射/通信失败；波特率与线长匹配；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
3. **MSP430 SBW 引脚** 支持 TEST + RST/NMI 两线调试；默认 WDT 开启；边界条件：只接 SWD 四线不适用 MSP430；代码启动先停 WDT（带密码 0x5A00）；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
4. **nRF APPROTECT / reset**：复用/功能为 nRF52/53/54 可启用 APPROTECT 禁止调试；复位脚可复用 GPIO；电气与使用约束：量产开启 APPROTECT 后需 nrfjprog --recover 擦除恢复；调试期间保持关闭。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
5. **MSP430 RST/NMI 与 TEST（SBW）**（TEST=SBWTDIO，RST/NMI=SBWTCK/复位；默认 WDT 启动）：复位脚外接电容不要过大（影响 SBW）；G2 仅 SBW；只接 UART 无法烧录 MSP430；代码先停 WDT（带 0x5A00 密码）；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
6. **ADC/模拟输入（跨平台模块接线）** 支持按数据手册；边界条件：核对输入量程、参考电压、采样时间与校准；高阻信号源加运放缓冲/RC 滤波；模拟电源去耦；输入不得超 VDD/VREF；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
7. **上电默认状态**：复用/功能为 STM32 复位后 GPIO 模拟模式；ESP32 复位高阻；RP2040 输入；AVR 输入；电气与使用约束：上电瞬间继电器/电机驱动应加下拉电阻防误动作；外接模块先查默认电平。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
8. **树莓派 40-pin ID EEPROM 引脚**（GPIO0/GPIO1（pin 27/28）为 ID_SD/ID_SC，HAT EEPROM 使用）：一般项目避免占用；若需作 GPIO 需禁用 HAT 探测/确认无 HAT；I2C 总线 0 与 ID EEPROM 相关；误接可能影响启动/识别；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
9. **低功耗/唤醒（跨平台模块接线）** 支持 3.3V 与 5V 模块共存：共地、电平转换、上拉电阻、限流；边界条件：核对睡眠模式关闭的时钟域/内存保持/唤醒源与唤醒时间；进入前处理未用外设与引脚上下拉；断开调试器/LED 实测休眠电流；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
10. **I2C 上拉电压选择**：复用/功能为上拉电阻接 3.3V 或 5V，必须与主从逻辑电平兼容；电气与使用约束：3.3V 主控用 3.3V 上拉；5V 主控接 3.3V 从机需电平转换/确认上拉位置；很多模块上拉到自身 VCC（可能 5V），接 3.3V MCU 前先测量 SDA/SCL 电压。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
11. **AVR RESET / SPIEN**（RESET 兼 ISP；RSTDISBL/DWEN fuse 可禁用 ISP/调试）：保留 ISP 下载能力；误烧 fuse 需高压编程器救砖；下载前备份 fuse；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
12. **Linux SBC 3.3V 与 5V 容忍** 支持树莓派/RK/全志/BeagleBone GPIO 3.3V（BBB ADC 1.8V）；非 5V 容忍；边界条件：外接 5V 传感器/串口需电平转换或分压；不要直接从 5V 引脚给 3.3V 外设供电；不同板卡排针 5V/3.3V 引脚位置相同但复用/编号不同；上电前核对 pinout；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。

## 对照表

| 引脚/焊盘 | 复用与功能 | 电气/约束 | 使用建议 |
| --- | --- | --- | --- |
| STM32 BOOT0 | BOOT0 高电平进入 System Memory bootloader，低电平从主 Flash 启动 | BOOT0 10k 下拉；需要串口/USB DFU 时再拉高；F1 还有 BOOT1 复用 | 按跨平台模块接线数据手册确认默认功能/上下拉后使用 |
| RS485/CAN 终端与共地 | RS485 A/B、CAN CANH/CANL 双绞线；总线两端各 120Ω 终端 | 收发器逻辑电平匹配（3.3V 用 MAX3485/SN65HVD230）；隔离/共地/偏置；无终端/星形拓扑/长支线会反射/通信失败；波特率与线长匹配 | 按跨平台模块接线数据手册确认默认功能/上下拉后使用 |
| MSP430 SBW 引脚 | TEST + RST/NMI 两线调试；默认 WDT 开启 | 只接 SWD 四线不适用 MSP430；代码启动先停 WDT（带密码 0x5A00） | 按跨平台模块接线数据手册确认默认功能/上下拉后使用 |
| nRF APPROTECT / reset | nRF52/53/54 可启用 APPROTECT 禁止调试；复位脚可复用 GPIO | 量产开启 APPROTECT 后需 nrfjprog --recover 擦除恢复；调试期间保持关闭 | 按跨平台模块接线数据手册确认默认功能/上下拉后使用 |
| MSP430 RST/NMI 与 TEST（SBW） | TEST=SBWTDIO，RST/NMI=SBWTCK/复位；默认 WDT 启动 | 复位脚外接电容不要过大（影响 SBW）；G2 仅 SBW；只接 UART 无法烧录 MSP430；代码先停 WDT（带 0x5A00 密码） | 按跨平台模块接线数据手册确认默认功能/上下拉后使用 |
| ADC/模拟输入（跨平台模块接线） | 按数据手册 | 核对输入量程、参考电压、采样时间与校准；高阻信号源加运放缓冲/RC 滤波；模拟电源去耦；输入不得超 VDD/VREF | 按跨平台模块接线数据手册确认默认功能/上下拉后使用 |

## 命令 / 代码片段

```bash
# 跨平台检查片段：跨平台模块接线
# 先确认平台 A 与平台 B 的引脚/电平/工具链版本，再按本表对照
# 备注：STM32 BOOT0
printf '%s\n' "对照本表逐项验证：引脚复用 -> 电平/上拉 -> 时钟 -> 外设寄存器 -> 工具链命令" 
```

## 使用与核验建议

把本表与相邻的引脚映射/外设/错误码表配合使用：跨平台模块接线的「STM32 BOOT0」往往牵涉时钟、复用与电平三处约束，ESP32-S3 / STM32F4 / RP2040 / nRF52840 / ATmega328P / MSP430 / 树莓派上板前请逐项核对并保存测量截图/日志摘要。

## 易错点与边界条件

- 易错点：BOOT0 10k 下拉；需要串口/USB DFU 时再拉高；F1 还有 BOOT1 复用。
- 边界条件：收发器逻辑电平匹配（3.3V 用 MAX3485/SN65HVD230）；隔离/共地/偏置；无终端/星形拓扑/长支线会反射/通信失败；波特率与线长匹配。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以跨平台模块接线对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 STM32F4 迁到 ESP32-S3 时：先核对目标平台 Pin Definitions/设备树中与「STM32 BOOT0」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「STM32 BOOT0」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

## 来源与口径

- 模块数据手册（SSD1306 / BME280 / MPU6050 / ST7789 / SX1278 等）
- 各平台官方 I2C/SPI/UART/GPIO 文档（2026-12 核验）
- SparkFun / Adafruit 模块 Hookup Guide 与开源硬件原理图
- 跨平台模块接线 Datasheet Pin Definitions / TRM GPIO 章节（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：引脚映射 / r01-cross-wiring-pinout-006](./r01-cross-wiring-pinout-006.md)

---

**上一篇**：[跨平台模块接线外设/寄存器速查表：看门狗 / 复位源（ESP32-S3 / STM32F4 /](./r01-cross-wiring-periph-006.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[跨平台模块接线引脚映射速查表：8051 复位极性（ESP32-S3 / STM32F4 / R](./r01-cross-wiring-pinout-002.md)
