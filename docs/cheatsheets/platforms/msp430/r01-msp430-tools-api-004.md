---
title: "MSP430 工具与低功耗 API 对照速查表：ADC 读取（MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad）"
description: "MSP430 工具与低功耗 API 对照速查表：ADC 读取；适用 MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad 与 TI CCS v12.x / MSP430-GCC 9.3.1.11 / mspdebug 0.25 / MSP430Flasher 1.3。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/API 对照"
category: "硬件速查表"
platform: "msp430"
sheet_type: "API 对照"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "MSP430 工具与低功耗 / MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad / TI CCS v12.x / MSP430-GCC 9.3.1.11 / mspdebug 0.25 / MSP430Flasher 1.3"
sources:
  - "TI MSP430 Hardware Tools User's Guide SLAU278AF"
  - "TI MSP430x2xx / F5xx / FR58xx User's Guides（SLAU144J / SLAU208Q / SLAU367P）"
  - "TI MSP430-GCC 9.3.1.11 & mspdebug 0.25 Documentation"
  - "MSP430 工具与低功耗 官方 SDK API 参考与例程（2026-12 核验）"
---

# MSP430 工具与低功耗 API 对照速查表：ADC 读取（MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad）

> **适用型号/版本**：MSP430 工具与低功耗（代表型号：MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad）｜ **SDK/工具链**：TI CCS v12.x / MSP430-GCC 9.3.1.11 / mspdebug 0.25 / MSP430Flasher 1.3 ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad（MSP430 工具与低功耗）
- 芯片/内核：16-bit RISC 低功耗架构（统一 CCS/GCC + SBW 调试）
- 存储/SDK 版本：按目标型号（Flash/FRAM 与 RAM 不同）；TI CCS v12.x / MSP430-GCC 9.3.1.11 / mspdebug 0.25 / MSP430Flasher 1.3
- 文档版本：TI MSP430 Hardware Tools User's Guide SLAU278AF
- 表型/平台组：API 对照（msp430）
- 核验日期：2026-12-16

## 12 个核心要点

