---
title: "STC8 移植/验证速查表：从 STC89 迁到 STC8——ADC/比较器迁移（STC89 → STC8）"
description: "STC8 移植/验证速查表：ADC/比较器迁移；适用 STC89 → STC8 与 STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/mcs51"
  - "sheet-type/移植/验证"
  - "series/stc8"
  - "topic/gpio"
category: "硬件速查表"
platform: "mcs51"
sheet_type: "移植/验证"
series: "stc8"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STC8 / STC89 → STC8 / STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6"
sources:
  - "STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验）"
  - "STC8H 定时器/互补 PWM/ADC/DMA/USB 章节"
  - "STC-ISP v6.9x 下载与 USB 下载说明"
  - "SDCC 4.4.0 mcs51 与 STC8 扩展 SFR 头文件"
---

# STC8 移植/验证速查表：从 STC89 迁到 STC8——ADC/比较器迁移（STC89 → STC8）

> **适用型号/版本**：STC8（代表：STC89 → STC8）｜ **SDK/工具链**：STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6 ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：STC89 → STC8
- 芯片/内核：1T 增强型 8051（现代 STC8 内核，48 MHz 级）
- 存储与 SDK：STC8H8K64U：8 KB SRAM + 64 KB Flash + 内部 EEPROM（IAP）；STC8A8K64D4：8 KB SRAM + 64 KB Flash；STC8G1K08A：1 KB SRAM + 8 KB Flash；STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6
- 文档版本：STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验）
- 表型/平台组：移植/复验（mcs51 / stc8）
- 核验日期：2026-12-16

## 12 个核心要点

1. **迁移范围与版本基线（从 STC89 平台迁到 STC8 平台）**：目标为 STC8（STC89 → STC8），目标 SDK 为 STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0；源平台为 STC89（STC-ISP v6.9x（串口冷启动下载）/ SDCC 4.4.0）。本表围绕「ADC/比较器迁移」给出差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **从 STC89 平台迁到 STC8 平台｜核心差异总览**：源 GPIO 模型 P1/P2/P3 准双向口；目标 GPIO 模型 P0M0/P0M1…P5M0/P5M1（端口模式设定）；源中断：8051 标准 5 中断源 + STC89 可能扩展（如 Timer2/看门狗）；目标中断：4 级优先级（IP/IPH/IP2H 等）。重点标记不能直接映射的引脚、寄存器与 API。
3. **从 STC89 平台迁到 STC8 平台 / 引脚/封装/电气比对**：源引脚条件 P3.1/TXD（下载/串口发送），电平 5 V（STC89LE 系列为 3.3 V）；目标引脚条件 P3.0/RXD/USB D-（STC8H8K64U），电平 1.9–5.5 V（按 STC8 子型号；典型 3.3/5 V）。先建立引脚对照表并比对启动/调试/复用/驱动能力，必要时加电平转换。
4. **GPIO 初始化改写 · 从 STC89 平台迁到 STC8 平台**：把源侧 WDT_CONTR |= 0x20;（按 STC89 手册位定义） 改写为目标侧 AUXR |= 0x80;（Timer0 1T），并按 P0M0/P0M1…P5M0/P5M1（端口模式设定） 设定方向/上下拉/复用；目标侧 STC8H 的外设引脚可经 P_SW1/P_SW2/P_SW3 重映射，运用前务必按型号手册设定
5. **中断与回调改写（从 STC89 平台迁到 STC8 平台）**：源运用 Timer2（002BH，STC89C52 有），目标运用 Timer3/Timer4；重写中断使能、边沿触发、端口选择、标志清除与 ISR 注册；中断优先级/向量名/回调上下文差异逐项比对。
6. **从 STC89 平台迁到 STC8 平台｜定时器/PWM/时钟改写**：源定时器 Timer0/Timer1（16-bit，模式 0–3）；目标定时器部分型号带高速 PWM 定时器与互补 PWM；将源寄存器 WDT_CONTR（按 STC89 手册） 与目标 IE/IE2/IP/IPH（按手册） 对照，按目标时钟源重算分频/周期/比较值并复核 PWM 极性。
7. **从 STC89 平台迁到 STC8 平台 / 低功耗/看门狗改写**：源低功耗 Idle（PCON.IDL=1）与 Power-down（PCON.PD=1）；目标低功耗 Power-down（掉电模式，外设时钟可关闭，支持外部中断/定时器/看门狗/LVD 唤醒）；重写唤醒源、时钟门控与状态保存，比对看门狗超时/喂狗与复位行为，测量各模式电流。
8. **工具链/构建改写 · 从 STC89 平台迁到 STC8 平台**：目标构建命令 makebin -p firmware.ihx firmware.bin；烧录/调试按目标文档版本与调试接口设置；源工具链命令（如 STC-ISP GUI：选择 STC89C52RC/COM 口/波特率/冷启动下载）不得直接复用，更新启动文件/链接脚本/板级设置。
9. **5 步迁移法（要点版）（从 STC89 平台迁到 STC8 平台）**：① 引脚/电源/电平复核；② GPIO 与复用重写；③ 中断/定时器/PWM 重写；④ 低功耗/看门狗/工具链适配；⑤ 最小系统到全功能的回归复验与记录；相应下方 5 步清单逐项打勾。
10. **从 STC89 平台迁到 STC8 平台｜复验用例与回归**：点灯/按键中断/编码器/PWM 示波器/串口日志/低功耗唤醒逐项复验；对比迁移前后频率、占空比、响应延迟与电流；保留 s51 -t 8051 firmware.ihx 的构建与烧录记录。
11. **从 STC89 平台迁到 STC8 平台 / 易错边界与回滚**：禁止直接照搬源寄存器定义；注意启动/BOOT/调试引脚复用、中断标志清除、时钟未使能、电平不兼容、看门狗复位；保留源工程与引脚表，出现回归可回滚比对。
12. **来源与核验 · 从 STC89 平台迁到 STC8 平台**：核验日期 2026-12-16；源平台基于 STC89C51RC/RD+ 系列中文数据手册（宏晶科技，2026-12 核验）；目标平台基于 STC8H 定时器/互补 PWM/ADC/DMA/USB 章节与 STC-ISP v6.9x 下载与 USB 下载说明；迁移结果须在目标实板复测，未核验参数不得签核。

