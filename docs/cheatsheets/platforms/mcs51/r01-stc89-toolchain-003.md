---
title: "STC89 工具链命令速查表：烧录失败排查（STC90C516RD+）"
description: "STC89 工具链命令速查表：烧录失败排查；适用 STC90C516RD+ 与 Keil C51 v9.61 / STC-ISP v6.92 / SDCC 4.4.0。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/mcs51"
  - "sheet-type/工具链命令"
category: "硬件速查表"
platform: "mcs51"
sheet_type: "工具链命令"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STC89 / STC90C516RD+ / Keil C51 v9.61 / STC-ISP v6.92 / SDCC 4.4.0"
sources:
  - "STC89C51RC/RD+ Series Datasheet（STC 官方 2021 版）, SFR / 定时器 / 串口 / ISP"
  - "STC-ISP v6.92 用户手册（冷启动下载与选项）"
  - "Keil C51 v9.61 User's Guide"
  - "STC89 官方 SDK/工具链文档与 CLI --help（2026-12 核验）"
---

# STC89 工具链命令速查表：烧录失败排查（STC90C516RD+）

> **适用型号/版本**：STC89（代表型号：STC90C516RD+）｜ **SDK/工具链**：Keil C51 v9.61 / STC-ISP v6.92 / SDCC 4.4.0 ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：STC90C516RD+（STC89）
- 芯片/内核：8051 8-bit，12T/6T 双模式，最高 40 MHz（STC89 系列）
- 存储/SDK 版本：8–64 KB Flash，512 B–1280 B RAM，内置 EEPROM（RD+ 型号 8–32 KB）；Keil C51 v9.61 / STC-ISP v6.92 / SDCC 4.4.0
- 文档版本：STC89C51RC/RD+ Series Datasheet（STC 官方 2021 版）, SFR / 定时器 / 串口 / ISP
- 表型/平台组：工具链命令（mcs51）
- 核验日期：2026-12-16

## 12 个核心要点

1. **烧录失败排查**：命令 `stcgal -P stc8 -p /dev/ttyUSB0 -v main.hex`；适用/版本：stcgal 1.6；说明：先点下载再上电冷启动；TX/RX 反接；型号/波特率；P3.2/P3.3/S4 触发脚；USB 驱动。
2. **硬件复位/下载电路** — 执行 `USB-TTL VCC/GND/TX/RX 接法；冷启动开关可串在 VCC`（硬件）；操作要点：USB-TTL 5V 供电与目标板电压匹配；可加二极管防倒灌；串口交叉连接；执行前确认端口/目标/权限与环境变量。
3. **反汇编/列表**：`sdcc --debug main.c && s51 -t 8052 main.ihx`；版本边界：SDCC 4.4.0；备注：仿真单步看 SFR/内存；Keil 用 .lst/.map 查看；失败时先看首个 error/日志，不要反复盲目重试。
4. **printf/串口调试**：命令 `Keil: 重定向 putchar 到 SBUF；SDCC: 实现 putchar 或自行发送`；适用/版本：Keil C51 / SDCC；说明：8051 栈小，printf 可能占大量 Flash/RAM；量产日志精简。
5. **C51/SDCC 关键字差异** — 执行 `Keil: sfr/sbit/interrupt 4；SDCC: __sfr __at()/__sbit/__interrupt(4)`（Keil C51 v9.61 / SDCC 4.4.0）；操作要点：移植时替换关键字；code/xdata/data 修饰；printf 重定向/putchar；执行前确认端口/目标/权限与环境变量。
6. **SDCC 编译选项**：`sdcc -mmcs51 --model-small --opt-code-size main.c`；版本边界：SDCC 4.4.0；备注：--model-small 默认内部 RAM，变量多会溢出；--stack-auto 支持重入；失败时先看首个 error/日志，不要反复盲目重试。
7. **固件下载排错流程**：命令 `确认供电→TX/RX 交叉→GND→选型号→冷启动→降波特率→更新 STC-ISP/stcgal`；适用/版本：STC-ISP v6.92 / stcgal 1.6；说明：按顺序排查，不要同时改多个变量；用示波器/逻辑分析仪看 P3.0/P3.1 波形。
8. **Keil C51 编译** — 执行 `UV4 -b project.uvproj -o build_log.txt`（Keil C51 v9.61 / uVision 5）；操作要点：器件包/头文件匹配；命令行需 Windows 或 Wine；查看 build_log；执行前确认端口/目标/权限与环境变量。
9. **工程目录规范**：`src/ inc/ build/ releases/ docs/ Makefile`；版本边界：通用；备注：Keil 工程/头文件/输出分离；build 产物不入库；记录器件/选项/工具版本；失败时先看首个 error/日志，不要反复盲目重试。
10. **固件校验/备份**：命令 `sha256sum main.hex && cp main.hex releases/`；适用/版本：Shell；说明：保留源码/hex/选项配置；量产版本可追溯；不要覆盖唯一副本。
11. **stcgal 下载** — 执行 `stcgal -P stc89 -p /dev/ttyUSB0 main.hex`（stcgal 1.6）；操作要点：Linux 命令行；型号协议 -P stc89/stc15/stc8；STC8H 等新型号确认支持；执行前确认端口/目标/权限与环境变量。
12. **选项字节/熔丝**：`STC-ISP 选项：IRC 频率、复位脚作 IO、WDT、EEPROM、LVD`；版本边界：STC-ISP v6.92；备注：选项在下载时写入；不要把复位脚设 IO/启用 WDT 后忘记；保留恢复手段；失败时先看首个 error/日志，不要反复盲目重试。

