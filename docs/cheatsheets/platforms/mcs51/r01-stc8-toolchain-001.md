---
title: "STC8 工具链命令速查表：工程目录规范（STC8H8K64U）"
description: "STC8 工具链命令速查表：工程目录规范；适用 STC8H8K64U 与 Keil C51 v9.61 / STC8 头文件 / STC-ISP v6.92 / SDCC 4.4.0。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/mcs51"
  - "sheet-type/工具链命令"
category: "硬件速查表"
platform: "mcs51"
sheet_type: "工具链命令"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STC8 / STC8H8K64U / Keil C51 v9.61 / STC8 头文件 / STC-ISP v6.92 / SDCC 4.4.0"
sources:
  - "STC8H Series Datasheet（STC 官方）, 12-bit ADC / 15-bit PWM / 硬件 USB / 定时器"
  - "STC8G/STC8A Series Datasheet & STC8 用户手册（2026-12 核验）"
  - "STC-ISP v6.92 用户手册"
  - "STC8 官方 SDK/工具链文档与 CLI --help（2026-12 核验）"
---

# STC8 工具链命令速查表：工程目录规范（STC8H8K64U）

> **适用型号/版本**：STC8（代表型号：STC8H8K64U）｜ **SDK/工具链**：Keil C51 v9.61 / STC8 头文件 / STC-ISP v6.92 / SDCC 4.4.0 ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：STC8H8K64U（STC8）
- 芯片/内核：8051 1T 架构，最高 45 MHz（STC8H）；部分型号带硬件 USB
- 存储/SDK 版本：8–64 KB Flash，1–8 KB SRAM，EEPROM/IAP 按型号；Keil C51 v9.61 / STC8 头文件 / STC-ISP v6.92 / SDCC 4.4.0
- 文档版本：STC8H Series Datasheet（STC 官方）, 12-bit ADC / 15-bit PWM / 硬件 USB / 定时器
- 表型/平台组：工具链命令（mcs51）
- 核验日期：2026-12-16

## 12 个核心要点

1. **工程目录规范**：命令 `src/ inc/ build/ releases/ docs/ Makefile`；适用/版本：通用；说明：Keil 工程/头文件/输出分离；build 产物不入库；记录器件/选项/工具版本。
2. **SDCC 编译选项** — 执行 `sdcc -mmcs51 --model-small --opt-code-size main.c`（SDCC 4.4.0）；操作要点：--model-small 默认内部 RAM，变量多会溢出；--stack-auto 支持重入；执行前确认端口/目标/权限与环境变量。
3. **读取设备/串口**：`python3 -m serial.tools.list_ports -v && lsusb`；版本边界：pyserial 3.x / usbutils；备注：确认 CH340/CP2102/PL2303 设备节点；驱动/权限 dialout；失败时先看首个 error/日志，不要反复盲目重试。
4. **Keil 头文件配置**：命令 `在工程中包含 STC8H.H / STC15.H / REG51.H 对应头文件`；适用/版本：Keil C51 v9.61；说明：头文件/器件不匹配会导致 SFR 未定义或地址错误；查具体型号手册。
5. **反汇编/列表** — 执行 `sdcc --debug main.c && s51 -t 8052 main.ihx`（SDCC 4.4.0）；操作要点：仿真单步看 SFR/内存；Keil 用 .lst/.map 查看；执行前确认端口/目标/权限与环境变量。
6. **选项字节/熔丝**：`STC-ISP 选项：IRC 频率、复位脚作 IO、WDT、EEPROM、LVD`；版本边界：STC-ISP v6.92；备注：选项在下载时写入；不要把复位脚设 IO/启用 WDT 后忘记；保留恢复手段；失败时先看首个 error/日志，不要反复盲目重试。
7. **stcgal 波特率/选项**：命令 `stcgal -P stc8 -b 115200 -p /dev/ttyUSB0 main.hex`；适用/版本：stcgal 1.6；说明：下载失败降波特率；选项字节（IRC/复位脚/WDT）谨慎；保留 ISP 脚。
8. **烧录失败排查** — 执行 `stcgal -P stc8 -p /dev/ttyUSB0 -v main.hex`（stcgal 1.6）；操作要点：先点下载再上电冷启动；TX/RX 反接；型号/波特率；P3.2/P3.3/S4 触发脚；USB 驱动；执行前确认端口/目标/权限与环境变量。
9. **生成 HEX**：`packihx main.ihx > main.hex`；版本边界：SDCC 4.4.0；备注：STC-ISP 用 .hex；检查输出路径与起始地址；失败时先看首个 error/日志，不要反复盲目重试。
10. **C51/SDCC 关键字差异**：命令 `Keil: sfr/sbit/interrupt 4；SDCC: __sfr __at()/__sbit/__interrupt(4)`；适用/版本：Keil C51 v9.61 / SDCC 4.4.0；说明：移植时替换关键字；code/xdata/data 修饰；printf 重定向/putchar。
11. **stcgal STC8 选项/波特率** — 执行 `stcgal -P stc8 -b 115200 -p /dev/ttyUSB0 -a main.hex`（stcgal 1.6）；操作要点：STC8H/8G/8A 协议支持确认；失败降波特率；冷启动上电时序；执行前确认端口/目标/权限与环境变量。
12. **STC8 USB 下载检查**：`lsusb | grep -i stc && stc-isp --help 2>/dev/null | head`；版本边界：STC-ISP v6.92 / STC8H；备注：仅支持型号；3.3V 供电/D+/D- 走线；官方工具版本；失败时先看首个 error/日志，不要反复盲目重试。

