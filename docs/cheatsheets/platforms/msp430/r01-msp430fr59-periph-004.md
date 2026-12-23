---
title: "MSP430FR59xx 外设/寄存器速查表：SD24（F6xx）（MSP430FR5949）"
description: "MSP430FR59xx 外设/寄存器速查表：SD24（F6xx）；适用 MSP430FR5949 与 TI CCS v12.x / MSP430-GCC 9.3.1.11 / Energia。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/外设/寄存器"
category: "硬件速查表"
platform: "msp430"
sheet_type: "外设/寄存器"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "MSP430FR59xx / MSP430FR5949 / TI CCS v12.x / MSP430-GCC 9.3.1.11 / Energia"
sources:
  - "TI MSP430FR5969 Datasheet SLAS704F, Pin Functions / FRAM / eUSCI / ADC12"
  - "TI MSP430FR58xx/59xx Family User's Guide SLAU367P"
  - "TI MSP-EXP430FR5969 LaunchPad User's Guide SLAU535"
  - "MSP430FR59xx Reference Manual / TRM 外设寄存器章节（2026-12 核验）"
---

# MSP430FR59xx 外设/寄存器速查表：SD24（F6xx）（MSP430FR5949）

> **适用型号/版本**：MSP430FR59xx（代表型号：MSP430FR5949）｜ **SDK/工具链**：TI CCS v12.x / MSP430-GCC 9.3.1.11 / Energia ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：MSP430FR5949（MSP430FR59xx）
- 芯片/内核：16-bit RISC 16 MHz，FRAM 非易失存储
- 存储/SDK 版本：64 KB FRAM / 2 KB SRAM（FR5969）；256 KB FRAM / 8 KB SRAM（FR5994）；TI CCS v12.x / MSP430-GCC 9.3.1.11 / Energia
- 文档版本：TI MSP430FR5969 Datasheet SLAS704F, Pin Functions / FRAM / eUSCI / ADC12
- 表型/平台组：外设/寄存器（msp430）
- 核验日期：2026-12-16

## 12 个核心要点

1. **SD24（F6xx）**：关键寄存器/接口 SD24CTL / SD24CCTLx / SD24MEMx；配置与用法：24-bit ΣΔ ADC，适合电能计量/精密传感器；差分输入；易错/边界：模拟前端滤波/基准；配置复杂；需校准与噪声评估。
2. **时钟系统** 寄存器组：G2: DCOCTL/BCSCTL1-3；F5xx/FR59: UCS（UCSCTL0-7）；使用要点：DCO/FLL 与 ACLK/SMCLK/MCLK；低功耗与 UART 波特率都依赖时钟配置；限制条件：LFXT1 晶振失效会置故障标志；UCS 初始化顺序/超时需处理；SMCLK 默认值随型号不同；初始化前先确认外设时钟/引脚复用与复位值。
3. **FRAM（FR59xx）** — 配置入口 FRCTL0 / FRCTL1 / FRAM 地址空间 / MPU；铁电存储：字节/字直接写、无需擦除、低功耗、高耐久；等待周期 FRWTH；边界条件：写耗尽/断电保护；MPU 边界配置；FRAM 地址空间与 Flash 下载方式不同；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
4. **DMA 控制器**：关键寄存器/接口 DMACTL0–4 / DMAxCTL / DMAxSA / DMAxDA / DMAxSZ；配置与用法：可在 CPU 低功耗时搬运 ADC12/UART 数据；触发源选择；易错/边界：DMA 通道有限；地址/大小需对齐；中断标志/传输完成配置。
5. **USCI / eUSCI I2C** 寄存器组：UCBxCTL1(UCTR/UCTXSTT/UCTXSTP)、UCBxI2CSA、UCBxI2COA、UCBxTXBUF/RXBUF；使用要点：I2C 主机/从机；需外部 4.7kΩ 上拉；中断处理 NACK/仲裁丢失；限制条件：I2C 总线挂死需发 STOP/9 时钟恢复；F5xx I2C 与 SPI 共用 UCB 模块不能同时用；初始化前先确认外设时钟/引脚复用与复位值。
6. **低功耗模式** — 配置入口 LPM0 / LPM1 / LPM2 / LPM3 / LPM4（FR59 另有 LPM4.5）；关闭 CPU/MCLK/SMCLK/DCO 等；唤醒时间不同；LPM4 仅保留最少唤醒源；边界条件：唤醒中断必须开启并对应运行中的时钟源；进入前关闭未用外设/GPIO；测电流要去除调试器/LED；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
7. **GPIO**：关键寄存器/接口 PxDIR / PxOUT / PxIN / PxREN / PxDS / PxSEL / PxSEL2（按系列）/ PxIES / PxIE / PxIFG / PxIV；配置与用法：端口 1/2 支持边沿中断；PxREN 使能上下拉；PxSEL 选外设功能；易错/边界：G2 与 F5xx 端口功能不同；未用引脚配置输出/上下拉降低漏电；PxIV 清除中断。
8. **定时器 / RTC（F5xx）** 寄存器组：RTCCTL01 / RTCSEC / RTCMIN / RTCHOUR / RTCDAY / RTCMON / RTCYEAR / RTCIV；Timer_B；使用要点：日历时钟；闹钟/校准；低功耗保持；限制条件：RTC 需要 LFXT1 或 VLO 参考；初始化需等待 RTCREADY；备份域/电池供电；初始化前先确认外设时钟/引脚复用与复位值。
9. **Flash 控制器（F5xx 等）** — 配置入口 FCTL1 / FCTL2 / FCTL3 / FCTL4；FlashCtl 驱动；段擦除/块擦除/字节写；Flash 时钟分频；保护位；边界条件：写 Flash 期间关中断/看门狗；擦除时间长；启动代码/中断向量在 Flash 中；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
10. **看门狗 WDT**：关键寄存器/接口 WDTCTL（密码 0x5A00）/ WDTCTL 位：WDTPW/WDTHOLD/WDTIS/WDTSSEL/CNTCL；配置与用法：看门狗/间隔定时器；上电默认开启 WDT（G2 约 32ms）；易错/边界：写入必须带密码，否则 PUC；低功耗下看门狗行为；启动代码尽早停狗/配置。
11. **GPIO 中断** 寄存器组：PxDIR/PxOUT/PxIN/PxREN/PxDS/PxSEL/PxIES/PxIE/PxIFG/PxIV；使用要点：端口中断可唤醒 LPM；读 PxIV 清中断标志；P1/P2 支持边沿选择；限制条件：忘记清 PxIFG 会反复进中断；PxIV 读取顺序影响优先级；引脚复用需查端口映射表；初始化前先确认外设时钟/引脚复用与复位值。
12. **SYS / 复位 / 中断** — 配置入口 SYSCTL / SFRIFG1 / SYSRSTIV / 中断向量表；__bis_SR_register / __no_operation；复位源识别（POR/PUC/BOR/WDT/FLASH）；中断向量与优先级；低功耗唤醒后处理；边界条件：读 SYSRSTIV 清复位源；中断函数用 __interrupt 声明；GIE 使能顺序；调试时先用最小寄存器读回/状态寄存器确认外设就绪。

