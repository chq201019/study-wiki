---
title: "MSP430G2 LaunchPad 外设/寄存器速查表：低功耗模式（MSP-EXP430G2ET (MSP430G2553)）"
description: "MSP430G2 LaunchPad 外设/寄存器速查表：低功耗模式；适用 MSP-EXP430G2ET (MSP430G2553) 与 TI CCS v12.x / MSP430-GCC 9.3.1.11 / Energia 1.8.10E23。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/外设/寄存器"
category: "硬件速查表"
platform: "msp430"
sheet_type: "外设/寄存器"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "MSP430G2 LaunchPad / MSP-EXP430G2ET (MSP430G2553) / TI CCS v12.x / MSP430-GCC 9.3.1.11 / Energia 1.8.10E23"
sources:
  - "TI MSP430G2x53 Datasheet SLAS735J, Pin Functions / ADC10 / Timer_A / USCI"
  - "TI MSP430x2xx Family User's Guide SLAU144J, P1/P2 Registers & Clock System"
  - "TI MSP-EXP430G2ET LaunchPad User's Guide SLAU772"
  - "MSP430G2 LaunchPad Reference Manual / TRM 外设寄存器章节（2026-12 核验）"
---

# MSP430G2 LaunchPad 外设/寄存器速查表：低功耗模式（MSP-EXP430G2ET (MSP430G2553)）

> **适用型号/版本**：MSP430G2 LaunchPad（代表型号：MSP-EXP430G2ET (MSP430G2553)）｜ **SDK/工具链**：TI CCS v12.x / MSP430-GCC 9.3.1.11 / Energia 1.8.10E23 ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：MSP-EXP430G2ET (MSP430G2553)（MSP430G2 LaunchPad）
- 芯片/内核：16-bit RISC 16 MHz（MSP430G2553）
- 存储/SDK 版本：16 KB Flash / 512 B RAM（G2553）；8 KB / 256 B（G2452）；TI CCS v12.x / MSP430-GCC 9.3.1.11 / Energia 1.8.10E23
- 文档版本：TI MSP430G2x53 Datasheet SLAS735J, Pin Functions / ADC10 / Timer_A / USCI
- 表型/平台组：外设/寄存器（msp430）
- 核验日期：2026-12-16

## 12 个核心要点

1. **低功耗模式**：关键寄存器/接口 LPM0 / LPM1 / LPM2 / LPM3 / LPM4（FR59 另有 LPM4.5）；配置与用法：关闭 CPU/MCLK/SMCLK/DCO 等；唤醒时间不同；LPM4 仅保留最少唤醒源；易错/边界：唤醒中断必须开启并对应运行中的时钟源；进入前关闭未用外设/GPIO；测电流要去除调试器/LED。
2. **比较器 / 运放** 寄存器组：CACTL1 / CACTL2 / CAPD；OA0CTL0/1（F5xx）；使用要点：模拟比较器可低功耗监测阈值；内置运放用于传感器放大；限制条件：输入共模范围；参考选择；低功耗下比较器可唤醒；配置查用户指南；初始化前先确认外设时钟/引脚复用与复位值。
3. **时钟系统** — 配置入口 G2: DCOCTL/BCSCTL1-3；F5xx/FR59: UCS（UCSCTL0-7）；DCO/FLL 与 ACLK/SMCLK/MCLK；低功耗与 UART 波特率都依赖时钟配置；边界条件：LFXT1 晶振失效会置故障标志；UCS 初始化顺序/超时需处理；SMCLK 默认值随型号不同；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
4. **SD24（F6xx）**：关键寄存器/接口 SD24CTL / SD24CCTLx / SD24MEMx；配置与用法：24-bit ΣΔ ADC，适合电能计量/精密传感器；差分输入；易错/边界：模拟前端滤波/基准；配置复杂；需校准与噪声评估。
5. **LCD 控制器（F6xx）** 寄存器组：LCDCTL0/1 / LCDMEMx / LCDAPCTL0/1；使用要点：段码式 LCD 驱动；多路复用/偏置；低功耗显示；限制条件：LCD 段码与 GPIO 复用冲突；偏置/电阻匹配；显示功耗与刷新；初始化前先确认外设时钟/引脚复用与复位值。
6. **GPIO** — 配置入口 PxDIR / PxOUT / PxIN / PxREN / PxDS / PxSEL / PxSEL2（按系列）/ PxIES / PxIE / PxIFG / PxIV；端口 1/2 支持边沿中断；PxREN 使能上下拉；PxSEL 选外设功能；边界条件：G2 与 F5xx 端口功能不同；未用引脚配置输出/上下拉降低漏电；PxIV 清除中断；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
7. **USCI/eUSCI I2C**：关键寄存器/接口 UCBxCTL1(UCTR/UCTXSTT/UCTXSTP) / UCBxI2CSA / UCBxI2COA / UCBxTXBUF / UCBxRXBUF；配置与用法：I2C 主机/从机；地址配置；中断处理 NACK/仲裁丢失；易错/边界：需外部上拉；与 SPI 共用模块；总线挂死恢复；F5xx 用 eUSCI_B。
8. **DMA / 低功耗** 寄存器组：DMACTL0-4、DMAxCTL/SA/DA/SZ；LPM0–LPM4（FR59 支持 LPM4.5）；使用要点：DMA 可在 CPU 睡眠时搬运 ADC/UART 数据；LPM 模式关闭不同时钟域；限制条件：唤醒源必须运行在对应时钟域；进入 LPM 前关闭未用外设/引脚避免漏电；初始化前先确认外设时钟/引脚复用与复位值。
9. **SYS / 复位 / 中断** — 配置入口 SYSCTL / SFRIFG1 / SYSRSTIV / 中断向量表；__bis_SR_register / __no_operation；复位源识别（POR/PUC/BOR/WDT/FLASH）；中断向量与优先级；低功耗唤醒后处理；边界条件：读 SYSRSTIV 清复位源；中断函数用 __interrupt 声明；GIE 使能顺序；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
10. **JTAG / SBW 调试**：关键寄存器/接口 JTAG 引脚 TDO/TDI/TMS/TCK/TEST；SBW: TEST + RST/NMI；配置与用法：F5xx 支持 SBW 两线；G2 仅 SBW；JTAG 引脚可复用但需配置；易错/边界：SBW 接线错误无法识别；RST 上拉/电容过大影响调试；调试时注意低功耗电流。
11. **USCI / eUSCI SPI** 寄存器组：UCBxCTL0/1、UCBxBR0/1、UCBxTXBUF/RXBUF；eUSCI_B: UCBxCTLW0、UCBxBRW、UCBxTXBUF；使用要点：SPI 主机/从机；时钟极性/相位 UCCKPL/UCCKPH；CS 可软件控制；限制条件：SPI 模式配置不匹配会读回 0xFF/错位；G2 与 F5xx 位名不同；初始化前先确认外设时钟/引脚复用与复位值。
12. **比较器 / 运放 / SD24** — 配置入口 CACTL1/2；OA0CTL0/1（F5xx）；SD24CTL/SD24CCTLx/SD24MEMx（F6xx）；低功耗阈值检测/模拟前端；F6xx SD24 用于精密测量（电能计量等）；边界条件：模拟外设对电源/地噪声敏感；配置寄存器位域多，需对照用户指南；调试时先用最小寄存器读回/状态寄存器确认外设就绪。

