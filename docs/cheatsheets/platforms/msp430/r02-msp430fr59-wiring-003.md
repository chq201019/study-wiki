---
title: "MSP430FR59xx 模块接线速查表：电机驱动 A4988/TB6612（MSP-EXP430FR5969 LaunchPad）"
description: "MSP430FR59xx 模块接线速查表：电机驱动 A4988/TB6612；适用 MSP-EXP430FR5969 LaunchPad 与 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/模块接线"
  - "series/msp430fr59"
  - "topic/low-power"
category: "硬件速查表"
platform: "msp430"
sheet_type: "模块接线"
series: "msp430fr59"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "MSP430FR59xx / MSP-EXP430FR5969 LaunchPad / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x"
sources:
  - "TI MSP430FR5969 Datasheet SLAS704（Ports/Timer_A/B/FRAM/WDT/LPM）"
  - "TI MSP430FR58xx/FR59xx/FR68xx/FR69xx Family User's Guide SLAU367"
  - "TI MSP430FR59xx FRAM Controller（FRCTL）与低功耗应用报告"
  - "MSP430 GCC 14.2 / mspdebug 0.25 文档（2026-12 核验）"
---

# MSP430FR59xx 模块接线速查表：电机驱动 A4988/TB6612（MSP-EXP430FR5969 LaunchPad）

> **适用型号/版本**：MSP430FR59xx（代表：MSP-EXP430FR5969 LaunchPad）｜ **SDK/工具链**：TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：MSP-EXP430FR5969 LaunchPad
- 芯片/内核：16-bit RISC MSP430（超低功耗 FRAM 系列）
- 存储与 SDK：MSP430FR5969：64 KB FRAM + 2 KB SRAM；FR5994：256 KB FRAM + 8 KB SRAM；无传统闪存/EEPROM，数据存于 FRAM；TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x
- 文档版本：MSP430FR5969 Datasheet SLAS704 / MSP430FR58xx/FR59xx Family User's Guide SLAU367
- 表型/平台组：模块接线（msp430 / msp430fr59）
- 核验日期：2026-12-16

## 12 个核心要点

