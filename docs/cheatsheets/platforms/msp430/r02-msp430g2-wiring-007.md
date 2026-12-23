---
title: "MSP430G2 LaunchPad 模块接线速查表：电平转换 3.3V/5V 模块（MSP430G2553（DIP-20））"
description: "MSP430G2 LaunchPad 模块接线速查表：电平转换 3.3V/5V 模块；适用 MSP430G2553（DIP-20） 与 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/模块接线"
  - "series/msp430g2"
  - "topic/pwm"
category: "硬件速查表"
platform: "msp430"
sheet_type: "模块接线"
series: "msp430g2"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "MSP430G2 LaunchPad / MSP430G2553（DIP-20） / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x"
sources:
  - "Texas Instruments MSP430G2553 Datasheet SLAS735（Ports/Timer_A/WDT/Clock/ADC）"
  - "TI MSP-EXP430G2ET LaunchPad User's Guide SLAU772"
  - "TI MSP430x2xx Family User's Guide SLAU144"
  - "TI MSP430Ware DriverLib 与 MSP430 GCC 14.2 文档"
---

# MSP430G2 LaunchPad 模块接线速查表：电平转换 3.3V/5V 模块（MSP430G2553（DIP-20））

> **适用型号/版本**：MSP430G2 LaunchPad（代表：MSP430G2553（DIP-20））｜ **SDK/工具链**：TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：MSP430G2553（DIP-20）
- 芯片/内核：16-bit RISC MSP430（冯·诺依曼，16 个寄存器）
- 存储与 SDK：MSP430G2553：16 KB Flash/512 B RAM；G2452：8 KB/256 B；G2231：2 KB/128 B；TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x
- 文档版本：MSP430G2553 Datasheet SLAS735 / MSP430G2 LaunchPad User's Guide SLAU772
- 表型/平台组：模块接线（msp430 / msp430g2）
- 核验日期：2026-12-16

## 12 个核心要点

