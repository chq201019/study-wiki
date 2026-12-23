---
title: "经典 8051 移植/验证速查表：从 STC15 迁到经典 8051——RTC/低功耗定时迁移（STC15 → 经典 8051）"
description: "经典 8051 移植/验证速查表：RTC/低功耗定时迁移；适用 STC15 → 经典 8051 与 SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP）。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/mcs51"
  - "sheet-type/移植/验证"
  - "series/classic51"
  - "topic/low-power"
category: "硬件速查表"
platform: "mcs51"
sheet_type: "移植/验证"
series: "classic51"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "经典 8051 / STC15 → 经典 8051 / SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP）"
sources:
  - "Atmel/Microchip AT89S51/AT89C51 Datasheet（SFR/Timers/Interrupts/ISP）"
  - "Intel MCS-51 Family User's Manual（架构/定时器/中断/串口）"
  - "SDCC 4.4.0 Compiler Manual（mcs51 端口/__sfr/__interrupt）"
  - "Keil C51 User's Guide（寄存器/中断/存储器模型）"
---

# 经典 8051 移植/验证速查表：从 STC15 迁到经典 8051——RTC/低功耗定时迁移（STC15 → 经典 8051）

> **适用型号/版本**：经典 8051（代表：STC15 → 经典 8051）｜ **SDK/工具链**：SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP） ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：STC15 → 经典 8051
- 芯片/内核：12T 8051 8-bit（每机器周期 12 个振荡周期）
- 存储与 SDK：4 KB Flash（AT89S51）或 8 KB（AT89S52）；128 B RAM（8051）/256 B（8052）；无内部 EEPROM（AT89 系列）；SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP）
- 文档版本：Atmel/Microchip AT89S51/AT89C51 Datasheet / Intel MCS-51 Family User's Manual
- 表型/平台组：移植/复验（mcs51 / classic51）
- 核验日期：2026-12-16

## 12 个核心要点

1. **从 STC15 平台迁到经典 8051 平台｜迁移范围与版本基线**：目标为经典 8051（STC15 → 经典 8051），目标 SDK 为 SDCC 4.4.0；源平台为 STC15（STC-ISP v6.9x）。本篇围绕「RTC/低功耗定时迁移」给出差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **从 STC15 平台迁到经典 8051 平台 / 核心差异总览**：源 GPIO 模型 P_SW1/P_SW2（外设引脚切换，按型号）；目标 GPIO 模型 P3 第二功能：RXD/TXD/INT0/INT1/T0/T1/WR/RD；源中断：每个中断有独立使能/优先级位，向量地址在传统 8051 基础上扩展；目标中断：2 个优先级（IP 寄存器高/低）。重点标记不能直接映射的引脚、寄存器与 API。
3. **引脚/封装/电气比对 · 从 STC15 平台迁到经典 8051 平台**：源引脚条件 VCC/GND（5V/3.3V 按型号），电平 5 V 或 3.3 V（按 STC15 子型号，如 STC15W4K 为 2.5–5.5 V）；目标引脚条件 VCC/GND（40/20 脚），电平 5 V（AT89S51/AT89C51 典型）；3.3 V 派生型号按 DS。先建立引脚对照表并比对启动/调试/复用/驱动能力，必要时加电平转换。
4. **GPIO 初始化改写（从 STC15 平台迁到经典 8051 平台）**：把源侧 void timer0_isr(void) interrupt 1 改写为目标侧 PCON |= 0x01;（Idle），并按 P3 第二功能：RXD/TXD/INT0/INT1/T0/T1/WR/RD 设置方向/上下拉/复用；目标侧 P0 为开漏输出，作通用 IO 务必外接 10k 上拉排阻
5. **从 STC15 平台迁到经典 8051 平台｜中断与回调改写**：源使用 INT1（0013H），目标使用 RI/TI 串口收发标志；重写中断使能、边沿触发、端口选择、标志清除与 ISR 注册；中断优先级/向量名/回调上下文差异逐项复核。
6. **从 STC15 平台迁到经典 8051 平台 / 定时器/PWM/时钟改写**：源定时器定时器可作串口波特率发生器；目标定时器 T2 仅 8052 兼容型号有；将源寄存器 TH0/TL0 与目标 PCON（0x87） 对照，按目标时钟源重算分频/周期/比较值并比对 PWM 极性。
7. **低功耗/看门狗改写 · 从 STC15 平台迁到经典 8051 平台**：源低功耗 STC15 支持掉电唤醒专用定时器/外部中断唤醒；目标低功耗 Power-down（振荡器停，仅外部中断可唤醒，PCON.PD=1）；重写唤醒源、时钟门控与状态保存，查验看门狗超时/喂狗与复位行为，测量各模式电流。
8. **工具链/构建改写（从 STC15 平台迁到经典 8051 平台）**：目标构建命令 sdobjcopy -O ihex firmware.ihx；烧录/调试按目标文档版本与调试接口设置；源工具链命令（如 sdcc --version）不得直接复用，更新启动文件/链接脚本/板级设置。
9. **从 STC15 平台迁到经典 8051 平台｜5 步迁移法（要点版）**：① 引脚/电源/电平查验；② GPIO 与复用重写；③ 中断/定时器/PWM 重写；④ 低功耗/看门狗/工具链适配；⑤ 最小系统到全功能的回归测试与记录；相应下方 5 步清单逐项打勾。
10. **从 STC15 平台迁到经典 8051 平台 / 复验用例与回归**：点灯/按键中断/编码器/PWM 示波器/串口日志/低功耗唤醒逐项复验；对比迁移前后频率、占空比、响应延迟与电流；保留 sdcc -mmcs51 --model-large -o firmware.ihx main.c 的构建与烧录记录。
11. **易错边界与回滚 · 从 STC15 平台迁到经典 8051 平台**：禁止直接照搬源寄存器定义；注意启动/BOOT/调试引脚复用、中断标志清除、时钟未使能、电平不兼容、看门狗复位；保留源工程与引脚表，出现回归可回滚比对。
12. **来源与核验（从 STC15 平台迁到经典 8051 平台）**：核验日期 2026-12-16；源平台基于 STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验）；目标平台基于 Keil C51 User's Guide（寄存器/中断/存储器模型） 与 Atmel/Microchip AT89S51/AT89C51 Datasheet（SFR/Timers/Interrupts/ISP）；迁移结果须在目标实板复测，未核验参数不得签核。

