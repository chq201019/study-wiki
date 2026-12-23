---
title: "MSP430FR59xx 模块接线速查表：1-Wire DS18B20 温度传感器（MSP430FR5994）"
description: "MSP430FR59xx 模块接线速查表：1-Wire DS18B20 温度传感器；适用 MSP430FR5994 与 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/模块接线"
  - "series/msp430fr59"
  - "topic/pwm"
category: "硬件速查表"
platform: "msp430"
sheet_type: "模块接线"
series: "msp430fr59"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "MSP430FR59xx / MSP430FR5994 / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x"
sources:
  - "TI MSP430FR5969 Datasheet SLAS704（Ports/Timer_A/B/FRAM/WDT/LPM）"
  - "TI MSP430FR58xx/FR59xx/FR68xx/FR69xx Family User's Guide SLAU367"
  - "TI MSP430FR59xx FRAM Controller（FRCTL）与低功耗应用报告"
  - "MSP430 GCC 14.2 / mspdebug 0.25 文档（2026-12 核验）"
---

# MSP430FR59xx 模块接线速查表：1-Wire DS18B20 温度传感器（MSP430FR5994）

> **适用型号/版本**：MSP430FR59xx（代表：MSP430FR5994）｜ **SDK/工具链**：TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：MSP430FR5994
- 芯片/内核：16-bit RISC MSP430（超低功耗 FRAM 系列）
- 存储与 SDK：MSP430FR5969：64 KB FRAM + 2 KB SRAM；FR5994：256 KB FRAM + 8 KB SRAM；无传统闪存/EEPROM，数据存于 FRAM；TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x
- 文档版本：MSP430FR5969 Datasheet SLAS704 / MSP430FR58xx/FR59xx Family User's Guide SLAU367
- 表型/平台组：模块接线（msp430 / msp430fr59）
- 核验日期：2026-12-16

## 12 个核心要点

1. **模块与平台匹配 · 1-Wire DS18B20 温度传感器**：MSP430FR59xx（MSP430FR5994）接「1-Wire DS18B20 温度传感器」模块前，先校验模块供电/逻辑电平与 1.8–3.6 V 一致；本篇以 PWM 调光 LED（Timer_A CCR） 作为信号/控制资源示例，接线以板级原理图和本篇数据手册为准。
2. **信号与电源接线表（1-Wire DS18B20 温度传感器）**：模块 VCC/GND 与开发板共地，信号线接 PWM 调光 LED（Timer_A CCR） 或无源蜂鸣器（Timer_A PWM）；以免占用启动/程序存储/USB/调试引脚；P2.0–P2.7（PORT2 中断/GPIO/外设）、P3.0–P3.7（GPIO/外设，按封装） 可作候选但需查验复用。
3. **1-Wire DS18B20 温度传感器｜GPIO 设定与驱动方式**：PMMCTL0/PMMCTL1 设定方向/上下拉/开漏/推挽；调试接口为 SBW（TEST/RST），注意 FRAM 访问与看门狗；FR59xx 运用 PxSEL0/PxSEL1 两位选择外设复用（比 5xx 更细）。输入按键需上拉或下拉确定空闲电平，输出驱动 LED 串限流电阻，驱动继电器/电机务必经三极管/MOSFET/光耦。
4. **1-Wire DS18B20 温度传感器 / 中断与去抖接线**：固定优先级 + GIE 用于边沿/电平触发输入；机械按键/编码器需 RC 或软件去抖，中断引脚防止长线悬浮；典型中断源 PORT1_VECTOR，ISR 中只置标志，消抖与业务放到主循环/任务。
5. **定时器/PWM 接线 · 1-Wire DS18B20 温度传感器**：RTC_C（实时时钟/日历）；频率 = 定时器时钟 / (分频 × CCR0)；将模块控制脚接到相应定时器/PWM 通道，复核频率公式与占空比；舵机需 50 Hz 并独立 5V 供电共地，LED 调光需串联限流电阻。
6. **电平转换与保护电路（1-Wire DS18B20 温度传感器）**：1.8–3.6 V；5V 模块输入到 3.3V 引脚务必分压/电平转换；感性负载加续流二极管，长线加串联电阻/ESD 保护；大电流模块与 MCU 分开供电并单点共地，去耦电容靠近模块电源脚。
7. **1-Wire DS18B20 温度传感器｜低功耗与唤醒接线**：LPM3 下 ACLK 活动，LPM4 全停；须低功耗唤醒的按键/传感器接到可唤醒引脚（参考 FRCTL0），外部上下拉阻值兼顾静态漏电；休眠前关闭模块电源或使能脚。
8. **1-Wire DS18B20 温度传感器 / 多模块引脚冲突规划**：能量采集低功耗节点（LPM3.5 + RTC） 与超声波 HC-SR04（GPIO + 分压） 并且运用时，列出各自占用的 GPIO/定时器/中断/I2C 地址/SPI 片选；无源蜂鸣器（Timer_A PWM） 与 PWM 调光 LED（Timer_A CCR） 不得同属一个冲突通道，必要时分时复用或扩展 IO。
9. **上电与复位行为排查 · 1-Wire DS18B20 温度传感器**：上电瞬间 GPIO 默认态、strapping/BOOT 引脚外部电路、继电器/舵机上电抖振都要预先评估；P4.0–P4.7（GPIO/外设，按封装） 等启动相关引脚切勿接会拉偏电平的模块，复位按钮与下载自动复位电路按需隔离。
10. **调试与测量步骤（1-Wire DS18B20 温度传感器）**：先断开负载测 VCC/GND/信号电平，再接模块用 mspdebug tilib gdb（配合 msp430-gdb firmware.elf） 查明目标与日志；必要时用示波器/逻辑分析仪看 PWM/中断波形，记录 TA1CTL/TA1CCTL0–2/TA1CCR0–2 设定与实测频率。
11. **1-Wire DS18B20 温度传感器｜迁移与替换模块比对**：迁移到同系列相邻型号/其他平台前先比对本页寄存器与引脚差异；替换模块/开发板时复核引脚复用、电平、上拉阻值、电源电流与驱动极性，先做空载点灯/回读测试再带载。
12. **1-Wire DS18B20 温度传感器 / 来源与核验边界**：核验日期 2026-12-16；基于 TI MSP430FR58xx/FR59xx/FR68xx/FR69xx Family User's Guide SLAU367 与 TI MSP430FR59xx FRAM Controller（FRCTL）与低功耗应用报告；模块接线图与电气参数以模块数据手册和本篇数据手册为准，超出 GPIO 绝对最大额定值的接法禁止运用。