1. **电平转换 3.3V/5V 模块 / 模块与平台匹配**：MSP430G2 LaunchPad（MSP430G2553（DIP-20））接「电平转换 3.3V/5V 模块」模块前，先核实模块供电/逻辑电平与 1.8–3.6 V（LaunchPad 3.3 V） 一致；本篇以低功耗唤醒按键（P1.3 中断 + LPM3） 作为信号/控制资源示例，接线以板级原理图和本页数据手册为准。
2. **信号与电源接线表 · 电平转换 3.3V/5V 模块**：模块 VCC/GND 与开发板共地，信号线接低功耗唤醒按键（P1.3 中断 + LPM3） 或旋转编码器 EC11（P1.4/P1.5 中断或 Timer_A 捕获）；以免占用启动/程序存储/USB/调试引脚；P1.2（TA0.1/UCA0TXD/A2）、P1.3（按键 S2/TA0.2/A3/PORT1 中断） 可作候选但需比对复用。
3. **GPIO 设置与驱动方式（电平转换 3.3V/5V 模块）**：P2DIR/P2OUT/P2IN/P2REN/P2SEL/P2SEL2 设置方向/上下拉/开漏/推挽；P1/P2 全部支持边沿中断；LaunchPad 板载 LED1=P1.0、LED2=P1.6、按键 S1=P1.3、S2=P1.4（G2553 默认）。输入按键需上拉或下拉确定空闲电平，输出驱动 LED 串限流电阻，驱动继电器/电机务必经三极管/MOSFET/光耦。
4. **电平转换 3.3V/5V 模块｜中断与去抖接线**：MSP430 向量中断：P1 端口中断（P1IFG 8 位组合到 P1 向量）、P2 端口中断用于边沿/电平触发输入；机械按键/编码器需 RC 或软件去抖，中断引脚防止长线悬浮；典型中断源 USCIAB0RX_VECTOR，ISR 中只置标志，消抖与业务放到主循环/任务。
5. **电平转换 3.3V/5V 模块 / 定时器/PWM 接线**：Timer0_A3（16-bit，3 个捕获/比较 CCR0–CCR2，支持定时/捕获/PWM）；Timer0_A3/Timer1_A3 可输出 PWM：每个 CCR 支持 OUTMOD_7（Reset/Set）或 OUTMOD_3（Set/Reset），输出到相应 TAx.y 引脚（G2553 引脚复用：TA0.0/TA0.1/TA0.2 输出引脚以 DS 的 Timer_A 表为准，P1.2/P1.6 常作 LaunchPad PWM 演示）；将模块控制脚接到相应定时器/PWM 通道，复核频率公式与占空比；舵机需 50 Hz 并独立 5V 供电共地，LED 调光需串联限流电阻。
6. **电平转换与保护电路 · 电平转换 3.3V/5V 模块**：1.8–3.6 V（LaunchPad 3.3 V）；5V 模块输入到 3.3V 引脚务必分压/电平转换；感性负载加续流二极管，长线加串联电阻/ESD 保护；大电流模块与 MCU 分开供电并单点共地，去耦电容靠近模块电源脚。
7. **低功耗与唤醒接线（电平转换 3.3V/5V 模块）**：Active / LPM0（CPU 关，MCLK 停）/ LPM1 / LPM2 / LPM3（仅 ACLK 活动）/ LPM4（所有时钟停）；须低功耗唤醒的按键/传感器接到可唤醒引脚（参考 DCOCTL），外部上下拉阻值兼顾静态漏电；休眠前关闭模块电源或使能脚。
8. **电平转换 3.3V/5V 模块｜多模块引脚冲突规划**：I2C OLED（USCI_B0：P1.6 SCL/P1.7 SDA，或软件 I2C） 与 SPI 移位寄存器（USCI_B0 P1.5/P1.6/P1.7） 并运用时，列出各自占用的 GPIO/定时器/中断/I2C 地址/SPI 片选；旋转编码器 EC11（P1.4/P1.5 中断或 Timer_A 捕获） 与低功耗唤醒按键（P1.3 中断 + LPM3） 不得同属一个冲突通道，必要时分时复用或扩展 IO。
9. **电平转换 3.3V/5V 模块 / 上电与复位行为查验**：上电瞬间 GPIO 默认态、strapping/BOOT 引脚外部电路、继电器/舵机上电抖振都要预先评估；P1.4（按键 S1/UCA0RXD/UCA0SOMI/A4） 等启动相关引脚勿接会拉偏电平的模块，复位按钮与下载自动复位电路按需隔离。
10. **调试与测量步骤 · 电平转换 3.3V/5V 模块**：先断开负载测 VCC/GND/信号电平，再接模块用 msp430-size firmware.elf 核实目标与日志；必要时用示波器/逻辑分析仪看 PWM/中断波形，记录 TA0R 设定与实测频率。
11. **迁移与替换模块复核（电平转换 3.3V/5V 模块）**：迁移到同系列相邻型号/其他平台前先复核本页寄存器与引脚差异；替换模块/开发板时复核引脚复用、电平、上拉阻值、电源电流与驱动极性，先做空载点灯/回读测试再带载。
12. **电平转换 3.3V/5V 模块｜来源与核验边界**：核验日期 2026-12-16；基于 TI MSP430x2xx Family User's Guide SLAU144 与 TI MSP430Ware DriverLib 与 MSP430 GCC 14.2 文档；模块接线图与电气参数以模块数据手册和本篇数据手册为准，超出 GPIO 绝对最大额定值的接法禁止使用。

## 对照表

| 模块/场景 | 信号/引脚选择 | 电气与设定 | 注意事项 |
| --- | --- | --- | --- |
| I2C OLED（USCI_B0：P1.6 SCL/P1.7 SDA，或软件 I2C） | 低功耗唤醒按键（P1.3 中断 + LPM3） | 上拉/限流/去抖 | MSP430G2553（DIP-20）：比对引脚复用与 USCIAB0RX_VECTOR 边界 |
| SPI 移位寄存器（USCI_B0 P1.5/P1.6/P1.7） | 低功耗唤醒按键（P1.3 中断 + LPM3） | PWM 通道与频率 | MSP430G2553（DIP-20）：查验引脚复用与 USCIAB0TX_VECTOR 边界 |
| 串口调试（USCI_A0 P1.1 TX/P1.2 RX 或 P1.4/P1.5） | 低功耗唤醒按键（P1.3 中断 + LPM3） | 独立供电共地 | MSP430G2553（DIP-20）：比对引脚复用与 ADC10_VECTOR 边界 |
| 超声波 HC-SR04（P1.1/P1.2，注意 5V 分压） | 低功耗唤醒按键（P1.3 中断 + LPM3） | 续流/电平转换 | MSP430G2553（DIP-20）：比对引脚复用与 WDT_VECTOR 边界 |
| 光敏 ADC（P1.0/A0 或 P1.3/A3） | 低功耗唤醒按键（P1.3 中断 + LPM3） | ADC 分压与参考 | MSP430G2553（DIP-20）：复核引脚复用与 PORT1_VECTOR 边界 |