## 对照表

| 外设/寄存器组 | 关键寄存器/地址/位域 | 配置/用法要点 | 易错与边界 |
| --- | --- | --- | --- |
| 低功耗模式 | LPM0 / LPM1 / LPM2 / LPM3 / LPM4（FR59 另有 LPM4.5） | 关闭 CPU/MCLK/SMCLK/DCO 等；唤醒时间不同；LPM4 仅保留最少唤醒源 | 唤醒中断必须开启并对应运行中的时钟源；进入前关闭未用外设/GPIO；测电流要去除调试器/LED |
| 比较器 / 运放 | CACTL1 / CACTL2 / CAPD；OA0CTL0/1（F5xx） | 模拟比较器可低功耗监测阈值；内置运放用于传感器放大 | 输入共模范围；参考选择；低功耗下比较器可唤醒；配置查用户指南 |
| 时钟系统 | G2: DCOCTL/BCSCTL1-3；F5xx/FR59: UCS（UCSCTL0-7） | DCO/FLL 与 ACLK/SMCLK/MCLK；低功耗与 UART 波特率都依赖时钟配置 | LFXT1 晶振失效会置故障标志；UCS 初始化顺序/超时需处理；SMCLK 默认值随型号不同 |
| SD24（F6xx） | SD24CTL / SD24CCTLx / SD24MEMx | 24-bit ΣΔ ADC，适合电能计量/精密传感器；差分输入 | 模拟前端滤波/基准；配置复杂；需校准与噪声评估 |
| LCD 控制器（F6xx） | LCDCTL0/1 / LCDMEMx / LCDAPCTL0/1 | 段码式 LCD 驱动；多路复用/偏置；低功耗显示 | LCD 段码与 GPIO 复用冲突；偏置/电阻匹配；显示功耗与刷新 |
| GPIO | PxDIR / PxOUT / PxIN / PxREN / PxDS / PxSEL / PxSEL2（按系列）/ PxIES / PxIE / PxIFG / PxIV | 端口 1/2 支持边沿中断；PxREN 使能上下拉；PxSEL 选外设功能 | G2 与 F5xx 端口功能不同；未用引脚配置输出/上下拉降低漏电；PxIV 清除中断 |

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
    // 备注：低功耗模式
}
#pragma vector = TIMER0_A0_VECTOR
__interrupt void timer_a_isr(void) { P1OUT ^= BIT0; }
```

## 使用与核验建议

排查 MSP430G2 LaunchPad 的「低功耗模式」问题时，先对照本表确认 MSP-EXP430G2ET (MSP430G2553) 的默认态与硬件连接，再验证软件配置；不要一次修改多个寄存器/接线，修复后补一条回归测试防止复发。

## 易错点与边界条件

- 易错点：唤醒中断必须开启并对应运行中的时钟源；进入前关闭未用外设/GPIO；测电流要去除调试器/LED。
- 边界条件：输入共模范围；参考选择；低功耗下比较器可唤醒；配置查用户指南。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 MSP430G2 LaunchPad 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 MSP430G2 LaunchPad 迁到 STM32L0 时：先核对目标平台 Pin Definitions/设备树中与「低功耗模式」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「低功耗模式」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：外设/寄存器 / r01-msp430g2-periph-006](./r01-msp430g2-periph-006.md)

---

**上一篇**：[MSP430G2 LaunchPad 外设/寄存器速查表：FRAM（FR59xx）（MSP430](./r01-msp430g2-periph-008.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[MSP430G2 LaunchPad 外设/寄存器速查表：FRAM（FR59xx）（MSP430](./r01-msp430g2-periph-010.md)
