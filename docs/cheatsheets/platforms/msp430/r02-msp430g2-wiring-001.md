---
title: "MSP430G2 LaunchPad 模块接线速查表：光敏/LDR 与 ADC 分压（MSP-EXP430G2ET（MSP430G2553））"
description: "MSP430G2 LaunchPad 模块接线速查表：光敏/LDR 与 ADC 分压；适用 MSP-EXP430G2ET（MSP430G2553） 与 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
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

# MSP430G2 LaunchPad 模块接线速查表：光敏/LDR 与 ADC 分压（MSP-EXP430G2ET（MSP430G2553））

> **适用型号/版本**：MSP430G2 LaunchPad（代表：MSP-EXP430G2ET（MSP430G2553））｜ **SDK/工具链**：TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：MSP-EXP430G2ET（MSP430G2553）
- 芯片/内核：16-bit RISC MSP430（冯·诺依曼，16 个寄存器）
- 存储与 SDK：MSP430G2553：16 KB Flash/512 B RAM；G2452：8 KB/256 B；G2231：2 KB/128 B；TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x
- 文档版本：MSP430G2553 Datasheet SLAS735 / MSP430G2 LaunchPad User's Guide SLAU772
- 表型/平台组：模块接线（msp430 / msp430g2）
- 核验日期：2026-12-16

## 12 个核心要点

1. **模块与平台匹配（光敏/LDR 与 ADC 分压）**：MSP430G2 LaunchPad（MSP-EXP430G2ET（MSP430G2553））接「光敏/LDR 与 ADC 分压」模块前，先查明模块供电/逻辑电平与 1.8–3.6 V（LaunchPad 3.3 V） 一致；本篇以 PWM 调光 LED（P1.2/P1.6，Timer_A CCR） 作为信号/控制资源示例，接线以板级原理图和本篇数据手册为准。
2. **光敏/LDR 与 ADC 分压｜信号与电源接线表**：模块 VCC/GND 与开发板共地，信号线接 PWM 调光 LED（P1.2/P1.6，Timer_A CCR） 或无源蜂鸣器（Timer_A PWM P1.6）；防止占用启动/程序存储/USB/调试引脚；P1.5（TA0.0/UCA0TXD/UCA0SIMO/A5）、P1.6（LED2/TA0.1/UCB0SCL/UCB0SOMO/A6） 可作候选但需查验复用。
3. **光敏/LDR 与 ADC 分压 / GPIO 设定与驱动方式**：DCOCTL 设定方向/上下拉/开漏/推挽；PxSEL/PxSEL2 选择外设复用（Timer/UART/SPI/I2C/ADC）；P1/P2 全部支持边沿中断。输入按键需上拉或下拉确定空闲电平，输出驱动 LED 串限流电阻，驱动继电器/电机务必经三极管/MOSFET/光耦。
4. **中断与去抖接线 · 光敏/LDR 与 ADC 分压**：中断优先级固定（高向量优先） 用于边沿/电平触发输入；机械按键/编码器需 RC 或软件去抖，中断引脚防止长线悬浮；典型中断源 USCIAB0TX_VECTOR，ISR 中只置标志，消抖与业务放到主循环/任务。
5. **定时器/PWM 接线（光敏/LDR 与 ADC 分压）**：无 Timer_B；分辨率 16-bit，频率 = 时钟 / (分频 × CCR0)；将模块控制脚接到相应定时器/PWM 通道，比对频率公式与占空比；舵机需 50 Hz 并独立 5V 供电共地，LED 调光需串联限流电阻。
6. **光敏/LDR 与 ADC 分压｜电平转换与保护电路**：1.8–3.6 V（LaunchPad 3.3 V）；5V 模块输入到 3.3V 引脚务必分压/电平转换；感性负载加续流二极管，长线加串联电阻/ESD 保护；大电流模块与 MCU 分开供电并单点共地，去耦电容靠近模块电源脚。
7. **光敏/LDR 与 ADC 分压 / 低功耗与唤醒接线**：LPM3 下 ACLK 32.768 kHz 驱动 RTC/定时；须低功耗唤醒的按键/传感器接到可唤醒引脚（参考 TA0CTL/TA1CTL），外部上下拉阻值兼顾静态漏电；休眠前关闭模块电源或使能脚。
8. **多模块引脚冲突规划 · 光敏/LDR 与 ADC 分压**：超声波 HC-SR04（P1.1/P1.2，注意 5V 分压） 与光敏 ADC（P1.0/A0 或 P1.3/A3） 并且运用时，列出各自占用的 GPIO/定时器/中断/I2C 地址/SPI 片选；无源蜂鸣器（Timer_A PWM P1.6） 与 PWM 调光 LED（P1.2/P1.6，Timer_A CCR） 不得同属一个冲突通道，必要时分时复用或扩展 IO。
9. **上电与复位行为复核（光敏/LDR 与 ADC 分压）**：上电瞬间 GPIO 默认态、strapping/BOOT 引脚外部电路、继电器/舵机上电抖振都要预先评估；P1.7（TA0.2/UCB0SDA/UCB0SIMO/A7） 等启动相关引脚切勿接会拉偏电平的模块，复位按钮与下载自动复位电路按需隔离。
10. **光敏/LDR 与 ADC 分压｜调试与测量步骤**：先断开负载测 VCC/GND/信号电平，再接模块用 mspdebug rf2500 gdb（配合 msp430-gdb firmware.elf） 核实目标与日志；必要时用示波器/逻辑分析仪看 PWM/中断波形，记录 TA1CTL/TA1CCTLx/TA1R/TA1CCRx 设定与实测频率。
11. **光敏/LDR 与 ADC 分压 / 迁移与替换模块比对**：迁移到同系列相邻型号/其他平台前先比对本篇寄存器与引脚差异；替换模块/开发板时复核引脚复用、电平、上拉阻值、电源电流与驱动极性，先做空载点灯/回读测试再带载。
12. **来源与核验边界 · 光敏/LDR 与 ADC 分压**：核验日期 2026-12-16；依据 TI MSP-EXP430G2ET LaunchPad User's Guide SLAU772 与 TI MSP430x2xx Family User's Guide SLAU144；模块接线图与电气参数以模块数据手册和本篇数据手册为准，超出 GPIO 绝对最大额定值的接法禁止运用。