## 对照表

| 外设/寄存器组 | 关键寄存器/地址/位域 | 配置/用法要点 | 易错与边界 |
| --- | --- | --- | --- |
| SD24（F6xx） | SD24CTL / SD24CCTLx / SD24MEMx | 24-bit ΣΔ ADC，适合电能计量/精密传感器；差分输入 | 模拟前端滤波/基准；配置复杂；需校准与噪声评估 |
| 时钟系统 | G2: DCOCTL/BCSCTL1-3；F5xx/FR59: UCS（UCSCTL0-7） | DCO/FLL 与 ACLK/SMCLK/MCLK；低功耗与 UART 波特率都依赖时钟配置 | LFXT1 晶振失效会置故障标志；UCS 初始化顺序/超时需处理；SMCLK 默认值随型号不同 |
| FRAM（FR59xx） | FRCTL0 / FRCTL1 / FRAM 地址空间 / MPU | 铁电存储：字节/字直接写、无需擦除、低功耗、高耐久；等待周期 FRWTH | 写耗尽/断电保护；MPU 边界配置；FRAM 地址空间与 Flash 下载方式不同 |
| DMA 控制器 | DMACTL0–4 / DMAxCTL / DMAxSA / DMAxDA / DMAxSZ | 可在 CPU 低功耗时搬运 ADC12/UART 数据；触发源选择 | DMA 通道有限；地址/大小需对齐；中断标志/传输完成配置 |
| USCI / eUSCI I2C | UCBxCTL1(UCTR/UCTXSTT/UCTXSTP)、UCBxI2CSA、UCBxI2COA、UCBxTXBUF/RXBUF | I2C 主机/从机；需外部 4.7kΩ 上拉；中断处理 NACK/仲裁丢失 | I2C 总线挂死需发 STOP/9 时钟恢复；F5xx I2C 与 SPI 共用 UCB 模块不能同时用 |
| 低功耗模式 | LPM0 / LPM1 / LPM2 / LPM3 / LPM4（FR59 另有 LPM4.5） | 关闭 CPU/MCLK/SMCLK/DCO 等；唤醒时间不同；LPM4 仅保留最少唤醒源 | 唤醒中断必须开启并对应运行中的时钟源；进入前关闭未用外设/GPIO；测电流要去除调试器/LED |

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
    // 备注：SD24（F6xx）
}
#pragma vector = TIMER0_A0_VECTOR
__interrupt void timer_a_isr(void) { P1OUT ^= BIT0; }
```

## 使用与核验建议

排查 MSP430FR59xx 的「SD24（F6xx）」问题时，先对照本表确认 MSP430FR5949 的默认态与硬件连接，再验证软件配置；不要一次修改多个寄存器/接线，修复后补一条回归测试防止复发。

## 易错点与边界条件

- 易错点：模拟前端滤波/基准；配置复杂；需校准与噪声评估。
- 边界条件：LFXT1 晶振失效会置故障标志；UCS 初始化顺序/超时需处理；SMCLK 默认值随型号不同。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 MSP430FR59xx 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 MSP430G2 LaunchPad 迁到 MSP430F5529 时：先核对目标平台 Pin Definitions/设备树中与「SD24（F6xx）」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「SD24（F6xx）」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：外设/寄存器 / r01-msp430fr59-periph-005](./r01-msp430fr59-periph-005.md)

---

**上一篇**：[MSP430FR59xx 外设/寄存器速查表：Timer_A / Timer_B（MSP-EXP](./r01-msp430fr59-periph-003.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[MSP430FR59xx 外设/寄存器速查表：GPIO（MSP430FR5969](./r01-msp430fr59-periph-005.md)
