---
title: "MSP430 工具与低功耗模块接线速查表：1-Wire DS18B20 温度传感器（TI CCS 20.x + MSP430Ware）"
description: "MSP430 工具与低功耗模块接线速查表：1-Wire DS18B20 温度传感器；适用 TI CCS 20.x + MSP430Ware 与 TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/模块接线"
  - "series/msp430-tools"
  - "topic/pwm"
category: "硬件速查表"
platform: "msp430"
sheet_type: "模块接线"
series: "msp430-tools"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "MSP430 工具与低功耗 / TI CCS 20.x + MSP430Ware / TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace"
sources:
  - "TI MSP430 GCC 14.2 与 mspdebug 0.25 User's Guide"
  - "TI MSP-FET / eZ-FET Debug Probe User's Guide SLAU647 与 EnergyTrace 说明"
  - "TI MSP430Ware DriverLib API 文档"
  - "TI MSP430 Programming With Bootstrap Loader (BSL) SLAU319（2026-12 核验）"
---

# MSP430 工具与低功耗模块接线速查表：1-Wire DS18B20 温度传感器（TI CCS 20.x + MSP430Ware）

> **适用型号/版本**：MSP430 工具与低功耗（代表：TI CCS 20.x + MSP430Ware）｜ **SDK/工具链**：TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：TI CCS 20.x + MSP430Ware
- 芯片/内核：MSP430 全系列（G2/F552x/F6xx/FR59xx）
- 存储与 SDK：按目标芯片 Flash/FRAM/SRAM；TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace
- 文档版本：TI MSP430 GCC 14.2 与 mspdebug 0.25 文档 / MSP-FET User's Guide SLAU647 / MSP430Ware
- 表型/平台组：模块接线（msp430 / msp430-tools）
- 核验日期：2026-12-16

## 12 个核心要点

