---
title: "MSP430FR59xx 外设/寄存器速查表：SYS / 复位 / 中断（MSP430FR5994）"
description: "MSP430FR59xx 外设/寄存器速查表：SYS / 复位 / 中断；适用 MSP430FR5994 与 TI CCS v12.x / MSP430-GCC 9.3.1.11 / Energia。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/外设/寄存器"
category: "硬件速查表"
platform: "msp430"
sheet_type: "外设/寄存器"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "MSP430FR59xx / MSP430FR5994 / TI CCS v12.x / MSP430-GCC 9.3.1.11 / Energia"
sources:
  - "TI MSP430FR5969 Datasheet SLAS704F, Pin Functions / FRAM / eUSCI / ADC12"
  - "TI MSP430FR58xx/59xx Family User's Guide SLAU367P"
  - "TI MSP-EXP430FR5969 LaunchPad User's Guide SLAU535"
  - "MSP430FR59xx Reference Manual / TRM 外设寄存器章节（2026-12 核验）"
---

# MSP430FR59xx 外设/寄存器速查表：SYS / 复位 / 中断（MSP430FR5994）

> **适用型号/版本**：MSP430FR59xx（代表型号：MSP430FR5994）｜ **SDK/工具链**：TI CCS v12.x / MSP430-GCC 9.3.1.11 / Energia ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：MSP430FR5994（MSP430FR59xx）
- 芯片/内核：16-bit RISC 16 MHz，FRAM 非易失存储
- 存储/SDK 版本：64 KB FRAM / 2 KB SRAM（FR5969）；256 KB FRAM / 8 KB SRAM（FR5994）；TI CCS v12.x / MSP430-GCC 9.3.1.11 / Energia
- 文档版本：TI MSP430FR5969 Datasheet SLAS704F, Pin Functions / FRAM / eUSCI / ADC12
- 表型/平台组：外设/寄存器（msp430）
- 核验日期：2026-12-16

## 12 个核心要点

1. **SYS / 复位 / 中断**：关键寄存器/接口 SYSCTL / SFRIFG1 / SYSRSTIV / 中断向量表；__bis_SR_register / __no_operation；配置与用法：复位源识别（POR/PUC/BOR/WDT/FLASH）；中断向量与优先级；低功耗唤醒后处理；易错/边界：读 SYSRSTIV 清复位源；中断函数用 __interrupt 声明；GIE 使能顺序。
2. **WDT / 复位** 寄存器组：WDTCTL（WDTPW=0x5A00 + WDTHOLD/WDTISx/WDTSSEL/CNTCL）；使用要点：上电默认 WDT 开启（约 32ms 级），程序需停狗或定时喂狗；PUC/POR/BOR 复位源可查；限制条件：WDTCTL 写入必须带密码；写错立即复位；调试时停在断点 WDT 可能复位；初始化前先确认外设时钟/引脚复用与复位值。
3. **比较器 / 运放 / SD24** — 配置入口 CACTL1/2；OA0CTL0/1（F5xx）；SD24CTL/SD24CCTLx/SD24MEMx（F6xx）；低功耗阈值检测/模拟前端；F6xx SD24 用于精密测量（电能计量等）；边界条件：模拟外设对电源/地噪声敏感；配置寄存器位域多，需对照用户指南；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
4. **USCI/eUSCI SPI**：关键寄存器/接口 UCBxCTL0/1 / UCBxBR0/1 / UCBxTXBUF / UCBxRXBUF；UCBxCTLW0/BRW/TXBUF/RXBUF；配置与用法：SPI 主机/从机；CPOL/CPHA；3/4 线；片选软件控制；易错/边界：与 I2C 共用 UCB 模块不能同时使用；SPI 时钟/相位不匹配读回错误。
5. **Flash 控制器（F5xx 等）** 寄存器组：FCTL1 / FCTL2 / FCTL3 / FCTL4；FlashCtl 驱动；使用要点：段擦除/块擦除/字节写；Flash 时钟分频；保护位；限制条件：写 Flash 期间关中断/看门狗；擦除时间长；启动代码/中断向量在 Flash 中；初始化前先确认外设时钟/引脚复用与复位值。
6. **比较器 / 运放** — 配置入口 CACTL1 / CACTL2 / CAPD；OA0CTL0/1（F5xx）；模拟比较器可低功耗监测阈值；内置运放用于传感器放大；边界条件：输入共模范围；参考选择；低功耗下比较器可唤醒；配置查用户指南；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
7. **LCD 控制器（F6xx）**：关键寄存器/接口 LCDCTL0/1 / LCDMEMx / LCDAPCTL0/1；配置与用法：段码式 LCD 驱动；多路复用/偏置；低功耗显示；易错/边界：LCD 段码与 GPIO 复用冲突；偏置/电阻匹配；显示功耗与刷新。
8. **UCS（F5xx/FR59）** 寄存器组：UCSCTL0–8；DCORSEL / SELM / SELS / SELA / DIVM / DIVS / DIVA / XT1/XT2；使用要点：统一时钟系统；FLL 参考；DCO 频率范围选择；时钟故障标志；限制条件：初始化顺序与超时处理；LFXT 起振等待；DCO 范围与目标频率计算；初始化前先确认外设时钟/引脚复用与复位值。
9. **FRAM / Flash** — 配置入口 FRAM: FRCTL0/FRCTL1、FRAM 直接地址；Flash: FCTL1-4 / FlashCtl（F5xx）；FRAM 可字节/字写无需擦除，但等待周期 FRWTH 与 MPU 保护需配置；Flash 写前解锁/擦除；边界条件：FRAM 越界 MPU 访问触发 SYSRSTIV/复位；Flash 擦除时间长，注意看门狗与中断；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
10. **低功耗模式**：关键寄存器/接口 LPM0 / LPM1 / LPM2 / LPM3 / LPM4（FR59 另有 LPM4.5）；配置与用法：关闭 CPU/MCLK/SMCLK/DCO 等；唤醒时间不同；LPM4 仅保留最少唤醒源；易错/边界：唤醒中断必须开启并对应运行中的时钟源；进入前关闭未用外设/GPIO；测电流要去除调试器/LED。
11. **GPIO 中断** 寄存器组：PxDIR/PxOUT/PxIN/PxREN/PxDS/PxSEL/PxIES/PxIE/PxIFG/PxIV；使用要点：端口中断可唤醒 LPM；读 PxIV 清中断标志；P1/P2 支持边沿选择；限制条件：忘记清 PxIFG 会反复进中断；PxIV 读取顺序影响优先级；引脚复用需查端口映射表；初始化前先确认外设时钟/引脚复用与复位值。
12. **USCI / eUSCI UART** — 配置入口 G2 USCI: UCA0CTL0/1、UCA0BR0/1、UCA0MCTL、UCA0TXBUF/RXBUF、UCA0IE/IFG/IV；F5xx/FR59 为 eUSCI_A：UCAxCTLW0、UCAxBRW、UCAxMCTLW、UCAxTXBUF、UCAxRXBUF；支持自动波特率/IrDA；边界条件：G2 与 F5xx 寄存器名/结构不同；波特率小数分频 MCTL 配置错误会乱码；调试时先用最小寄存器读回/状态寄存器确认外设就绪。