1. **ADC 读取**：Energia/Arduino：`Energia: analogRead(A0)`；寄存器/DriverLib：`G2 寄存器: ADC10CTL0/1、ADC10AE0、ADC10MEM；F5xx/FR59: ADC12CTL0/1/2、ADC12MEM、ADC12MCTL；DriverLib: ADC12_A_init/start`；差异/注意：G2 10-bit vs F5xx/FR59 12-bit；参考电压/采样时间/输入使能 AE0/PxSEL；多次平均/校准。
2. **睡眠/低功耗** — Energia/Arduino 写法：Energia: suspend/sleep（库有限）；寄存器/DriverLib 写法：寄存器: __bis_SR_register(LPM3_bits + GIE); / __low_power_mode_3; DriverLib: PCM_gotoLPM3；迁移边界：LPM 模式关闭时钟域不同；唤醒中断需使能；ISR 后恢复；测 µA 电流移除调试器/LED；注意初始化顺序/时钟与错误返回。
3. **UART 初始化/发送**：Energia/Arduino → Energia: Serial.begin(9600); Serial.print("hi"); Serial.available/read；寄存器/DriverLib → G2: UCA0CTL0/1=...; UCA0BR0/1; UCA0MCTL; UCA0TXBUF; F5xx eUSCI: UCA0CTLW0/UCA0BRW/UCA0MCTLW/UCA0TXBUF；关键差异：G2 USCI 与 F5xx eUSCI 寄存器名/结构不同；PxSEL 配置引脚；LaunchPad 虚拟串口；时钟源/波特率；封装时保留统一错误码与超时。
4. **看门狗**：Energia/Arduino：`Energia: 看门狗库/手动寄存器`；寄存器/DriverLib：`寄存器: WDTCTL = WDTPW | WDTHOLD; 喂狗/配置；DriverLib: WDT_A_hold(WDT_A_BASE) / WDT_A_initWatchdogTimer()`；差异/注意：上电默认 WDT 开启！启动先停狗；WDTCTL 写入必须带 WDTPW=0x5A00；超时周期按 SMCLK/ACLK 计算。
5. **Flash/FRAM 存储** — Energia/Arduino 写法：Energia: EEPROM 库（仅部分）/ FRAM 库；寄存器/DriverLib 写法：F5xx: FCTL1-4/FlashCtl；FR59: FRAM 直接地址写 + FRCTL0 等待周期/MPU；DriverLib: FRAMCtl_*；迁移边界：Flash 需擦除/写；FRAM 字节写但注意 FRWTH 等待周期与 MPU 边界；写期间处理中断/看门狗；数据校验；注意初始化顺序/时钟与错误返回。
6. **PWM 输出**：Energia/Arduino → Energia: analogWrite(pin, value)（库支持/引脚）；寄存器/DriverLib → 寄存器: Timer_A CCR 比较模式（OUTMOD）+ PxSEL 输出；DriverLib: Timer_A_initUpMode/Timer_A_outputPWM；关键差异：G2 Timer_A TA0/TA1；F5xx TA0/TA1/TA2/TB0；输出模式/CCR0/引脚复用；舵机 50Hz；封装时保留统一错误码与超时。
7. **定时器 PWM/捕获**：Energia/Arduino：`Energia: analogWrite/Tone/定时器库`；寄存器/DriverLib：` Timer_A/B: TAxCCTLx 配置 CAP/OUTMOD/CCIS；TAxCCRx 比较/捕获值`；差异/注意：输入捕获测脉宽/频率；输出比较 PWM；Timer_B 与 Timer_A 差异；时钟源 ACLK/SMCLK/TACLK。
8. **外部中断** — Energia/Arduino 写法：Energia: attachInterrupt(digitalPinToInterrupt(pin), isr, RISING)；寄存器/DriverLib 写法：寄存器: P1IES |= BITx; P1IE |= BITx; __enable_interrupt; #pragma vector=PORT1_VECTOR __interrupt void ...；迁移边界：G2/FR59 端口中断向量；F5xx 类似；ISR 中读 PxIV 清标志；低功耗唤醒源；消抖；注意初始化顺序/时钟与错误返回。
9. **SPI 收发**：Energia/Arduino → Energia: SPI.begin; SPI.transfer(data)（库）；寄存器/DriverLib → G2: UCB0CTL0/1、UCB0BR0/1、UCB0TXBUF/RXBUF；F5xx eUSCI_B: UCB0CTLW0/BRW/TXBUF/RXBUF；DriverLib: SPI_init...；关键差异：USCI/eUSCI_B 可配 SPI 或 I2C 但不能同时；CPOL/CPHA/位序；CS 软件控制；引脚映射；封装时保留统一错误码与超时。
10. **GPIO 输出**：Energia/Arduino：`Energia/Arduino: pinMode(PIN, OUTPUT); digitalWrite(PIN, HIGH)`；寄存器/DriverLib：`寄存器: P1DIR |= BIT0; P1OUT |= BIT0; / DriverLib: GPIO_setAsOutputPin(GPIO_PORT_P1, GPIO_PIN0); GPIO_setOutputHighOnPin()`；差异/注意：G2/F5xx 端口中断/寄存器结构相似；LaunchPad LED 引脚按板卡；未用引脚配置输出/上下拉降漏电。
11. **RTC 日历（F5xx）** — Energia/Arduino 写法：Energia: RTC 库有限/自定义；寄存器/DriverLib 写法：寄存器: RTCCTL01、RTCSEC/MIN/HOUR/DAY/MON/YEAR；RTCIV；DriverLib: RTC_C_initCalendar/configCalendarAlarm；迁移边界：需要 LFXT1 或 VLO；初始化要等 RTCREADY；BCD 编码；闹钟中断/低功耗唤醒；注意初始化顺序/时钟与错误返回。
12. **DriverLib vs 寄存器 vs Energia**：Energia/Arduino → Energia/Arduino: 引脚抽象、库封装；寄存器/DriverLib → TI DriverLib: API 函数（GPIO_setAsOutputPin 等）；寄存器直写；关键差异：DriverLib 可读性好/占 Flash 略大；寄存器最省资源但易错；Energia 快速原型/兼容 Arduino 库；封装时保留统一错误码与超时。

## 对照表