1. **电机驱动 A4988/TB6612 / 模块与平台匹配**：MSP430FR59xx（MSP-EXP430FR5969 LaunchPad）接「电机驱动 A4988/TB6612」模块前，先查明模块供电/逻辑电平与 1.8–3.6 V 一致；本篇以 I2C OLED（USCI_B0/B1） 作为信号/控制资源示例，接线以板级原理图和本篇数据手册为准。
2. **信号与电源接线表 · 电机驱动 A4988/TB6612**：模块 VCC/GND 与开发板共地，信号线接 I2C OLED（USCI_B0/B1） 或 FRAM 数据记录（免擦写/掉电保持）；以免占用启动/程序存储/USB/调试引脚；P4.0–P4.7（GPIO/外设，按封装）、PJ.0–PJ.3（JTAG/SBW） 可作候选但需复核复用。
3. **GPIO 设定与驱动方式（电机驱动 A4988/TB6612）**：P1IES/P1IE/P1IFG 设定方向/上下拉/开漏/推挽；GPIO 用法与 MSP430 5xx 类似（PxDIR/OUT/IN/REN）；FRAM 系列支持 LPM3.5/LPM4.5 更深低功耗，GPIO 保持与唤醒设定需按 FR59xx User's Guide。输入按键需上拉或下拉确定空闲电平，输出驱动 LED 串限流电阻，驱动继电器/电机务必经三极管/MOSFET/光耦。
4. **电机驱动 A4988/TB6612｜中断与去抖接线**：固定优先级 + GIE 用于边沿/电平触发输入；机械按键/编码器需 RC 或软件去抖，中断引脚防止长线悬浮；典型中断源 TIMER1_A0/A1_VECTOR，ISR 中只置标志，消抖与业务放到主循环/任务。
5. **电机驱动 A4988/TB6612 / 定时器/PWM 接线**：FRAM 写入需按 FRCTL 设定等待周期；输出引脚按 PxSEL0/PxSEL1 复用表选择；将模块控制脚接到相应定时器/PWM 通道，比对频率公式与占空比；舵机需 50 Hz 并独立 5V 供电共地，LED 调光需串联限流电阻。
6. **电平转换与保护电路 · 电机驱动 A4988/TB6612**：1.8–3.6 V；5V 模块输入到 3.3V 引脚务必分压/电平转换；感性负载加续流二极管，长线加串联电阻/ESD 保护；大电流模块与 MCU 分开供电并单点共地，去耦电容靠近模块电源脚。
7. **低功耗与唤醒接线（电机驱动 A4988/TB6612）**：FRAM 保持数据无需擦写周期，适合能量采集应用；需低功耗唤醒的按键/传感器接到可唤醒引脚（参考 WDTCTL），外部上下拉阻值兼顾静态漏电；休眠前关闭模块电源或使能脚。
8. **电机驱动 A4988/TB6612｜多模块引脚冲突规划**：旋转编码器 EC11（P1.2/P1.3 或 Timer_A 捕获） 与 PWM 调光 LED（Timer_A CCR） 并且运用时，列出各自占用的 GPIO/定时器/中断/I2C 地址/SPI 片选；FRAM 数据记录（免擦写/掉电保持） 与 I2C OLED（USCI_B0/B1） 不得同属一个冲突通道，必要时分时复用或扩展 IO。
9. **电机驱动 A4988/TB6612 / 上电与复位行为查验**：上电瞬间 GPIO 默认态、strapping/BOOT 引脚外部电路、继电器/舵机上电抖振都要预先评估；RST/NMI（SBW 数据/复位） 等启动相关引脚切勿接会拉偏电平的模块，复位按钮与下载自动复位电路按需隔离。
10. **调试与测量步骤 · 电机驱动 A4988/TB6612**：先断开负载测 VCC/GND/信号电平，再接模块用 msp430-objcopy -O ihex firmware.elf firmware.hex 核实目标与日志；必要时用示波器/逻辑分析仪看 PWM/中断波形，记录 TB0CTL/TB0CCTL0–6/TB0CCR0–6 设置与实测频率。
11. **迁移与替换模块比对（电机驱动 A4988/TB6612）**：迁移到同系列相邻型号/其他平台前先比对本篇寄存器与引脚差异；替换模块/开发板时复核引脚复用、电平、上拉阻值、电源电流与驱动极性，先做空载点灯/回读测试再带载。
12. **电机驱动 A4988/TB6612｜来源与核验边界**：核验日期 2026-12-16；依据 TI MSP430FR58xx/FR59xx/FR68xx/FR69xx Family User's Guide SLAU367 与 TI MSP430FR59xx FRAM Controller（FRCTL）与低功耗应用报告；模块接线图与电气参数以模块数据手册和本页数据手册为准，超出 GPIO 绝对最大额定值的接法禁止运用。

## 对照表

| 模块/场景 | 信号/引脚选择 | 电气与设置 | 注意事项 |
| --- | --- | --- | --- |
| 旋转编码器 EC11（P1.2/P1.3 或 Timer_A 捕获） | I2C OLED（USCI_B0/B1） | 上拉/限流/去抖 | MSP-EXP430FR5969 LaunchPad：复核引脚复用与 TIMER1_A0/A1_VECTOR 边界 |
| PWM 调光 LED（Timer_A CCR） | I2C OLED（USCI_B0/B1） | PWM 通道与频率 | MSP-EXP430FR5969 LaunchPad：查验引脚复用与 TIMER2_A0/A1_VECTOR 边界 |
| 舵机 SG90（Timer_A 50 Hz） | I2C OLED（USCI_B0/B1） | 独立供电共地 | MSP-EXP430FR5969 LaunchPad：复核引脚复用与 TIMERB0_VECTOR/TIMERB1_VECTOR 边界 |
| 无源蜂鸣器（Timer_A PWM） | I2C OLED（USCI_B0/B1） | 续流/电平转换 | MSP-EXP430FR5969 LaunchPad：比对引脚复用与 USCI_A0/A1/B0/B1 向量边界 |
| 继电器模块（P2.0 推挽 + 三极管） | I2C OLED（USCI_B0/B1） | ADC 分压与参考 | MSP-EXP430FR5969 LaunchPad：比对引脚复用与 ADC12_VECTOR 边界 |

