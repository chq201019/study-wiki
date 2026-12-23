---
title: "MSP430 工具与低功耗移植/验证速查表：从 MSP430F5525 迁到 MSP430 工具与低功耗——调试引脚与烧录接口迁移（MSP430F5525 → MSP430 工具与低功耗）"
description: "MSP430 工具与低功耗移植/验证速查表：调试引脚与烧录接口迁移；适用 MSP430F5525 → MSP430 工具与低功耗与 TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/移植/验证"
  - "series/msp430-tools"
  - "topic/pwm"
category: "硬件速查表"
platform: "msp430"
sheet_type: "移植/验证"
series: "msp430-tools"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "MSP430 工具与低功耗 / MSP430F5525 → MSP430 工具与低功耗 / TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace"
sources:
  - "TI MSP430 GCC 14.2 与 mspdebug 0.25 User's Guide"
  - "TI MSP-FET / eZ-FET Debug Probe User's Guide SLAU647 与 EnergyTrace 说明"
  - "TI MSP430Ware DriverLib API 文档"
  - "TI MSP430 Programming With Bootstrap Loader (BSL) SLAU319（2026-12 核验）"
---

# MSP430 工具与低功耗移植/验证速查表：从 MSP430F5525 迁到 MSP430 工具与低功耗——调试引脚与烧录接口迁移（MSP430F5525 → MSP430 工具与低功耗）

> **适用型号/版本**：MSP430 工具与低功耗（代表：MSP430F5525 → MSP430 工具与低功耗）｜ **SDK/工具链**：TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：MSP430F5525 → MSP430 工具与低功耗
- 芯片/内核：MSP430 全系列（G2/F552x/F6xx/FR59xx）
- 存储与 SDK：按目标芯片 Flash/FRAM/SRAM；TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace
- 文档版本：TI MSP430 GCC 14.2 与 mspdebug 0.25 文档 / MSP-FET User's Guide SLAU647 / MSP430Ware
- 表型/平台组：移植/复验（msp430 / msp430-tools）
- 核验日期：2026-12-16

## 12 个核心要点

