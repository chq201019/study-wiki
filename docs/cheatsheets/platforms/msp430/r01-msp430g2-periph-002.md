---
title: "MSP430G2 LaunchPad 外设/寄存器速查表：比较器 / 运放 / SD24（MSP430G2452）"
description: "MSP430G2 LaunchPad 外设/寄存器速查表：比较器 / 运放 / SD24；适用 MSP430G2452 与 TI CCS v12.x / MSP430-GCC 9.3.1.11 / Energia 1.8.10E23。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/外设/寄存器"
category: "硬件速查表"
platform: "msp430"
sheet_type: "外设/寄存器"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "MSP430G2 LaunchPad / MSP430G2452 / TI CCS v12.x / MSP430-GCC 9.3.1.11 / Energia 1.8.10E23"
sources:
  - "TI MSP430G2x53 Datasheet SLAS735J, Pin Functions / ADC10 / Timer_A / USCI"
  - "TI MSP430x2xx Family User's Guide SLAU144J, P1/P2 Registers & Clock System"
  - "TI MSP-EXP430G2ET LaunchPad User's Guide SLAU772"
  - "MSP430G2 LaunchPad Reference Manual / TRM 外设寄存器章节（2026-12 核验）"
---

# MSP430G2 LaunchPad 外设/寄存器速查表：比较器 / 运放 / SD24（MSP430G2452）

> **适用型号/版本**：MSP430G2 LaunchPad（代表型号：MSP430G2452）｜ **SDK/工具链**：TI CCS v12.x / MSP430-GCC 9.3.1.11 / Energia 1.8.10E23 ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：MSP430G2452（MSP430G2 LaunchPad）
- 芯片/内核：16-bit RISC 16 MHz（MSP430G2553）
- 存储/SDK 版本：16 KB Flash / 512 B RAM（G2553）；8 KB / 256 B（G2452）；TI CCS v12.x / MSP430-GCC 9.3.1.11 / Energia 1.8.10E23
- 文档版本：TI MSP430G2x53 Datasheet SLAS735J, Pin Functions / ADC10 / Timer_A / USCI
- 表型/平台组：外设/寄存器（msp430）
- 核验日期：2026-12-16

## 12 个核心要点

