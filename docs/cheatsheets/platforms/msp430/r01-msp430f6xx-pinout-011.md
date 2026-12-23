---
title: "MSP430F6xx 引脚映射速查表：LCD 控制器（MSP430F6638）"
description: "MSP430F6xx 引脚映射速查表：LCD 控制器；适用 MSP430F6638 与 TI CCS v12.x / MSP430-GCC 9.3.1.11。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/引脚映射"
category: "硬件速查表"
platform: "msp430"
sheet_type: "引脚映射"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "MSP430F6xx / MSP430F6638 / TI CCS v12.x / MSP430-GCC 9.3.1.11"
sources:
  - "TI MSP430F673x Datasheet SLAS731E, Pin Functions / LCD / SD24 / ADC12"
  - "TI MSP430F5xx/6xx Family User's Guide SLAU208Q"
  - "TI MSP430F6638 Datasheet SLAS680（按型号核对修订版）"
  - "MSP430F6xx Datasheet Pin Definitions / TRM GPIO 章节（2026-12 核验）"
---

# MSP430F6xx 引脚映射速查表：LCD 控制器（MSP430F6638）

> **适用型号/版本**：MSP430F6xx（代表型号：MSP430F6638）｜ **SDK/工具链**：TI CCS v12.x / MSP430-GCC 9.3.1.11 ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：MSP430F6638（MSP430F6xx）
- 芯片/内核：16-bit RISC 25 MHz（含 LCD 控制器与 SD24）
- 存储/SDK 版本：128–512 KB Flash / 8–32 KB RAM（按型号）；TI CCS v12.x / MSP430-GCC 9.3.1.11
- 文档版本：TI MSP430F673x Datasheet SLAS731E, Pin Functions / LCD / SD24 / ADC12
- 表型/平台组：引脚映射（msp430）
- 核验日期：2026-12-16

## 12 个核心要点

1. **LCD 控制器**：复用/功能为 LCDCTL0/1、LCDMEMx、LCDAPCTL0/1；电气与使用约束：段码式 LCD（非点阵）；需配置偏置/Com 数并注意引脚复用与显示功耗。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
2. **P1.0–P1.7**（GPIO / Timer_A / USCI / 外部中断）：3.3V 逻辑；F6xx 端口功能按具体封装和型号（F6736/F6779/F6638）查 Pin Functions；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
3. **下载与调试接口（MSP430F6xx）** 支持 RST/NMI（SBW） / SBW: TEST + RST/NMI；边界条件：记录 MSP430F6xx 下载/调试引脚、电平与工具链（TI CCS v12.x / MSP430-GCC 9.3.1.11）；保留测试点/排针与恢复路径；避免外围电路把 BOOT/复位脚拉错；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
4. **ADC/模拟输入（MSP430F6xx）**：复用/功能为按数据手册；电气与使用约束：核对输入量程、参考电压、采样时间与校准；高阻信号源加运放缓冲/RC 滤波；模拟电源去耦；输入不得超 VDD/VREF。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
5. **P7.0–P7.7**（GPIO / ADC12 / SD24 / LCD（按型号））：F6xx 有 SD24 24-bit ΣΔ ADC（部分型号），模拟前端需差分/滤波设计；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
6. **电源/模拟参考** 支持 VCC 1.8–3.6V / AVCC / REF；边界条件：去耦 100nF+1uF；模拟输入/参考滤波；测低功耗断调试器/LED；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
7. **P9.0–P9.7 扩展口**：复用/功能为 GPIO / LCD / 外设（大封装）；电气与使用约束：F6779 等大封装；引脚映射查 datasheet；LCD 段码冲突注意。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
8. **P7.0–P7.7 SD24/ADC12**（SD24 差分输入 / ADC12 / GPIO（按型号））：SD24 24-bit 差分输入需滤波/基准；输入范围/配置查用户指南；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
9. **XT1/XT2 晶振** 支持 32.768kHz / 高频晶振；边界条件：RTC/LCD 用 32.768k；负载电容按晶体 CL；晶振失效标志；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
10. **P8.0–P8.3 扩展口**：复用/功能为 GPIO / LCD / 外设（大封装）；电气与使用约束：F6736/F6779 等封装有 P8；LaunchPad/最小系统引出以板卡为准。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
11. **SD24 差分输入**（SD24CCTLx / SD24MEMx / 外部 RC 滤波）：电能计量精密测量；差分输入/基准/校准；模拟地与数字地隔离；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
12. **GPIO 中断/低功耗** 支持 P1/P2 端口中断、LPM0–4；边界条件：唤醒源使能/清标志；测 µA 电流；未用引脚输出/上下拉；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。

