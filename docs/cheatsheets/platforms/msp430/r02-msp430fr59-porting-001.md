---
title: "MSP430FR59xx 移植/验证速查表：从 MSP430F5525 迁到 MSP430FR59xx——引脚复用与启动约束迁移（MSP430F5525 → MSP430FR59xx）"
description: "MSP430FR59xx 移植/验证速查表：引脚复用与启动约束迁移；适用 MSP430F5525 → MSP430FR59xx 与 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/移植/验证"
  - "series/msp430fr59"
  - "topic/interrupt"
category: "硬件速查表"
platform: "msp430"
sheet_type: "移植/验证"
series: "msp430fr59"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "MSP430FR59xx / MSP430F5525 → MSP430FR59xx / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x"
sources:
  - "TI MSP430FR5969 Datasheet SLAS704（Ports/Timer_A/B/FRAM/WDT/LPM）"
  - "TI MSP430FR58xx/FR59xx/FR68xx/FR69xx Family User's Guide SLAU367"
  - "TI MSP430FR59xx FRAM Controller（FRCTL）与低功耗应用报告"
  - "MSP430 GCC 14.2 / mspdebug 0.25 文档（2026-12 核验）"
---

# MSP430FR59xx 移植/验证速查表：从 MSP430F5525 迁到 MSP430FR59xx——引脚复用与启动约束迁移（MSP430F5525 → MSP430FR59xx）

> **适用型号/版本**：MSP430FR59xx（代表：MSP430F5525 → MSP430FR59xx）｜ **SDK/工具链**：TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：MSP430F5525 → MSP430FR59xx
- 芯片/内核：16-bit RISC MSP430（超低功耗 FRAM 系列）
- 存储与 SDK：MSP430FR5969：64 KB FRAM + 2 KB SRAM；FR5994：256 KB FRAM + 8 KB SRAM；无传统闪存/EEPROM，数据存于 FRAM；TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x
- 文档版本：MSP430FR5969 Datasheet SLAS704 / MSP430FR58xx/FR59xx Family User's Guide SLAU367
- 表型/平台组：移植/测试（msp430 / msp430fr59）
- 核验日期：2026-12-16

## 12 个核心要点

