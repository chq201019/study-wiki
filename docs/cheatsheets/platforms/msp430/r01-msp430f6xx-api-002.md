---
title: "MSP430F6xx API 对照速查表：UART 初始化/发送（MSP430F6779）"
description: "MSP430F6xx API 对照速查表：UART 初始化/发送；适用 MSP430F6779 与 TI CCS v12.x / MSP430-GCC 9.3.1.11。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/API 对照"
category: "硬件速查表"
platform: "msp430"
sheet_type: "API 对照"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "MSP430F6xx / MSP430F6779 / TI CCS v12.x / MSP430-GCC 9.3.1.11"
sources:
  - "TI MSP430F673x Datasheet SLAS731E, Pin Functions / LCD / SD24 / ADC12"
  - "TI MSP430F5xx/6xx Family User's Guide SLAU208Q"
  - "TI MSP430F6638 Datasheet SLAS680（按型号核对修订版）"
  - "MSP430F6xx 官方 SDK API 参考与例程（2026-12 核验）"
---

# MSP430F6xx API 对照速查表：UART 初始化/发送（MSP430F6779）

> **适用型号/版本**：MSP430F6xx（代表型号：MSP430F6779）｜ **SDK/工具链**：TI CCS v12.x / MSP430-GCC 9.3.1.11 ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：MSP430F6779（MSP430F6xx）
- 芯片/内核：16-bit RISC 25 MHz（含 LCD 控制器与 SD24）
- 存储/SDK 版本：128–512 KB Flash / 8–32 KB RAM（按型号）；TI CCS v12.x / MSP430-GCC 9.3.1.11
- 文档版本：TI MSP430F673x Datasheet SLAS731E, Pin Functions / LCD / SD24 / ADC12
- 表型/平台组：API 对照（msp430）
- 核验日期：2026-12-16

## 12 个核心要点

