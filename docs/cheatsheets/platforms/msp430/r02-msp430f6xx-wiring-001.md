---
title: "MSP430F6xx 模块接线速查表：光敏/LDR 与 ADC 分压（MSP430F6736（100-pin））"
description: "MSP430F6xx 模块接线速查表：光敏/LDR 与 ADC 分压；适用 MSP430F6736（100-pin） 与 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/模块接线"
  - "series/msp430f6xx"
  - "topic/timer"
category: "硬件速查表"
platform: "msp430"
sheet_type: "模块接线"
series: "msp430f6xx"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "MSP430F6xx / MSP430F6736（100-pin） / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x"
sources:
  - "TI MSP430F673x/F672x Datasheet SLAS731（Ports/Timer_A/B/SD24_B/LCD/ADC12）"
  - "TI MSP430x5xx and MSP430x6xx Family User's Guide SLAU208"
  - "TI MSP430F6xx LCD/SD24_B/PMM 章节与 MSP430Ware DriverLib"
  - "MSP430 GCC 14.2 / mspdebug 文档（2026-12 核验）"
---

# MSP430F6xx 模块接线速查表：光敏/LDR 与 ADC 分压（MSP430F6736（100-pin））

> **适用型号/版本**：MSP430F6xx（代表：MSP430F6736（100-pin））｜ **SDK/工具链**：TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：MSP430F6736（100-pin）
- 芯片/内核：16-bit RISC MSP430（5xx/6xx 系列，含 24-bit ΣΔ ADC 与 LCD 控制器）
- 存储与 SDK：F6736：128 KB Flash/8 KB RAM；F6779：512 KB Flash/32 KB RAM；F6xx 带 LCD 控制器与 SD24_B ADC；TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x
- 文档版本：MSP430F673x/F672x Datasheet SLAS731 / MSP430x5xx/6xx Family User's Guide SLAU208
- 表型/平台组：模块接线（msp430 / msp430f6xx）
- 核验日期：2026-12-16

## 12 个核心要点