1. **从 MSP430F5525 平台迁到 MSP430 工具与低功耗平台 / 迁移范围与版本基线**：目标为 MSP430 工具与低功耗（MSP430F5525 → MSP430 工具与低功耗），目标 SDK 为 TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25；源平台为 MSP430F5525（TI MSP430 GCC 14.2）。本篇围绕「调试引脚与烧录接口迁移」给出差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **核心差异总览 · 从 MSP430F5525 平台迁到 MSP430 工具与低功耗平台**：源 GPIO 模型 P7MAP0–P7MAP7；目标 GPIO 模型 P1/P2 中断引脚用于低功耗唤醒；源中断：固定优先级 + GIE；目标中断：工具链调试中断需正确加载符号与向量表：msp430-gdb/mspdebug 可断点在 ISR。重点标记不能直接映射的引脚、寄存器与 API。
3. **引脚/封装/电气查验（从 MSP430F5525 平台迁到 MSP430 工具与低功耗平台）**：源引脚条件 XTAL1/XTAL2，电平 1.8–3.6 V；目标引脚条件 FR5969 LaunchPad 排针，电平目标板 1.8–3.6 V；调试器 VCC 检测需与目标电平匹配。先建立引脚对照表并查验启动/调试/复用/驱动能力，必要时加电平转换。
4. **从 MSP430F5525 平台迁到 MSP430 工具与低功耗平台｜GPIO 初始化改写**：把源侧 __bis_SR_register(LPM3_bits | GIE); 改写为目标侧 TA0CTL = TASSEL_1 | MC_1 | TACLR;（ACLK），并且按 P1/P2 中断引脚用于低功耗唤醒设定方向/上下拉/复用；目标侧 MSP430 工具链核心是 SBW（2-wire Spy-Bi-Wire）与 EnergyTrace 功耗测量：SBW 需共地、RST/NMI 与 TEST 正确连接、目标板独立/正确供电
5. **从 MSP430F5525 平台迁到 MSP430 工具与低功耗平台 / 中断与回调改写**：源使用 ADC12_VECTOR，目标使用 WDT_VECTOR；重写中断使能、边沿触发、端口选择、标志清除与 ISR 注册；中断优先级/向量名/回调上下文差异逐项比对。
6. **定时器/PWM/时钟改写 · 从 MSP430F5525 平台迁到 MSP430 工具与低功耗平台**：源定时器 WDT；目标定时器定时器功耗与精度：ACLK 由 32.768 kHz 晶振驱动，Timer_A/B 可在 LPM3 计数；将源寄存器 TB0EX0 与目标 UCSCTL0–12（5xx/6xx） 对照，按目标时钟源重算分频/周期/比较值并复核 PWM 极性。
7. **低功耗/看门狗改写（从 MSP430F5525 平台迁到 MSP430 工具与低功耗平台）**：源低功耗 Active / LPM0–LPM4（5xx 系列）；目标低功耗进入方式 __bis_SR_register(LPMx_bits | GIE)；重写唤醒源、时钟门控与状态保存，查验看门狗超时/喂狗与复位行为，测量各模式电流。
8. **从 MSP430F5525 平台迁到 MSP430 工具与低功耗平台｜工具链/构建改写**：目标构建命令 msp430-size firmware.elf；烧录/调试按目标文档版本与调试接口设置；源工具链命令（如 mspdebug tilib 'prog firmware.elf'）不得直接复用，更新启动文件/链接脚本/板级设置。
9. **从 MSP430F5525 平台迁到 MSP430 工具与低功耗平台 / 5 步迁移法（要点版）**：① 引脚/电源/电平比对；② GPIO 与复用重写；③ 中断/定时器/PWM 重写；④ 低功耗/看门狗/工具链适配；⑤ 最小系统到全功能的回归测试与记录；相应下方 5 步清单逐项打勾。
10. **测试用例与回归 · 从 MSP430F5525 平台迁到 MSP430 工具与低功耗平台**：点灯/按键中断/编码器/PWM 示波器/串口日志/低功耗唤醒逐项测试；对比迁移前后频率、占空比、响应延迟与电流；保留 mspdebug rf2500 'prog firmware.elf' 的构建与烧录记录。
11. **易错边界与回滚（从 MSP430F5525 平台迁到 MSP430 工具与低功耗平台）**：禁止直接照搬源寄存器定义；注意启动/BOOT/调试引脚复用、中断标志清除、时钟未使能、电平不兼容、看门狗复位；保留源工程与引脚表，出现回归可回滚比对。
12. **从 MSP430F5525 平台迁到 MSP430 工具与低功耗平台｜来源与核验**：核验日期 2026-12-16；源平台基于 TI MSP430F552x Datasheet SLAS590 系列（Ports/Timer_A/B/UCS/PMM/USB）；目标平台基于 TI MSP430 Programming With Bootstrap Loader (BSL) SLAU319（2026-12 核验） 与 TI MSP430 GCC 14.2 与 mspdebug 0.25 User's Guide；迁移结果须在目标实板复测，未核验参数不得签核。

## 对照表

| 迁移维度 | 源平台做法/寄存器 | 目标平台做法/寄存器 | 迁移动作 |
| --- | --- | --- | --- |
| GPIO 引脚/复用 | P7MAP0–P7MAP7 | P1/P2 中断引脚用于低功耗唤醒 | 按调试引脚与烧录接口迁移改写并回归测试；目标 MSP430 工具与低功耗 |
| 中断与回调 | ADC12_VECTOR | WDT_VECTOR | 按调试引脚与烧录接口迁移改写并回归复验；目标 MSP430 工具与低功耗 |
| 定时器/PWM | TB0EX0 | UCSCTL0–12（5xx/6xx） | 按调试引脚与烧录接口迁移改写并回归复验；目标 MSP430 工具与低功耗 |
| 低功耗/唤醒 | P1IE/P1IES/P1IFG | WDTCTL | 按调试引脚与烧录接口迁移改写并回归测试；目标 MSP430 工具与低功耗 |
| 工具链/烧录 | mspdebug tilib 'prog firmware.elf' | msp430-size firmware.elf | 按调试引脚与烧录接口迁移改写并回归测试；目标 MSP430 工具与低功耗 |

## 命令 / 代码片段

```c
/* TI MSP430 GCC 14.2 / MSP430Ware LPM · MSP430 工具与低功耗 · MSP430F5525 → MSP430 工具与低功耗 · 
 * 主题: 调试引脚与烧录接口迁移 | 焦点: SBW RST/NMI（SBWTDIO） */
#include <msp430.h>
void r02_lowpower(void) {
    P1DIR |= BIT0; P1OUT &= ~BIT0;
    P1REN |= BIT1; P1OUT |= BIT1;
    P1IE |= BIT1; P1IES |= BIT1; P1IFG &= ~BIT1;
    PMMCTL0_H = PMMPW_H;               /* 5xx/6xx 系列需解锁 PMM */
    __bis_SR_register(LPM3_bits | GIE);
}
```

## 使用与核验建议

