---
title: "MSP430FR59xx 引脚映射速查表：电源与去耦（MSP430FR59xx）（MSP430FR5949）"
description: "MSP430FR59xx 引脚映射速查表：电源与去耦（MSP430FR59xx）；适用 MSP430FR5949 与 TI CCS v12.x / MSP430-GCC 9.3.1.11 / Energia。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/引脚映射"
category: "硬件速查表"
platform: "msp430"
sheet_type: "引脚映射"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "MSP430FR59xx / MSP430FR5949 / TI CCS v12.x / MSP430-GCC 9.3.1.11 / Energia"
sources:
  - "TI MSP430FR5969 Datasheet SLAS704F, Pin Functions / FRAM / eUSCI / ADC12"
  - "TI MSP430FR58xx/59xx Family User's Guide SLAU367P"
  - "TI MSP-EXP430FR5969 LaunchPad User's Guide SLAU535"
  - "MSP430FR59xx Datasheet Pin Definitions / TRM GPIO 章节（2026-12 核验）"
---

# MSP430FR59xx 引脚映射速查表：电源与去耦（MSP430FR59xx）（MSP430FR5949）

> **适用型号/版本**：MSP430FR59xx（代表型号：MSP430FR5949）｜ **SDK/工具链**：TI CCS v12.x / MSP430-GCC 9.3.1.11 / Energia ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：MSP430FR5949（MSP430FR59xx）
- 芯片/内核：16-bit RISC 16 MHz，FRAM 非易失存储
- 存储/SDK 版本：64 KB FRAM / 2 KB SRAM（FR5969）；256 KB FRAM / 8 KB SRAM（FR5994）；TI CCS v12.x / MSP430-GCC 9.3.1.11 / Energia
- 文档版本：TI MSP430FR5969 Datasheet SLAS704F, Pin Functions / FRAM / eUSCI / ADC12
- 表型/平台组：引脚映射（msp430）
- 核验日期：2026-12-16

## 12 个核心要点

1. **电源与去耦（MSP430FR59xx）**：复用/功能为 VDD/GND/VDDA/IO 电压域与去耦；电气与使用约束：1.8–3.6V；GPIO 3.3V 逻辑；FRAM 写入无需擦除；每路电源就近 100nF + 1uF/10uF；模拟/射频电源滤波；大电流外设独立供电并与主控共地。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
2. **Timer_A / Timer_B**（TA0CTL/CCR、TB0CTL/CCR）：多定时器 PWM/捕获；低功耗定时唤醒；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
3. **Flash/PSRAM/存储占用（MSP430FR59xx）** 支持 64 KB FRAM / 2 KB SRAM（FR5969）；256 KB FRAM / 8 KB SRAM（FR5994）；边界条件：模组内部 Flash/PSRAM 占用引脚禁止外接；核对分区表/链接脚本/擦写保护与启动偏移；Flash 写期间注意取指停顿/断电保护；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
4. **PJ.0–PJ.3**：复用/功能为 JTAG 引脚（TDO/TDI/TMS/TCK）；电气与使用约束：SBW 调试释放后作 GPIO 需配置；不要外接强负载。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
5. **P4.0–P4.7**（GPIO / LCD / 外设（按封装））：FR5969 64-pin 有 P4；LaunchPad 部分引出；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
6. **ADC12_B** 支持 ADC12CTL0–3、ADC12MEMx、ADC12MCTLx；边界条件：12-bit ADC 多通道/窗口比较；参考电压与采样时间配置；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
7. **eUSCI / 比较器 / 温度**：复用/功能为 COMP_E、eUSCI、内部温度传感器；电气与使用约束：比较器可低功耗监测阈值；温度传感器需校准值计算。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
8. **ADC/模拟输入（MSP430FR59xx）**（按数据手册）：核对输入量程、参考电压、采样时间与校准；高阻信号源加运放缓冲/RC 滤波；模拟电源去耦；输入不得超 VDD/VREF；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
9. **P1.0–P1.7** 支持 GPIO / eUSCI_A0/B0 / Timer_A / 外部中断；边界条件：3.3V 逻辑；FR5969 LaunchPad 40-pin 排针引出，具体复用查 Pin Functions 表；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
10. **能量采集**：复用/功能为 FR59xx 低功耗 + FRAM 适合能量采集/传感记录；电气与使用约束：注意上电复位/BOR 阈值与写入可靠性；保留掉电检测与数据校验。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
11. **P2.0–P2.7**（GPIO / UART / SPI / PWM / ADC）：P2.0/P2.1 常作 UART0 或 GPIO；注意 LaunchPad 跳线隔离；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
12. **PWM/定时器资源（MSP430FR59xx）** 支持 16-bit RISC 16 MHz，FRAM 非易失存储的定时器/PWM 通道；边界条件：按数据手册核对定时器通道与引脚复用；计算频率/分辨率/占空比；注意库/RTOS/系统节拍占用定时器；先 GPIO 翻转验证时基；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。