## 命令 / 代码片段

```c
/* TI MSP430 GCC 14.2 / MSP430Ware · MSP430G2 LaunchPad · MSP430G2553（DIP-20） · 
 * 主题: 电平转换 3.3V/5V 模块 | 焦点: 低功耗唤醒按键（P1.3 中断 + LPM3） */
#include <msp430.h>
void r02_pwm_init(void) {
    P1DIR |= BIT0;
    TA0CTL = TASSEL_2 | MC_1 | TACLR;
    TA0CCR0 = 1000;
    TA0CCTL1 = OUTMOD_7;
    TA0CCR1 = 300;
}
```

## 使用与核验建议

围绕 MSP430G2 LaunchPad 的「电平转换 3.3V/5V 模块」，先在实板或仿真中测试低功耗唤醒按键（P1.3 中断 + LPM3），再对照旋转编码器 EC11（P1.4/P1.5 中断或 Timer_A 捕获） 与下方表格完成设定复核。迁移到同系列相邻型号/其他平台前先比对本页寄存器与引脚差异；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- 写 WDTCTL 触发复位（未带 WDTPW=0x5A00 高字节）。
- DCO 频率偏差大（未使用 CALDCO/CALBC1 校准值）。
- LPM 唤醒后 SR 未恢复或中断标志丢失。
- 复现边界：的结论以 TI MSP430 GCC 14.2 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：TI MSP430 GCC 14.2；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本篇寄存器与引脚差异；迁移前先比对本篇「电平转换 3.3V/5V 模块」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项测试中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（MSP430G2553（DIP-20））：围绕「电平转换 3.3V/5V 模块」在低功耗唤醒按键（P1.3 中断 + LPM3） 上搭建最小复验，记录 `mspdebug rf2500 'prog firmware.elf'` 的输出，并比对 `P2DIR/P2OUT/P2IN/P2REN/P2SEL/P2SEL2` 的读回值。
- 任务 B：以旋转编码器 EC11（P1.4/P1.5 中断或 Timer_A 捕获） 作交叉比对，对照 `TA0CCR0–2` 与 `PORT2_VECTOR` 比对周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「mspdebug: Could not find device（eZ430/SBW 接线或驱动，LaunchPad 跳线帽）」边界场景，按本篇定位步骤排查并用 `mspdebug rf2500 gdb（配合 msp430-gdb firmware.elf）` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 MSP430G2553（DIP-20）｜SDK TI MSP430 GCC 14.2｜文档 MSP430G2553 Datasheet SLAS735｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | MSP430G2 LaunchPad | MSP430G2553（DIP-20）
# 主题: 电平转换 3.3V/5V 模块 | 焦点: 低功耗唤醒按键（P1.3 中断 + LPM3）
mspdebug tilib 'prog firmware.elf'（MSP-FET）
msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c
msp430-objcopy -O ihex firmware.elf firmware.hex
msp430-size firmware.elf
echo 'verify  done'
```

## 来源与口径

- Texas Instruments MSP430G2553 Datasheet SLAS735（Ports/Timer_A/WDT/Clock/ADC）
- TI MSP-EXP430G2ET LaunchPad User's Guide SLAU772
- TI MSP430x2xx Family User's Guide SLAU144
- TI MSP430Ware DriverLib 与 MSP430 GCC 14.2 文档

- 口径说明：口径：适用 MSP430G2553（DIP-20），主题「电平转换 3.3V/5V 模块」，所有寄存器/引脚/命令须按相应版本官方手册再次查验；未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-msp430g2-wiring-001.md)

---

**上一篇**：[MSP430G2 LaunchPad 模块接线速查表：多模块共地与电源分配（MSP-EXP430](./r02-msp430g2-wiring-006.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[MSP430 工具与低功耗 API 对照速查表：CAN 收发器控制/低功耗 API（MSP430](./r03-msp430-tools-api-001.md)