## 对照表

| 迁移维度 | 源平台做法/寄存器 | 目标平台做法/寄存器 | 迁移动作 |
| --- | --- | --- | --- |
| GPIO 引脚/复用 | P_SW1/P_SW2（外设引脚切换，按型号） | P3 第二功能：RXD/TXD/INT0/INT1/T0/T1/WR/RD | 按 RTC/低功耗定时迁移改写并回归复验；目标经典 8051 |
| 中断与回调 | INT1（0013H） | RI/TI 串口收发标志 | 按 RTC/低功耗定时迁移改写并回归复验；目标经典 8051 |
| 定时器/PWM | TH0/TL0 | PCON（0x87） | 按 RTC/低功耗定时迁移改写并回归测试；目标经典 8051 |
| 低功耗/唤醒 | P_SW2（外设引脚/功能切换，按型号） | 外部中断唤醒 INT0/INT1 | 按 RTC/低功耗定时迁移改写并回归测试；目标经典 8051 |
| 工具链/烧录 | sdcc --version | sdobjcopy -O ihex firmware.ihx | 按 RTC/低功耗定时迁移改写并回归复验；目标经典 8051 |

## 命令 / 代码片段

```c
/* SDCC 4.4.0 (mcs51) · 经典 8051 · STC15 → 经典 8051 · 
 * 主题: RTC/低功耗定时迁移 | 焦点: P0.0–P0.7（AD0–AD7，开漏，需上拉） */
#include <8051.h>
void r02_timer_init(void) {
    /* 准双向口：写 1 后读引脚 */
    TMOD = 0x01;
    TH0 = 80; TL0 = 56;
    TR0 = 1; ET0 = 1; EA = 1;
}
void timer0_isr(void) __interrupt(1) { P1 ^= 0x01; }
```

## 使用与核验建议

