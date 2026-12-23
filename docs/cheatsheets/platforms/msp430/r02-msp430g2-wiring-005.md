---
title: "MSP430G2 LaunchPad 模块接线速查表：中断按键与低功耗唤醒（MSP430G2955）"
description: "MSP430G2 LaunchPad 模块接线速查表：中断按键与低功耗唤醒；适用 MSP430G2955 与 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/模块接线"
  - "series/msp430g2"
  - "topic/interrupt"
category: "硬件速查表"
platform: "msp430"
sheet_type: "模块接线"
series: "msp430g2"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "MSP430G2 LaunchPad / MSP430G2955 / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x"
sources:
  - "Texas Instruments MSP430G2553 Datasheet SLAS735（Ports/Timer_A/WDT/Clock/ADC）"
  - "TI MSP-EXP430G2ET LaunchPad User's Guide SLAU772"
  - "TI MSP430x2xx Family User's Guide SLAU144"
  - "TI MSP430Ware DriverLib 与 MSP430 GCC 14.2 文档"
---

# MSP430G2 LaunchPad 模块接线速查表：中断按键与低功耗唤醒（MSP430G2955）

> **适用型号/版本**：MSP430G2 LaunchPad（代表：MSP430G2955）｜ **SDK/工具链**：TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：MSP430G2955
- 芯片/内核：16-bit RISC MSP430（冯·诺依曼，16 个寄存器）
- 存储与 SDK：MSP430G2553：16 KB Flash/512 B RAM；G2452：8 KB/256 B；G2231：2 KB/128 B；TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x
- 文档版本：MSP430G2553 Datasheet SLAS735 / MSP430G2 LaunchPad User's Guide SLAU772
- 表型/平台组：模块接线（msp430 / msp430g2）
- 核验日期：2026-12-16

## 12 个核心要点

