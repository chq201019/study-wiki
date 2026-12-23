---
title: "MSP430 工具与低功耗外设/寄存器速查表：JTAG / SBW 调试（MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad）"
description: "MSP430 工具与低功耗外设/寄存器速查表：JTAG / SBW 调试；适用 MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad 与 TI CCS v12.x / MSP430-GCC 9.3.1.11 / mspdebug 0.25 / MSP430Flasher 1.3。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/外设/寄存器"
category: "硬件速查表"
platform: "msp430"
sheet_type: "外设/寄存器"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "MSP430 工具与低功耗 / MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad / TI CCS v12.x / MSP430-GCC 9.3.1.11 / mspdebug 0.25 / MSP430Flasher 1.3"
sources:
  - "TI MSP430 Hardware Tools User's Guide SLAU278AF"
  - "TI MSP430x2xx / F5xx / FR58xx User's Guides（SLAU144J / SLAU208Q / SLAU367P）"
  - "TI MSP430-GCC 9.3.1.11 & mspdebug 0.25 Documentation"
  - "MSP430 工具与低功耗 Reference Manual / TRM 外设寄存器章节（2026-12 核验）"
---

# MSP430 工具与低功耗外设/寄存器速查表：JTAG / SBW 调试（MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad）

> **适用型号/版本**：MSP430 工具与低功耗（代表型号：MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad）｜ **SDK/工具链**：TI CCS v12.x / MSP430-GCC 9.3.1.11 / mspdebug 0.25 / MSP430Flasher 1.3 ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad（MSP430 工具与低功耗）
- 芯片/内核：16-bit RISC 低功耗架构（统一 CCS/GCC + SBW 调试）
- 存储/SDK 版本：按目标型号（Flash/FRAM 与 RAM 不同）；TI CCS v12.x / MSP430-GCC 9.3.1.11 / mspdebug 0.25 / MSP430Flasher 1.3
- 文档版本：TI MSP430 Hardware Tools User's Guide SLAU278AF
- 表型/平台组：外设/寄存器（msp430）
- 核验日期：2026-12-16

## 12 个核心要点