## 对照表

| 引脚/焊盘 | 复用与功能 | 电气/约束 | 使用建议 |
| --- | --- | --- | --- |
| 电源与去耦（MSP430FR59xx） | VDD/GND/VDDA/IO 电压域与去耦 | 1.8–3.6V；GPIO 3.3V 逻辑；FRAM 写入无需擦除；每路电源就近 100nF + 1uF/10uF；模拟/射频电源滤波；大电流外设独立供电并与主控共地 | 按 MSP430FR59xx 数据手册确认默认功能/上下拉后使用 |
| Timer_A / Timer_B | TA0CTL/CCR、TB0CTL/CCR | 多定时器 PWM/捕获；低功耗定时唤醒 | 按 MSP430FR59xx 数据手册确认默认功能/上下拉后使用 |
| Flash/PSRAM/存储占用（MSP430FR59xx） | 64 KB FRAM / 2 KB SRAM（FR5969）；256 KB FRAM / 8 KB SRAM（FR5994） | 模组内部 Flash/PSRAM 占用引脚禁止外接；核对分区表/链接脚本/擦写保护与启动偏移；Flash 写期间注意取指停顿/断电保护 | 按 MSP430FR59xx 数据手册确认默认功能/上下拉后使用 |
| PJ.0–PJ.3 | JTAG 引脚（TDO/TDI/TMS/TCK） | SBW 调试释放后作 GPIO 需配置；不要外接强负载 | 按 MSP430FR59xx 数据手册确认默认功能/上下拉后使用 |
| P4.0–P4.7 | GPIO / LCD / 外设（按封装） | FR5969 64-pin 有 P4；LaunchPad 部分引出 | 按 MSP430FR59xx 数据手册确认默认功能/上下拉后使用 |
| ADC12_B | ADC12CTL0–3、ADC12MEMx、ADC12MCTLx | 12-bit ADC 多通道/窗口比较；参考电压与采样时间配置 | 按 MSP430FR59xx 数据手册确认默认功能/上下拉后使用 |

## 命令 / 代码片段

```c
/* MSP430FR59xx MSP430 寄存器级片段（CCS v12 / MSP430-GCC 9.3.1，） */
#include <msp430.h>
int main(void) {
    WDTCTL = WDTPW | WDTHOLD;  // 先停看门狗（必须带密码）
    P1DIR |= BIT0;             // P1.0 输出
    P1OUT |= BIT0;
    TA0CTL = TASSEL_2 | MC_1 | TACLR; // SMCLK 增计数
    TA0CCR0 = 1000;            // 按 SMCLK 频率计算周期
    TA0CCTL0 = CCIE;
    __bis_SR_register(LPM0_bits + GIE);
    // 备注：电源与去耦（MSP430FR59xx）
}
#pragma vector = TIMER0_A0_VECTOR
__interrupt void timer_a_isr(void) { P1OUT ^= BIT0; }
```

## 使用与核验建议

本表用于 MSP430FR59xx 的「电源与去耦（MSP430FR59xx）」核对：先确认供电/共地与 MSP430FR5949 的默认引脚状态，再按 12 个要点逐项打勾；每改一项只引入一个变量并记录测量结果。

## 易错点与边界条件

- 易错点：1.8–3.6V；GPIO 3.3V 逻辑；FRAM 写入无需擦除；每路电源就近 100nF + 1uF/10uF；模拟/射频电源滤波；大电流外设独立供电并与主控共地。
- 边界条件：多定时器 PWM/捕获；低功耗定时唤醒。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 MSP430FR59xx 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 MSP430F6xx 迁到 MSP430FR59xx 时：先核对目标平台 Pin Definitions/设备树中与「电源与去耦（MSP430FR59xx）」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「电源与去耦（MSP430FR59xx）」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

## 来源与口径

- TI MSP430FR5969 Datasheet SLAS704F, Pin Functions / FRAM / eUSCI / ADC12
- TI MSP430FR58xx/59xx Family User's Guide SLAU367P
- TI MSP-EXP430FR5969 LaunchPad User's Guide SLAU535
- MSP430FR59xx Datasheet Pin Definitions / TRM GPIO 章节（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：引脚映射 / r01-msp430fr59-pinout-001](./r01-msp430fr59-pinout-001.md)

---

**上一篇**：[MSP430FR59xx 引脚映射速查表：引脚分配与 strapping 检查（MSP430FR](./r01-msp430fr59-pinout-003.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[MSP430FR59xx 引脚映射速查表：DMA / 低功耗（MSP430FR5969 · R0](./r01-msp430fr59-pinout-005.md)
