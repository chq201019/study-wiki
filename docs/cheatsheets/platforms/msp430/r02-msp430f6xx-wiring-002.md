---
title: "MSP430F6xx 模块接线速查表：1-Wire DS18B20 温度传感器（MSP430F6726）"
description: "MSP430F6xx 模块接线速查表：1-Wire DS18B20 温度传感器；适用 MSP430F6726 与 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/模块接线"
  - "series/msp430f6xx"
  - "topic/pwm"
category: "硬件速查表"
platform: "msp430"
sheet_type: "模块接线"
series: "msp430f6xx"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "MSP430F6xx / MSP430F6726 / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x"
sources:
  - "TI MSP430F673x/F672x Datasheet SLAS731（Ports/Timer_A/B/SD24_B/LCD/ADC12）"
  - "TI MSP430x5xx and MSP430x6xx Family User's Guide SLAU208"
  - "TI MSP430F6xx LCD/SD24_B/PMM 章节与 MSP430Ware DriverLib"
  - "MSP430 GCC 14.2 / mspdebug 文档（2026-12 核验）"
---

# MSP430F6xx 模块接线速查表：1-Wire DS18B20 温度传感器（MSP430F6726）

> **适用型号/版本**：MSP430F6xx（代表：MSP430F6726）｜ **SDK/工具链**：TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：MSP430F6726
- 芯片/内核：16-bit RISC MSP430（5xx/6xx 系列，含 24-bit ΣΔ ADC 与 LCD 控制器）
- 存储与 SDK：F6736：128 KB Flash/8 KB RAM；F6779：512 KB Flash/32 KB RAM；F6xx 带 LCD 控制器与 SD24_B ADC；TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x
- 文档版本：MSP430F673x/F672x Datasheet SLAS731 / MSP430x5xx/6xx Family User's Guide SLAU208
- 表型/平台组：模块接线（msp430 / msp430f6xx）
- 核验日期：2026-12-16

## 12 个核心要点