1. **比较器 / 运放 / SD24**：关键寄存器/接口 CACTL1/2；OA0CTL0/1（F5xx）；SD24CTL/SD24CCTLx/SD24MEMx（F6xx）；配置与用法：低功耗阈值检测/模拟前端；F6xx SD24 用于精密测量（电能计量等）；易错/边界：模拟外设对电源/地噪声敏感；配置寄存器位域多，需对照用户指南。
2. **USCI / eUSCI UART** 寄存器组：G2 USCI: UCA0CTL0/1、UCA0BR0/1、UCA0MCTL、UCA0TXBUF/RXBUF、UCA0IE/IFG/IV；使用要点：F5xx/FR59 为 eUSCI_A：UCAxCTLW0、UCAxBRW、UCAxMCTLW、UCAxTXBUF、UCAxRXBUF；支持自动波特率/IrDA；限制条件：G2 与 F5xx 寄存器名/结构不同；波特率小数分频 MCTL 配置错误会乱码；初始化前先确认外设时钟/引脚复用与复位值。
3. **时钟系统** — 配置入口 G2: DCOCTL/BCSCTL1-3；F5xx/FR59: UCS（UCSCTL0-7）；DCO/FLL 与 ACLK/SMCLK/MCLK；低功耗与 UART 波特率都依赖时钟配置；边界条件：LFXT1 晶振失效会置故障标志；UCS 初始化顺序/超时需处理；SMCLK 默认值随型号不同；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
4. **SD24（F6xx）**：关键寄存器/接口 SD24CTL / SD24CCTLx / SD24MEMx；配置与用法：24-bit ΣΔ ADC，适合电能计量/精密传感器；差分输入；易错/边界：模拟前端滤波/基准；配置复杂；需校准与噪声评估。
5. **低功耗模式** 寄存器组：LPM0 / LPM1 / LPM2 / LPM3 / LPM4（FR59 另有 LPM4.5）；使用要点：关闭 CPU/MCLK/SMCLK/DCO 等；唤醒时间不同；LPM4 仅保留最少唤醒源；限制条件：唤醒中断必须开启并对应运行中的时钟源；进入前关闭未用外设/GPIO；测电流要去除调试器/LED；初始化前先确认外设时钟/引脚复用与复位值。
6. **Flash 控制器（F5xx 等）** — 配置入口 FCTL1 / FCTL2 / FCTL3 / FCTL4；FlashCtl 驱动；段擦除/块擦除/字节写；Flash 时钟分频；保护位；边界条件：写 Flash 期间关中断/看门狗；擦除时间长；启动代码/中断向量在 Flash 中；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
7. **DMA / 低功耗**：关键寄存器/接口 DMACTL0-4、DMAxCTL/SA/DA/SZ；LPM0–LPM4（FR59 支持 LPM4.5）；配置与用法：DMA 可在 CPU 睡眠时搬运 ADC/UART 数据；LPM 模式关闭不同时钟域；易错/边界：唤醒源必须运行在对应时钟域；进入 LPM 前关闭未用外设/引脚避免漏电。
8. **比较器 / 运放** 寄存器组：CACTL1 / CACTL2 / CAPD；OA0CTL0/1（F5xx）；使用要点：模拟比较器可低功耗监测阈值；内置运放用于传感器放大；限制条件：输入共模范围；参考选择；低功耗下比较器可唤醒；配置查用户指南；初始化前先确认外设时钟/引脚复用与复位值。
9. **Timer_A / Timer_B** — 配置入口 TAxCTL、TAxCCTL0-x、TAxCCR0-x、TAxR、TAxEX0；TB0 类似；16-bit 定时器，支持捕获/比较/PWM/up-down 模式；ACLK/SMCLK/外部时钟源；边界条件：输出模式配置错误无 PWM；Timer_B 通道数/寄存器与 Timer_A 有差异；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
10. **时钟系统（G2）**：关键寄存器/接口 DCOCTL / BCSCTL1 / BCSCTL2 / BCSCTL3；CALDCO_xMHZ / CALBC1_xMHZ；配置与用法：DCO 数控振荡器 + 校准值；ACLK/SMCLK/MCLK 分频；LFXT1 32.768kHz；易错/边界：DCO 校准值存信息段；LFXT1 失效标志；UART 波特率依赖 SMCLK 准确度。
11. **JTAG / SBW 调试** 寄存器组：JTAG 引脚 TDO/TDI/TMS/TCK/TEST；SBW: TEST + RST/NMI；使用要点：F5xx 支持 SBW 两线；G2 仅 SBW；JTAG 引脚可复用但需配置；限制条件：SBW 接线错误无法识别；RST 上拉/电容过大影响调试；调试时注意低功耗电流；初始化前先确认外设时钟/引脚复用与复位值。
12. **LCD 控制器（F6xx）** — 配置入口 LCDCTL0/1 / LCDMEMx / LCDAPCTL0/1；段码式 LCD 驱动；多路复用/偏置；低功耗显示；边界条件：LCD 段码与 GPIO 复用冲突；偏置/电阻匹配；显示功耗与刷新；调试时先用最小寄存器读回/状态寄存器确认外设就绪。

## 对照表

