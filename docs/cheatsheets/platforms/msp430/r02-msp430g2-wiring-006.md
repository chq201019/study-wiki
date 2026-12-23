---
title: "MSP430G2 LaunchPad 模块接线速查表：多模块共地与电源分配（MSP-EXP430G2ET（MSP430G2553））"
description: "MSP430G2 LaunchPad 模块接线速查表：多模块共地与电源分配；适用 MSP-EXP430G2ET（MSP430G2553） 与 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/模块接线"
  - "series/msp430g2"
  - "topic/timer"
category: "硬件速查表"
platform: "msp430"
sheet_type: "模块接线"
series: "msp430g2"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "MSP430G2 LaunchPad / MSP-EXP430G2ET（MSP430G2553） / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x"
sources:
  - "Texas Instruments MSP430G2553 Datasheet SLAS735（Ports/Timer_A/WDT/Clock/ADC）"
  - "TI MSP-EXP430G2ET LaunchPad User's Guide SLAU772"
  - "TI MSP430x2xx Family User's Guide SLAU144"
  - "TI MSP430Ware DriverLib 与 MSP430 GCC 14.2 文档"
---

# MSP430G2 LaunchPad 模块接线速查表：多模块共地与电源分配（MSP-EXP430G2ET（MSP430G2553））

> **适用型号/版本**：MSP430G2 LaunchPad（代表：MSP-EXP430G2ET（MSP430G2553））｜ **SDK/工具链**：TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：MSP-EXP430G2ET（MSP430G2553）
- 芯片/内核：16-bit RISC MSP430（冯·诺依曼，16 个寄存器）
- 存储与 SDK：MSP430G2553：16 KB Flash/512 B RAM；G2452：8 KB/256 B；G2231：2 KB/128 B；TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x
- 文档版本：MSP430G2553 Datasheet SLAS735 / MSP430G2 LaunchPad User's Guide SLAU772
- 表型/平台组：模块接线（msp430 / msp430g2）
- 核验日期：2026-12-16

## 12 个核心要点