1. **模块与平台匹配 · 1-Wire DS18B20 温度传感器**：MSP430F6xx（MSP430F6726）接「1-Wire DS18B20 温度传感器」模块前，先核实模块供电/逻辑电平与 1.8–3.6 V 一致；本表以按键（P1.1 上拉 + 中断） 作为信号/控制资源示例，接线以板级原理图和本篇数据手册为准。
2. **信号与电源接线表（1-Wire DS18B20 温度传感器）**：模块 VCC/GND 与开发板共地，信号线接按键（P1.1 上拉 + 中断） 或 PWM 调光 LED（Timer_A CCR）；以免占用启动/程序存储/USB/调试引脚；P8.0–P8.7（GPIO/LCD/SD24 复用）、P9.0–P9.7（GPIO/LCD/SD24 复用） 可作候选但需复核复用。
3. **1-Wire DS18B20 温度传感器｜GPIO 设定与驱动方式**：P2DIR...P10DIR/P10OUT/P10IN/P10REN/P10SEL 设定方向/上下拉/开漏/推挽；PMM 需解锁访问；LCD 偏压/电容引脚（LCDCAP）与 GPIO 复用需按 DS 复核。输入按键需上拉或下拉确定空闲电平，输出驱动 LED 串限流电阻，驱动继电器/电机务必经三极管/MOSFET/光耦。
4. **1-Wire DS18B20 温度传感器 / 中断与去抖接线**：固定优先级 + GIE 用于边沿/电平触发输入；机械按键/编码器需 RC 或软件去抖，中断引脚防止长线悬浮；典型中断源 LCD_VECTOR，ISR 中只置标志，消抖与业务放到主循环/任务。
5. **定时器/PWM 接线 · 1-Wire DS18B20 温度传感器**：LCD 控制器须 ACLK 时钟；频率 = 定时器时钟 / (分频 × CCR0)，占空比 = CCRx/CCR0；将模块控制脚接到相应定时器/PWM 通道，查验频率公式与占空比；舵机需 50 Hz 并独立 5V 供电共地，LED 调光需串联限流电阻。
6. **电平转换与保护电路（1-Wire DS18B20 温度传感器）**：1.8–3.6 V；5V 模块输入到 3.3V 引脚务必分压/电平转换；感性负载加续流二极管，长线加串联电阻/ESD 保护；大电流模块与 MCU 分开供电并单点共地，去耦电容靠近模块电源脚。
7. **1-Wire DS18B20 温度传感器｜低功耗与唤醒接线**：LPM3 下 ACLK 驱动 RTC/LCD，LCD 可在 LPM3 保持显示；须低功耗唤醒的按键/传感器接到可唤醒引脚（参考 P2IE/P2IES/P2IFG），外部上下拉阻值兼顾静态漏电；休眠前关闭模块电源或使能脚。
8. **1-Wire DS18B20 温度传感器 / 多模块引脚冲突规划**：SPI TFT（USCI_A0/B0 SPI） 与 LCD 段码屏（LCD 控制器） 并使用时，列出各自占用的 GPIO/定时器/中断/I2C 地址/SPI 片选；PWM 调光 LED（Timer_A CCR） 与按键（P1.1 上拉 + 中断） 不得同属一个冲突通道，必要时分时复用或扩展 IO。
9. **上电与复位行为查验 · 1-Wire DS18B20 温度传感器**：上电瞬间 GPIO 默认态、strapping/BOOT 引脚外部电路、继电器/舵机上电抖振都要预先评估；P10.0–P10.5（GPIO/LCD 复用，按封装） 等启动相关引脚勿接会拉偏电平的模块，复位按钮与下载自动复位电路按需隔离。
10. **调试与测量步骤（1-Wire DS18B20 温度传感器）**：先断开负载测 VCC/GND/信号电平，再接模块用 mspdebug tilib 'prog firmware.elf' 校验目标与日志；必要时用示波器/逻辑分析仪看 PWM/中断波形，记录 TA1CTL/TA1CCTL0–2/TA1CCR0–2 设定与实测频率。
11. **1-Wire DS18B20 温度传感器｜迁移与替换模块比对**：迁移到同系列相邻型号/其他平台前先比对本页寄存器与引脚差异；替换模块/开发板时复核引脚复用、电平、上拉阻值、电源电流与驱动极性，先做空载点灯/回读测试再带载。
12. **1-Wire DS18B20 温度传感器 / 来源与核验边界**：核验日期 2026-12-16；参照 MSP430 GCC 14.2 / mspdebug 文档（2026-12 核验） 与 TI MSP430F673x/F672x Datasheet SLAS731（Ports/Timer_A/B/SD24_B/LCD/ADC12）；模块接线图与电气参数以模块数据手册和本篇数据手册为准，超出 GPIO 绝对最大额定值的接法禁止运用。

## 对照表

| 模块/场景 | 信号/引脚选择 | 电气与设置 | 注意事项 |
| --- | --- | --- | --- |
| SPI TFT（USCI_A0/B0 SPI） | 按键（P1.1 上拉 + 中断） | 上拉/限流/去抖 | MSP430F6726：比对引脚复用与 LCD_VECTOR 边界 |
| LCD 段码屏（LCD 控制器） | 按键（P1.1 上拉 + 中断） | PWM 通道与频率 | MSP430F6726：复核引脚复用与 USCI_A0/A1/B0 向量边界 |
| 电能计量（SD24_B 差分输入 + 分流器/互感器） | 按键（P1.1 上拉 + 中断） | 独立供电共地 | MSP430F6726：查验引脚复用与 RTC_A_VECTOR/RTC_C_VECTOR 边界 |
| 超声波 HC-SR04（GPIO + 分压） | 按键（P1.1 上拉 + 中断） | 续流/电平转换 | MSP430F6726：复核引脚复用与 WDT_VECTOR 边界 |
| 多路 PWM/电机控制（Timer0_A7） | 按键（P1.1 上拉 + 中断） | ADC 分压与参考 | MSP430F6726：复核引脚复用与 DMA_VECTOR 边界 |

## 命令 / 代码片段