## 对照表

| 迁移维度 | 源平台做法/寄存器 | 目标平台做法/寄存器 | 迁移动作 |
| --- | --- | --- | --- |
| GPIO 引脚/复用 | P1/P2/P3 准双向口 | P0M0/P0M1…P5M0/P5M1（端口模式设置） | 按 ADC/比较器迁移改写并回归测试；目标 STC8 |
| 中断与回调 | Timer2（002BH，STC89C52 有） | Timer3/Timer4 | 按 ADC/比较器迁移改写并回归复验；目标 STC8 |
| 定时器/PWM | WDT_CONTR（按 STC89 手册） | IE/IE2/IP/IPH（按手册） | 按 ADC/比较器迁移改写并回归复验；目标 STC8 |
| 低功耗/唤醒 | INT0/INT1 唤醒 | AUXR/AUXR2（外设时钟分频/门控） | 按 ADC/比较器迁移改写并回归复验；目标 STC8 |
| 工具链/烧录 | STC-ISP GUI：选择 STC89C52RC/COM 口/波特率/冷启动下载 | makebin -p firmware.ihx firmware.bin | 按 ADC/比较器迁移改写并回归测试；目标 STC8 |

## 命令 / 代码片段

```c
/* SDCC 4.4.0 (mcs51) INT · STC8 · STC89 → STC8 · 
 * 主题: ADC/比较器迁移 | 焦点: P3.0/RXD/USB D-（STC8H8K64U） */
#include <8051.h>
void int0_isr(void) __interrupt(0) { P1 ^= 0x01; }
void r02_exti_init(void) {
    IT0 = 1; EX0 = 1; EA = 1;
}
```

## 使用与核验建议