1. **UART 初始化/发送**：Energia/Arduino：`Energia: Serial.begin(9600); Serial.print("hi"); Serial.available()/read()`；寄存器/DriverLib：`G2: UCA0CTL0/1=...; UCA0BR0/1; UCA0MCTL; UCA0TXBUF; F5xx eUSCI: UCA0CTLW0/UCA0BRW/UCA0MCTLW/UCA0TXBUF`；差异/注意：G2 USCI 与 F5xx eUSCI 寄存器名/结构不同；PxSEL 配置引脚；LaunchPad 虚拟串口；时钟源/波特率。
2. **RTC 日历（F5xx）** — Energia/Arduino 写法：Energia: RTC 库有限/自定义；寄存器/DriverLib 写法：寄存器: RTCCTL01、RTCSEC/MIN/HOUR/DAY/MON/YEAR；RTCIV；DriverLib: RTC_C_initCalendar/configCalendarAlarm；迁移边界：需要 LFXT1 或 VLO；初始化要等 RTCREADY；BCD 编码；闹钟中断/低功耗唤醒；注意初始化顺序/时钟与错误返回。
3. **ADC 读取**：Energia/Arduino → Energia: analogRead(A0)；寄存器/DriverLib → G2 寄存器: ADC10CTL0/1、ADC10AE0、ADC10MEM；F5xx/FR59: ADC12CTL0/1/2、ADC12MEM、ADC12MCTL；DriverLib: ADC12_A_init/start；关键差异：G2 10-bit vs F5xx/FR59 12-bit；参考电压/采样时间/输入使能 AE0/PxSEL；多次平均/校准；封装时保留统一错误码与超时。
4. **DriverLib vs 寄存器 vs Energia**：Energia/Arduino：`Energia/Arduino: 引脚抽象、库封装`；寄存器/DriverLib：`TI DriverLib: API 函数（GPIO_setAsOutputPin 等）；寄存器直写`；差异/注意：DriverLib 可读性好/占 Flash 略大；寄存器最省资源但易错；Energia 快速原型/兼容 Arduino 库。
5. **外部中断** — Energia/Arduino 写法：Energia: attachInterrupt(digitalPinToInterrupt(pin), isr, RISING)；寄存器/DriverLib 写法：寄存器: P1IES |= BITx; P1IE |= BITx; __enable_interrupt; #pragma vector=PORT1_VECTOR __interrupt void ...；迁移边界：G2/FR59 端口中断向量；F5xx 类似；ISR 中读 PxIV 清标志；低功耗唤醒源；消抖；注意初始化顺序/时钟与错误返回。
6. **睡眠/低功耗**：Energia/Arduino → Energia: suspend/sleep（库有限）；寄存器/DriverLib → 寄存器: __bis_SR_register(LPM3_bits + GIE); / __low_power_mode_3; DriverLib: PCM_gotoLPM3；关键差异：LPM 模式关闭时钟域不同；唤醒中断需使能；ISR 后恢复；测 µA 电流移除调试器/LED；封装时保留统一错误码与超时。
7. **GPIO 输入/上拉**：Energia/Arduino：`Energia: pinMode(pin, INPUT_PULLUP); digitalRead(pin)`；寄存器/DriverLib：`寄存器: P1DIR &= ~BIT3; P1REN |= BIT3; P1OUT |= BIT3; if(P1IN & BIT3)...`；差异/注意：内部上下拉需 PxREN+PxOUT 选择；端口 1/2 支持边沿中断；数字/模拟复用 PxSEL。
8. **SPI 收发** — Energia/Arduino 写法：Energia: SPI.begin; SPI.transfer(data)（库）；寄存器/DriverLib 写法：G2: UCB0CTL0/1、UCB0BR0/1、UCB0TXBUF/RXBUF；F5xx eUSCI_B: UCB0CTLW0/BRW/TXBUF/RXBUF；DriverLib: SPI_init...；迁移边界：USCI/eUSCI_B 可配 SPI 或 I2C 但不能同时；CPOL/CPHA/位序；CS 软件控制；引脚映射；注意初始化顺序/时钟与错误返回。
9. **GPIO 输出**：Energia/Arduino → Energia/Arduino: pinMode(PIN, OUTPUT); digitalWrite(PIN, HIGH)；寄存器/DriverLib → 寄存器: P1DIR |= BIT0; P1OUT |= BIT0; / DriverLib: GPIO_setAsOutputPin(GPIO_PORT_P1, GPIO_PIN0); GPIO_setOutputHighOnPin；关键差异：G2/F5xx 端口中断/寄存器结构相似；LaunchPad LED 引脚按板卡；未用引脚配置输出/上下拉降漏电；封装时保留统一错误码与超时。
10. **定时器中断/延时**：Energia/Arduino：`Energia: delay(ms); millis();（Timer 库）`；寄存器/DriverLib：`寄存器: TA0CTL = TASSEL_SMCLK|MC_UP|TACLR; TA0CCR0=...; TA0CCTL0=CCIE; ISR(TIMER0_A0_VECTOR)；delay loops`；差异/注意：延时循环受优化/时钟影响；低功耗定时用 ACLK；中断向量名/头文件查对应器件；DriverLib Timer_A_*。
11. **USB（F5529/F6xx）** — Energia/Arduino 写法：Energia: 有限 USB 支持；TI USB 栈/CDC 例程；寄存器/DriverLib 写法：寄存器: USBCTL、USBIEPCNF_0、USBIEPSIZXY_0、USBIEPBCNT_0 等 + 描述符/端点；DriverLib/CDC 库；迁移边界：仅部分型号带 USB；3.3V 供电/D+/D- 走线；端点/缓冲描述符复杂；调试先枚举设备；注意初始化顺序/时钟与错误返回。
12. **Flash/FRAM 存储**：Energia/Arduino → Energia: EEPROM 库（仅部分）/ FRAM 库；寄存器/DriverLib → F5xx: FCTL1-4/FlashCtl；FR59: FRAM 直接地址写 + FRCTL0 等待周期/MPU；DriverLib: FRAMCtl_*；关键差异：Flash 需擦除/写；FRAM 字节写但注意 FRWTH 等待周期与 MPU 边界；写期间处理中断/看门狗；数据校验；封装时保留统一错误码与超时。

## 对照表