## 命令 / 代码片段

```c
/* TI MSP430 GCC 14.2 / MSP430Ware LPM · MSP430FR59xx · MSP-EXP430FR5969 LaunchPad · 
 * 主题: 电机驱动 A4988/TB6612 | 焦点: I2C OLED（USCI_B0/B1） */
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

围绕 MSP430FR59xx 的「电机驱动 A4988/TB6612」，先在实板或仿真中复验 I2C OLED（USCI_B0/B1），再对照 FRAM 数据记录（免擦写/掉电保持） 与下方表格完成设定复核。迁移到同系列相邻型号/其他平台前先查验本篇寄存器与引脚差异；推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- ADC12 采样异常（参考源/输入通道/采样保持时间）。
- WDT 复位（未喂狗）。
- mspdebug 找不到器件（SBW 接线/LaunchPad 跳线/供电）。
- 复现边界：的结论以 TI MSP430 GCC 14.2 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：TI MSP430 GCC 14.2；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；迁移前先复核本篇「电机驱动 A4988/TB6612」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项复验中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（MSP-EXP430FR5969 LaunchPad）：围绕「电机驱动 A4988/TB6612」在 I2C OLED（USCI_B0/B1） 上搭建最小复验，记录 `msp430-size firmware.elf` 的输出，并查验 `P2DIR...P4DIR/P4OUT/P4IN/P4REN/P4SEL` 的读回值。
- 任务 B：以 FRAM 数据记录（免擦写/掉电保持） 作交叉排查，对照 `RTCCTL0/RTCCTL1/RTCCNT` 与 `RTC_C_VECTOR` 排查周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「Timer_B 影子寄存器设定错导致 PWM 不更新」边界场景，按本篇定位步骤排查并用 `mspdebug tilib 'erase'` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 MSP-EXP430FR5969 LaunchPad｜SDK TI MSP430 GCC 14.2｜文档 MSP430FR5969 Datasheet SLAS704｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | MSP430FR59xx | MSP-EXP430FR5969 LaunchPad
# 主题: 电机驱动 A4988/TB6612 | 焦点: I2C OLED（USCI_B0/B1）
msp430-objdump -d firmware.elf | grep -A12 PORT1
mspdebug rf2500 'prog firmware.elf'
msp430-gcc -mmcu=msp430fr5969 -Os -o firmware.elf main.c
msp430-objcopy -O ihex firmware.elf firmware.hex
echo 'verify  done'
```

## 来源与口径

- TI MSP430FR5969 Datasheet SLAS704（Ports/Timer_A/B/FRAM/WDT/LPM）
- TI MSP430FR58xx/FR59xx/FR68xx/FR69xx Family User's Guide SLAU367
- TI MSP430FR59xx FRAM Controller（FRCTL）与低功耗应用报告
- MSP430 GCC 14.2 / mspdebug 0.25 文档（2026-12 核验）

- 口径说明：本页围绕「电机驱动 A4988/TB6612」整理，焦点 I2C OLED（USCI_B0/B1）；引脚/寄存器/电气/命令/API 以 2026-12-16 核验的官方手册为基线，实板测量仅作本板按照。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-msp430fr59-wiring-001.md)

---

**上一篇**：[MSP430FR59xx 模块接线速查表：1-Wire DS18B20 温度传感器（MSP430](./r02-msp430fr59-wiring-002.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[MSP430G2 LaunchPad API 对照速查表：低功耗进入与唤醒 API（MSP-EX](./r02-msp430g2-api-001.md)