1. **JTAG / SBW 调试**：关键寄存器/接口 JTAG 引脚 TDO/TDI/TMS/TCK/TEST；SBW: TEST + RST/NMI；配置与用法：F5xx 支持 SBW 两线；G2 仅 SBW；JTAG 引脚可复用但需配置；易错/边界：SBW 接线错误无法识别；RST 上拉/电容过大影响调试；调试时注意低功耗电流。
2. **DMA / 低功耗** 寄存器组：DMACTL0-4、DMAxCTL/SA/DA/SZ；LPM0–LPM4（FR59 支持 LPM4.5）；使用要点：DMA 可在 CPU 睡眠时搬运 ADC/UART 数据；LPM 模式关闭不同时钟域；限制条件：唤醒源必须运行在对应时钟域；进入 LPM 前关闭未用外设/引脚避免漏电；初始化前先确认外设时钟/引脚复用与复位值。
3. **UCS（F5xx/FR59）** — 配置入口 UCSCTL0–8；DCORSEL / SELM / SELS / SELA / DIVM / DIVS / DIVA / XT1/XT2；统一时钟系统；FLL 参考；DCO 频率范围选择；时钟故障标志；边界条件：初始化顺序与超时处理；LFXT 起振等待；DCO 范围与目标频率计算；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
4. **WDT / 复位**：关键寄存器/接口 WDTCTL（WDTPW=0x5A00 + WDTHOLD/WDTISx/WDTSSEL/CNTCL）；配置与用法：上电默认 WDT 开启（约 32ms 级），程序需停狗或定时喂狗；PUC/POR/BOR 复位源可查；易错/边界：WDTCTL 写入必须带密码；写错立即复位；调试时停在断点 WDT 可能复位。
5. **LCD 控制器（F6xx）** 寄存器组：LCDCTL0/1 / LCDMEMx / LCDAPCTL0/1；使用要点：段码式 LCD 驱动；多路复用/偏置；低功耗显示；限制条件：LCD 段码与 GPIO 复用冲突；偏置/电阻匹配；显示功耗与刷新；初始化前先确认外设时钟/引脚复用与复位值。
6. **USCI / eUSCI UART** — 配置入口 G2 USCI: UCA0CTL0/1、UCA0BR0/1、UCA0MCTL、UCA0TXBUF/RXBUF、UCA0IE/IFG/IV；F5xx/FR59 为 eUSCI_A：UCAxCTLW0、UCAxBRW、UCAxMCTLW、UCAxTXBUF、UCAxRXBUF；支持自动波特率/IrDA；边界条件：G2 与 F5xx 寄存器名/结构不同；波特率小数分频 MCTL 配置错误会乱码；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
7. **GPIO**：关键寄存器/接口 PxDIR / PxOUT / PxIN / PxREN / PxDS / PxSEL / PxSEL2（按系列）/ PxIES / PxIE / PxIFG / PxIV；配置与用法：端口 1/2 支持边沿中断；PxREN 使能上下拉；PxSEL 选外设功能；易错/边界：G2 与 F5xx 端口功能不同；未用引脚配置输出/上下拉降低漏电；PxIV 清除中断。
8. **Timer_A / Timer_B** 寄存器组：TAxCTL、TAxCCTL0-x、TAxCCR0-x、TAxR、TAxEX0；TB0 类似；使用要点：16-bit 定时器，支持捕获/比较/PWM/up-down 模式；ACLK/SMCLK/外部时钟源；限制条件：输出模式配置错误无 PWM；Timer_B 通道数/寄存器与 Timer_A 有差异；初始化前先确认外设时钟/引脚复用与复位值。
9. **看门狗 WDT** — 配置入口 WDTCTL（密码 0x5A00）/ WDTCTL 位：WDTPW/WDTHOLD/WDTIS/WDTSSEL/CNTCL；看门狗/间隔定时器；上电默认开启 WDT（G2 约 32ms）；边界条件：写入必须带密码，否则 PUC；低功耗下看门狗行为；启动代码尽早停狗/配置；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
10. **FRAM / Flash**：关键寄存器/接口 FRAM: FRCTL0/FRCTL1、FRAM 直接地址；Flash: FCTL1-4 / FlashCtl（F5xx）；配置与用法：FRAM 可字节/字写无需擦除，但等待周期 FRWTH 与 MPU 保护需配置；Flash 写前解锁/擦除；易错/边界：FRAM 越界 MPU 访问触发 SYSRSTIV/复位；Flash 擦除时间长，注意看门狗与中断。
11. **USCI/eUSCI SPI** 寄存器组：UCBxCTL0/1 / UCBxBR0/1 / UCBxTXBUF / UCBxRXBUF；UCBxCTLW0/BRW/TXBUF/RXBUF；使用要点：SPI 主机/从机；CPOL/CPHA；3/4 线；片选软件控制；限制条件：与 I2C 共用 UCB 模块不能同时使用；SPI 时钟/相位不匹配读回错误；初始化前先确认外设时钟/引脚复用与复位值。
12. **GPIO 中断** — 配置入口 PxDIR/PxOUT/PxIN/PxREN/PxDS/PxSEL/PxIES/PxIE/PxIFG/PxIV；端口中断可唤醒 LPM；读 PxIV 清中断标志；P1/P2 支持边沿选择；边界条件：忘记清 PxIFG 会反复进中断；PxIV 读取顺序影响优先级；引脚复用需查端口映射表；调试时先用最小寄存器读回/状态寄存器确认外设就绪。

## 对照表