1. **模块与平台匹配（中断按键与低功耗唤醒）**：MSP430G2 LaunchPad（MSP430G2955）接「中断按键与低功耗唤醒」模块前，先校验模块供电/逻辑电平与 1.8–3.6 V（LaunchPad 3.3 V） 一致；本篇以超声波 HC-SR04（P1.1/P1.2，注意 5V 分压） 作为信号/控制资源示例，接线以板级原理图和本篇数据手册为准。
2. **中断按键与低功耗唤醒｜信号与电源接线表**：模块 VCC/GND 与开发板共地，信号线接超声波 HC-SR04（P1.1/P1.2，注意 5V 分压） 或低功耗唤醒按键（P1.3 中断 + LPM3）；防止占用启动/程序存储/USB/调试引脚；P1.2（TA0.1/UCA0TXD/A2）、P1.3（按键 S2/TA0.2/A3/PORT1 中断） 可作候选但需查验复用。
3. **中断按键与低功耗唤醒 / GPIO 设定与驱动方式**：P2DIR/P2OUT/P2IN/P2REN/P2SEL/P2SEL2 设定方向/上下拉/开漏/推挽；MSP430G2 用 PxDIR/PxOUT/PxIN/PxREN 设定方向/输出/输入/上拉（PxREN=1 且 PxOUT=1 为上拉，PxOUT=0 为下拉）；PxSEL/PxSEL2 选择外设复用（Timer/UART/SPI/I2C/ADC）。输入按键需上拉或下拉确定空闲电平，输出驱动 LED 串限流电阻，驱动继电器/电机务必经三极管/MOSFET/光耦。
4. **中断与去抖接线 · 中断按键与低功耗唤醒**：全局 GIE 用于边沿/电平触发输入；机械按键/编码器需 RC 或软件去抖，中断引脚以免长线悬浮；典型中断源 ADC10_VECTOR，ISR 中只置标志，消抖与业务放到主循环/任务。
5. **定时器/PWM 接线（中断按键与低功耗唤醒）**：WDT（看门狗/间隔定时器）；Timer0_A3/Timer1_A3 可输出 PWM：每个 CCR 支持 OUTMOD_7（Reset/Set）或 OUTMOD_3（Set/Reset），输出到相应 TAx.y 引脚（G2553 引脚复用：TA0.0/TA0.1/TA0.2 输出引脚以 DS 的 Timer_A 表为准，P1.2/P1.6 常作 LaunchPad PWM 演示）；将模块控制脚接到相应定时器/PWM 通道，复核频率公式与占空比；舵机需 50 Hz 并独立 5V 供电共地，LED 调光需串联限流电阻。
6. **中断按键与低功耗唤醒｜电平转换与保护电路**：1.8–3.6 V（LaunchPad 3.3 V）；5V 模块输入到 3.3V 引脚务必分压/电平转换；感性负载加续流二极管，长线加串联电阻/ESD 保护；大电流模块与 MCU 分开供电并单点共地，去耦电容靠近模块电源脚。
7. **中断按键与低功耗唤醒 / 低功耗与唤醒接线**：P1/P2 中断、Timer、WDT 可唤醒；须低功耗唤醒的按键/传感器接到可唤醒引脚（参考 DCOCTL），外部上下拉阻值兼顾静态漏电；休眠前关闭模块电源或使能脚。
8. **多模块引脚冲突规划 · 中断按键与低功耗唤醒**：无源蜂鸣器（Timer_A PWM P1.6） 与继电器模块（P1.7 推挽/三极管） 并且运用时，列出各自占用的 GPIO/定时器/中断/I2C 地址/SPI 片选；低功耗唤醒按键（P1.3 中断 + LPM3） 与超声波 HC-SR04（P1.1/P1.2，注意 5V 分压） 不得同属一个冲突通道，必要时分时复用或扩展 IO。
9. **上电与复位行为查验（中断按键与低功耗唤醒）**：上电瞬间 GPIO 默认态、strapping/BOOT 引脚外部电路、继电器/舵机上电抖振都要预先评估；P1.4（按键 S1/UCA0RXD/UCA0SOMI/A4） 等启动相关引脚切勿接会拉偏电平的模块，复位按钮与下载自动复位电路按需隔离。
10. **中断按键与低功耗唤醒｜调试与测量步骤**：先断开负载测 VCC/GND/信号电平，再接模块用 msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c 核实目标与日志；必要时用示波器/逻辑分析仪看 PWM/中断波形，记录 TA0R 设定与实测频率。
11. **中断按键与低功耗唤醒 / 迁移与替换模块复核**：迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；替换模块/开发板时复核引脚复用、电平、上拉阻值、电源电流与驱动极性，先做空载点灯/回读测试再带载。
12. **来源与核验边界 · 中断按键与低功耗唤醒**：核验日期 2026-12-16；依据 Texas Instruments MSP430G2553 Datasheet SLAS735（Ports/Timer_A/WDT/Clock/ADC） 与 TI MSP-EXP430G2ET LaunchPad User's Guide SLAU772；模块接线图与电气参数以模块数据手册和本篇数据手册为准，超出 GPIO 绝对最大额定值的接法禁止使用。

## 对照表

| 模块/场景 | 信号/引脚选择 | 电气与设置 | 注意事项 |
| --- | --- | --- | --- |
| 无源蜂鸣器（Timer_A PWM P1.6） | 超声波 HC-SR04（P1.1/P1.2，注意 5V 分压） | 上拉/限流/去抖 | MSP430G2955：比对引脚复用与 ADC10_VECTOR 边界 |
| 继电器模块（P1.7 推挽/三极管） | 超声波 HC-SR04（P1.1/P1.2，注意 5V 分压） | PWM 通道与频率 | MSP430G2955：比对引脚复用与 WDT_VECTOR 边界 |
| I2C OLED（USCI_B0：P1.6 SCL/P1.7 SDA，或软件 I2C） | 超声波 HC-SR04（P1.1/P1.2，注意 5V 分压） | 独立供电共地 | MSP430G2955：查验引脚复用与 PORT1_VECTOR 边界 |
| SPI 移位寄存器（USCI_B0 P1.5/P1.6/P1.7） | 超声波 HC-SR04（P1.1/P1.2，注意 5V 分压） | 续流/电平转换 | MSP430G2955：比对引脚复用与 PORT2_VECTOR 边界 |
| 串口调试（USCI_A0 P1.1 TX/P1.2 RX 或 P1.4/P1.5） | 超声波 HC-SR04（P1.1/P1.2，注意 5V 分压） | ADC 分压与参考 | MSP430G2955：复核引脚复用与 TIMER0_A1_VECTOR（CCR1/2/TAIFG） 边界 |

## 命令 / 代码片段