1. **模块与平台匹配 · 多模块共地与电源分配**：MSP430G2 LaunchPad（MSP-EXP430G2ET（MSP430G2553））接「多模块共地与电源分配」模块前，先核实模块供电/逻辑电平与 1.8–3.6 V（LaunchPad 3.3 V） 一致；本篇以无源蜂鸣器（Timer_A PWM P1.6） 作为信号/控制资源示例，接线以板级原理图和本篇数据手册为准。
2. **信号与电源接线表（多模块共地与电源分配）**：模块 VCC/GND 与开发板共地，信号线接无源蜂鸣器（Timer_A PWM P1.6） 或 I2C OLED（USCI_B0：P1.6 SCL/P1.7 SDA，或软件 I2C）；以免占用启动/程序存储/USB/调试引脚；P1.7（TA0.2/UCB0SDA/UCB0SIMO/A7）、P2.0–P2.5（GPIO/PORT2 中断/晶振，按封装） 可作候选但需复核复用。
3. **多模块共地与电源分配｜GPIO 设置与驱动方式**：P1DIR/P1OUT/P1IN/P1REN/P1SEL/P1SEL2 设置方向/上下拉/开漏/推挽；P1/P2 全部支持边沿中断；LaunchPad 板载 LED1=P1.0、LED2=P1.6、按键 S1=P1.3、S2=P1.4（G2553 默认）。输入按键需上拉或下拉确定空闲电平，输出驱动 LED 串限流电阻，驱动继电器/电机务必经三极管/MOSFET/光耦。
4. **多模块共地与电源分配 / 中断与去抖接线**：中断优先级固定（高向量优先） 用于边沿/电平触发输入；机械按键/编码器需 RC 或软件去抖，中断引脚防止长线悬浮；典型中断源 TIMER0_A0_VECTOR（CCR0），ISR 中只置标志，消抖与业务放到主循环/任务。
5. **定时器/PWM 接线 · 多模块共地与电源分配**：无 Timer_B；分辨率 16-bit，频率 = 时钟 / (分频 × CCR0)；将模块控制脚接到相应定时器/PWM 通道，复核频率公式与占空比；舵机需 50 Hz 并独立 5V 供电共地，LED 调光需串联限流电阻。
6. **电平转换与保护电路（多模块共地与电源分配）**：1.8–3.6 V（LaunchPad 3.3 V）；5V 模块输入到 3.3V 引脚务必分压/电平转换；感性负载加续流二极管，长线加串联电阻/ESD 保护；大电流模块与 MCU 分开供电并单点共地，去耦电容靠近模块电源脚。
7. **多模块共地与电源分配｜低功耗与唤醒接线**：LPM3 下 ACLK 32.768 kHz 驱动 RTC/定时；需低功耗唤醒的按键/传感器接到可唤醒引脚（参考 SR（CPUOFF/OSCOFF/SCG0/SCG1/GIE）），外部上下拉阻值兼顾静态漏电；休眠前关闭模块电源或使能脚。
8. **多模块共地与电源分配 / 多模块引脚冲突规划**：低功耗唤醒按键（P1.3 中断 + LPM3） 与按键（P1.3 上拉输入 + 下降沿中断） 并使用时，列出各自占用的 GPIO/定时器/中断/I2C 地址/SPI 片选；I2C OLED（USCI_B0：P1.6 SCL/P1.7 SDA，或软件 I2C） 与无源蜂鸣器（Timer_A PWM P1.6） 不得同属一个冲突通道，必要时分时复用或扩展 IO。
9. **上电与复位行为排查 · 多模块共地与电源分配**：上电瞬间 GPIO 默认态、strapping/BOOT 引脚外部电路、继电器/舵机上电抖振都要预先评估；P2.3/P2.4（按 20-pin 封装映射） 等启动相关引脚勿接会拉偏电平的模块，复位按钮与下载自动复位电路按需隔离。
10. **调试与测量步骤（多模块共地与电源分配）**：先断开负载测 VCC/GND/信号电平，再接模块用 mspdebug rf2500 'prog firmware.elf' 校验目标与日志；必要时用示波器/逻辑分析仪看 PWM/中断波形，记录 TA0CTL（TASSEL/ID/ MC/TACLR/TAIE） 设定与实测频率。
11. **多模块共地与电源分配｜迁移与替换模块查验**：迁移到同系列相邻型号/其他平台前先查验本页寄存器与引脚差异；替换模块/开发板时复核引脚复用、电平、上拉阻值、电源电流与驱动极性，先做空载点灯/回读测试再带载。
12. **多模块共地与电源分配 / 来源与核验边界**：核验日期 2026-12-16；基于 TI MSP430Ware DriverLib 与 MSP430 GCC 14.2 文档与 Texas Instruments MSP430G2553 Datasheet SLAS735（Ports/Timer_A/WDT/Clock/ADC）；模块接线图与电气参数以模块数据手册和本页数据手册为准，超出 GPIO 绝对最大额定值的接法禁止运用。

## 对照表

| 模块/场景 | 信号/引脚选择 | 电气与设定 | 注意事项 |
| --- | --- | --- | --- |
| 低功耗唤醒按键（P1.3 中断 + LPM3） | 无源蜂鸣器（Timer_A PWM P1.6） | 上拉/限流/去抖 | MSP-EXP430G2ET（MSP430G2553）：复核引脚复用与 TIMER0_A0_VECTOR（CCR0） 边界 |
| 按键（P1.3 上拉输入 + 下降沿中断） | 无源蜂鸣器（Timer_A PWM P1.6） | PWM 通道与频率 | MSP-EXP430G2ET（MSP430G2553）：复核引脚复用与 TIMER1_A1_VECTOR 边界 |
| 旋转编码器 EC11（P1.4/P1.5 中断或 Timer_A 捕获） | 无源蜂鸣器（Timer_A PWM P1.6） | 独立供电共地 | MSP-EXP430G2ET（MSP430G2553）：查验引脚复用与 TIMER1_A0_VECTOR 边界 |
| PWM 调光 LED（P1.2/P1.6，Timer_A CCR） | 无源蜂鸣器（Timer_A PWM P1.6） | 续流/电平转换 | MSP-EXP430G2ET（MSP430G2553）：复核引脚复用与 USCIAB0RX_VECTOR 边界 |
| 舵机 SG90（Timer_A 50 Hz，P1.2） | 无源蜂鸣器（Timer_A PWM P1.6） | ADC 分压与参考 | MSP-EXP430G2ET（MSP430G2553）：比对引脚复用与 USCIAB0TX_VECTOR 边界 |