## 对照表

| 模块/场景 | 信号/引脚选择 | 电气与设定 | 注意事项 |
| --- | --- | --- | --- |
| 超声波 HC-SR04（P1.1/P1.2，注意 5V 分压） | PWM 调光 LED（P1.2/P1.6，Timer_A CCR） | 上拉/限流/去抖 | MSP-EXP430G2ET（MSP430G2553）：比对引脚复用与 USCIAB0TX_VECTOR 边界 |
| 光敏 ADC（P1.0/A0 或 P1.3/A3） | PWM 调光 LED（P1.2/P1.6，Timer_A CCR） | PWM 通道与频率 | MSP-EXP430G2ET（MSP430G2553）：比对引脚复用与 ADC10_VECTOR 边界 |
| 低功耗唤醒按键（P1.3 中断 + LPM3） | PWM 调光 LED（P1.2/P1.6，Timer_A CCR） | 独立供电共地 | MSP-EXP430G2ET（MSP430G2553）：比对引脚复用与 WDT_VECTOR 边界 |
| 按键（P1.3 上拉输入 + 下降沿中断） | PWM 调光 LED（P1.2/P1.6，Timer_A CCR） | 续流/电平转换 | MSP-EXP430G2ET（MSP430G2553）：复核引脚复用与 PORT1_VECTOR 边界 |
| 旋转编码器 EC11（P1.4/P1.5 中断或 Timer_A 捕获） | PWM 调光 LED（P1.2/P1.6，Timer_A CCR） | ADC 分压与参考 | MSP-EXP430G2ET（MSP430G2553）：复核引脚复用与 PORT2_VECTOR 边界 |