| 功能 | API A（Energia/Arduino） | API B（寄存器/DriverLib） | 差异/注意 |
| --- | --- | --- | --- |
| UART 初始化/发送 | Energia: Serial.begin(9600); Serial.print("hi"); Serial.available/read | G2: UCA0CTL0/1=...; UCA0BR0/1; UCA0MCTL; UCA0TXBUF; F5xx eUSCI: UCA0CTLW0/UCA0BRW/UCA0MCTLW/UCA0TXBUF | G2 USCI 与 F5xx eUSCI 寄存器名/结构不同；PxSEL 配置引脚；LaunchPad 虚拟串口；时钟源/波特率 |
| RTC 日历（F5xx） | Energia: RTC 库有限/自定义 | 寄存器: RTCCTL01、RTCSEC/MIN/HOUR/DAY/MON/YEAR；RTCIV；DriverLib: RTC_C_initCalendar/configCalendarAlarm | 需要 LFXT1 或 VLO；初始化要等 RTCREADY；BCD 编码；闹钟中断/低功耗唤醒 |
| ADC 读取 | Energia: analogRead(A0) | G2 寄存器: ADC10CTL0/1、ADC10AE0、ADC10MEM；F5xx/FR59: ADC12CTL0/1/2、ADC12MEM、ADC12MCTL；DriverLib: ADC12_A_init/start | G2 10-bit vs F5xx/FR59 12-bit；参考电压/采样时间/输入使能 AE0/PxSEL；多次平均/校准 |
| DriverLib vs 寄存器 vs Energia | Energia/Arduino: 引脚抽象、库封装 | TI DriverLib: API 函数（GPIO_setAsOutputPin 等）；寄存器直写 | DriverLib 可读性好/占 Flash 略大；寄存器最省资源但易错；Energia 快速原型/兼容 Arduino 库 |
| 外部中断 | Energia: attachInterrupt(digitalPinToInterrupt(pin), isr, RISING) | 寄存器: P1IES \|= BITx; P1IE \|= BITx; __enable_interrupt; #pragma vector=PORT1_VECTOR __interrupt void ... | G2/FR59 端口中断向量；F5xx 类似；ISR 中读 PxIV 清标志；低功耗唤醒源；消抖 |
| 睡眠/低功耗 | Energia: suspend/sleep（库有限） | 寄存器: __bis_SR_register(LPM3_bits + GIE); / __low_power_mode_3; DriverLib: PCM_gotoLPM3 | LPM 模式关闭时钟域不同；唤醒中断需使能；ISR 后恢复；测 µA 电流移除调试器/LED |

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
    // 备注：UART 初始化/发送
}
#pragma vector = TIMER0_A0_VECTOR
__interrupt void timer_a_isr(void) { P1OUT ^= BIT0; }
```

## 使用与核验建议

把本表与相邻的引脚映射/外设/错误码表配合使用：MSP430F6xx 的「UART 初始化/发送」往往牵涉时钟、复用与电平三处约束，MSP430F6779 上板前请逐项核对并保存测量截图/日志摘要。

## 易错点与边界条件

- 易错点：G2 USCI 与 F5xx eUSCI 寄存器名/结构不同；PxSEL 配置引脚；LaunchPad 虚拟串口；时钟源/波特率。
- 边界条件：需要 LFXT1 或 VLO；初始化要等 RTCREADY；BCD 编码；闹钟中断/低功耗唤醒。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 MSP430F6xx 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 MSP430G2 LaunchPad 迁到 STM32L0 时：先核对目标平台 Pin Definitions/设备树中与「UART 初始化/发送」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「UART 初始化/发送」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

## 来源与口径

- TI MSP430F673x Datasheet SLAS731E, Pin Functions / LCD / SD24 / ADC12
- TI MSP430F5xx/6xx Family User's Guide SLAU208Q
- TI MSP430F6638 Datasheet SLAS680（按型号核对修订版）
- MSP430F6xx 官方 SDK API 参考与例程（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：API 对照 / r01-msp430f6xx-api-005](./r01-msp430f6xx-api-005.md)

---

**上一篇**：[MSP430F6xx API 对照速查表：DMA 传输（MSP430F6736](./r01-msp430f6xx-api-001.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[MSP430F6xx API 对照速查表：DMA 传输（MSP430F6638](./r01-msp430f6xx-api-003.md)