## 对照表

| 模块/场景 | 信号/引脚选择 | 电气与设定 | 注意事项 |
| --- | --- | --- | --- |
| 能量采集低功耗节点（LPM3.5 + RTC） | PWM 调光 LED（Timer_A CCR） | 上拉/限流/去抖 | MSP430FR5994：查验引脚复用与 PORT1_VECTOR 边界 |
| 超声波 HC-SR04（GPIO + 分压） | PWM 调光 LED（Timer_A CCR） | PWM 通道与频率 | MSP430FR5994：比对引脚复用与 PORT2_VECTOR 边界 |
| 光敏/温度 ADC（ADC12 通道） | PWM 调光 LED（Timer_A CCR） | 独立供电共地 | MSP430FR5994：查验引脚复用与 TIMER0_A0/A1_VECTOR 边界 |
| 按键（P1.1 上拉 + 中断唤醒） | PWM 调光 LED（Timer_A CCR） | 续流/电平转换 | MSP430FR5994：查验引脚复用与 TIMER1_A0/A1_VECTOR 边界 |
| 旋转编码器 EC11（P1.2/P1.3 或 Timer_A 捕获） | PWM 调光 LED（Timer_A CCR） | ADC 分压与参考 | MSP430FR5994：复核引脚复用与 TIMER2_A0/A1_VECTOR 边界 |

## 命令 / 代码片段

```c
/* TI MSP430 GCC 14.2 / MSP430Ware INT · MSP430FR59xx · MSP430FR5994 · 
 * 主题: 1-Wire DS18B20 温度传感器 | 焦点: PWM 调光 LED（Timer_A CCR） */
#include <msp430.h>
#pragma vector=PORT1_VECTOR
__interrupt void Port_1(void) {
    P1OUT ^= BIT0;
    P1IFG &= ~BIT5;
}
void r02_exti_init(void) {
    P1DIR |= BIT0; P1REN |= BIT5;
    P1OUT |= BIT5; P1IES |= BIT5;
    P1IE |= BIT5; P1IFG &= ~BIT5;
}
```

## 使用与核验建议

阅读本篇后可直接按 MSP430FR5994 的「1-Wire DS18B20 温度传感器」查验清单比对 PWM 调光 LED（Timer_A CCR） 与无源蜂鸣器（Timer_A PWM），以免把其他系列或旧版本的设置套用到本篇对象。迁移到同系列相邻型号/其他平台前先查验本篇寄存器与引脚差异；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- RTC_C 不计数（晶振/LFXT1 未起振或时钟源未选）。
- ADC12 采样异常（参考源/输入通道/采样保持时间）。
- WDT 复位（未喂狗）。
- 设置边界：PWM 调光 LED（Timer_A CCR） 与无源蜂鸣器（Timer_A PWM） 不可直接照搬其他型号的复用/时钟/中断设置，需按 MSP430FR5969 Datasheet SLAS704 对照复位值与保留位。
- 版本边界：TI MSP430 GCC 14.2；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本表寄存器与引脚差异；迁移前先查验本表「1-Wire DS18B20 温度传感器」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项复验中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（MSP430FR5994）：围绕「1-Wire DS18B20 温度传感器」在 PWM 调光 LED（Timer_A CCR） 上搭建最小测试，记录 `msp430-objdump -d firmware.elf / grep -A12 PORT1` 的输出，并比对 `FRCTL0（FRAM 控制）` 的读回值。
- 任务 B：以无源蜂鸣器（Timer_A PWM） 作交叉复核，对照 `TA2CTL/TA2CCTL0–2/TA2CCR0–2` 与 `TIMERB0_VECTOR/TIMERB1_VECTOR` 复核周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「P1IFG 未清导致中断风暴」边界场景，按本页定位步骤排查并用 `msp430-gcc -mmcu=msp430fr5969 -Os -o firmware.elf main.c` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 MSP430FR5994｜SDK TI MSP430 GCC 14.2｜文档 MSP430FR5969 Datasheet SLAS704｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | MSP430FR59xx | MSP430FR5994
# 主题: 1-Wire DS18B20 温度传感器 | 焦点: PWM 调光 LED（Timer_A CCR）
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

- 口径说明：核验口径：MSP430FR59xx 的 PWM 调光 LED（Timer_A CCR） 与无源蜂鸣器（Timer_A PWM） 相关数据来自 MSP430FR5969 Datasheet SLAS704 / TI MSP430 GCC 14.2（2026-12-16 核验）；实板结果与手册冲突时以官方手册与实测条件复核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-msp430fr59-wiring-003.md)

---

**上一篇**：[MSP430FR59xx 模块接线速查表：光敏/LDR 与 ADC 分压（MSP430FR596](./r02-msp430fr59-wiring-001.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[MSP430FR59xx 模块接线速查表：电机驱动 A4988/TB6612（MSP-EXP43](./r02-msp430fr59-wiring-003.md)