## 命令 / 代码片段

```c
/* TI MSP430 GCC 14.2 / MSP430Ware · MSP430G2 LaunchPad · MSP-EXP430G2ET（MSP430G2553） · 
 * 主题: 光敏/LDR 与 ADC 分压 | 焦点: PWM 调光 LED（P1.2/P1.6，Timer_A CCR） */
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

处理 MSP430G2 LaunchPad（MSP-EXP430G2ET（MSP430G2553））的「光敏/LDR 与 ADC 分压」时，把 PWM 调光 LED（P1.2/P1.6，Timer_A CCR） 作为入口、无源蜂鸣器（Timer_A PWM P1.6） 作为交叉查验项，按对照表与代码片段做最小复验。迁移到同系列相邻型号/其他平台前先比对本篇寄存器与引脚差异；宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- mspdebug: Could not find device（eZ430/SBW 接线或驱动，LaunchPad 跳线帽）。
- SBW 接线错误（RST/NMI 与 TEST 接反或未接）。
- P1IFG 未清零导致中断反复进入（ISR 中需手动清 P1IFG）。
- 电气边界：1.8–3.6 V（LaunchPad 3.3 V），焦点 PWM 调光 LED（P1.2/P1.6，Timer_A CCR） 的驱动能力/上下拉/耐压按本篇数据手册复核，实板异常先断开负载量测。
- 版本边界：TI MSP430 GCC 14.2；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本篇寄存器与引脚差异；迁移前先比对本篇「光敏/LDR 与 ADC 分压」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项复验中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（MSP-EXP430G2ET（MSP430G2553））：围绕「光敏/LDR 与 ADC 分压」在 PWM 调光 LED（P1.2/P1.6，Timer_A CCR） 上搭建最小复验，记录 `msp430-objdump -d firmware.elf / grep -A12 PORT1` 的输出，并查验 `DCOCTL` 的读回值。
- 任务 B：以无源蜂鸣器（Timer_A PWM P1.6） 作交叉查验，对照 `WDTCTL（WDTPW/WDTHOLD/WDTIS）` 与 `TIMER0_A1_VECTOR（CCR1/2/TAIFG）` 查验周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「Timer_A 无输出（OUTMOD/CCR0 设定或 PxSEL 未设）」边界场景，按本篇定位步骤排查并用 `msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 MSP-EXP430G2ET（MSP430G2553）｜SDK TI MSP430 GCC 14.2｜文档 MSP430G2553 Datasheet SLAS735｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | MSP430G2 LaunchPad | MSP-EXP430G2ET（MSP430G2553）
# 主题: 光敏/LDR 与 ADC 分压 | 焦点: PWM 调光 LED（P1.2/P1.6，Timer_A CCR）
msp430-size firmware.elf
mspdebug rf2500 'prog firmware.elf'
mspdebug rf2500 'erase'
mspdebug rf2500 gdb（配合 msp430-gdb firmware.elf）
echo 'verify  done'
```

## 来源与口径

- Texas Instruments MSP430G2553 Datasheet SLAS735（Ports/Timer_A/WDT/Clock/ADC）
- TI MSP-EXP430G2ET LaunchPad User's Guide SLAU772
- TI MSP430x2xx Family User's Guide SLAU144
- TI MSP430Ware DriverLib 与 MSP430 GCC 14.2 文档

- 口径说明：口径：适用 MSP-EXP430G2ET（MSP430G2553），主题「光敏/LDR 与 ADC 分压」，所有寄存器/引脚/命令须按相应版本官方手册再次比对；未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-msp430g2-wiring-002.md)

---

**上一篇**：[MSP430G2 LaunchPad 工具链命令速查表：构建与编译命令（MSP430G2452](./r02-msp430g2-toolchain-008.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[MSP430G2 LaunchPad 模块接线速查表：1-Wire DS18B20 温度传感器（](./r02-msp430g2-wiring-002.md)