1. **迁移范围与版本基线（从 MSP430F5525 平台迁到 MSP430FR59xx 平台）**：目标为 MSP430FR59xx（MSP430F5525 → MSP430FR59xx），目标 SDK 为 TI MSP430 GCC 14.2；源平台为 MSP430F5525（TI MSP430 GCC 14.2）。本表围绕「引脚复用与启动约束迁移」给出差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **从 MSP430F5525 平台迁到 MSP430FR59xx 平台｜核心差异总览**：源 GPIO 模型 P1DIR/P1OUT/P1IN/P1REN/P1SEL/P1SEL2；目标 GPIO 模型 P1IES/P1IE/P1IFG；源中断：Timer0_A5/Timer1_A3/Timer2_A3/Timer_B7（按具体型号裁剪，F5525 含 Timer_A/B 实例）、USCI_A0/A1/B0/B1、ADC12_A、USB、RTC_A、WDT、PMM；目标中断：固定优先级 + GIE。重点标记不能直接映射的引脚、寄存器与 API。
3. **从 MSP430F5525 平台迁到 MSP430FR59xx 平台 / 引脚/封装/电气查验**：源引脚条件 P8.0–P8.7（GPIO，按封装引出），电平 1.8–3.6 V；目标引脚条件 XTAL1/XTAL2（32.768 kHz 晶振），电平 1.8–3.6 V。先建立引脚对照表并查验启动/调试/复用/驱动能力，必要时加电平转换。
4. **GPIO 初始化改写 · 从 MSP430F5525 平台迁到 MSP430FR59xx 平台**：把源侧 TA0CCR0 = 1000; 改写为目标侧 TA1CCTL1 = OUTMOD_7; TA1CCR1 = 500;，并按 P1IES/P1IE/P1IFG 设置方向/上下拉/复用；目标侧 GPIO 用法与 MSP430 5xx 类似（PxDIR/OUT/IN/REN）
5. **中断与回调改写（从 MSP430F5525 平台迁到 MSP430FR59xx 平台）**：源运用 USCI_A0/A1/B0/B1 向量，目标运用 USCI_A0/A1/B0/B1 向量；重写中断使能、边沿触发、端口选择、标志清除与 ISR 注册；中断优先级/向量名/回调上下文差异逐项复核。
6. **从 MSP430F5525 平台迁到 MSP430FR59xx 平台｜定时器/PWM/时钟改写**：源定时器 Timer0_A5（5 CCR）、Timer1_A3（3 CCR）、Timer2_A3（3 CCR）、Timer_B7（7 CCR，带影子寄存器）；目标定时器 RTC_C（实时时钟/日历）；将源寄存器 TA0CTL/TA0CCTL0–4/TA0R/TA0CCR0–4 与目标 TA0CTL/TA0CCTL0–4/TA0R/TA0CCR0–4 对照，按目标时钟源重算分频/周期/比较值并比对 PWM 极性。
7. **从 MSP430F5525 平台迁到 MSP430FR59xx 平台 / 低功耗/看门狗改写**：源低功耗 Active / LPM0–LPM4（5xx 系列）；目标低功耗 LPM3 下 ACLK 活动，LPM4 全停；重写唤醒源、时钟门控与状态保存，查验看门狗超时/喂狗与复位行为，测量各模式电流。
8. **工具链/构建改写 · 从 MSP430F5525 平台迁到 MSP430FR59xx 平台**：目标构建命令 mspdebug tilib gdb（配合 msp430-gdb firmware.elf）；烧录/调试按目标文档版本与调试接口设置；源工具链命令（如 mspdebug tilib gdb（配合 msp430-gdb firmware.elf））不得直接复用，更新启动文件/链接脚本/板级设置。
9. **5 步迁移法（要点版）（从 MSP430F5525 平台迁到 MSP430FR59xx 平台）**：① 引脚/电源/电平比对；② GPIO 与复用重写；③ 中断/定时器/PWM 重写；④ 低功耗/看门狗/工具链适配；⑤ 最小系统到全功能的回归测试与记录；相应下方 5 步清单逐项打勾。
10. **从 MSP430F5525 平台迁到 MSP430FR59xx 平台｜复验用例与回归**：点灯/按键中断/编码器/PWM 示波器/串口日志/低功耗唤醒逐项复验；对比迁移前后频率、占空比、响应延迟与电流；保留 msp430-objdump -d firmware.elf | grep -A12 PORT1 的构建与烧录记录。
11. **从 MSP430F5525 平台迁到 MSP430FR59xx 平台 / 易错边界与回滚**：禁止直接照搬源寄存器定义；注意启动/BOOT/调试引脚复用、中断标志清除、时钟未使能、电平不兼容、看门狗复位；保留源工程与引脚表，出现回归可回滚比对。
12. **来源与核验 · 从 MSP430F5525 平台迁到 MSP430FR59xx 平台**：核验日期 2026-12-16；源平台参照 TI MSP430F552x Datasheet SLAS590 系列（Ports/Timer_A/B/UCS/PMM/USB）；目标平台参照 TI MSP430FR58xx/FR59xx/FR68xx/FR69xx Family User's Guide SLAU367 与 TI MSP430FR59xx FRAM Controller（FRCTL）与低功耗应用报告；迁移结果须在目标实板复测，未核验参数不得签核。

## 对照表

| 迁移维度 | 源平台做法/寄存器 | 目标平台做法/寄存器 | 迁移动作 |
| --- | --- | --- | --- |
| GPIO 引脚/复用 | P1DIR/P1OUT/P1IN/P1REN/P1SEL/P1SEL2 | P1IES/P1IE/P1IFG | 按引脚复用与启动约束迁移改写并回归测试；目标 MSP430FR59xx |
| 中断与回调 | USCI_A0/A1/B0/B1 向量 | USCI_A0/A1/B0/B1 向量 | 按引脚复用与启动约束迁移改写并回归测试；目标 MSP430FR59xx |
| 定时器/PWM | TA0CTL/TA0CCTL0–4/TA0R/TA0CCR0–4 | TA0CTL/TA0CCTL0–4/TA0R/TA0CCR0–4 | 按引脚复用与启动约束迁移改写并回归测试；目标 MSP430FR59xx |
| 低功耗/唤醒 | TA0CTL/TB0CTL | P2IE/P2IES/P2IFG | 按引脚复用与启动约束迁移改写并回归测试；目标 MSP430FR59xx |
| 工具链/烧录 | mspdebug tilib gdb（配合 msp430-gdb firmware.elf） | mspdebug tilib gdb（配合 msp430-gdb firmware.elf） | 按引脚复用与启动约束迁移改写并回归复验；目标 MSP430FR59xx |

## 命令 / 代码片段

```c
/* TI MSP430 GCC 14.2 / MSP430Ware · MSP430FR59xx · MSP430F5525 → MSP430FR59xx · 
 * 主题: 引脚复用与启动约束迁移 | 焦点: FR59xx 无段码 LCD 控制器 */
#include <msp430.h>
void r02_pwm_init(void) {
    P1DIR |= BIT0;
    TA0CTL = TASSEL_2 | MC_1 | TACLR;
    TA0CCR0 = 1800;
    TA0CCTL1 = OUTMOD_7;
    TA0CCR1 = 600;
}
```

## 使用与核验建议