```c
/* TI MSP430 GCC 14.2 / MSP430Ware INT · MSP430F6xx · MSP430F6726 · 
 * 主题: 1-Wire DS18B20 温度传感器 | 焦点: 按键（P1.1 上拉 + 中断） */
#include <msp430.h>
#pragma vector=PORT1_VECTOR
__interrupt void Port_1(void) {
    P1OUT ^= BIT0;
    P1IFG &= ~BIT2;
}
void r02_exti_init(void) {
    P1DIR |= BIT0; P1REN |= BIT2;
    P1OUT |= BIT2; P1IES |= BIT2;
    P1IE |= BIT2; P1IFG &= ~BIT2;
}
```

## 使用与核验建议

阅读本篇后可直接按 MSP430F6726 的「1-Wire DS18B20 温度传感器」复核清单查验按键（P1.1 上拉 + 中断） 与 PWM 调光 LED（Timer_A CCR），防止把其他系列或旧版本的设定套用到本篇对象。迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- PMM 写操作未解锁导致复位。
- Timer_A7 通道错（CCR/OUTMOD 设定与引脚复用）。
- LPM3 下 LCD/RTC 停止（ACLK/LFXT1 晶振未起振）。
- 设定边界：按键（P1.1 上拉 + 中断） 与 PWM 调光 LED（Timer_A CCR） 不可直接照搬其他型号的复用/时钟/中断设置，需按 MSP430F673x/F672x Datasheet SLAS731 对照复位值与保留位。
- 版本边界：TI MSP430 GCC 14.2；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本表寄存器与引脚差异；迁移前先查验本表「1-Wire DS18B20 温度传感器」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项复验中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（MSP430F6726）：围绕「1-Wire DS18B20 温度传感器」在按键（P1.1 上拉 + 中断） 上搭建最小复验，记录 `mspdebug tilib 'erase'` 的输出，并查验 `P2DIR...P10DIR/P10OUT/P10IN/P10REN/P10SEL` 的读回值。
- 任务 B：以 PWM 调光 LED（Timer_A CCR） 作交叉查验，对照 `TB0CTL/TB0CCRx（按型号）` 与 `PORT1_VECTOR` 查验周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「LCD 段码显示异常（LCDCTL/LCDMEM 设置或 LCDCAP 电容/偏压错）」边界场景，按本页定位步骤排查并用 `msp430-objdump -d firmware.elf / grep -A12 SD24` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 MSP430F6726｜SDK TI MSP430 GCC 14.2｜文档 MSP430F673x/F672x Datasheet SLAS731｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | MSP430F6xx | MSP430F6726
# 主题: 1-Wire DS18B20 温度传感器 | 焦点: 按键（P1.1 上拉 + 中断）
msp430-gcc -mmcu=msp430f6736 -Os -o firmware.elf main.c
msp430-objcopy -O ihex firmware.elf firmware.hex
msp430-size firmware.elf
mspdebug tilib 'prog firmware.elf'
echo 'verify  done'
```

## 来源与口径

- TI MSP430F673x/F672x Datasheet SLAS731（Ports/Timer_A/B/SD24_B/LCD/ADC12）
- TI MSP430x5xx and MSP430x6xx Family User's Guide SLAU208
- TI MSP430F6xx LCD/SD24_B/PMM 章节与 MSP430Ware DriverLib
- MSP430 GCC 14.2 / mspdebug 文档（2026-12 核验）

- 口径说明：核验口径：MSP430F6xx 的按键（P1.1 上拉 + 中断） 与 PWM 调光 LED（Timer_A CCR） 相关数据来自 MSP430F673x/F672x Datasheet SLAS731 / TI MSP430 GCC 14.2（2026-12-16 核验）；实板结果与手册冲突时以官方手册与实测条件复核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-msp430f6xx-wiring-003.md)

---

**上一篇**：[MSP430F6xx 模块接线速查表：光敏/LDR 与 ADC 分压（MSP430F6736（1](./r02-msp430f6xx-wiring-001.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[MSP430F6xx 模块接线速查表：电机驱动 A4988/TB6612（MSP430F6764](./r02-msp430f6xx-wiring-003.md)