## 对照表

| 任务 | 命令 | 适用版本 | 备注/边界 |
| --- | --- | --- | --- |
| 烧录失败排查 | stcgal -P stc8 -p /dev/ttyUSB0 -v main.hex | stcgal 1.6 | 先点下载再上电冷启动；TX/RX 反接；型号/波特率；P3.2/P3.3/S4 触发脚；USB 驱动 |
| 硬件复位/下载电路 | USB-TTL VCC/GND/TX/RX 接法；冷启动开关可串在 VCC | 硬件 | USB-TTL 5V 供电与目标板电压匹配；可加二极管防倒灌；串口交叉连接 |
| 反汇编/列表 | sdcc --debug main.c && s51 -t 8052 main.ihx | SDCC 4.4.0 | 仿真单步看 SFR/内存；Keil 用 .lst/.map 查看 |
| printf/串口调试 | Keil: 重定向 putchar 到 SBUF；SDCC: 实现 putchar 或自行发送 | Keil C51 / SDCC | 8051 栈小，printf 可能占大量 Flash/RAM；量产日志精简 |
| C51/SDCC 关键字差异 | Keil: sfr/sbit/interrupt 4；SDCC: __sfr __at/__sbit/__interrupt(4) | Keil C51 v9.61 / SDCC 4.4.0 | 移植时替换关键字；code/xdata/data 修饰；printf 重定向/putchar |
| SDCC 编译选项 | sdcc -mmcs51 --model-small --opt-code-size main.c | SDCC 4.4.0 | --model-small 默认内部 RAM，变量多会溢出；--stack-auto 支持重入 |

## 命令 / 代码片段

```bash
# STC89 常用命令片段（按本表顺序执行）
# 烧录失败排查 | stcgal 1.6
stcgal -P stc8 -p /dev/ttyUSB0 -v main.hex
# 硬件复位/下载电路 | 硬件
USB-TTL VCC/GND/TX/RX 接法；冷启动开关可串在 VCC
# 反汇编/列表 | SDCC 4.4.0
sdcc --debug main.c && s51 -t 8052 main.ihx
# printf/串口调试 | Keil C51 / SDCC
Keil: 重定向 putchar 到 SBUF；SDCC: 实现 putchar 或自行发送
# C51/SDCC 关键字差异 | Keil C51 v9.61 / SDCC 4.4.0
Keil: sfr/sbit/interrupt 4；SDCC: __sfr __at()/__sbit/__interrupt(4)
```

## 使用与核验建议

把本表与相邻的引脚映射/外设/错误码表配合使用：STC89 的「烧录失败排查」往往牵涉时钟、复用与电平三处约束，STC90C516RD+ 上板前请逐项核对并保存测量截图/日志摘要。

## 易错点与边界条件

- 易错点：先点下载再上电冷启动；TX/RX 反接；型号/波特率；P3.2/P3.3/S4 触发脚；USB 驱动。
- 边界条件：USB-TTL 5V 供电与目标板电压匹配；可加二极管防倒灌；串口交叉连接。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 STC89 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 STC89 迁到 STC15 时：先核对目标平台 Pin Definitions/设备树中与「烧录失败排查」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「烧录失败排查」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

## 来源与口径

- STC89C51RC/RD+ Series Datasheet（STC 官方 2021 版）, SFR / 定时器 / 串口 / ISP
- STC-ISP v6.92 用户手册（冷启动下载与选项）
- Keil C51 v9.61 User's Guide
- STC89 官方 SDK/工具链文档与 CLI --help（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：工具链命令 / r01-stc89-toolchain-002](./r01-stc89-toolchain-002.md)

---

**上一篇**：[STC89 工具链命令速查表：Keil C51 编译（STC89C58RD+](./r01-stc89-toolchain-002.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STC89 工具链命令速查表：固件校验/备份（STC89LE52RC (3.3V) ·](./r01-stc89-toolchain-004.md)
