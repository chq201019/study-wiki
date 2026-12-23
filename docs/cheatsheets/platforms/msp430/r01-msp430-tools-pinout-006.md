---
title: "MSP430 工具与低功耗引脚映射速查表：下载与调试接口（MSP430 工具与低功耗）（MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad）"
description: "MSP430 工具与低功耗引脚映射速查表：下载与调试接口（MSP430 工具与低功耗）；适用 MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad 与 TI CCS v12.x / MSP430-GCC 9.3.1.11 / mspdebug 0.25 / MSP430Flasher 1.3。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/引脚映射"
category: "硬件速查表"
platform: "msp430"
sheet_type: "引脚映射"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "MSP430 工具与低功耗 / MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad / TI CCS v12.x / MSP430-GCC 9.3.1.11 / mspdebug 0.25 / MSP430Flasher 1.3"
sources:
  - "TI MSP430 Hardware Tools User's Guide SLAU278AF"
  - "TI MSP430x2xx / F5xx / FR58xx User's Guides（SLAU144J / SLAU208Q / SLAU367P）"
  - "TI MSP430-GCC 9.3.1.11 & mspdebug 0.25 Documentation"
  - "MSP430 工具与低功耗 Datasheet Pin Definitions / TRM GPIO 章节（2026-12 核验）"
---

# MSP430 工具与低功耗引脚映射速查表：下载与调试接口（MSP430 工具与低功耗）（MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad）

> **适用型号/版本**：MSP430 工具与低功耗（代表型号：MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad）｜ **SDK/工具链**：TI CCS v12.x / MSP430-GCC 9.3.1.11 / mspdebug 0.25 / MSP430Flasher 1.3 ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad（MSP430 工具与低功耗）
- 芯片/内核：16-bit RISC 低功耗架构（统一 CCS/GCC + SBW 调试）
- 存储/SDK 版本：按目标型号（Flash/FRAM 与 RAM 不同）；TI CCS v12.x / MSP430-GCC 9.3.1.11 / mspdebug 0.25 / MSP430Flasher 1.3
- 文档版本：TI MSP430 Hardware Tools User's Guide SLAU278AF
- 表型/平台组：引脚映射（msp430）
- 核验日期：2026-12-16

## 12 个核心要点

1. **下载与调试接口（MSP430 工具与低功耗）**：复用/功能为 RST/NMI（SBW） / SBW: TEST + RST/NMI；电气与使用约束：记录 MSP430 工具与低功耗下载/调试引脚、电平与工具链（TI CCS v12.x / MSP430-GCC 9.3.1.11 / mspdebug 0.25 / MSP430Flasher 1.3）；保留测试点/排针与恢复路径；避免外围电路把 BOOT/复位脚拉错。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
2. **ADC 采样**（ADC10（G2）/ ADC12（F5xx/FR59））：模拟输入需配置 AE0 / 参考电压 / 采样时间；输入电压不可超 VCC；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
3. **低功耗/唤醒（MSP430 工具与低功耗）** 支持目标 1.8–3.6V；SBW 调试需 TEST/RST/GND/VCC 四线；低功耗电流 µA 级；边界条件：核对睡眠模式关闭的时钟域/内存保持/唤醒源与唤醒时间；进入前处理未用外设与引脚上下拉；断开调试器/LED 实测休眠电流；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
4. **烧录命令**：复用/功能为 mspdebug tilib "prog main.hex" / MSP430Flasher；电气与使用约束：tilib 驱动需匹配调试器；Erase 后重新 prog；注意锁定位/BSL。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
5. **ADC/模拟输入（MSP430 工具与低功耗）**（按数据手册）：核对输入量程、参考电压、采样时间与校准；高阻信号源加运放缓冲/RC 滤波；模拟电源去耦；输入不得超 VDD/VREF；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
6. **调试器** 支持 eZ-FET / MSP-FET / MSP-FET430UIF / LaunchPad 板载调试器；边界条件：固件版本过旧会导致 CCS 识别失败；Windows 需驱动，Linux 需 udev 权限；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
7. **Flash/PSRAM/存储占用（MSP430 工具与低功耗）**：复用/功能为按目标型号（Flash/FRAM 与 RAM 不同）；电气与使用约束：模组内部 Flash/PSRAM 占用引脚禁止外接；核对分区表/链接脚本/擦写保护与启动偏移；Flash 写期间注意取指停顿/断电保护。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
8. **时钟故障**（LFXT1 失效标志 / UCS 故障标志）：晶振负载电容不匹配会停振；可先切内部 DCO 调试确认；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
9. **时钟配置** 支持 DCO/BCSCTL（G2）或 UCS（F5xx/FR59）；边界条件：ACLK/SMCLK/MCLK 源与分频影响 UART 波特率与低功耗模式；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
10. **启动与复位**：复用/功能为 PUC / POR / BOR / WDT / 复位向量 0xFFFE；电气与使用约束：程序入口在复位向量；中断向量表与 startup 文件需匹配型号。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
11. **GPIO 中断唤醒**（PxDIR/PxOUT/PxREN/PxIES/PxIE/PxIFG/PxIV）：唤醒后读 PxIV 清标志；注意 P1/P2 中断向量与端口分组；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
12. **Flash / FRAM 读写** 支持 FlashCtl / FRAMCtl（FR 系列）/ IAP；边界条件：Flash 需先擦除后写；FRAM 可直接写但注意等待周期与 MPU 保护；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。

