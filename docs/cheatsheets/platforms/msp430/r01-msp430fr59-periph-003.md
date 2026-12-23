---
title: "MSP430FR59xx 外设/寄存器速查表：Timer_A / Timer_B（MSP-EXP430FR5969 LaunchPad）"
description: "MSP430FR59xx 外设/寄存器速查表：Timer_A / Timer_B；适用 MSP-EXP430FR5969 LaunchPad 与 TI CCS v12.x / MSP430-GCC 9.3.1.11 / Energia。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/外设/寄存器"
category: "硬件速查表"
platform: "msp430"
sheet_type: "外设/寄存器"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "MSP430FR59xx / MSP-EXP430FR5969 LaunchPad / TI CCS v12.x / MSP430-GCC 9.3.1.11 / Energia"
sources:
  - "TI MSP430FR5969 Datasheet SLAS704F, Pin Functions / FRAM / eUSCI / ADC12"
  - "TI MSP430FR58xx/59xx Family User's Guide SLAU367P"
  - "TI MSP-EXP430FR5969 LaunchPad User's Guide SLAU535"
  - "MSP430FR59xx Reference Manual / TRM 外设寄存器章节（2026-12 核验）"
---

# MSP430FR59xx 外设/寄存器速查表：Timer_A / Timer_B（MSP-EXP430FR5969 LaunchPad）

> **适用型号/版本**：MSP430FR59xx（代表型号：MSP-EXP430FR5969 LaunchPad）｜ **SDK/工具链**：TI CCS v12.x / MSP430-GCC 9.3.1.11 / Energia ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：MSP-EXP430FR5969 LaunchPad（MSP430FR59xx）
- 芯片/内核：16-bit RISC 16 MHz，FRAM 非易失存储
- 存储/SDK 版本：64 KB FRAM / 2 KB SRAM（FR5969）；256 KB FRAM / 8 KB SRAM（FR5994）；TI CCS v12.x / MSP430-GCC 9.3.1.11 / Energia
- 文档版本：TI MSP430FR5969 Datasheet SLAS704F, Pin Functions / FRAM / eUSCI / ADC12
- 表型/平台组：外设/寄存器（msp430）
- 核验日期：2026-12-16

## 12 个核心要点

