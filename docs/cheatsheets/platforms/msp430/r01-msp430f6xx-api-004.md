---
title: "MSP430F6xx API 对照速查表：Flash/FRAM 存储（MSP430F67791）"
description: "MSP430F6xx API 对照速查表：Flash/FRAM 存储；适用 MSP430F67791 与 TI CCS v12.x / MSP430-GCC 9.3.1.11。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/API 对照"
category: "硬件速查表"
platform: "msp430"
sheet_type: "API 对照"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "MSP430F6xx / MSP430F67791 / TI CCS v12.x / MSP430-GCC 9.3.1.11"
sources:
  - "TI MSP430F673x Datasheet SLAS731E, Pin Functions / LCD / SD24 / ADC12"
  - "TI MSP430F5xx/6xx Family User's Guide SLAU208Q"
  - "TI MSP430F6638 Datasheet SLAS680（按型号核对修订版）"
  - "MSP430F6xx 官方 SDK API 参考与例程（2026-12 核验）"
---

# MSP430F6xx API 对照速查表：Flash/FRAM 存储（MSP430F67791）

> **适用型号/版本**：MSP430F6xx（代表型号：MSP430F67791）｜ **SDK/工具链**：TI CCS v12.x / MSP430-GCC 9.3.1.11 ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：MSP430F67791（MSP430F6xx）
- 芯片/内核：16-bit RISC 25 MHz（含 LCD 控制器与 SD24）
- 存储/SDK 版本：128–512 KB Flash / 8–32 KB RAM（按型号）；TI CCS v12.x / MSP430-GCC 9.3.1.11
- 文档版本：TI MSP430F673x Datasheet SLAS731E, Pin Functions / LCD / SD24 / ADC12
- 表型/平台组：API 对照（msp430）
- 核验日期：2026-12-16

## 12 个核心要点

