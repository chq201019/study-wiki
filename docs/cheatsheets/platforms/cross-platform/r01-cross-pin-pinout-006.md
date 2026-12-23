---
title: "跨平台引脚复用与电气引脚映射速查表：模拟输入范围汇总（ESP32-S3 / STM32 / RP2040 / nRF52 / AVR / 8051 / MSP430 / 树莓派 / RK3568）"
description: "跨平台引脚复用与电气引脚映射速查表：模拟输入范围汇总；适用 ESP32-S3 / STM32 / RP2040 / nRF52 / AVR / 8051 / MSP430 / 树莓派 / RK3568 与各平台数据手册 Pin Definitions 章节。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/引脚映射"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "引脚映射"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "跨平台引脚复用与电气 / ESP32-S3 / STM32 / RP2040 / nRF52 / AVR / 8051 / MSP430 / 树莓派 / RK3568 / 各平台数据手册 Pin Definitions 章节"
sources:
  - "各平台 Datasheet Pin Definitions / Pinout 章节（2026-12 核验）"
  - "ESP32-S3 Datasheet v1.7 / STM32F4 DS8626 / RP2040 Datasheet"
  - "ATmega328P DS40002061B / STC89/STC8 Datasheet / MSP430G2x53 SLAS735J"
  - "跨平台引脚复用与电气 Datasheet Pin Definitions / TRM GPIO 章节（2026-12 核验）"
---

# 跨平台引脚复用与电气引脚映射速查表：模拟输入范围汇总（ESP32-S3 / STM32 / RP2040 / nRF52 / AVR / 8051 / MSP430 / 树莓派 / RK3568）

> **适用型号/版本**：跨平台引脚复用与电气（代表型号：ESP32-S3 / STM32 / RP2040 / nRF52 / AVR / 8051 / MSP430 / 树莓派 / RK3568）｜ **SDK/工具链**：各平台数据手册 Pin Definitions 章节 ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ESP32-S3 / STM32 / RP2040 / nRF52 / AVR / 8051 / MSP430 / 树莓派 / RK3568（跨平台引脚复用与电气）
- 芯片/内核：引脚复用、strapping、电平与驱动能力对照
- 存储/SDK 版本：按平台；各平台数据手册 Pin Definitions 章节
- 文档版本：各平台 Datasheet Pin Definitions / Pinout 章节（2026-12 核验）
- 表型/平台组：引脚映射（cross-platform）
- 核验日期：2026-12-16

## 12 个核心要点

1. **模拟输入范围汇总**：复用/功能为 ESP32/STM32/RP2040/nRF/MSP430/树莓派=3.3V 级；AVR=5V 级；BBB=1.8V；8051 STC 5V 供电时分压/参考；电气与使用约束：分压/钳位/运放缓冲；参考电压决定满量程；高阻源加采样时间/电容；输入超 VDD/VREF 可能损坏；5V 平台接 3.3V 传感器通常可读高电平阈值需确认。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
2. **8051 复位极性**（8051 高电平复位；STC 冷启动下载需断电重新上电）：复位电路 10uF+10k；下载工具先点下载再上电；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
3. **ESP32 strapping 引脚** 支持 ESP32 GPIO0/2/12/15；S3 GPIO0/3/45/46；C3 GPIO2/8/9；C6 GPIO8/9/15；边界条件：迁移/设计时先列 strapping 表；外接上拉/下拉/模块不得破坏启动电平；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
4. **低功耗/唤醒（跨平台引脚复用与电气）**：复用/功能为 3.3V vs 5V、5V 容忍、开漏/推挽、上拉/下拉、最大灌/拉电流；电气与使用约束：核对睡眠模式关闭的时钟域/内存保持/唤醒源与唤醒时间；进入前处理未用外设与引脚上下拉；断开调试器/LED 实测休眠电流。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
5. **MSP430 RST/NMI 与 TEST（SBW）**（TEST=SBWTDIO，RST/NMI=SBWTCK/复位；默认 WDT 启动）：复位脚外接电容不要过大（影响 SBW）；G2 仅 SBW；只接 UART 无法烧录 MSP430；代码先停 WDT（带 0x5A00 密码）；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
6. **AVR RESET / SPIEN** 支持 RESET 兼 ISP；RSTDISBL/DWEN fuse 可禁用 ISP/调试；边界条件：保留 ISP 下载能力；误烧 fuse 需高压编程器救砖；下载前备份 fuse；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
7. **驱动电流/灌电流**：复用/功能为 MCU GPIO 典型 4–20mA 级，不能直接驱动电机/继电器/大功率 LED；电气与使用约束：用 MOSFET/三极管/MOSFET 模块驱动；感性负载加续流二极管；共地。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
8. **1-Wire / DS18B20 上拉**（DQ 线上 4.7kΩ 上拉到逻辑电压（3.3V 或 5V））：长线需减小上拉/屏蔽/降低速率；寄生供电需强上拉；上拉过小增加功耗/拉不动；过大导致上升沿慢/通信失败；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
9. **串口电平** 支持 3.3V TTL UART 与 5V TTL 均非 RS232；RS232 ±12V 需 MAX232 等转换；边界条件：USB-TTL 选择 3.3V/5V 跳线并确认目标板电压；TX/RX 交叉 + GND；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
10. **Linux SBC GPIO 编号**：复用/功能为树莓派 BCM 编号 vs libgpiod line offset；RK/sunxi/BBB 公式不同；电气与使用约束：不要跨板硬编码编号；用 `gpioinfo`/设备树 label 查，改板先重查映射。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
11. **nRF APPROTECT / NFC 引脚**（P0.09/P0.10 可作 NFC 天线；APPROTECT 禁用 SWD 调试）：NFC 启用时引脚不可 GPIO；APPROTECT 启用后需 --recover 擦除；恢复会丢数据；量产/调试策略先定；nRF53/54 安全特性更多；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
12. **下载与调试接口（跨平台引脚复用与电气）** 支持 ESP32 GPIO0/S3 GPIO0 / STM32 BOOT0 / RP2040 BOOTSEL / AVR RESET / ESP32 JTAG / STM32 PA13-14 / RP2040 SWD / 8051 ISP / MSP430 SBW / Linux SSH+UART；边界条件：记录跨平台引脚复用与电气下载/调试引脚、电平与工具链（各平台数据手册 Pin Definitions 章节）；保留测试点/排针与恢复路径；避免外围电路把 BOOT/复位脚拉错；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。

