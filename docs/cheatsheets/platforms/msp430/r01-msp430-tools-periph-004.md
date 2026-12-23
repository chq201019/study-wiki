---
title: "MSP430 工具与低功耗外设/寄存器速查表：SYS / 复位 / 中断（MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad）"
description: "MSP430 工具与低功耗外设/寄存器速查表：SYS / 复位 / 中断；适用 MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad 与 TI CCS v12.x / MSP430-GCC 9.3.1.11 / mspdebug 0.25 / MSP430Flasher 1.3。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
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

# MSP430 工具与低功耗外设/寄存器速查表：SYS / 复位 / 中断（MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad）

> **适用型号/版本**：MSP430 工具与低功耗（代表型号：MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad）｜ **SDK/工具链**：TI CCS v12.x / MSP430-GCC 9.3.1.11 / mspdebug 0.25 / MSP430Flasher 1.3 ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad（MSP430 工具与低功耗）
- 芯片/内核：16-bit RISC 低功耗架构（统一 CCS/GCC + SBW 调试）
- 存储/SDK 版本：按目标型号（Flash/FRAM 与 RAM 不同）；TI CCS v12.x / MSP430-GCC 9.3.1.11 / mspdebug 0.25 / MSP430Flasher 1.3
- 文档版本：TI MSP430 Hardware Tools User's Guide SLAU278AF
- 表型/平台组：外设/寄存器（msp430）
- 核验日期：2026-12-16

## 12 个核心要点

1. **SYS / 复位 / 中断**：关键寄存器/接口 SYSCTL / SFRIFG1 / SYSRSTIV / 中断向量表；__bis_SR_register / __no_operation；配置与用法：复位源识别（POR/PUC/BOR/WDT/FLASH）；中断向量与优先级；低功耗唤醒后处理；易错/边界：读 SYSRSTIV 清复位源；中断函数用 __interrupt 声明；GIE 使能顺序。
2. **USCI（G2）/ eUSCI（F5xx+）UART** 寄存器组：UCAxCTL0/1 / UCAxBR0/1 / UCAxMCTL / UCAxTXBUF / UCAxRXBUF；eUSCI：UCAxCTLW0/BRW/MCTLW/TXBUF/RXBUF；使用要点：异步 UART；波特率整数+小数分频；中断/向量 UCAxIV；支持 SPI 模式；限制条件：BRW/MCTL 计算需按 BRCLK；G2 与 F5xx 寄存器名不同；TX/RX 引脚映射查端口表；初始化前先确认外设时钟/引脚复用与复位值。
3. **GPIO** — 配置入口 PxDIR / PxOUT / PxIN / PxREN / PxDS / PxSEL / PxSEL2（按系列）/ PxIES / PxIE / PxIFG / PxIV；端口 1/2 支持边沿中断；PxREN 使能上下拉；PxSEL 选外设功能；边界条件：G2 与 F5xx 端口功能不同；未用引脚配置输出/上下拉降低漏电；PxIV 清除中断；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
4. **比较器 / 运放**：关键寄存器/接口 CACTL1 / CACTL2 / CAPD；OA0CTL0/1（F5xx）；配置与用法：模拟比较器可低功耗监测阈值；内置运放用于传感器放大；易错/边界：输入共模范围；参考选择；低功耗下比较器可唤醒；配置查用户指南。
5. **USCI / eUSCI I2C** 寄存器组：UCBxCTL1(UCTR/UCTXSTT/UCTXSTP)、UCBxI2CSA、UCBxI2COA、UCBxTXBUF/RXBUF；使用要点：I2C 主机/从机；需外部 4.7kΩ 上拉；中断处理 NACK/仲裁丢失；限制条件：I2C 总线挂死需发 STOP/9 时钟恢复；F5xx I2C 与 SPI 共用 UCB 模块不能同时用；初始化前先确认外设时钟/引脚复用与复位值。
6. **GPIO 中断** — 配置入口 PxDIR/PxOUT/PxIN/PxREN/PxDS/PxSEL/PxIES/PxIE/PxIFG/PxIV；端口中断可唤醒 LPM；读 PxIV 清中断标志；P1/P2 支持边沿选择；边界条件：忘记清 PxIFG 会反复进中断；PxIV 读取顺序影响优先级；引脚复用需查端口映射表；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
7. **FRAM（FR59xx）**：关键寄存器/接口 FRCTL0 / FRCTL1 / FRAM 地址空间 / MPU；配置与用法：铁电存储：字节/字直接写、无需擦除、低功耗、高耐久；等待周期 FRWTH；易错/边界：写耗尽/断电保护；MPU 边界配置；FRAM 地址空间与 Flash 下载方式不同。
8. **FRAM / Flash** 寄存器组：FRAM: FRCTL0/FRCTL1、FRAM 直接地址；Flash: FCTL1-4 / FlashCtl（F5xx）；使用要点：FRAM 可字节/字写无需擦除，但等待周期 FRWTH 与 MPU 保护需配置；Flash 写前解锁/擦除；限制条件：FRAM 越界 MPU 访问触发 SYSRSTIV/复位；Flash 擦除时间长，注意看门狗与中断；初始化前先确认外设时钟/引脚复用与复位值。
9. **看门狗 WDT** — 配置入口 WDTCTL（密码 0x5A00）/ WDTCTL 位：WDTPW/WDTHOLD/WDTIS/WDTSSEL/CNTCL；看门狗/间隔定时器；上电默认开启 WDT（G2 约 32ms）；边界条件：写入必须带密码，否则 PUC；低功耗下看门狗行为；启动代码尽早停狗/配置；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
10. **LCD 控制器（F6xx）**：关键寄存器/接口 LCDCTL0/1 / LCDMEMx / LCDAPCTL0/1；配置与用法：段码式 LCD 驱动；多路复用/偏置；低功耗显示；易错/边界：LCD 段码与 GPIO 复用冲突；偏置/电阻匹配；显示功耗与刷新。
11. **USCI / eUSCI SPI** 寄存器组：UCBxCTL0/1、UCBxBR0/1、UCBxTXBUF/RXBUF；eUSCI_B: UCBxCTLW0、UCBxBRW、UCBxTXBUF；使用要点：SPI 主机/从机；时钟极性/相位 UCCKPL/UCCKPH；CS 可软件控制；限制条件：SPI 模式配置不匹配会读回 0xFF/错位；G2 与 F5xx 位名不同；初始化前先确认外设时钟/引脚复用与复位值。
12. **JTAG / SBW 调试** — 配置入口 JTAG 引脚 TDO/TDI/TMS/TCK/TEST；SBW: TEST + RST/NMI；F5xx 支持 SBW 两线；G2 仅 SBW；JTAG 引脚可复用但需配置；边界条件：SBW 接线错误无法识别；RST 上拉/电容过大影响调试；调试时注意低功耗电流；调试时先用最小寄存器读回/状态寄存器确认外设就绪。

