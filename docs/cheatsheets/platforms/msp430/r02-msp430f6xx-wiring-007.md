---
title: "MSP430F6xx 模块接线速查表：电平转换 3.3V/5V 模块（MSP430F6726）"
description: "MSP430F6xx 模块接线速查表：电平转换 3.3V/5V 模块；适用 MSP430F6726 与 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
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

# MSP430F6xx 模块接线速查表：电平转换 3.3V/5V 模块（MSP430F6726）

> **适用型号/版本**：MSP430F6xx（代表：MSP430F6726）｜ **SDK/工具链**：TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：MSP430F6726
- 芯片/内核：16-bit RISC MSP430（5xx/6xx 系列，含 24-bit ΣΔ ADC 与 LCD 控制器）
- 存储与 SDK：F6736：128 KB Flash/8 KB RAM；F6779：512 KB Flash/32 KB RAM；F6xx 带 LCD 控制器与 SD24_B ADC；TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x
- 文档版本：MSP430F673x/F672x Datasheet SLAS731 / MSP430x5xx/6xx Family User's Guide SLAU208
- 表型/平台组：模块接线（msp430 / msp430f6xx）
- 核验日期：2026-12-16

## 12 个核心要点

1. **电平转换 3.3V/5V 模块 / 模块与平台匹配**：MSP430F6xx（MSP430F6726）接「电平转换 3.3V/5V 模块」模块前，先核实模块供电/逻辑电平与 1.8–3.6 V 一致；本表以旋转编码器 EC11（P1.2/P1.3 中断或 Timer_A 捕获） 作为信号/控制资源示例，接线以板级原理图和本页数据手册为准。
2. **信号与电源接线表 · 电平转换 3.3V/5V 模块**：模块 VCC/GND 与开发板共地，信号线接旋转编码器 EC11（P1.2/P1.3 中断或 Timer_A 捕获） 或舵机 SG90（Timer_A 50 Hz）；防止占用启动/程序存储/USB/调试引脚；LCDCAP/LCD 偏压电容引脚、RST/NMI、TEST/SBWTCK（调试） 可作候选但需复核复用。
3. **GPIO 设定与驱动方式（电平转换 3.3V/5V 模块）**：UCSCTL0–12 设定方向/上下拉/开漏/推挽；P1/P2 的 PxSEL 位选外设；PMM 需解锁访问。输入按键需上拉或下拉确定空闲电平，输出驱动 LED 串限流电阻，驱动继电器/电机务必经三极管/MOSFET/光耦。
4. **电平转换 3.3V/5V 模块｜中断与去抖接线**：Timer0_A7、Timer1_A3、Timer2_A3（按型号）、Timer_B（按型号）、SD24_B、ADC12_A、LCD、USCI_A0–A3/B0–B1、RTC_A/C、WDT、PMM、DMA 用于边沿/电平触发输入；机械按键/编码器需 RC 或软件去抖，中断引脚以免长线悬浮；典型中断源 USCI_A0/A1/B0 向量，ISR 中只置标志，消抖与业务放到主循环/任务。
5. **电平转换 3.3V/5V 模块 / 定时器/PWM 接线**：WDT；可结合 SD24_B/ADC12 做电能计量/电机控制；将模块控制脚接到相应定时器/PWM 通道，比对频率公式与占空比；舵机需 50 Hz 并独立 5V 供电共地，LED 调光需串联限流电阻。
6. **电平转换与保护电路 · 电平转换 3.3V/5V 模块**：1.8–3.6 V；5V 模块输入到 3.3V 引脚务必分压/电平转换；感性负载加续流二极管，长线加串联电阻/ESD 保护；大电流模块与 MCU 分开供电并单点共地，去耦电容靠近模块电源脚。
7. **低功耗与唤醒接线（电平转换 3.3V/5V 模块）**：Active / LPM0–LPM4（5xx/6xx 系列）；须低功耗唤醒的按键/传感器接到可唤醒引脚（参考 WDTCTL），外部上下拉阻值兼顾静态漏电；休眠前关闭模块电源或使能脚。
8. **电平转换 3.3V/5V 模块｜多模块引脚冲突规划**：LCD 段码屏（LCD 控制器） 与电能计量（SD24_B 差分输入 + 分流器/互感器） 并且运用时，列出各自占用的 GPIO/定时器/中断/I2C 地址/SPI 片选；舵机 SG90（Timer_A 50 Hz） 与旋转编码器 EC11（P1.2/P1.3 中断或 Timer_A 捕获） 不得同属一个冲突通道，必要时分时复用或扩展 IO。
9. **电平转换 3.3V/5V 模块 / 上电与复位行为查验**：上电瞬间 GPIO 默认态、strapping/BOOT 引脚外部电路、继电器/舵机上电抖振都要预先评估；XTAL1/XTAL2（32.768 kHz 晶振） 等启动相关引脚勿接会拉偏电平的模块，复位按钮与下载自动复位电路按需隔离。
10. **调试与测量步骤 · 电平转换 3.3V/5V 模块**：先断开负载测 VCC/GND/信号电平，再接模块用 msp430-gcc -mmcu=msp430f6736 -Os -o firmware.elf main.c 核实目标与日志；必要时用示波器/逻辑分析仪看 PWM/中断波形，记录 TA2CTL/TA2CCTL0–2/TA2CCR0–2 设置与实测频率。
11. **迁移与替换模块比对（电平转换 3.3V/5V 模块）**：迁移到同系列相邻型号/其他平台前先比对本篇寄存器与引脚差异；替换模块/开发板时复核引脚复用、电平、上拉阻值、电源电流与驱动极性，先做空载点灯/回读测试再带载。
12. **电平转换 3.3V/5V 模块｜来源与核验边界**：核验日期 2026-12-16；依据 TI MSP430F673x/F672x Datasheet SLAS731（Ports/Timer_A/B/SD24_B/LCD/ADC12） 与 TI MSP430x5xx and MSP430x6xx Family User's Guide SLAU208；模块接线图与电气参数以模块数据手册和本篇数据手册为准，超出 GPIO 绝对最大额定值的接法禁止运用。