## 对照表

| 任务 | 命令 | 适用版本 | 备注/边界 |
| --- | --- | --- | --- |
| 工程目录规范 | src/ inc/ build/ releases/ docs/ Makefile | 通用 | Keil 工程/头文件/输出分离；build 产物不入库；记录器件/选项/工具版本 |
| SDCC 编译选项 | sdcc -mmcs51 --model-small --opt-code-size main.c | SDCC 4.4.0 | --model-small 默认内部 RAM，变量多会溢出；--stack-auto 支持重入 |
| 读取设备/串口 | python3 -m serial.tools.list_ports -v && lsusb | pyserial 3.x / usbutils | 确认 CH340/CP2102/PL2303 设备节点；驱动/权限 dialout |
| Keil 头文件配置 | 在工程中包含 STC8H.H / STC15.H / REG51.H 对应头文件 | Keil C51 v9.61 | 头文件/器件不匹配会导致 SFR 未定义或地址错误；查具体型号手册 |
| 反汇编/列表 | sdcc --debug main.c && s51 -t 8052 main.ihx | SDCC 4.4.0 | 仿真单步看 SFR/内存；Keil 用 .lst/.map 查看 |
| 选项字节/熔丝 | STC-ISP 选项：IRC 频率、复位脚作 IO、WDT、EEPROM、LVD | STC-ISP v6.92 | 选项在下载时写入；不要把复位脚设 IO/启用 WDT 后忘记；保留恢复手段 |

## 命令 / 代码片段

```bash
# STC8 常用命令片段（按本表顺序执行）
# 工程目录规范 | 通用
src/ inc/ build/ releases/ docs/ Makefile
# SDCC 编译选项 | SDCC 4.4.0
sdcc -mmcs51 --model-small --opt-code-size main.c
# 读取设备/串口 | pyserial 3.x / usbutils
python3 -m serial.tools.list_ports -v && lsusb
# Keil 头文件配置 | Keil C51 v9.61
在工程中包含 STC8H.H / STC15.H / REG51.H 对应头文件
# 反汇编/列表 | SDCC 4.4.0
sdcc --debug main.c && s51 -t 8052 main.ihx
```

## 使用与核验建议

用于 STC8 项目评审时，可按「工程目录规范」逐条对照本表：每条给出设计依据/测试记录/责任人，并确认 STC8H8K64U 的引脚占用、电平与 SDK 版本一致后再冻结方案。

## 易错点与边界条件

- 易错点：Keil 工程/头文件/输出分离；build 产物不入库；记录器件/选项/工具版本。
- 边界条件：--model-small 默认内部 RAM，变量多会溢出；--stack-auto 支持重入。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 STC8 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 STC8 迁到 STM32F1 时：先核对目标平台 Pin Definitions/设备树中与「工程目录规范」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「工程目录规范」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

## 来源与口径

- STC8H Series Datasheet（STC 官方）, 12-bit ADC / 15-bit PWM / 硬件 USB / 定时器
- STC8G/STC8A Series Datasheet & STC8 用户手册（2026-12 核验）
- STC-ISP v6.92 用户手册
- STC8 官方 SDK/工具链文档与 CLI --help（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：工具链命令 / r01-stc8-toolchain-002](./r01-stc8-toolchain-002.md)

---

**上一篇**：[STC8 移植/验证速查表：从 STC89 迁到 STC8：ADC/PWM 模拟外设（STC8H](./r01-stc8-porting-005.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STC8 工具链命令速查表：Keil 头文件配置（STC8G1K08A）](./r01-stc8-toolchain-002.md)