1. **Timer_A / Timer_B**：关键寄存器/接口 TAxCTL、TAxCCTL0-x、TAxCCR0-x、TAxR、TAxEX0；TB0 类似；配置与用法：16-bit 定时器，支持捕获/比较/PWM/up-down 模式；ACLK/SMCLK/外部时钟源；易错/边界：输出模式配置错误无 PWM；Timer_B 通道数/寄存器与 Timer_A 有差异。
2. **SD24（F6xx）** 寄存器组：SD24CTL / SD24CCTLx / SD24MEMx；使用要点：24-bit ΣΔ ADC，适合电能计量/精密传感器；差分输入；限制条件：模拟前端滤波/基准；配置复杂；需校准与噪声评估；初始化前先确认外设时钟/引脚复用与复位值。
3. **比较器 / 运放** — 配置入口 CACTL1 / CACTL2 / CAPD；OA0CTL0/1（F5xx）；模拟比较器可低功耗监测阈值；内置运放用于传感器放大；边界条件：输入共模范围；参考选择；低功耗下比较器可唤醒；配置查用户指南；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
4. **USCI（G2）/ eUSCI（F5xx+）UART**：关键寄存器/接口 UCAxCTL0/1 / UCAxBR0/1 / UCAxMCTL / UCAxTXBUF / UCAxRXBUF；eUSCI：UCAxCTLW0/BRW/MCTLW/TXBUF/RXBUF；配置与用法：异步 UART；波特率整数+小数分频；中断/向量 UCAxIV；支持 SPI 模式；易错/边界：BRW/MCTL 计算需按 BRCLK；G2 与 F5xx 寄存器名不同；TX/RX 引脚映射查端口表。
5. **LCD 控制器（F6xx）** 寄存器组：LCDCTL0/1 / LCDMEMx / LCDAPCTL0/1；使用要点：段码式 LCD 驱动；多路复用/偏置；低功耗显示；限制条件：LCD 段码与 GPIO 复用冲突；偏置/电阻匹配；显示功耗与刷新；初始化前先确认外设时钟/引脚复用与复位值。
6. **USCI/eUSCI I2C** — 配置入口 UCBxCTL1(UCTR/UCTXSTT/UCTXSTP) / UCBxI2CSA / UCBxI2COA / UCBxTXBUF / UCBxRXBUF；I2C 主机/从机；地址配置；中断处理 NACK/仲裁丢失；边界条件：需外部上拉；与 SPI 共用模块；总线挂死恢复；F5xx 用 eUSCI_B；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
7. **FRAM / Flash**：关键寄存器/接口 FRAM: FRCTL0/FRCTL1、FRAM 直接地址；Flash: FCTL1-4 / FlashCtl（F5xx）；配置与用法：FRAM 可字节/字写无需擦除，但等待周期 FRWTH 与 MPU 保护需配置；Flash 写前解锁/擦除；易错/边界：FRAM 越界 MPU 访问触发 SYSRSTIV/复位；Flash 擦除时间长，注意看门狗与中断。
8. **定时器 / RTC（F5xx）** 寄存器组：RTCCTL01 / RTCSEC / RTCMIN / RTCHOUR / RTCDAY / RTCMON / RTCYEAR / RTCIV；Timer_B；使用要点：日历时钟；闹钟/校准；低功耗保持；限制条件：RTC 需要 LFXT1 或 VLO 参考；初始化需等待 RTCREADY；备份域/电池供电；初始化前先确认外设时钟/引脚复用与复位值。
9. **UCS（F5xx/FR59）** — 配置入口 UCSCTL0–8；DCORSEL / SELM / SELS / SELA / DIVM / DIVS / DIVA / XT1/XT2；统一时钟系统；FLL 参考；DCO 频率范围选择；时钟故障标志；边界条件：初始化顺序与超时处理；LFXT 起振等待；DCO 范围与目标频率计算；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
10. **ADC10（G2）**：关键寄存器/接口 ADC10CTL0 / ADC10CTL1 / ADC10MEM / ADC10AE0 / ADC10DTC0/1；配置与用法：10-bit SAR；8 通道；参考 VCC/1.5V/2.5V；采样时间；DTC 自动搬运；易错/边界：ADC10AE0 使能模拟输入并关闭数字缓冲；输入电压 0–VCC；首次转换需校准/稳定。
11. **USB（F5529/F6xx 等）** 寄存器组：USBCTL / USBIEPCNF_x / USBIEPSIZXY_x / USBIEPBCNT_x / USBIEPBCT_x；使用要点：USB 2.0 Full-Speed；端点/缓冲区描述符；限制条件：仅部分型号带 USB；D+/D- 差分走线；USB 栈/描述符配置；供电与 ESD；初始化前先确认外设时钟/引脚复用与复位值。
12. **GPIO** — 配置入口 PxDIR / PxOUT / PxIN / PxREN / PxDS / PxSEL / PxSEL2（按系列）/ PxIES / PxIE / PxIFG / PxIV；端口 1/2 支持边沿中断；PxREN 使能上下拉；PxSEL 选外设功能；边界条件：G2 与 F5xx 端口功能不同；未用引脚配置输出/上下拉降低漏电；PxIV 清除中断；调试时先用最小寄存器读回/状态寄存器确认外设就绪。

## 对照表