| 外设/寄存器组 | 关键寄存器/地址/位域 | 配置/用法要点 | 易错与边界 |
| --- | --- | --- | --- |
| 比较器 / 运放 / SD24 | CACTL1/2；OA0CTL0/1（F5xx）；SD24CTL/SD24CCTLx/SD24MEMx（F6xx） | 低功耗阈值检测/模拟前端；F6xx SD24 用于精密测量（电能计量等） | 模拟外设对电源/地噪声敏感；配置寄存器位域多，需对照用户指南 |
| USCI / eUSCI UART | G2 USCI: UCA0CTL0/1、UCA0BR0/1、UCA0MCTL、UCA0TXBUF/RXBUF、UCA0IE/IFG/IV | F5xx/FR59 为 eUSCI_A：UCAxCTLW0、UCAxBRW、UCAxMCTLW、UCAxTXBUF、UCAxRXBUF；支持自动波特率/IrDA | G2 与 F5xx 寄存器名/结构不同；波特率小数分频 MCTL 配置错误会乱码 |
| 时钟系统 | G2: DCOCTL/BCSCTL1-3；F5xx/FR59: UCS（UCSCTL0-7） | DCO/FLL 与 ACLK/SMCLK/MCLK；低功耗与 UART 波特率都依赖时钟配置 | LFXT1 晶振失效会置故障标志；UCS 初始化顺序/超时需处理；SMCLK 默认值随型号不同 |
| SD24（F6xx） | SD24CTL / SD24CCTLx / SD24MEMx | 24-bit ΣΔ ADC，适合电能计量/精密传感器；差分输入 | 模拟前端滤波/基准；配置复杂；需校准与噪声评估 |
| 低功耗模式 | LPM0 / LPM1 / LPM2 / LPM3 / LPM4（FR59 另有 LPM4.5） | 关闭 CPU/MCLK/SMCLK/DCO 等；唤醒时间不同；LPM4 仅保留最少唤醒源 | 唤醒中断必须开启并对应运行中的时钟源；进入前关闭未用外设/GPIO；测电流要去除调试器/LED |
| Flash 控制器（F5xx 等） | FCTL1 / FCTL2 / FCTL3 / FCTL4；FlashCtl 驱动 | 段擦除/块擦除/字节写；Flash 时钟分频；保护位 | 写 Flash 期间关中断/看门狗；擦除时间长；启动代码/中断向量在 Flash 中 |

## 命令 / 代码片段

```c
/* MSP430G2 LaunchPad MSP430 寄存器级片段（CCS v12 / MSP430-GCC 9.3.1，） */
#include <msp430.h>
int main(void) {
    WDTCTL = WDTPW | WDTHOLD;  // 先停看门狗（必须带密码）
    P1DIR |= BIT0;             // P1.0 输出
    P1OUT |= BIT0;
    TA0CTL = TASSEL_2 | MC_1 | TACLR; // SMCLK 增计数
    TA0CCR0 = 1000;            // 按 SMCLK 频率计算周期
    TA0CCTL0 = CCIE;
    __bis_SR_register(LPM0_bits + GIE);
    // 备注：比较器 / 运放 / SD24
}
#pragma vector = TIMER0_A0_VECTOR
__interrupt void timer_a_isr(void) { P1OUT ^= BIT0; }
```

## 使用与核验建议

阅读顺序建议：先看 12 个核心要点建立 MSP430G2 LaunchPad「比较器 / 运放 / SD24」边界，再查对照表定位引脚/寄存器/命令，最后按命令片段在 MSP430G2452 上小步验证并记录版本与日期。

## 易错点与边界条件

- 易错点：模拟外设对电源/地噪声敏感；配置寄存器位域多，需对照用户指南。
- 边界条件：G2 与 F5xx 寄存器名/结构不同；波特率小数分频 MCTL 配置错误会乱码。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 MSP430G2 LaunchPad 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 MSP430F5529 迁到 MSP430FR59xx 时：先核对目标平台 Pin Definitions/设备树中与「比较器 / 运放 / SD24」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「比较器 / 运放 / SD24」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

## 来源与口径

- TI MSP430G2x53 Datasheet SLAS735J, Pin Functions / ADC10 / Timer_A / USCI
- TI MSP430x2xx Family User's Guide SLAU144J, P1/P2 Registers & Clock System
- TI MSP-EXP430G2ET LaunchPad User's Guide SLAU772
- MSP430G2 LaunchPad Reference Manual / TRM 外设寄存器章节（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：外设/寄存器 / r01-msp430g2-periph-003](./r01-msp430g2-periph-003.md)

---

**上一篇**：[MSP430G2 LaunchPad 外设/寄存器速查表：Timer_A / Timer_B（M](./r01-msp430g2-periph-001.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[MSP430G2 LaunchPad 外设/寄存器速查表：USB（F5529/F6xx 按型号）](./r01-msp430g2-periph-003.md)