围绕 MSP430 工具与低功耗的「调试引脚与烧录接口迁移」，先在实板或仿真中测试 SBW RST/NMI（SBWTDIO），再对照 4-wire JTAG TDO/TDI/TMS/TCK（部分型号） 与下方表格完成设置复核。推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- EnergyTrace 电流异常偏高（调试器连接/跳线帽未断开/未用 GPIO 悬空）。
- LPM3 唤醒周期不准（ACLK 晶振未起振或 Timer 时钟源选为 SMCLK）。
- msp430-gcc: error: device not supported（-mmcu 型号拼写）。
- 复现边界：的结论以 TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 MSP430F5525 平台迁到 MSP430 工具与低功耗平台（5 步）

- 步骤 1（引脚与电气）：查验 MSP430F5525 与 MSP430 工具与低功耗的引脚功能、封装/排针、电平与驱动能力，建立引脚对照表，标出 SBW RST/NMI（SBWTDIO） 的目标引脚。
- 步骤 2（GPIO 与复用）：把源侧 P7MAP0–P7MAP7 / __bis_SR_register(LPM3_bits | GIE); 改为目标侧 P1/P2 中断引脚用于低功耗唤醒 / TA0CTL = TASSEL_1 | MC_1 | TACLR;（ACLK），并测试上下拉、开漏与方向。
- 步骤 3（中断/定时器/PWM）：重写 ADC12_VECTOR 到 WDT_VECTOR、TB0EX0 到 UCSCTL0–12（5xx/6xx），按目标时钟重算分频/周期/占空比并测波形。
- 步骤 4（低功耗与工具链）：按目标 WDTCTL 设置低功耗与唤醒，按 msp430-size firmware.elf 构建/烧录/调试，比对看门狗与复位行为。
- 步骤 5（回归验收）：依次复验点灯、按键中断、编码器、PWM/舵机、UART 日志、低功耗唤醒与全功能，记录 TI MSP430 GCC 14.2 与 mspdebug 0.25 文档 / MSP-FET User's Guide SLAU647 / MSP430Ware 版本、实测频率/电流与遗留差异。

## 实作任务单

- 任务 A（MSP430F5525 → MSP430 工具与低功耗）：围绕「调试引脚与烧录接口迁移」在 SBW RST/NMI（SBWTDIO） 上搭建最小测试，记录 `msp430-objcopy -O ihex firmware.elf firmware.hex` 的输出，并复核 `SBW：RST/NMI（SBWTDIO）、TEST（SBWTCK）` 的读回值。
- 任务 B：以 4-wire JTAG TDO/TDI/TMS/TCK（部分型号） 作交叉查验，对照 `BCSCTL1–3/DCOCTL（G2）` 与 `TIMERB0_VECTOR` 查验周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「mspdebug: RF2500 not found（G2 LaunchPad 需 rf2500 驱动/跳线帽）」边界场景，按本页定位步骤排查并用 `mspdebug rf2500 'prog firmware.elf'` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 MSP430F5525 → MSP430 工具与低功耗｜SDK TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25｜文档 TI MSP430 GCC 14.2 与 mspdebug 0.25 文档｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | MSP430 工具与低功耗 | MSP430F5525 → MSP430 工具与低功耗
# 主题: 调试引脚与烧录接口迁移 | 焦点: SBW RST/NMI（SBWTDIO）
mspdebug tilib gdb（配合 msp430-gdb firmware.elf）
msp430-objdump -d firmware.elf | grep -A12 PORT1
mspdebug rf2500 'md 0x0200 16'（读内存）
CCS EnergyTrace 测量电流/能量（GUI）
echo 'verify  done'
```

## 来源与口径

- TI MSP430 GCC 14.2 与 mspdebug 0.25 User's Guide
- TI MSP-FET / eZ-FET Debug Probe User's Guide SLAU647 与 EnergyTrace 说明
- TI MSP430Ware DriverLib API 文档
- TI MSP430 Programming With Bootstrap Loader (BSL) SLAU319（2026-12 核验）

- 口径说明：本篇围绕「调试引脚与烧录接口迁移」整理，焦点 SBW RST/NMI（SBWTDIO）；引脚/寄存器/电气/命令/API 以 2026-12-16 核验的官方手册为基线，实板测量仅作本板按照。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-msp430-tools-porting-001.md)

---

**上一篇**：[MSP430 工具与低功耗移植/验证速查表：从 ATmega328P 迁到 MSP430 工具](./r02-msp430-tools-porting-002.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[MSP430 工具与低功耗工具链命令速查表：CMake/Kconfig 配置（MSP430 G](./r02-msp430-tools-toolchain-001.md)