```c
/* TI MSP430 GCC 14.2 / MSP430Ware INT · MSP430G2 LaunchPad · MSP430G2955 · 
 * 主题: 中断按键与低功耗唤醒 | 焦点: 超声波 HC-SR04（P1.1/P1.2，注意 5V 分压） */
#include <msp430.h>
#pragma vector=PORT1_VECTOR
__interrupt void Port_1(void) {
    P1OUT ^= BIT0;
    P1IFG &= ~BIT4;
}
void r02_exti_init(void) {
    P1DIR |= BIT0; P1REN |= BIT4;
    P1OUT |= BIT4; P1IES |= BIT4;
    P1IE |= BIT4; P1IFG &= ~BIT4;
}
```

## 使用与核验建议

处理 MSP430G2 LaunchPad（MSP430G2955）的「中断按键与低功耗唤醒」时，把超声波 HC-SR04（P1.1/P1.2，注意 5V 分压） 作为入口、低功耗唤醒按键（P1.3 中断 + LPM3） 作为交叉查验项，按对照表与代码片段做最小复验。迁移到同系列相邻型号/其他平台前先查验本篇寄存器与引脚差异；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- DCO 频率偏差大（未使用 CALDCO/CALBC1 校准值）。
- LPM 唤醒后 SR 未恢复或中断标志丢失。
- Timer_A 无输出（OUTMOD/CCR0 设定或 PxSEL 未设）。
- 电气边界：1.8–3.6 V（LaunchPad 3.3 V），焦点超声波 HC-SR04（P1.1/P1.2，注意 5V 分压） 的驱动能力/上下拉/耐压按本篇数据手册查验，实板异常先断开负载量测。
- 版本边界：TI MSP430 GCC 14.2；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本表寄存器与引脚差异；迁移前先复核本表「中断按键与低功耗唤醒」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项测试中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（MSP430G2955）：围绕「中断按键与低功耗唤醒」在超声波 HC-SR04（P1.1/P1.2，注意 5V 分压） 上搭建最小测试，记录 `msp430-objcopy -O ihex firmware.elf firmware.hex` 的输出，并比对 `P2DIR/P2OUT/P2IN/P2REN/P2SEL/P2SEL2` 的读回值。
- 任务 B：以低功耗唤醒按键（P1.3 中断 + LPM3） 作交叉查验，对照 `TA0CCR0–2` 与 `TIMER0_A0_VECTOR（CCR0）` 查验周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「SBW 接线错误（RST/NMI 与 TEST 接反或未接）」边界场景，按本篇定位步骤排查并用 `mspdebug rf2500 'prog firmware.elf'` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 MSP430G2955｜SDK TI MSP430 GCC 14.2｜文档 MSP430G2553 Datasheet SLAS735｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | MSP430G2 LaunchPad | MSP430G2955
# 主题: 中断按键与低功耗唤醒 | 焦点: 超声波 HC-SR04（P1.1/P1.2，注意 5V 分压）
mspdebug rf2500 gdb（配合 msp430-gdb firmware.elf）
msp430-objdump -d firmware.elf | grep -A12 PORT1
mspdebug tilib 'prog firmware.elf'（MSP-FET）
msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c
echo 'verify  done'
```

## 来源与口径

- Texas Instruments MSP430G2553 Datasheet SLAS735（Ports/Timer_A/WDT/Clock/ADC）
- TI MSP-EXP430G2ET LaunchPad User's Guide SLAU772
- TI MSP430x2xx Family User's Guide SLAU144
- TI MSP430Ware DriverLib 与 MSP430 GCC 14.2 文档

- 口径说明：核验口径：MSP430G2 LaunchPad 的超声波 HC-SR04（P1.1/P1.2，注意 5V 分压） 与低功耗唤醒按键（P1.3 中断 + LPM3） 相关数据来自 MSP430G2553 Datasheet SLAS735 / TI MSP430 GCC 14.2（2026-12-16 核验）；实板结果与手册冲突时以官方手册与实测条件复核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-msp430g2-wiring-006.md)

---

**上一篇**：[MSP430G2 LaunchPad 模块接线速查表：旋转编码器 + 定时器正交解码（MSP43](./r02-msp430g2-wiring-004.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[MSP430G2 LaunchPad 模块接线速查表：多模块共地与电源分配（MSP-EXP430](./r02-msp430g2-wiring-006.md)