1. **Flash/FRAM 存储**：Energia/Arduino：`Energia: EEPROM 库（仅部分）/ FRAM 库`；寄存器/DriverLib：`F5xx: FCTL1-4/FlashCtl；FR59: FRAM 直接地址写 + FRCTL0 等待周期/MPU；DriverLib: FRAMCtl_*`；差异/注意：Flash 需擦除/写；FRAM 字节写但注意 FRWTH 等待周期与 MPU 边界；写期间处理中断/看门狗；数据校验。
2. **外部中断** — Energia/Arduino 写法：Energia: attachInterrupt(digitalPinToInterrupt(pin), isr, RISING)；寄存器/DriverLib 写法：寄存器: P1IES |= BITx; P1IE |= BITx; __enable_interrupt; #pragma vector=PORT1_VECTOR __interrupt void ...；迁移边界：G2/FR59 端口中断向量；F5xx 类似；ISR 中读 PxIV 清标志；低功耗唤醒源；消抖；注意初始化顺序/时钟与错误返回。
3. **睡眠/低功耗**：Energia/Arduino → Energia: suspend/sleep（库有限）；寄存器/DriverLib → 寄存器: __bis_SR_register(LPM3_bits + GIE); / __low_power_mode_3; DriverLib: PCM_gotoLPM3；关键差异：LPM 模式关闭时钟域不同；唤醒中断需使能；ISR 后恢复；测 µA 电流移除调试器/LED；封装时保留统一错误码与超时。
4. **SPI 收发**：Energia/Arduino：`Energia: SPI.begin(); SPI.transfer(data)（库）`；寄存器/DriverLib：`G2: UCB0CTL0/1、UCB0BR0/1、UCB0TXBUF/RXBUF；F5xx eUSCI_B: UCB0CTLW0/BRW/TXBUF/RXBUF；DriverLib: SPI_init...`；差异/注意：USCI/eUSCI_B 可配 SPI 或 I2C 但不能同时；CPOL/CPHA/位序；CS 软件控制；引脚映射。
5. **DMA 传输** — Energia/Arduino 写法：Energia: 无标准 API；直接寄存器；寄存器/DriverLib 写法：DMACTL0-4、DMAxCTL/SA/DA/SZ；DriverLib: DMA_init/DMA_setTransferSize/DMA_enableTransfer；迁移边界：DMA 通道有限/触发源选择；ADC/UART 搬运；低功耗下可用；地址/大小/中断；注意初始化顺序/时钟与错误返回。
6. **GPIO 输出**：Energia/Arduino → Energia/Arduino: pinMode(PIN, OUTPUT); digitalWrite(PIN, HIGH)；寄存器/DriverLib → 寄存器: P1DIR |= BIT0; P1OUT |= BIT0; / DriverLib: GPIO_setAsOutputPin(GPIO_PORT_P1, GPIO_PIN0); GPIO_setOutputHighOnPin；关键差异：G2/F5xx 端口中断/寄存器结构相似；LaunchPad LED 引脚按板卡；未用引脚配置输出/上下拉降漏电；封装时保留统一错误码与超时。
7. **PWM 输出**：Energia/Arduino：`Energia: analogWrite(pin, value)（库支持/引脚）`；寄存器/DriverLib：`寄存器: Timer_A CCR 比较模式（OUTMOD）+ PxSEL 输出；DriverLib: Timer_A_initUpMode/Timer_A_outputPWM`；差异/注意：G2 Timer_A TA0/TA1；F5xx TA0/TA1/TA2/TB0；输出模式/CCR0/引脚复用；舵机 50Hz。
8. **定时器中断/延时** — Energia/Arduino 写法：Energia: delay(ms); millis;（Timer 库）；寄存器/DriverLib 写法：寄存器: TA0CTL = TASSEL_SMCLK|MC_UP|TACLR; TA0CCR0=...; TA0CCTL0=CCIE; ISR(TIMER0_A0_VECTOR)；delay loops；迁移边界：延时循环受优化/时钟影响；低功耗定时用 ACLK；中断向量名/头文件查对应器件；DriverLib Timer_A_*；注意初始化顺序/时钟与错误返回。
9. **UART 初始化/发送**：Energia/Arduino → Energia: Serial.begin(9600); Serial.print("hi"); Serial.available/read；寄存器/DriverLib → G2: UCA0CTL0/1=...; UCA0BR0/1; UCA0MCTL; UCA0TXBUF; F5xx eUSCI: UCA0CTLW0/UCA0BRW/UCA0MCTLW/UCA0TXBUF；关键差异：G2 USCI 与 F5xx eUSCI 寄存器名/结构不同；PxSEL 配置引脚；LaunchPad 虚拟串口；时钟源/波特率；封装时保留统一错误码与超时。
10. **I2C 读写**：Energia/Arduino：`Energia: Wire.begin(); Wire.beginTransmission(addr); Wire.write(); Wire.endTransmission()`；寄存器/DriverLib：`G2: UCB0CTL1/UCB0I2CSA/UCB0TXBUF/UCB0RXBUF；F5xx: UCB0CTLW0/UCB0I2CSA/UCB0TXBUF；DriverLib: I2C_init...`；差异/注意：上拉 4.7kΩ；NACK/状态处理；USCI_B 与 SPI 共用；F5xx 寄存器叫 eUSCI_B；中断处理。
11. **看门狗** — Energia/Arduino 写法：Energia: 看门狗库/手动寄存器；寄存器/DriverLib 写法：寄存器: WDTCTL = WDTPW | WDTHOLD; 喂狗/配置；DriverLib: WDT_A_hold(WDT_A_BASE) / WDT_A_initWatchdogTimer；迁移边界：上电默认 WDT 开启！启动先停狗；WDTCTL 写入必须带 WDTPW=0x5A00；超时周期按 SMCLK/ACLK 计算；注意初始化顺序/时钟与错误返回。
12. **GPIO 输入/上拉**：Energia/Arduino → Energia: pinMode(pin, INPUT_PULLUP); digitalRead(pin)；寄存器/DriverLib → 寄存器: P1DIR &= ~BIT3; P1REN |= BIT3; P1OUT |= BIT3; if(P1IN & BIT3)...；关键差异：内部上下拉需 PxREN+PxOUT 选择；端口 1/2 支持边沿中断；数字/模拟复用 PxSEL；封装时保留统一错误码与超时。