## 对照表

| 引脚/焊盘 | 复用与功能 | 电气/约束 | 使用建议 |
| --- | --- | --- | --- |
| 下载与调试接口（MSP430 工具与低功耗） | RST/NMI（SBW） / SBW: TEST + RST/NMI | 记录 MSP430 工具与低功耗下载/调试引脚、电平与工具链（TI CCS v12.x / MSP430-GCC 9.3.1.11 / mspdebug 0.25 / MSP430Flasher 1.3）；保留测试点/排针与恢复路径；避免外围电路把 BOOT/复位脚拉错 | 按 MSP430 工具与低功耗数据手册确认默认功能/上下拉后使用 |
| ADC 采样 | ADC10（G2）/ ADC12（F5xx/FR59） | 模拟输入需配置 AE0 / 参考电压 / 采样时间；输入电压不可超 VCC | 按 MSP430 工具与低功耗数据手册确认默认功能/上下拉后使用 |
| 低功耗/唤醒（MSP430 工具与低功耗） | 目标 1.8–3.6V；SBW 调试需 TEST/RST/GND/VCC 四线；低功耗电流 µA 级 | 核对睡眠模式关闭的时钟域/内存保持/唤醒源与唤醒时间；进入前处理未用外设与引脚上下拉；断开调试器/LED 实测休眠电流 | 按 MSP430 工具与低功耗数据手册确认默认功能/上下拉后使用 |
| 烧录命令 | mspdebug tilib "prog main.hex" / MSP430Flasher | tilib 驱动需匹配调试器；Erase 后重新 prog；注意锁定位/BSL | 按 MSP430 工具与低功耗数据手册确认默认功能/上下拉后使用 |
| ADC/模拟输入（MSP430 工具与低功耗） | 按数据手册 | 核对输入量程、参考电压、采样时间与校准；高阻信号源加运放缓冲/RC 滤波；模拟电源去耦；输入不得超 VDD/VREF | 按 MSP430 工具与低功耗数据手册确认默认功能/上下拉后使用 |
| 调试器 | eZ-FET / MSP-FET / MSP-FET430UIF / LaunchPad 板载调试器 | 固件版本过旧会导致 CCS 识别失败；Windows 需驱动，Linux 需 udev 权限 | 按 MSP430 工具与低功耗数据手册确认默认功能/上下拉后使用 |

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
    // 备注：下载与调试接口（MSP430 工具与低功耗）
}
#pragma vector = TIMER0_A0_VECTOR
__interrupt void timer_a_isr(void) { P1OUT ^= BIT0; }
```

## 使用与核验建议

在 MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad 上落实「下载与调试接口（MSP430 工具与低功耗）」时，建议先跑最小例程验证时钟与串口，再接入本表列出的外设/命令；遇到异常按「供电→时钟→复位/BOOT→引脚复用→电平→协议」顺序排除。

## 易错点与边界条件

- 易错点：记录 MSP430 工具与低功耗下载/调试引脚、电平与工具链（TI CCS v12.x / MSP430-GCC 9.3.1.11 / mspdebug 0.25 / MSP430Flasher 1.3）；保留测试点/排针与恢复路径；避免外围电路把 BOOT/复位脚拉错。
- 边界条件：模拟输入需配置 AE0 / 参考电压 / 采样时间；输入电压不可超 VCC。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 MSP430 工具与低功耗对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 MSP430G2 LaunchPad 迁到 MSP430FR59xx 时：先核对目标平台 Pin Definitions/设备树中与「下载与调试接口（MSP430 工具与低功耗）」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「下载与调试接口（MSP430 工具与低功耗）」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：引脚映射 / r01-msp430-tools-pinout-005](./r01-msp430-tools-pinout-005.md)

---

**上一篇**：[MSP430 工具与低功耗引脚映射速查表：定时器唤醒（MSP430G2553 / F5529](./r01-msp430-tools-pinout-005.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[MSP430 工具与低功耗移植/验证速查表：从 MSP430G2 LaunchPad 迁到 S](./r01-msp430-tools-porting-001.md)