| 外设/寄存器组 | 关键寄存器/地址/位域 | 配置/用法要点 | 易错与边界 |
| --- | --- | --- | --- |
| JTAG / SBW 调试 | JTAG 引脚 TDO/TDI/TMS/TCK/TEST；SBW: TEST + RST/NMI | F5xx 支持 SBW 两线；G2 仅 SBW；JTAG 引脚可复用但需配置 | SBW 接线错误无法识别；RST 上拉/电容过大影响调试；调试时注意低功耗电流 |
| DMA / 低功耗 | DMACTL0-4、DMAxCTL/SA/DA/SZ；LPM0–LPM4（FR59 支持 LPM4.5） | DMA 可在 CPU 睡眠时搬运 ADC/UART 数据；LPM 模式关闭不同时钟域 | 唤醒源必须运行在对应时钟域；进入 LPM 前关闭未用外设/引脚避免漏电 |
| UCS（F5xx/FR59） | UCSCTL0–8；DCORSEL / SELM / SELS / SELA / DIVM / DIVS / DIVA / XT1/XT2 | 统一时钟系统；FLL 参考；DCO 频率范围选择；时钟故障标志 | 初始化顺序与超时处理；LFXT 起振等待；DCO 范围与目标频率计算 |
| WDT / 复位 | WDTCTL（WDTPW=0x5A00 + WDTHOLD/WDTISx/WDTSSEL/CNTCL） | 上电默认 WDT 开启（约 32ms 级），程序需停狗或定时喂狗；PUC/POR/BOR 复位源可查 | WDTCTL 写入必须带密码；写错立即复位；调试时停在断点 WDT 可能复位 |
| LCD 控制器（F6xx） | LCDCTL0/1 / LCDMEMx / LCDAPCTL0/1 | 段码式 LCD 驱动；多路复用/偏置；低功耗显示 | LCD 段码与 GPIO 复用冲突；偏置/电阻匹配；显示功耗与刷新 |
| USCI / eUSCI UART | G2 USCI: UCA0CTL0/1、UCA0BR0/1、UCA0MCTL、UCA0TXBUF/RXBUF、UCA0IE/IFG/IV | F5xx/FR59 为 eUSCI_A：UCAxCTLW0、UCAxBRW、UCAxMCTLW、UCAxTXBUF、UCAxRXBUF；支持自动波特率/IrDA | G2 与 F5xx 寄存器名/结构不同；波特率小数分频 MCTL 配置错误会乱码 |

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
    // 备注：JTAG / SBW 调试
}
#pragma vector = TIMER0_A0_VECTOR
__interrupt void timer_a_isr(void) { P1OUT ^= BIT0; }
```

## 使用与核验建议

把本表与相邻的引脚映射/外设/错误码表配合使用：MSP430 工具与低功耗的「JTAG / SBW 调试」往往牵涉时钟、复用与电平三处约束，MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad 上板前请逐项核对并保存测量截图/日志摘要。

## 易错点与边界条件

- 易错点：SBW 接线错误无法识别；RST 上拉/电容过大影响调试；调试时注意低功耗电流。
- 边界条件：唤醒源必须运行在对应时钟域；进入 LPM 前关闭未用外设/引脚避免漏电。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 MSP430 工具与低功耗对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 MSP430G2 LaunchPad 迁到 STM32L0 时：先核对目标平台 Pin Definitions/设备树中与「JTAG / SBW 调试」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「JTAG / SBW 调试」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

## 来源与口径

- TI MSP430 Hardware Tools User's Guide SLAU278AF
- TI MSP430x2xx / F5xx / FR58xx User's Guides（SLAU144J / SLAU208Q / SLAU367P）
- TI MSP430-GCC 9.3.1.11 & mspdebug 0.25 Documentation
- MSP430 工具与低功耗 Reference Manual / TRM 外设寄存器章节（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：外设/寄存器 / r01-msp430-tools-periph-004](./r01-msp430-tools-periph-004.md)

---

**上一篇**：[MSP430 工具与低功耗外设/寄存器速查表：USB（F5529/F6xx 等）（MSP430](./r01-msp430-tools-periph-005.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[MSP430 工具与低功耗引脚映射速查表：电源去耦（MSP430G2553 / F5529 /](./r01-msp430-tools-pinout-001.md)