## 对照表

| 功能 | API A（Energia/Arduino） | API B（寄存器/DriverLib） | 差异/注意 |
| --- | --- | --- | --- |
| Flash/FRAM 存储 | Energia: EEPROM 库（仅部分）/ FRAM 库 | F5xx: FCTL1-4/FlashCtl；FR59: FRAM 直接地址写 + FRCTL0 等待周期/MPU；DriverLib: FRAMCtl_* | Flash 需擦除/写；FRAM 字节写但注意 FRWTH 等待周期与 MPU 边界；写期间处理中断/看门狗；数据校验 |
| 外部中断 | Energia: attachInterrupt(digitalPinToInterrupt(pin), isr, RISING) | 寄存器: P1IES \|= BITx; P1IE \|= BITx; __enable_interrupt; #pragma vector=PORT1_VECTOR __interrupt void ... | G2/FR59 端口中断向量；F5xx 类似；ISR 中读 PxIV 清标志；低功耗唤醒源；消抖 |
| 睡眠/低功耗 | Energia: suspend/sleep（库有限） | 寄存器: __bis_SR_register(LPM3_bits + GIE); / __low_power_mode_3; DriverLib: PCM_gotoLPM3 | LPM 模式关闭时钟域不同；唤醒中断需使能；ISR 后恢复；测 µA 电流移除调试器/LED |
| SPI 收发 | Energia: SPI.begin; SPI.transfer(data)（库） | G2: UCB0CTL0/1、UCB0BR0/1、UCB0TXBUF/RXBUF；F5xx eUSCI_B: UCB0CTLW0/BRW/TXBUF/RXBUF；DriverLib: SPI_init... | USCI/eUSCI_B 可配 SPI 或 I2C 但不能同时；CPOL/CPHA/位序；CS 软件控制；引脚映射 |
| DMA 传输 | Energia: 无标准 API；直接寄存器 | DMACTL0-4、DMAxCTL/SA/DA/SZ；DriverLib: DMA_init/DMA_setTransferSize/DMA_enableTransfer | DMA 通道有限/触发源选择；ADC/UART 搬运；低功耗下可用；地址/大小/中断 |
| GPIO 输出 | Energia/Arduino: pinMode(PIN, OUTPUT); digitalWrite(PIN, HIGH) | 寄存器: P1DIR \|= BIT0; P1OUT \|= BIT0; / DriverLib: GPIO_setAsOutputPin(GPIO_PORT_P1, GPIO_PIN0); GPIO_setOutputHighOnPin | G2/F5xx 端口中断/寄存器结构相似；LaunchPad LED 引脚按板卡；未用引脚配置输出/上下拉降漏电 |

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
    // 备注：Flash/FRAM 存储
}
#pragma vector = TIMER0_A0_VECTOR
__interrupt void timer_a_isr(void) { P1OUT ^= BIT0; }
```

## 使用与核验建议

把本表当作 MSP430F6xx 的「Flash/FRAM 存储」检查单：硬件上先查 MSP430F67791 的引脚复用/电平与去耦，软件上再核对时钟、初始化顺序与错误处理，最后用逻辑分析仪或示波器复测。

## 易错点与边界条件

- 易错点：Flash 需擦除/写；FRAM 字节写但注意 FRWTH 等待周期与 MPU 边界；写期间处理中断/看门狗；数据校验。
- 边界条件：G2/FR59 端口中断向量；F5xx 类似；ISR 中读 PxIV 清标志；低功耗唤醒源；消抖。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 MSP430F6xx 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 MSP430F6xx 迁到 MSP430FR59xx 时：先核对目标平台 Pin Definitions/设备树中与「Flash/FRAM 存储」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「Flash/FRAM 存储」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：API 对照 / r01-msp430f6xx-api-003](./r01-msp430f6xx-api-003.md)

---

**上一篇**：[MSP430F6xx API 对照速查表：DMA 传输（MSP430F6638](./r01-msp430f6xx-api-003.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[MSP430F6xx API 对照速查表：ADC 读取（MSP430F6736](./r01-msp430f6xx-api-005.md)