## 对照表

| 外设/寄存器组 | 关键寄存器/地址/位域 | 配置/用法要点 | 易错与边界 |
| --- | --- | --- | --- |
| SYS / 复位 / 中断 | SYSCTL / SFRIFG1 / SYSRSTIV / 中断向量表；__bis_SR_register / __no_operation | 复位源识别（POR/PUC/BOR/WDT/FLASH）；中断向量与优先级；低功耗唤醒后处理 | 读 SYSRSTIV 清复位源；中断函数用 __interrupt 声明；GIE 使能顺序 |
| WDT / 复位 | WDTCTL（WDTPW=0x5A00 + WDTHOLD/WDTISx/WDTSSEL/CNTCL） | 上电默认 WDT 开启（约 32ms 级），程序需停狗或定时喂狗；PUC/POR/BOR 复位源可查 | WDTCTL 写入必须带密码；写错立即复位；调试时停在断点 WDT 可能复位 |
| 比较器 / 运放 / SD24 | CACTL1/2；OA0CTL0/1（F5xx）；SD24CTL/SD24CCTLx/SD24MEMx（F6xx） | 低功耗阈值检测/模拟前端；F6xx SD24 用于精密测量（电能计量等） | 模拟外设对电源/地噪声敏感；配置寄存器位域多，需对照用户指南 |
| USCI/eUSCI SPI | UCBxCTL0/1 / UCBxBR0/1 / UCBxTXBUF / UCBxRXBUF；UCBxCTLW0/BRW/TXBUF/RXBUF | SPI 主机/从机；CPOL/CPHA；3/4 线；片选软件控制 | 与 I2C 共用 UCB 模块不能同时使用；SPI 时钟/相位不匹配读回错误 |
| Flash 控制器（F5xx 等） | FCTL1 / FCTL2 / FCTL3 / FCTL4；FlashCtl 驱动 | 段擦除/块擦除/字节写；Flash 时钟分频；保护位 | 写 Flash 期间关中断/看门狗；擦除时间长；启动代码/中断向量在 Flash 中 |
| 比较器 / 运放 | CACTL1 / CACTL2 / CAPD；OA0CTL0/1（F5xx） | 模拟比较器可低功耗监测阈值；内置运放用于传感器放大 | 输入共模范围；参考选择；低功耗下比较器可唤醒；配置查用户指南 |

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
    // 备注：SYS / 复位 / 中断
}
#pragma vector = TIMER0_A0_VECTOR
__interrupt void timer_a_isr(void) { P1OUT ^= BIT0; }
```

## 使用与核验建议

本页聚焦 MSP430FR59xx 的「SYS / 复位 / 中断」：设计/调试阶段先核对数据手册对应章节与板卡原理图，保留 MSP430FR5994 的调试与恢复入口；量产前对电气边界、错误码与命令版本做二次复核。

## 易错点与边界条件

- 易错点：读 SYSRSTIV 清复位源；中断函数用 __interrupt 声明；GIE 使能顺序。
- 边界条件：WDTCTL 写入必须带密码；写错立即复位；调试时停在断点 WDT 可能复位。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 MSP430FR59xx 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 MSP430F5529 迁到 MSP430FR59xx 时：先核对目标平台 Pin Definitions/设备树中与「SYS / 复位 / 中断」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「SYS / 复位 / 中断」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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

**上一篇**：[MSP430FR59xx 外设/寄存器速查表：WDT / 复位（MSP430FR5969 · R](./r01-msp430fr59-periph-001.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[MSP430FR59xx 外设/寄存器速查表：Timer_A / Timer_B（MSP-EXP](./r01-msp430fr59-periph-003.md)