## 命令 / 代码片段

```c
/* TI MSP430 GCC 14.2 / MSP430Ware LPM · MSP430G2 LaunchPad · MSP-EXP430G2ET（MSP430G2553） · 
 * 主题: 多模块共地与电源分配 | 焦点: 无源蜂鸣器（Timer_A PWM P1.6） */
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

阅读本篇后可直接按 MSP-EXP430G2ET（MSP430G2553） 的「多模块共地与电源分配」查验清单比对无源蜂鸣器（Timer_A PWM P1.6） 与 I2C OLED（USCI_B0：P1.6 SCL/P1.7 SDA，或软件 I2C），防止把其他系列或旧版本的设置套用到本篇对象。迁移到同系列相邻型号/其他平台前先查验本篇寄存器与引脚差异；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- LPM 唤醒后 SR 未恢复或中断标志丢失。
- Timer_A 无输出（OUTMOD/CCR0 设置或 PxSEL 未设）。
- USCI 波特率不准（SMCLK/ACLK 时钟源与分频设定错）。
- 设置边界：无源蜂鸣器（Timer_A PWM P1.6） 与 I2C OLED（USCI_B0：P1.6 SCL/P1.7 SDA，或软件 I2C） 不可直接照搬其他型号的复用/时钟/中断设置，需按 MSP430G2553 Datasheet SLAS735 对照复位值与保留位。
- 版本边界：TI MSP430 GCC 14.2；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本表寄存器与引脚差异；迁移前先复核本表「多模块共地与电源分配」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项测试中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（MSP-EXP430G2ET（MSP430G2553））：围绕「多模块共地与电源分配」在无源蜂鸣器（Timer_A PWM P1.6） 上搭建最小复验，记录 `mspdebug rf2500 'erase'` 的输出，并查验 `P1DIR/P1OUT/P1IN/P1REN/P1SEL/P1SEL2` 的读回值。
- 任务 B：以 I2C OLED（USCI_B0：P1.6 SCL/P1.7 SDA，或软件 I2C） 作交叉比对，对照 `TA0CCTL0–2（OUTMOD/CAP/CCIE）` 与 `ADC10_VECTOR` 比对周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「P1IFG 未清零导致中断反复进入（ISR 中需手动清 P1IFG）」边界场景，按本页定位步骤排查并用 `msp430-objdump -d firmware.elf / grep -A12 PORT1` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 MSP-EXP430G2ET（MSP430G2553）｜SDK TI MSP430 GCC 14.2｜文档 MSP430G2553 Datasheet SLAS735｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | MSP430G2 LaunchPad | MSP-EXP430G2ET（MSP430G2553）
# 主题: 多模块共地与电源分配 | 焦点: 无源蜂鸣器（Timer_A PWM P1.6）
msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c
msp430-objcopy -O ihex firmware.elf firmware.hex
msp430-size firmware.elf
mspdebug rf2500 'prog firmware.elf'
echo 'verify  done'
```

## 来源与口径

- Texas Instruments MSP430G2553 Datasheet SLAS735（Ports/Timer_A/WDT/Clock/ADC）
- TI MSP-EXP430G2ET LaunchPad User's Guide SLAU772
- TI MSP430x2xx Family User's Guide SLAU144
- TI MSP430Ware DriverLib 与 MSP430 GCC 14.2 文档

- 口径说明：本篇围绕「多模块共地与电源分配」整理，焦点无源蜂鸣器（Timer_A PWM P1.6）；引脚/寄存器/电气/命令/API 以 2026-12-16 核验的官方手册为基线，实板测量仅作本板按照。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-msp430g2-wiring-007.md)

---

**上一篇**：[MSP430G2 LaunchPad 模块接线速查表：中断按键与低功耗唤醒（MSP430G295](./r02-msp430g2-wiring-005.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[MSP430G2 LaunchPad 模块接线速查表：电平转换 3.3V/5V 模块（MSP43](./r02-msp430g2-wiring-007.md)