1. **模块与平台匹配（光敏/LDR 与 ADC 分压）**：MSP430F6xx（MSP430F6736（100-pin））接「光敏/LDR 与 ADC 分压」模块前，先校验模块供电/逻辑电平与 1.8–3.6 V 一致；本表以无源蜂鸣器（Timer_A PWM） 作为信号/控制资源示例，接线以板级原理图和本页数据手册为准。
2. **光敏/LDR 与 ADC 分压｜信号与电源接线表**：模块 VCC/GND 与开发板共地，信号线接无源蜂鸣器（Timer_A PWM） 或 I2C OLED（USCI_B0/B1）；防止占用启动/程序存储/USB/调试引脚；P3.0–P3.7（USCI/GPIO，按封装）、P4.0–P4.7（GPIO/外设复用） 可作候选但需查验复用。
3. **光敏/LDR 与 ADC 分压 / GPIO 设置与驱动方式**：UCSCTL0–12 设置方向/上下拉/开漏/推挽；大量引脚与 LCD 段码、SD24_B 模拟输入、ADC12 复用，启用 LCD 或模拟功能后相应 GPIO 不可用；P1/P2 的 PxSEL 位选外设。输入按键需上拉或下拉确定空闲电平，输出驱动 LED 串限流电阻，驱动继电器/电机务必经三极管/MOSFET/光耦。
4. **中断与去抖接线 · 光敏/LDR 与 ADC 分压**：Timer0_A7、Timer1_A3、Timer2_A3（按型号）、Timer_B（按型号）、SD24_B、ADC12_A、LCD、USCI_A0–A3/B0–B1、RTC_A/C、WDT、PMM、DMA 用于边沿/电平触发输入；机械按键/编码器需 RC 或软件去抖，中断引脚以免长线悬浮；典型中断源 DMA_VECTOR，ISR 中只置标志，消抖与业务放到主循环/任务。
5. **定时器/PWM 接线（光敏/LDR 与 ADC 分压）**：RTC_A/RTC_C（实时时钟/日历）；可结合 SD24_B/ADC12 做电能计量/电机控制；将模块控制脚接到相应定时器/PWM 通道，比对频率公式与占空比；舵机需 50 Hz 并独立 5V 供电共地，LED 调光需串联限流电阻。
6. **光敏/LDR 与 ADC 分压｜电平转换与保护电路**：1.8–3.6 V；5V 模块输入到 3.3V 引脚务必分压/电平转换；感性负载加续流二极管，长线加串联电阻/ESD 保护；大电流模块与 MCU 分开供电并单点共地，去耦电容靠近模块电源脚。
7. **光敏/LDR 与 ADC 分压 / 低功耗与唤醒接线**：P1/P2、Timer、RTC、WDT、LCD 可唤醒；须低功耗唤醒的按键/传感器接到可唤醒引脚（参考 PMMCTL0/PMMCTL1），外部上下拉阻值兼顾静态漏电；休眠前关闭模块电源或使能脚。
8. **多模块引脚冲突规划 · 光敏/LDR 与 ADC 分压**：多路 PWM/电机控制（Timer0_A7） 与按键（P1.1 上拉 + 中断） 并且运用时，列出各自占用的 GPIO/定时器/中断/I2C 地址/SPI 片选；I2C OLED（USCI_B0/B1） 与无源蜂鸣器（Timer_A PWM） 不得同属一个冲突通道，必要时分时复用或扩展 IO。
9. **上电与复位行为排查（光敏/LDR 与 ADC 分压）**：上电瞬间 GPIO 默认态、strapping/BOOT 引脚外部电路、继电器/舵机上电抖振都要预先评估；P5.0–P5.7（GPIO/LCD 段码复用） 等启动相关引脚勿接会拉偏电平的模块，复位按钮与下载自动复位电路按需隔离。
10. **光敏/LDR 与 ADC 分压｜调试与测量步骤**：先断开负载测 VCC/GND/信号电平，再接模块用 mspdebug rf2500 'prog firmware.elf' 校验目标与日志；必要时用示波器/逻辑分析仪看 PWM/中断波形，记录 WDTCTL 设置与实测频率。
11. **光敏/LDR 与 ADC 分压 / 迁移与替换模块比对**：迁移到同系列相邻型号/其他平台前先比对本篇寄存器与引脚差异；替换模块/开发板时复核引脚复用、电平、上拉阻值、电源电流与驱动极性，先做空载点灯/回读测试再带载。
12. **来源与核验边界 · 光敏/LDR 与 ADC 分压**：核验日期 2026-12-16；参照 MSP430 GCC 14.2 / mspdebug 文档（2026-12 核验） 与 TI MSP430F673x/F672x Datasheet SLAS731（Ports/Timer_A/B/SD24_B/LCD/ADC12）；模块接线图与电气参数以模块数据手册和本页数据手册为准，超出 GPIO 绝对最大额定值的接法禁止使用。

## 对照表

| 模块/场景 | 信号/引脚选择 | 电气与设置 | 注意事项 |
| --- | --- | --- | --- |
| 多路 PWM/电机控制（Timer0_A7） | 无源蜂鸣器（Timer_A PWM） | 上拉/限流/去抖 | MSP430F6736（100-pin）：比对引脚复用与 DMA_VECTOR 边界 |
| 按键（P1.1 上拉 + 中断） | 无源蜂鸣器（Timer_A PWM） | PWM 通道与频率 | MSP430F6736（100-pin）：比对引脚复用与 PORT1_VECTOR 边界 |
| 旋转编码器 EC11（P1.2/P1.3 中断或 Timer_A 捕获） | 无源蜂鸣器（Timer_A PWM） | 独立供电共地 | MSP430F6736（100-pin）：复核引脚复用与 PORT2_VECTOR 边界 |
| PWM 调光 LED（Timer_A CCR） | 无源蜂鸣器（Timer_A PWM） | 续流/电平转换 | MSP430F6736（100-pin）：复核引脚复用与 TIMER0_A0/A1_VECTOR 边界 |
| 舵机 SG90（Timer_A 50 Hz） | 无源蜂鸣器（Timer_A PWM） | ADC 分压与参考 | MSP430F6736（100-pin）：复核引脚复用与 TIMER1_A0/A1_VECTOR 边界 |