| 功能 | API A（Energia/Arduino） | API B（寄存器/DriverLib） | 差异/注意 |
| --- | --- | --- | --- |
| ADC 读取 | Energia: analogRead(A0) | G2 寄存器: ADC10CTL0/1、ADC10AE0、ADC10MEM；F5xx/FR59: ADC12CTL0/1/2、ADC12MEM、ADC12MCTL；DriverLib: ADC12_A_init/start | G2 10-bit vs F5xx/FR59 12-bit；参考电压/采样时间/输入使能 AE0/PxSEL；多次平均/校准 |
| 睡眠/低功耗 | Energia: suspend/sleep（库有限） | 寄存器: __bis_SR_register(LPM3_bits + GIE); / __low_power_mode_3; DriverLib: PCM_gotoLPM3 | LPM 模式关闭时钟域不同；唤醒中断需使能；ISR 后恢复；测 µA 电流移除调试器/LED |
| UART 初始化/发送 | Energia: Serial.begin(9600); Serial.print("hi"); Serial.available/read | G2: UCA0CTL0/1=...; UCA0BR0/1; UCA0MCTL; UCA0TXBUF; F5xx eUSCI: UCA0CTLW0/UCA0BRW/UCA0MCTLW/UCA0TXBUF | G2 USCI 与 F5xx eUSCI 寄存器名/结构不同；PxSEL 配置引脚；LaunchPad 虚拟串口；时钟源/波特率 |
| 看门狗 | Energia: 看门狗库/手动寄存器 | 寄存器: WDTCTL = WDTPW \| WDTHOLD; 喂狗/配置；DriverLib: WDT_A_hold(WDT_A_BASE) / WDT_A_initWatchdogTimer | 上电默认 WDT 开启！启动先停狗；WDTCTL 写入必须带 WDTPW=0x5A00；超时周期按 SMCLK/ACLK 计算 |
| Flash/FRAM 存储 | Energia: EEPROM 库（仅部分）/ FRAM 库 | F5xx: FCTL1-4/FlashCtl；FR59: FRAM 直接地址写 + FRCTL0 等待周期/MPU；DriverLib: FRAMCtl_* | Flash 需擦除/写；FRAM 字节写但注意 FRWTH 等待周期与 MPU 边界；写期间处理中断/看门狗；数据校验 |
| PWM 输出 | Energia: analogWrite(pin, value)（库支持/引脚） | 寄存器: Timer_A CCR 比较模式（OUTMOD）+ PxSEL 输出；DriverLib: Timer_A_initUpMode/Timer_A_outputPWM | G2 Timer_A TA0/TA1；F5xx TA0/TA1/TA2/TB0；输出模式/CCR0/引脚复用；舵机 50Hz |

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
    // 备注：ADC 读取
}
#pragma vector = TIMER0_A0_VECTOR
__interrupt void timer_a_isr(void) { P1OUT ^= BIT0; }
```

## 使用与核验建议

本页聚焦 MSP430 工具与低功耗的「ADC 读取」：设计/调试阶段先核对数据手册对应章节与板卡原理图，保留 MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad 的调试与恢复入口；量产前对电气边界、错误码与命令版本做二次复核。

## 易错点与边界条件

- 易错点：G2 10-bit vs F5xx/FR59 12-bit；参考电压/采样时间/输入使能 AE0/PxSEL；多次平均/校准。
- 边界条件：LPM 模式关闭时钟域不同；唤醒中断需使能；ISR 后恢复；测 µA 电流移除调试器/LED。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 MSP430 工具与低功耗对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 MSP430F6xx 迁到 MSP430FR59xx 时：先核对目标平台 Pin Definitions/设备树中与「ADC 读取」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「ADC 读取」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

## 来源与口径

- TI MSP430 Hardware Tools User's Guide SLAU278AF
- TI MSP430x2xx / F5xx / FR58xx User's Guides（SLAU144J / SLAU208Q / SLAU367P）
- TI MSP430-GCC 9.3.1.11 & mspdebug 0.25 Documentation
- MSP430 工具与低功耗官方 SDK API 参考与例程（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：API 对照 / r01-msp430-tools-api-002](./r01-msp430-tools-api-002.md)

---

**上一篇**：[MSP430 工具与低功耗 API 对照速查表：RTC/时钟配置（G2）（MSP430G2553](./r01-msp430-tools-api-003.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[MSP430 工具与低功耗错误码速查表：SPI 通信错位/读回 0xFF（MSP430G255](./r01-msp430-tools-error-001.md)