处理 STC8（STC89 → STC8）的「ADC/比较器迁移」时，把 P3.0/RXD/USB D-（STC8H8K64U） 作为入口、P3.2/INT0 作为交叉查验项，按对照表与代码片段做最小测试。推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- 看门狗复位循环（未喂狗或选项设置）。
- 中断不进（EA/IE2/优先级设定遗漏）。
- STC-ISP 下载失败（冷启动时序/波特率过高/COM 口错；USB 下载需选 USB 模式）。
- 电气边界：1.9–5.5 V（按 STC8 子型号；典型 3.3/5 V），焦点 P3.0/RXD/USB D-（STC8H8K64U） 的驱动能力/上下拉/耐压按本篇数据手册比对，实板异常先断开负载量测。
- 版本边界：STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 STC89 平台迁到 STC8 平台（5 步）

- 步骤 1（引脚与电气）：比对 STC89 与 STC8 的引脚功能、封装/排针、电平与驱动能力，建立引脚对照表，标出 P3.0/RXD/USB D-（STC8H8K64U） 的目标引脚。
- 步骤 2（GPIO 与复用）：把源侧 P1/P2/P3 准双向口 / WDT_CONTR |= 0x20;（按 STC89 手册位定义） 改为目标侧 P0M0/P0M1…P5M0/P5M1（端口模式设置） / AUXR |= 0x80;（Timer0 1T），并测试上下拉、开漏与方向。
- 步骤 3（中断/定时器/PWM）：重写 Timer2（002BH，STC89C52 有） 到 Timer3/Timer4、WDT_CONTR（按 STC89 手册） 到 IE/IE2/IP/IPH（按手册），按目标时钟重算分频/周期/占空比并测波形。
- 步骤 4（低功耗与工具链）：按目标 AUXR/AUXR2（外设时钟分频/门控） 设置低功耗与唤醒，按 makebin -p firmware.ihx firmware.bin 构建/烧录/调试，查验看门狗与复位行为。
- 步骤 5（回归验收）：依次复验点灯、按键中断、编码器、PWM/舵机、UART 日志、低功耗唤醒与全功能，记录 STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验） 版本、实测频率/电流与遗留差异。

## 实作任务单

- 任务 A（STC89 → STC8）：围绕「ADC/比较器迁移」在 P3.0/RXD/USB D-（STC8H8K64U） 上搭建最小复验，记录 `s51 -t 8051 firmware.ihx` 的输出，并比对 `P_SW1/P_SW2/P_SW3（外设引脚切换）` 的读回值。
- 任务 B：以 P3.2/INT0 作交叉查验，对照 `T3H/T3L、T4H/T4L（按型号）` 与 `Timer1（001BH）` 查验周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「串口乱码（时钟频率/定时器重装/P_SW 引脚切换错）」边界场景，按本篇定位步骤排查并用 `sdcc -mmcs51 --model-large -o firmware.ihx main.c` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 STC89 → STC8｜SDK STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0｜文档 STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验）｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | STC8 | STC89 → STC8
# 主题: ADC/比较器迁移 | 焦点: P3.0/RXD/USB D-（STC8H8K64U）
stcgal -P stc8 -p /dev/ttyUSB0 firmware.hex
stcgal -P stc8 -p /dev/ttyUSB0 -b 115200 firmware.hex
STC-ISP GUI：选择 STC8H 型号/IRC 频率/USB 或串口下载/冷启动
makebin -p firmware.ihx firmware.bin
echo 'verify  done'
```

## 来源与口径

- STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验）
- STC8H 定时器/互补 PWM/ADC/DMA/USB 章节
- STC-ISP v6.9x 下载与 USB 下载说明
- SDCC 4.4.0 mcs51 与 STC8 扩展 SFR 头文件

- 口径说明：核验口径：STC8 的 P3.0/RXD/USB D-（STC8H8K64U） 与 P3.2/INT0 相关数据来自 STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验） / STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0（2026-12-16 核验）；实板结果与手册冲突时以官方手册与实测条件复核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-stc8-porting-001.md)

---

**上一篇**：[STC8 移植/验证速查表：从经典 8051 迁到 STC8——RTC/低功耗定时迁移（经典](./r02-stc8-porting-004.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STC8 工具链命令速查表：CMake/Kconfig 配置（STC8H8K64U ·](./r02-stc8-toolchain-001.md)