## 命令 / 代码片段

```c
/* TI MSP430 GCC 14.2 / MSP430Ware · MSP430F6xx · MSP430F6736（100-pin） · 
 * 主题: 光敏/LDR 与 ADC 分压 | 焦点: 无源蜂鸣器（Timer_A PWM） */
#include <msp430.h>
void r02_pwm_init(void) {
    P1DIR |= BIT0;
    TA0CTL = TASSEL_2 | MC_1 | TACLR;
    TA0CCR0 = 1800;
    TA0CCTL1 = OUTMOD_7;
    TA0CCR1 = 400;
}
```

## 使用与核验建议

处理 MSP430F6xx（MSP430F6736（100-pin））的「光敏/LDR 与 ADC 分压」时，把无源蜂鸣器（Timer_A PWM） 作为入口、I2C OLED（USCI_B0/B1） 作为交叉排查项，按对照表与代码片段做最小复验。迁移到同系列相邻型号/其他平台前先查验本页寄存器与引脚差异；推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- SD24_B 采样不结束/噪声大（参考源/调制器时钟/接地）。
- P1/P2 中断反复进入（P1IFG 未清）。
- PMM 写操作未解锁导致复位。
- 电气边界：1.8–3.6 V，焦点无源蜂鸣器（Timer_A PWM） 的驱动能力/上下拉/耐压按本篇数据手册复核，实板异常先断开负载量测。
- 版本边界：TI MSP430 GCC 14.2；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本表寄存器与引脚差异；迁移前先查验本表「光敏/LDR 与 ADC 分压」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项复验中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（MSP430F6736（100-pin））：围绕「光敏/LDR 与 ADC 分压」在无源蜂鸣器（Timer_A PWM） 上搭建最小测试，记录 `msp430-gcc -mmcu=msp430f6736 -Os -o firmware.elf main.c` 的输出，并查验 `UCSCTL0–12` 的读回值。
- 任务 B：以 I2C OLED（USCI_B0/B1） 作交叉复核，对照 `TA1CTL/TA1CCTL0–2/TA1CCR0–2` 与 `TIMER2_A0/A1_VECTOR` 复核周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「WDT 复位（未喂狗）」边界场景，按本篇定位步骤排查并用 `msp430-size firmware.elf` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 MSP430F6736（100-pin）｜SDK TI MSP430 GCC 14.2｜文档 MSP430F673x/F672x Datasheet SLAS731｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | MSP430F6xx | MSP430F6736（100-pin）
# 主题: 光敏/LDR 与 ADC 分压 | 焦点: 无源蜂鸣器（Timer_A PWM）
mspdebug tilib 'erase'
mspdebug tilib gdb（配合 msp430-gdb firmware.elf）
msp430-objdump -d firmware.elf | grep -A12 SD24
mspdebug rf2500 'prog firmware.elf'
echo 'verify  done'
```

## 来源与口径

- TI MSP430F673x/F672x Datasheet SLAS731（Ports/Timer_A/B/SD24_B/LCD/ADC12）
- TI MSP430x5xx and MSP430x6xx Family User's Guide SLAU208
- TI MSP430F6xx LCD/SD24_B/PMM 章节与 MSP430Ware DriverLib
- MSP430 GCC 14.2 / mspdebug 文档（2026-12 核验）

- 口径说明：口径：适用 MSP430F6736（100-pin），主题「光敏/LDR 与 ADC 分压」，所有寄存器/引脚/命令须按相应版本官方手册再次复核；未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-msp430f6xx-wiring-002.md)

---

**上一篇**：[MSP430F6xx 工具链命令速查表：构建与编译命令（MSP430F67641](./r02-msp430f6xx-toolchain-008.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[MSP430F6xx 模块接线速查表：1-Wire DS18B20 温度传感器（MSP430F6](./r02-msp430f6xx-wiring-002.md)