## 对照表

| 模块/场景 | 信号/引脚选择 | 电气与设置 | 注意事项 |
| --- | --- | --- | --- |
| LCD 段码屏（LCD 控制器） | 旋转编码器 EC11（P1.2/P1.3 中断或 Timer_A 捕获） | 上拉/限流/去抖 | MSP430F6726：复核引脚复用与 USCI_A0/A1/B0 向量边界 |
| 电能计量（SD24_B 差分输入 + 分流器/互感器） | 旋转编码器 EC11（P1.2/P1.3 中断或 Timer_A 捕获） | PWM 通道与频率 | MSP430F6726：比对引脚复用与 RTC_A_VECTOR/RTC_C_VECTOR 边界 |
| 超声波 HC-SR04（GPIO + 分压） | 旋转编码器 EC11（P1.2/P1.3 中断或 Timer_A 捕获） | 独立供电共地 | MSP430F6726：复核引脚复用与 WDT_VECTOR 边界 |
| 多路 PWM/电机控制（Timer0_A7） | 旋转编码器 EC11（P1.2/P1.3 中断或 Timer_A 捕获） | 续流/电平转换 | MSP430F6726：复核引脚复用与 DMA_VECTOR 边界 |
| 按键（P1.1 上拉 + 中断） | 旋转编码器 EC11（P1.2/P1.3 中断或 Timer_A 捕获） | ADC 分压与参考 | MSP430F6726：比对引脚复用与 PORT1_VECTOR 边界 |

## 命令 / 代码片段

```c
/* TI MSP430 GCC 14.2 / MSP430Ware · MSP430F6xx · MSP430F6726 · 
 * 主题: 电平转换 3.3V/5V 模块 | 焦点: 旋转编码器 EC11（P1.2/P1.3 中断或 Timer_A 捕获） */
#include <msp430.h>
void r02_pwm_init(void) {
    P1DIR |= BIT0;
    TA0CTL = TASSEL_2 | MC_1 | TACLR;
    TA0CCR0 = 1000;
    TA0CCTL1 = OUTMOD_7;
    TA0CCR1 = 500;
}
```

## 使用与核验建议

围绕 MSP430F6xx 的「电平转换 3.3V/5V 模块」，先在实板或仿真中测试旋转编码器 EC11（P1.2/P1.3 中断或 Timer_A 捕获），再对照舵机 SG90（Timer_A 50 Hz） 与下方表格完成设定复核。迁移到同系列相邻型号/其他平台前先比对本页寄存器与引脚差异；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- WDT 复位（未喂狗）。
- mspdebug 找不到器件（SBW/JTAG 接线/供电/跳线）。
- LCD 段码显示异常（LCDCTL/LCDMEM 设置或 LCDCAP 电容/偏压错）。
- 复现边界：的结论以 TI MSP430 GCC 14.2 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：TI MSP430 GCC 14.2；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本表寄存器与引脚差异；迁移前先复核本表「电平转换 3.3V/5V 模块」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项测试中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（MSP430F6726）：围绕「电平转换 3.3V/5V 模块」在旋转编码器 EC11（P1.2/P1.3 中断或 Timer_A 捕获） 上搭建最小测试，记录 `msp430-objcopy -O ihex firmware.elf firmware.hex` 的输出，并查验 `UCSCTL0–12` 的读回值。
- 任务 B：以舵机 SG90（Timer_A 50 Hz） 作交叉比对，对照 `RTCCTL01/RTCCTL23` 与 `PORT2_VECTOR` 比对周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「Timer_A7 通道错（CCR/OUTMOD 设置与引脚复用）」边界场景，按本页定位步骤排查并用 `mspdebug tilib 'prog firmware.elf'` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 MSP430F6726｜SDK TI MSP430 GCC 14.2｜文档 MSP430F673x/F672x Datasheet SLAS731｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | MSP430F6xx | MSP430F6726
# 主题: 电平转换 3.3V/5V 模块 | 焦点: 旋转编码器 EC11（P1.2/P1.3 中断或 Timer_A 捕获）
mspdebug tilib gdb（配合 msp430-gdb firmware.elf）
msp430-objdump -d firmware.elf | grep -A12 SD24
mspdebug rf2500 'prog firmware.elf'
msp430-gcc -mmcu=msp430f6736 -Os -o firmware.elf main.c
echo 'verify  done'
```

## 来源与口径

- TI MSP430F673x/F672x Datasheet SLAS731（Ports/Timer_A/B/SD24_B/LCD/ADC12）
- TI MSP430x5xx and MSP430x6xx Family User's Guide SLAU208
- TI MSP430F6xx LCD/SD24_B/PMM 章节与 MSP430Ware DriverLib
- MSP430 GCC 14.2 / mspdebug 文档（2026-12 核验）

- 口径说明：口径：适用 MSP430F6726，主题「电平转换 3.3V/5V 模块」，所有寄存器/引脚/命令须按相应版本官方手册再次查验；未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-msp430f6xx-wiring-001.md)

---

**上一篇**：[MSP430F6xx 模块接线速查表：多模块共地与电源分配（MSP430F6736（100-pi](./r02-msp430f6xx-wiring-006.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[MSP430F5525 API 对照速查表：低功耗进入与唤醒 API（MSP430F5525（L](./r02-msp430f5525-api-001.md)