## 对照表

| 外设/寄存器组 | 关键寄存器/地址/位域 | 配置/用法要点 | 易错与边界 |
| --- | --- | --- | --- |
| SYS / 复位 / 中断 | SYSCTL / SFRIFG1 / SYSRSTIV / 中断向量表；__bis_SR_register / __no_operation | 复位源识别（POR/PUC/BOR/WDT/FLASH）；中断向量与优先级；低功耗唤醒后处理 | 读 SYSRSTIV 清复位源；中断函数用 __interrupt 声明；GIE 使能顺序 |
| USCI（G2）/ eUSCI（F5xx+）UART | UCAxCTL0/1 / UCAxBR0/1 / UCAxMCTL / UCAxTXBUF / UCAxRXBUF；eUSCI：UCAxCTLW0/BRW/MCTLW/TXBUF/RXBUF | 异步 UART；波特率整数+小数分频；中断/向量 UCAxIV；支持 SPI 模式 | BRW/MCTL 计算需按 BRCLK；G2 与 F5xx 寄存器名不同；TX/RX 引脚映射查端口表 |
| GPIO | PxDIR / PxOUT / PxIN / PxREN / PxDS / PxSEL / PxSEL2（按系列）/ PxIES / PxIE / PxIFG / PxIV | 端口 1/2 支持边沿中断；PxREN 使能上下拉；PxSEL 选外设功能 | G2 与 F5xx 端口功能不同；未用引脚配置输出/上下拉降低漏电；PxIV 清除中断 |
| 比较器 / 运放 | CACTL1 / CACTL2 / CAPD；OA0CTL0/1（F5xx） | 模拟比较器可低功耗监测阈值；内置运放用于传感器放大 | 输入共模范围；参考选择；低功耗下比较器可唤醒；配置查用户指南 |
| USCI / eUSCI I2C | UCBxCTL1(UCTR/UCTXSTT/UCTXSTP)、UCBxI2CSA、UCBxI2COA、UCBxTXBUF/RXBUF | I2C 主机/从机；需外部 4.7kΩ 上拉；中断处理 NACK/仲裁丢失 | I2C 总线挂死需发 STOP/9 时钟恢复；F5xx I2C 与 SPI 共用 UCB 模块不能同时用 |
| GPIO 中断 | PxDIR/PxOUT/PxIN/PxREN/PxDS/PxSEL/PxIES/PxIE/PxIFG/PxIV | 端口中断可唤醒 LPM；读 PxIV 清中断标志；P1/P2 支持边沿选择 | 忘记清 PxIFG 会反复进中断；PxIV 读取顺序影响优先级；引脚复用需查端口映射表 |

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
    // 备注：SYS / 复位 / 中断
}
#pragma vector = TIMER0_A0_VECTOR
__interrupt void timer_a_isr(void) { P1OUT ^= BIT0; }
```

## 使用与核验建议

排查 MSP430 工具与低功耗的「SYS / 复位 / 中断」问题时，先对照本表确认 MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad 的默认态与硬件连接，再验证软件配置；不要一次修改多个寄存器/接线，修复后补一条回归测试防止复发。

## 易错点与边界条件

- 易错点：读 SYSRSTIV 清复位源；中断函数用 __interrupt 声明；GIE 使能顺序。
- 边界条件：BRW/MCTL 计算需按 BRCLK；G2 与 F5xx 寄存器名不同；TX/RX 引脚映射查端口表。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 MSP430 工具与低功耗对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 MSP430G2 LaunchPad 迁到 MSP430F5529 时：先核对目标平台 Pin Definitions/设备树中与「SYS / 复位 / 中断」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「SYS / 复位 / 中断」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：外设/寄存器 / r01-msp430-tools-periph-006](./r01-msp430-tools-periph-006.md)

---

**上一篇**：[MSP430 工具与低功耗外设/寄存器速查表：USCI/eUSCI I2C（MSP430G25](./r01-msp430-tools-periph-003.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[MSP430 工具与低功耗外设/寄存器速查表：USB（F5529/F6xx 等）（MSP430](./r01-msp430-tools-periph-005.md)
