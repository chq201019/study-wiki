---
title: "MSP430 工具与低功耗引脚映射速查表：电源去耦（MSP430G2553 / F5529 / F6736 / FR5969）"
description: "MSP430 工具与低功耗引脚映射速查表：电源去耦；适用 MSP430G2553 / F5529 / F6736 / FR5969 与 TI CCS v12.x / MSP430-GCC 9.3.1.11 / mspdebug 0.25 / MSP430Flasher 1.3。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/引脚映射"
category: "硬件速查表"
platform: "msp430"
sheet_type: "引脚映射"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "MSP430 工具与低功耗 / MSP430G2553 / F5529 / F6736 / FR5969 / TI CCS v12.x / MSP430-GCC 9.3.1.11 / mspdebug 0.25 / MSP430Flasher 1.3"
sources:
  - "TI MSP430 Hardware Tools User's Guide SLAU278AF"
  - "TI MSP430x2xx / F5xx / FR58xx User's Guides（SLAU144J / SLAU208Q / SLAU367P）"
  - "TI MSP430-GCC 9.3.1.11 & mspdebug 0.25 Documentation"
  - "MSP430 工具与低功耗 Datasheet Pin Definitions / TRM GPIO 章节（2026-12 核验）"
---

# MSP430 工具与低功耗引脚映射速查表：电源去耦（MSP430G2553 / F5529 / F6736 / FR5969）

> **适用型号/版本**：MSP430 工具与低功耗（代表型号：MSP430G2553 / F5529 / F6736 / FR5969）｜ **SDK/工具链**：TI CCS v12.x / MSP430-GCC 9.3.1.11 / mspdebug 0.25 / MSP430Flasher 1.3 ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：MSP430G2553 / F5529 / F6736 / FR5969（MSP430 工具与低功耗）
- 芯片/内核：16-bit RISC 低功耗架构（统一 CCS/GCC + SBW 调试）
- 存储/SDK 版本：按目标型号（Flash/FRAM 与 RAM 不同）；TI CCS v12.x / MSP430-GCC 9.3.1.11 / mspdebug 0.25 / MSP430Flasher 1.3
- 文档版本：TI MSP430 Hardware Tools User's Guide SLAU278AF
- 表型/平台组：引脚映射（msp430）
- 核验日期：2026-12-16

## 12 个核心要点

1. **电源去耦**：复用/功能为每颗 VCC 引脚 100nF 去耦电容 + 1uF 体电容；电气与使用约束：模拟参考/ADC 输入加 100nF；大电流外设独立供电共地。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
2. **低功耗模式**（LPM0（CPU off）/ LPM1 / LPM2 / LPM3 / LPM4 / LPM4.5）：进入用 __bis_SR_register(LPMx_bits + GIE)；唤醒源需开启中断并清标志；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
3. **启动与复位** 支持 PUC / POR / BOR / WDT / 复位向量 0xFFFE；边界条件：程序入口在复位向量；中断向量表与 startup 文件需匹配型号；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
4. **看门狗**：复用/功能为 WDTCTL = WDTPW | WDTHOLD / WDT+ 定时喂狗；电气与使用约束：写 WDTCTL 必须带 0x5A00 密码；上电默认开启 WDT，忘记停狗会循环复位。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
5. **调试器**（eZ-FET / MSP-FET / MSP-FET430UIF / LaunchPad 板载调试器）：固件版本过旧会导致 CCS 识别失败；Windows 需驱动，Linux 需 udev 权限；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
6. **ADC/模拟输入（MSP430 工具与低功耗）** 支持按数据手册；边界条件：核对输入量程、参考电压、采样时间与校准；高阻信号源加运放缓冲/RC 滤波；模拟电源去耦；输入不得超 VDD/VREF；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
7. **SBW 调试接口**：复用/功能为 TEST (SBWTDIO) + RST/NMI (SBWTCK) + VCC + GND；电气与使用约束：仅接 TX/RX 不适用于 MSP430；eZ-FET/LaunchPad 需隔离跳帽。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
8. **Flash / FRAM 读写**（FlashCtl / FRAMCtl（FR 系列）/ IAP）：Flash 需先擦除后写；FRAM 可直接写但注意等待周期与 MPU 保护；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
9. **定时器唤醒** 支持 Timer_A/Timer_B CCR + 中断；边界条件：低功耗定时用 ACLK 32.768kHz；周期计算注意 SMCLK/ACLK 分频；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
10. **GPIO 中断唤醒**：复用/功能为 PxDIR/PxOUT/PxREN/PxIES/PxIE/PxIFG/PxIV；电气与使用约束：唤醒后读 PxIV 清标志；注意 P1/P2 中断向量与端口分组。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
11. **下载与调试接口（MSP430 工具与低功耗）**（RST/NMI（SBW） / SBW: TEST + RST/NMI）：记录 MSP430 工具与低功耗下载/调试引脚、电平与工具链（TI CCS v12.x / MSP430-GCC 9.3.1.11 / mspdebug 0.25 / MSP430Flasher 1.3）；保留测试点/排针与恢复路径；避免外围电路把 BOOT/复位脚拉错；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
12. **时钟故障** 支持 LFXT1 失效标志 / UCS 故障标志；边界条件：晶振负载电容不匹配会停振；可先切内部 DCO 调试确认；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。