## 对照表

| 引脚/焊盘 | 复用与功能 | 电气/约束 | 使用建议 |
| --- | --- | --- | --- |
| LCD 控制器 | LCDCTL0/1、LCDMEMx、LCDAPCTL0/1 | 段码式 LCD（非点阵）；需配置偏置/Com 数并注意引脚复用与显示功耗 | 按 MSP430F6xx 数据手册确认默认功能/上下拉后使用 |
| P1.0–P1.7 | GPIO / Timer_A / USCI / 外部中断 | 3.3V 逻辑；F6xx 端口功能按具体封装和型号（F6736/F6779/F6638）查 Pin Functions | 按 MSP430F6xx 数据手册确认默认功能/上下拉后使用 |
| 下载与调试接口（MSP430F6xx） | RST/NMI（SBW） / SBW: TEST + RST/NMI | 记录 MSP430F6xx 下载/调试引脚、电平与工具链（TI CCS v12.x / MSP430-GCC 9.3.1.11）；保留测试点/排针与恢复路径；避免外围电路把 BOOT/复位脚拉错 | 按 MSP430F6xx 数据手册确认默认功能/上下拉后使用 |
| ADC/模拟输入（MSP430F6xx） | 按数据手册 | 核对输入量程、参考电压、采样时间与校准；高阻信号源加运放缓冲/RC 滤波；模拟电源去耦；输入不得超 VDD/VREF | 按 MSP430F6xx 数据手册确认默认功能/上下拉后使用 |
| P7.0–P7.7 | GPIO / ADC12 / SD24 / LCD（按型号） | F6xx 有 SD24 24-bit ΣΔ ADC（部分型号），模拟前端需差分/滤波设计 | 按 MSP430F6xx 数据手册确认默认功能/上下拉后使用 |
| 电源/模拟参考 | VCC 1.8–3.6V / AVCC / REF | 去耦 100nF+1uF；模拟输入/参考滤波；测低功耗断调试器/LED | 按 MSP430F6xx 数据手册确认默认功能/上下拉后使用 |

## 命令 / 代码片段

```c
/* MSP430F6xx MSP430 寄存器级片段（CCS v12 / MSP430-GCC 9.3.1，） */
#include <msp430.h>
int main(void) {
    WDTCTL = WDTPW | WDTHOLD;  // 先停看门狗（必须带密码）
    P1DIR |= BIT0;             // P1.0 输出
    P1OUT |= BIT0;
    TA0CTL = TASSEL_2 | MC_1 | TACLR; // SMCLK 增计数
    TA0CCR0 = 1000;            // 按 SMCLK 频率计算周期
    TA0CCTL0 = CCIE;
    __bis_SR_register(LPM0_bits + GIE);
    // 备注：LCD 控制器
}
#pragma vector = TIMER0_A0_VECTOR
__interrupt void timer_a_isr(void) { P1OUT ^= BIT0; }
```

## 使用与核验建议

排查 MSP430F6xx 的「LCD 控制器」问题时，先对照本表确认 MSP430F6638 的默认态与硬件连接，再验证软件配置；不要一次修改多个寄存器/接线，修复后补一条回归测试防止复发。

## 易错点与边界条件

- 易错点：段码式 LCD（非点阵）；需配置偏置/Com 数并注意引脚复用与显示功耗。
- 边界条件：3.3V 逻辑；F6xx 端口功能按具体封装和型号（F6736/F6779/F6638）查 Pin Functions。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 MSP430F6xx 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 MSP430G2 LaunchPad 迁到 MSP430FR59xx 时：先核对目标平台 Pin Definitions/设备树中与「LCD 控制器」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「LCD 控制器」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

## 来源与口径

- TI MSP430F673x Datasheet SLAS731E, Pin Functions / LCD / SD24 / ADC12
- TI MSP430F5xx/6xx Family User's Guide SLAU208Q
- TI MSP430F6638 Datasheet SLAS680（按型号核对修订版）
- MSP430F6xx Datasheet Pin Definitions / TRM GPIO 章节（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：引脚映射 / r01-msp430f6xx-pinout-001](./r01-msp430f6xx-pinout-001.md)

---

**上一篇**：[MSP430F6xx 引脚映射速查表：串口/总线默认引脚（MSP430F6xx）（MSP430F](./r01-msp430f6xx-pinout-010.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[MSP430F6xx 移植/验证速查表：从 MSP430F6xx 迁到 MSP430FR59xx](./r01-msp430f6xx-porting-001.md)