| 外设/寄存器组 | 关键寄存器/地址/位域 | 配置/用法要点 | 易错与边界 |
| --- | --- | --- | --- |
| Timer_A / Timer_B | TAxCTL、TAxCCTL0-x、TAxCCR0-x、TAxR、TAxEX0；TB0 类似 | 16-bit 定时器，支持捕获/比较/PWM/up-down 模式；ACLK/SMCLK/外部时钟源 | 输出模式配置错误无 PWM；Timer_B 通道数/寄存器与 Timer_A 有差异 |
| SD24（F6xx） | SD24CTL / SD24CCTLx / SD24MEMx | 24-bit ΣΔ ADC，适合电能计量/精密传感器；差分输入 | 模拟前端滤波/基准；配置复杂；需校准与噪声评估 |
| 比较器 / 运放 | CACTL1 / CACTL2 / CAPD；OA0CTL0/1（F5xx） | 模拟比较器可低功耗监测阈值；内置运放用于传感器放大 | 输入共模范围；参考选择；低功耗下比较器可唤醒；配置查用户指南 |
| USCI（G2）/ eUSCI（F5xx+）UART | UCAxCTL0/1 / UCAxBR0/1 / UCAxMCTL / UCAxTXBUF / UCAxRXBUF；eUSCI：UCAxCTLW0/BRW/MCTLW/TXBUF/RXBUF | 异步 UART；波特率整数+小数分频；中断/向量 UCAxIV；支持 SPI 模式 | BRW/MCTL 计算需按 BRCLK；G2 与 F5xx 寄存器名不同；TX/RX 引脚映射查端口表 |
| LCD 控制器（F6xx） | LCDCTL0/1 / LCDMEMx / LCDAPCTL0/1 | 段码式 LCD 驱动；多路复用/偏置；低功耗显示 | LCD 段码与 GPIO 复用冲突；偏置/电阻匹配；显示功耗与刷新 |
| USCI/eUSCI I2C | UCBxCTL1(UCTR/UCTXSTT/UCTXSTP) / UCBxI2CSA / UCBxI2COA / UCBxTXBUF / UCBxRXBUF | I2C 主机/从机；地址配置；中断处理 NACK/仲裁丢失 | 需外部上拉；与 SPI 共用模块；总线挂死恢复；F5xx 用 eUSCI_B |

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
    // 备注：Timer_A / Timer_B
}
#pragma vector = TIMER0_A0_VECTOR
__interrupt void timer_a_isr(void) { P1OUT ^= BIT0; }
```

## 使用与核验建议

用于 MSP430FR59xx 项目评审时，可按「Timer_A / Timer_B」逐条对照本表：每条给出设计依据/测试记录/责任人，并确认 MSP-EXP430FR5969 LaunchPad 的引脚占用、电平与 SDK 版本一致后再冻结方案。

## 易错点与边界条件

- 易错点：输出模式配置错误无 PWM；Timer_B 通道数/寄存器与 Timer_A 有差异。
- 边界条件：模拟前端滤波/基准；配置复杂；需校准与噪声评估。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 MSP430FR59xx 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 MSP430F6xx 迁到 MSP430FR59xx 时：先核对目标平台 Pin Definitions/设备树中与「Timer_A / Timer_B」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「Timer_A / Timer_B」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

## 来源与口径

- TI MSP430FR5969 Datasheet SLAS704F, Pin Functions / FRAM / eUSCI / ADC12
- TI MSP430FR58xx/59xx Family User's Guide SLAU367P
- TI MSP-EXP430FR5969 LaunchPad User's Guide SLAU535
- MSP430FR59xx Reference Manual / TRM 外设寄存器章节（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：外设/寄存器 / r01-msp430fr59-periph-002](./r01-msp430fr59-periph-002.md)

---

**上一篇**：[MSP430FR59xx 外设/寄存器速查表：SYS / 复位 / 中断（MSP430FR599](./r01-msp430fr59-periph-002.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[MSP430FR59xx 外设/寄存器速查表：SD24（F6xx）（MSP430FR5949](./r01-msp430fr59-periph-004.md)