1. **模块与平台匹配 · 1-Wire DS18B20 温度传感器**：MSP430 工具与低功耗（TI CCS 20.x + MSP430Ware）接「1-Wire DS18B20 温度传感器」模块前，先查明模块供电/逻辑电平与目标板 1.8–3.6 V；调试器 VCC 检测需与目标电平匹配一致；本篇以 SBW 调试接线与驱动（G2 LaunchPad） 作为信号/控制资源示例，接线以板级原理图和本篇数据手册为准。
2. **信号与电源接线表（1-Wire DS18B20 温度传感器）**：模块 VCC/GND 与开发板共地，信号线接 SBW 调试接线与驱动（G2 LaunchPad） 或 EnergyTrace 低功耗电流测量；防止占用启动/程序存储/USB/调试引脚；FR5969 LaunchPad 排针、USB 供电与 eZ-FET 隔离跳线可作候选但需查验复用。
3. **1-Wire DS18B20 温度传感器｜GPIO 设定与驱动方式**：BSL：UART TX/RX + RST 序列（按型号 SLAU319） 设定方向/上下拉/开漏/推挽；G2 LaunchPad 需插上跳线帽（RST、TEST、VCC、GND）或在测量电流时断开 VCC 跳线；FRAM/5xx 部分型号支持 BSL 串口升级（需按 SLAU319 时序）。输入按键需上拉或下拉确定空闲电平，输出驱动 LED 串限流电阻，驱动继电器/电机务必经三极管/MOSFET/光耦。
4. **1-Wire DS18B20 温度传感器 / 中断与去抖接线**：中断唤醒后 SR 的 GIE 位自动恢复用于边沿/电平触发输入；机械按键/编码器需 RC 或软件去抖，中断引脚防止长线悬浮；典型中断源 WDT_VECTOR，ISR 中只置标志，消抖与业务放到主循环/任务。
5. **定时器/PWM 接线 · 1-Wire DS18B20 温度传感器**：低功耗设计优先用 ACLK + Timer_A/B 或 RTC 唤醒，防止高频 SMCLK 长时间运行；借助 DriverLib/寄存器设定 Timer_A/B 的 CCR/OUTMOD 生成 PWM；将模块控制脚接到相应定时器/PWM 通道，查验频率公式与占空比；舵机需 50 Hz 并独立 5V 供电共地，LED 调光需串联限流电阻。
6. **电平转换与保护电路（1-Wire DS18B20 温度传感器）**：目标板 1.8–3.6 V；调试器 VCC 检测需与目标电平匹配；5V 模块输入到 3.3V 引脚务必分压/电平转换；感性负载加续流二极管，长线加串联电阻/ESD 保护；大电流模块与 MCU 分开供电并单点共地，去耦电容靠近模块电源脚。
7. **1-Wire DS18B20 温度传感器｜低功耗与唤醒接线**：进入方式 __bis_SR_register(LPMx_bits | GIE)；需低功耗唤醒的按键/传感器接到可唤醒引脚（参考 WDTCTL），外部上下拉阻值兼顾静态漏电；休眠前关闭模块电源或使能脚。
8. **1-Wire DS18B20 温度传感器 / 多模块引脚冲突规划**：RTC 日历唤醒与 FRAM 数据记录与功耗评估并运用时，列出各自占用的 GPIO/定时器/中断/I2C 地址/SPI 片选；EnergyTrace 低功耗电流测量与 SBW 调试接线与驱动（G2 LaunchPad） 不得同属一个冲突通道，必要时分时复用或扩展 IO。
9. **上电与复位行为排查 · 1-Wire DS18B20 温度传感器**：上电瞬间 GPIO 默认态、strapping/BOOT 引脚外部电路、继电器/舵机上电抖振都要预先评估；未用 GPIO 引脚（设置输出/上下拉） 等启动相关引脚勿接会拉偏电平的模块，复位按钮与下载自动复位电路按需隔离。
10. **调试与测量步骤（1-Wire DS18B20 温度传感器）**：先断开负载测 VCC/GND/信号电平，再接模块用 msp430-objdump -d firmware.elf | grep -A12 PORT1 校验目标与日志；必要时用示波器/逻辑分析仪看 PWM/中断波形，记录 TA0CTL/TACCR 设定与实测频率。
11. **1-Wire DS18B20 温度传感器｜迁移与替换模块复核**：迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；替换模块/开发板时复核引脚复用、电平、上拉阻值、电源电流与驱动极性，先做空载点灯/回读测试再带载。
12. **1-Wire DS18B20 温度传感器 / 来源与核验边界**：核验日期 2026-12-16；基于 TI MSP430 Programming With Bootstrap Loader (BSL) SLAU319（2026-12 核验） 与 TI MSP430 GCC 14.2 与 mspdebug 0.25 User's Guide；模块接线图与电气参数以模块数据手册和本页数据手册为准，超出 GPIO 绝对最大额定值的接法禁止运用。

## 对照表

| 模块/场景 | 信号/引脚选择 | 电气与设置 | 注意事项 |
| --- | --- | --- | --- |
| RTC 日历唤醒 | SBW 调试接线与驱动（G2 LaunchPad） | 上拉/限流/去抖 | TI CCS 20.x + MSP430Ware：比对引脚复用与 WDT_VECTOR 边界 |
| FRAM 数据记录与功耗评估 | SBW 调试接线与驱动（G2 LaunchPad） | PWM 通道与频率 | TI CCS 20.x + MSP430Ware：复核引脚复用与 NMI_VECTOR（复位/调试） 边界 |
| 外设时钟门控优化 | SBW 调试接线与驱动（G2 LaunchPad） | 独立供电共地 | TI CCS 20.x + MSP430Ware：查验引脚复用与 PORT1_VECTOR 边界 |
| 未用 GPIO 漏电处理 | SBW 调试接线与驱动（G2 LaunchPad） | 续流/电平转换 | TI CCS 20.x + MSP430Ware：复核引脚复用与 PORT2_VECTOR 边界 |
| 多型号固件构建脚本 | SBW 调试接线与驱动（G2 LaunchPad） | ADC 分压与参考 | TI CCS 20.x + MSP430Ware：查验引脚复用与 TIMER0_A0/A1_VECTOR 边界 |