## 对照表

| 引脚/焊盘 | 复用与功能 | 电气/约束 | 使用建议 |
| --- | --- | --- | --- |
| 电源去耦 | 每颗 VCC 引脚 100nF 去耦电容 + 1uF 体电容 | 模拟参考/ADC 输入加 100nF；大电流外设独立供电共地 | 按 MSP430 工具与低功耗数据手册确认默认功能/上下拉后使用 |
| 低功耗模式 | LPM0（CPU off）/ LPM1 / LPM2 / LPM3 / LPM4 / LPM4.5 | 进入用 __bis_SR_register(LPMx_bits + GIE)；唤醒源需开启中断并清标志 | 按 MSP430 工具与低功耗数据手册确认默认功能/上下拉后使用 |
| 启动与复位 | PUC / POR / BOR / WDT / 复位向量 0xFFFE | 程序入口在复位向量；中断向量表与 startup 文件需匹配型号 | 按 MSP430 工具与低功耗数据手册确认默认功能/上下拉后使用 |
| 看门狗 | WDTCTL = WDTPW \| WDTHOLD / WDT+ 定时喂狗 | 写 WDTCTL 必须带 0x5A00 密码；上电默认开启 WDT，忘记停狗会循环复位 | 按 MSP430 工具与低功耗数据手册确认默认功能/上下拉后使用 |
| 调试器 | eZ-FET / MSP-FET / MSP-FET430UIF / LaunchPad 板载调试器 | 固件版本过旧会导致 CCS 识别失败；Windows 需驱动，Linux 需 udev 权限 | 按 MSP430 工具与低功耗数据手册确认默认功能/上下拉后使用 |
| ADC/模拟输入（MSP430 工具与低功耗） | 按数据手册 | 核对输入量程、参考电压、采样时间与校准；高阻信号源加运放缓冲/RC 滤波；模拟电源去耦；输入不得超 VDD/VREF | 按 MSP430 工具与低功耗数据手册确认默认功能/上下拉后使用 |

## 命令 / 代码片段

```c
/* MSP430 工具与低功耗 MSP430 寄存器级片段（CCS v12 / MSP430-GCC 9.3.1，） */
#include <msp430.h>
int main(void) {
    WDTCTL = WDTPW | WDTHOLD;  // 先停看门狗（必须带密码）
    P1DIR |= BIT0;             // P1.0 输出
    P1OUT |= BIT0;
    TA0CTL = TASSEL_2 | MC_1 | TACLR; // SMCLK 增计数
    TA0CCR0 = 1000;            // 按 SMCLK 频率计算周期
    TA0CCTL0 = CCIE;
    __bis_SR_register(LPM0_bits + GIE);
    // 备注：电源去耦
}
#pragma vector = TIMER0_A0_VECTOR
__interrupt void timer_a_isr(void) { P1OUT ^= BIT0; }
```

## 使用与核验建议

排查 MSP430 工具与低功耗的「电源去耦」问题时，先对照本表确认 MSP430G2553 / F5529 / F6736 / FR5969 的默认态与硬件连接，再验证软件配置；不要一次修改多个寄存器/接线，修复后补一条回归测试防止复发。

## 易错点与边界条件

- 易错点：模拟参考/ADC 输入加 100nF；大电流外设独立供电共地。
- 边界条件：进入用 __bis_SR_register(LPMx_bits + GIE)；唤醒源需开启中断并清标志。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 MSP430 工具与低功耗对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 MSP430G2 LaunchPad 迁到 MSP430FR59xx 时：先核对目标平台 Pin Definitions/设备树中与「电源去耦」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「电源去耦」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

## 来源与口径

- TI MSP430 Hardware Tools User's Guide SLAU278AF
- TI MSP430x2xx / F5xx / FR58xx User's Guides（SLAU144J / SLAU208Q / SLAU367P）
- TI MSP430-GCC 9.3.1.11 & mspdebug 0.25 Documentation
- MSP430 工具与低功耗 Datasheet Pin Definitions / TRM GPIO 章节（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：引脚映射 / r01-msp430-tools-pinout-006](./r01-msp430-tools-pinout-006.md)

---

**上一篇**：[MSP430 工具与低功耗外设/寄存器速查表：JTAG / SBW 调试（MSP-EXP430](./r01-msp430-tools-periph-006.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[MSP430 工具与低功耗引脚映射速查表：启动与复位（MSP-EXP430G2ET / F55](./r01-msp430-tools-pinout-002.md)