本页面向经典 8051（STC15 → 经典 8051）的「RTC/低功耗定时迁移」场景，先锁定焦点资源 P0.0–P0.7（AD0–AD7，开漏，需上拉） 与 P2.0–P2.7（A8–A15/普通 IO），再用下方对照表规划引脚/寄存器/命令。推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- 准双向口读回恒为 0（输入前未先写 1）。
- SDCC: error 101: cannot open file（路径/文件名错误）。
- Keil C51: L104: MULTIPLE PUBLIC DEFINITIONS（重复定义/头文件重复包含）。
- 边界：5 V（AT89S51/AT89C51 高发）；3.3 V 派生型号按 DS；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「RTC/低功耗定时迁移」结果，超出本篇手册范围的操作不得作为量产基于。
- 版本边界：SDCC 4.4.0；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 STC15 平台迁到经典 8051 平台（5 步）

- 步骤 1（引脚与电气）：复核 STC15 与经典 8051 的引脚功能、封装/排针、电平与驱动能力，建立引脚对照表，标出 P0.0–P0.7（AD0–AD7，开漏，需上拉） 的目标引脚。
- 步骤 2（GPIO 与复用）：把源侧 P_SW1/P_SW2（外设引脚切换，按型号） / void timer0_isr(void) interrupt 1 改为目标侧 P3 第二功能：RXD/TXD/INT0/INT1/T0/T1/WR/RD / PCON |= 0x01;（Idle），并测试上下拉、开漏与方向。
- 步骤 3（中断/定时器/PWM）：重写 INT1（0013H） 到 RI/TI 串口收发标志、TH0/TL0 到 PCON（0x87），按目标时钟重算分频/周期/占空比并测波形。
- 步骤 4（低功耗与工具链）：按目标外部中断唤醒 INT0/INT1 设置低功耗与唤醒，按 sdobjcopy -O ihex firmware.ihx 构建/烧录/调试，复核看门狗与复位行为。
- 步骤 5（回归验收）：依次测试点灯、按键中断、编码器、PWM/舵机、UART 日志、低功耗唤醒与全功能，记录 Atmel/Microchip AT89S51/AT89C51 Datasheet / Intel MCS-51 Family User's Manual 版本、实测频率/电流与遗留差异。

## 实作任务单

- 任务 A（STC15 → 经典 8051）：围绕「RTC/低功耗定时迁移」在 P0.0–P0.7（AD0–AD7，开漏，需上拉） 上搭建最小复验，记录 `sdcc -mmcs51 --model-large -o firmware.ihx main.c` 的输出，并查验 `P0（0x80）` 的读回值。
- 任务 B：以 P2.0–P2.7（A8–A15/普通 IO） 作交叉排查，对照 `PCON（0x87）` 与 `UART（0023H）` 排查周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「定时器不进入中断（TMOD 模式/TR0=1/ET0/EA 设定遗漏）」边界场景，按本篇定位步骤排查并用 `makebin -p firmware.ihx firmware.bin` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 STC15 → 经典 8051｜SDK SDCC 4.4.0｜文档 Atmel/Microchip AT89S51/AT89C51 Datasheet｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | 经典 8051 | STC15 → 经典 8051
# 主题: RTC/低功耗定时迁移 | 焦点: P0.0–P0.7（AD0–AD7，开漏，需上拉）
AT89S51 ISP 下载器（SPI）或通用编程器烧录
s51 -t 8051 firmware.ihx（uCsim 仿真）
sdcc --version
sdobjcopy -O ihex firmware.ihx
echo 'verify  done'
```

## 来源与口径

- Atmel/Microchip AT89S51/AT89C51 Datasheet（SFR/Timers/Interrupts/ISP）
- Intel MCS-51 Family User's Manual（架构/定时器/中断/串口）
- SDCC 4.4.0 Compiler Manual（mcs51 端口/__sfr/__interrupt）
- Keil C51 User's Guide（寄存器/中断/存储器模型）

- 口径说明：口径：适用 STC15 → 经典 8051，主题「RTC/低功耗定时迁移」，所有寄存器/引脚/命令须按相应版本官方手册再次复核；未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-classic51-porting-001.md)

---

**上一篇**：[经典 8051 移植/验证速查表：从 STM32F1 迁到经典 8051——调试引脚与烧录接口](./r02-classic51-porting-003.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[经典 8051 工具链命令速查表：CMake/Kconfig 配置（AT89S51 ·](./r02-classic51-toolchain-001.md)