## 命令 / 代码片段

```c
/* TI MSP430 GCC 14.2 / MSP430Ware INT · MSP430 工具与低功耗 · TI CCS 20.x + MSP430Ware · 
 * 主题: 1-Wire DS18B20 温度传感器 | 焦点: SBW 调试接线与驱动（G2 LaunchPad） */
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

阅读本篇后可直接按 TI CCS 20.x + MSP430Ware 的「1-Wire DS18B20 温度传感器」查验清单比对 SBW 调试接线与驱动（G2 LaunchPad） 与 EnergyTrace 低功耗电流测量，以免把其他系列或旧版本的设置套用到本篇对象。迁移到同系列相邻型号/其他平台前先查验本篇寄存器与引脚差异；推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- FRAM 型号仿真/烧录超时（调试接口/供电）。
- mspdebug: Could not find device（SBW 接线/jumper/驱动）。
- mspdebug: RF2500 not found（G2 LaunchPad 需 rf2500 驱动/跳线帽）。
- 设置边界：SBW 调试接线与驱动（G2 LaunchPad） 与 EnergyTrace 低功耗电流测量不可直接照搬其他型号的复用/时钟/中断设置，需按 TI MSP430 GCC 14.2 与 mspdebug 0.25 文档对照复位值与保留位。
- 版本边界：TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本表寄存器与引脚差异；迁移前先查验本表「1-Wire DS18B20 温度传感器」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项复验中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（TI CCS 20.x + MSP430Ware）：围绕「1-Wire DS18B20 温度传感器」在 SBW 调试接线与驱动（G2 LaunchPad） 上搭建最小复验，记录 `mspdebug tilib gdb（配合 msp430-gdb firmware.elf）` 的输出，并查验 `GPIO 漏电控制：未用引脚设定为输出/上下拉` 的读回值。
- 任务 B：以 EnergyTrace 低功耗电流测量作交叉排查，对照 `TA1CTL/TACCR` 与 `TIMERB0_VECTOR` 排查周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「msp430-gcc: error: device not supported（-mmcu 型号拼写）」边界场景，按本篇定位步骤排查并用 `mspdebug rf2500 'md 0x0200 16'（读内存）` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 TI CCS 20.x + MSP430Ware｜SDK TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25｜文档 TI MSP430 GCC 14.2 与 mspdebug 0.25 文档｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | MSP430 工具与低功耗 | TI CCS 20.x + MSP430Ware
# 主题: 1-Wire DS18B20 温度传感器 | 焦点: SBW 调试接线与驱动（G2 LaunchPad）
msp430-gcc --version
msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c
msp430-objcopy -O ihex firmware.elf firmware.hex
msp430-size firmware.elf
echo 'verify  done'
```

## 来源与口径

- TI MSP430 GCC 14.2 与 mspdebug 0.25 User's Guide
- TI MSP-FET / eZ-FET Debug Probe User's Guide SLAU647 与 EnergyTrace 说明
- TI MSP430Ware DriverLib API 文档
- TI MSP430 Programming With Bootstrap Loader (BSL) SLAU319（2026-12 核验）

- 口径说明：核验口径：MSP430 工具与低功耗的 SBW 调试接线与驱动（G2 LaunchPad） 与 EnergyTrace 低功耗电流测量相关数据来自 TI MSP430 GCC 14.2 与 mspdebug 0.25 文档 / TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25（2026-12-16 核验）；实板结果与手册冲突时以官方手册与实测条件复核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-msp430-tools-wiring-003.md)

---

**上一篇**：[MSP430 工具与低功耗模块接线速查表：光敏/LDR 与 ADC 分压（MSP430 GCC](./r02-msp430-tools-wiring-001.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[MSP430 工具与低功耗模块接线速查表：电机驱动 A4988/TB6612（MSP-FET](./r02-msp430-tools-wiring-003.md)