## 对照表

| 引脚/焊盘 | 复用与功能 | 电气/约束 | 使用建议 |
| --- | --- | --- | --- |
| 模拟输入范围汇总 | ESP32/STM32/RP2040/nRF/MSP430/树莓派=3.3V 级；AVR=5V 级；BBB=1.8V；8051 STC 5V 供电时分压/参考 | 分压/钳位/运放缓冲；参考电压决定满量程；高阻源加采样时间/电容；输入超 VDD/VREF 可能损坏；5V 平台接 3.3V 传感器通常可读高电平阈值需确认 | 按跨平台引脚复用与电气数据手册确认默认功能/上下拉后使用 |
| 8051 复位极性 | 8051 高电平复位；STC 冷启动下载需断电重新上电 | 复位电路 10uF+10k；下载工具先点下载再上电 | 按跨平台引脚复用与电气数据手册确认默认功能/上下拉后使用 |
| ESP32 strapping 引脚 | ESP32 GPIO0/2/12/15；S3 GPIO0/3/45/46；C3 GPIO2/8/9；C6 GPIO8/9/15 | 迁移/设计时先列 strapping 表；外接上拉/下拉/模块不得破坏启动电平 | 按跨平台引脚复用与电气数据手册确认默认功能/上下拉后使用 |
| 低功耗/唤醒（跨平台引脚复用与电气） | 3.3V vs 5V、5V 容忍、开漏/推挽、上拉/下拉、最大灌/拉电流 | 核对睡眠模式关闭的时钟域/内存保持/唤醒源与唤醒时间；进入前处理未用外设与引脚上下拉；断开调试器/LED 实测休眠电流 | 按跨平台引脚复用与电气数据手册确认默认功能/上下拉后使用 |
| MSP430 RST/NMI 与 TEST（SBW） | TEST=SBWTDIO，RST/NMI=SBWTCK/复位；默认 WDT 启动 | 复位脚外接电容不要过大（影响 SBW）；G2 仅 SBW；只接 UART 无法烧录 MSP430；代码先停 WDT（带 0x5A00 密码） | 按跨平台引脚复用与电气数据手册确认默认功能/上下拉后使用 |
| AVR RESET / SPIEN | RESET 兼 ISP；RSTDISBL/DWEN fuse 可禁用 ISP/调试 | 保留 ISP 下载能力；误烧 fuse 需高压编程器救砖；下载前备份 fuse | 按跨平台引脚复用与电气数据手册确认默认功能/上下拉后使用 |

## 命令 / 代码片段

```bash
# 跨平台检查片段：跨平台引脚复用与电气
# 先确认平台 A 与平台 B 的引脚/电平/工具链版本，再按本表对照
# 备注：模拟输入范围汇总
printf '%s\n' "对照本表逐项验证：引脚复用 -> 电平/上拉 -> 时钟 -> 外设寄存器 -> 工具链命令" 
```

## 使用与核验建议

本页聚焦跨平台引脚复用与电气的「模拟输入范围汇总」：设计/调试阶段先核对数据手册对应章节与板卡原理图，保留 ESP32-S3 / STM32 / RP2040 / nRF52 / AVR / 8051 / MSP430 / 树莓派 / RK3568 的调试与恢复入口；量产前对电气边界、错误码与命令版本做二次复核。

## 易错点与边界条件

- 易错点：分压/钳位/运放缓冲；参考电压决定满量程；高阻源加采样时间/电容；输入超 VDD/VREF 可能损坏；5V 平台接 3.3V 传感器通常可读高电平阈值需确认。
- 边界条件：复位电路 10uF+10k；下载工具先点下载再上电。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以跨平台引脚复用与电气对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 nRF52 迁到 STM32F4 时：先核对目标平台 Pin Definitions/设备树中与「模拟输入范围汇总」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「模拟输入范围汇总」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

## 来源与口径

- 各平台 Datasheet Pin Definitions / Pinout 章节（2026-12 核验）
- ESP32-S3 Datasheet v1.7 / STM32F4 DS8626 / RP2040 Datasheet
- ATmega328P DS40002061B / STC89/STC8 Datasheet / MSP430G2x53 SLAS735J
- 跨平台引脚复用与电气 Datasheet Pin Definitions / TRM GPIO 章节（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：引脚映射 / r01-cross-pin-pinout-007](./r01-cross-pin-pinout-007.md)

---

**上一篇**：[跨平台引脚复用与电气引脚映射速查表：引脚占用与扩展 IO 方案（ESP32-S3 / STM3](./r01-cross-pin-pinout-005.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[跨平台引脚复用与电气引脚映射速查表：Linux SBC GPIO 编号（ESP32-S3 /](./r01-cross-pin-pinout-007.md)