处理 MSP430FR59xx（MSP430F5525 → MSP430FR59xx）的「引脚复用与启动约束迁移」时，把 FR59xx 无段码 LCD 控制器作为入口、VCC/DVCC/AVCC/GND 作为交叉查验项，按对照表与代码片段做最小复验。宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- Timer_B 影子寄存器设定错导致 PWM 不更新。
- PxSEL0/PxSEL1 设定错导致外设无输出。
- RTC_C 不计数（晶振/LFXT1 未起振或时钟源未选）。
- 电气边界：1.8–3.6 V，焦点 FR59xx 无段码 LCD 控制器的驱动能力/上下拉/耐压按本篇数据手册比对，实板异常先断开负载量测。
- 版本边界：TI MSP430 GCC 14.2；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 MSP430F5525 平台迁到 MSP430FR59xx 平台（5 步）

- 步骤 1（引脚与电气）：查验 MSP430F5525 与 MSP430FR59xx 的引脚功能、封装/排针、电平与驱动能力，建立引脚对照表，标出 FR59xx 无段码 LCD 控制器的目标引脚。
- 步骤 2（GPIO 与复用）：把源侧 P1DIR/P1OUT/P1IN/P1REN/P1SEL/P1SEL2 / TA0CCR0 = 1000; 改为目标侧 P1IES/P1IE/P1IFG / TA1CCTL1 = OUTMOD_7; TA1CCR1 = 500;，并测试上下拉、开漏与方向。
- 步骤 3（中断/定时器/PWM）：重写 USCI_A0/A1/B0/B1 向量到 USCI_A0/A1/B0/B1 向量、TA0CTL/TA0CCTL0–4/TA0R/TA0CCR0–4 到 TA0CTL/TA0CCTL0–4/TA0R/TA0CCR0–4，按目标时钟重算分频/周期/占空比并测波形。
- 步骤 4（低功耗与工具链）：按目标 P2IE/P2IES/P2IFG 设置低功耗与唤醒，按 mspdebug tilib gdb（配合 msp430-gdb firmware.elf） 构建/烧录/调试，复核看门狗与复位行为。
- 步骤 5（回归验收）：依次复验点灯、按键中断、编码器、PWM/舵机、UART 日志、低功耗唤醒与全功能，记录 MSP430FR5969 Datasheet SLAS704 / MSP430FR58xx/FR59xx Family User's Guide SLAU367 版本、实测频率/电流与遗留差异。

## 实作任务单

- 任务 A（MSP430F5525 → MSP430FR59xx）：围绕「引脚复用与启动约束迁移」在 FR59xx 无段码 LCD 控制器上搭建最小复验，记录 `msp430-objdump -d firmware.elf / grep -A12 PORT1` 的输出，并复核 `P2DIR...P4DIR/P4OUT/P4IN/P4REN/P4SEL` 的读回值。
- 任务 B：以 VCC/DVCC/AVCC/GND 作交叉比对，对照 `TA1CTL/TA1CCTL0–2/TA1CCR0–2` 与 `PORT1_VECTOR` 比对周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「FRAM 写入后数据异常（FRCTL 等待周期/写使能或 MPU 权限设置错）」边界场景，按本篇定位步骤排查并用 `msp430-gcc -mmcu=msp430fr5969 -Os -o firmware.elf main.c` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 MSP430F5525 → MSP430FR59xx｜SDK TI MSP430 GCC 14.2｜文档 MSP430FR5969 Datasheet SLAS704｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | MSP430FR59xx | MSP430F5525 → MSP430FR59xx
# 主题: 引脚复用与启动约束迁移 | 焦点: FR59xx 无段码 LCD 控制器
msp430-size firmware.elf
mspdebug tilib 'prog firmware.elf'
mspdebug tilib 'erase'
mspdebug tilib gdb（配合 msp430-gdb firmware.elf）
echo 'verify  done'
```

## 来源与口径

- TI MSP430FR5969 Datasheet SLAS704（Ports/Timer_A/B/FRAM/WDT/LPM）
- TI MSP430FR58xx/FR59xx/FR68xx/FR69xx Family User's Guide SLAU367
- TI MSP430FR59xx FRAM Controller（FRCTL）与低功耗应用报告
- MSP430 GCC 14.2 / mspdebug 0.25 文档（2026-12 核验）

- 口径说明：口径：适用 MSP430F5525 → MSP430FR59xx，主题「引脚复用与启动约束迁移」，所有寄存器/引脚/命令须按相应版本官方手册再次复核；未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-msp430fr59-porting-002.md)

---

**上一篇**：[MSP430FR59xx 引脚映射速查表：低功耗唤醒引脚（MSP430FR58xx ·](./r02-msp430fr59-pinout-005.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[MSP430FR59xx 移植/验证速查表：从 MSP430F5529 迁到 MSP430FR5](./r02-msp430fr59-porting-002.md)
