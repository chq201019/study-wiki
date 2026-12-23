---
title: "MSP430F6xx 外设/寄存器速查表：ADC10 / ADC12（MSP430F6779）"
description: "MSP430F6xx 外设/寄存器速查表：ADC10 / ADC12；适用 MSP430F6779 与 TI CCS v12.x / MSP430-GCC 9.3.1.11。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/外设/寄存器"
category: "硬件速查表"
platform: "msp430"
sheet_type: "外设/寄存器"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "MSP430F6xx / MSP430F6779 / TI CCS v12.x / MSP430-GCC 9.3.1.11"
sources:
  - "TI MSP430F673x Datasheet SLAS731E, Pin Functions / LCD / SD24 / ADC12"
  - "TI MSP430F5xx/6xx Family User's Guide SLAU208Q"
  - "TI MSP430F6638 Datasheet SLAS680（按型号核对修订版）"
  - "MSP430F6xx Reference Manual / TRM 外设寄存器章节（2026-12 核验）"
---

# MSP430F6xx 外设/寄存器速查表：ADC10 / ADC12（MSP430F6779）

> **适用型号/版本**：MSP430F6xx（代表型号：MSP430F6779）｜ **SDK/工具链**：TI CCS v12.x / MSP430-GCC 9.3.1.11 ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：MSP430F6779（MSP430F6xx）
- 芯片/内核：16-bit RISC 25 MHz（含 LCD 控制器与 SD24）
- 存储/SDK 版本：128–512 KB Flash / 8–32 KB RAM（按型号）；TI CCS v12.x / MSP430-GCC 9.3.1.11
- 文档版本：TI MSP430F673x Datasheet SLAS731E, Pin Functions / LCD / SD24 / ADC12
- 表型/平台组：外设/寄存器（msp430）
- 核验日期：2026-12-16

## 12 个核心要点

1. **ADC10 / ADC12**：关键寄存器/接口 G2: ADC10CTL0/1、ADC10MEM、ADC10AE0、ADC10DTC；F5xx: ADC12CTL0-2、ADC12MEM0-15、ADC12MCTL；配置与用法：10-bit（G2）/12-bit（F5xx/FR59）；参考电压 VCC/内部 1.5V/2.5V；采样时间与输入阻抗匹配；易错/边界：输入引脚需配置模拟功能（AE0/PxSEL）；未配置时读值异常；DTC/DMA 传输注意缓存。
2. **定时器 / RTC（F5xx）** 寄存器组：RTCCTL01 / RTCSEC / RTCMIN / RTCHOUR / RTCDAY / RTCMON / RTCYEAR / RTCIV；Timer_B；使用要点：日历时钟；闹钟/校准；低功耗保持；限制条件：RTC 需要 LFXT1 或 VLO 参考；初始化需等待 RTCREADY；备份域/电池供电；初始化前先确认外设时钟/引脚复用与复位值。
3. **UCS（F5xx/FR59）** — 配置入口 UCSCTL0–8；DCORSEL / SELM / SELS / SELA / DIVM / DIVS / DIVA / XT1/XT2；统一时钟系统；FLL 参考；DCO 频率范围选择；时钟故障标志；边界条件：初始化顺序与超时处理；LFXT 起振等待；DCO 范围与目标频率计算；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
4. **USCI / eUSCI I2C**：关键寄存器/接口 UCBxCTL1(UCTR/UCTXSTT/UCTXSTP)、UCBxI2CSA、UCBxI2COA、UCBxTXBUF/RXBUF；配置与用法：I2C 主机/从机；需外部 4.7kΩ 上拉；中断处理 NACK/仲裁丢失；易错/边界：I2C 总线挂死需发 STOP/9 时钟恢复；F5xx I2C 与 SPI 共用 UCB 模块不能同时用。
5. **USB（F5529/F6xx 等）** 寄存器组：USBCTL / USBIEPCNF_x / USBIEPSIZXY_x / USBIEPBCNT_x / USBIEPBCT_x；使用要点：USB 2.0 Full-Speed；端点/缓冲区描述符；限制条件：仅部分型号带 USB；D+/D- 差分走线；USB 栈/描述符配置；供电与 ESD；初始化前先确认外设时钟/引脚复用与复位值。
6. **DMA 控制器** — 配置入口 DMACTL0–4 / DMAxCTL / DMAxSA / DMAxDA / DMAxSZ；可在 CPU 低功耗时搬运 ADC12/UART 数据；触发源选择；边界条件：DMA 通道有限；地址/大小需对齐；中断标志/传输完成配置；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
7. **USCI（G2）/ eUSCI（F5xx+）UART**：关键寄存器/接口 UCAxCTL0/1 / UCAxBR0/1 / UCAxMCTL / UCAxTXBUF / UCAxRXBUF；eUSCI：UCAxCTLW0/BRW/MCTLW/TXBUF/RXBUF；配置与用法：异步 UART；波特率整数+小数分频；中断/向量 UCAxIV；支持 SPI 模式；易错/边界：BRW/MCTL 计算需按 BRCLK；G2 与 F5xx 寄存器名不同；TX/RX 引脚映射查端口表。
8. **比较器 / 运放 / SD24** 寄存器组：CACTL1/2；OA0CTL0/1（F5xx）；SD24CTL/SD24CCTLx/SD24MEMx（F6xx）；使用要点：低功耗阈值检测/模拟前端；F6xx SD24 用于精密测量（电能计量等）；限制条件：模拟外设对电源/地噪声敏感；配置寄存器位域多，需对照用户指南；初始化前先确认外设时钟/引脚复用与复位值。
9. **FRAM / Flash** — 配置入口 FRAM: FRCTL0/FRCTL1、FRAM 直接地址；Flash: FCTL1-4 / FlashCtl（F5xx）；FRAM 可字节/字写无需擦除，但等待周期 FRWTH 与 MPU 保护需配置；Flash 写前解锁/擦除；边界条件：FRAM 越界 MPU 访问触发 SYSRSTIV/复位；Flash 擦除时间长，注意看门狗与中断；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
10. **ADC12（F5xx/FR59）**：关键寄存器/接口 ADC12CTL0–3 / ADC12MEM0–15 / ADC12MCTL0–15 / ADC12IFG / ADC12IV；配置与用法：12-bit SAR；多通道扫描；内部/外部参考；DMA/DTC 搬运；易错/边界：参考电压与采样时间；输入阻抗；ADC12 时钟不超过 datasheet 限制；通道映射。
11. **JTAG / SBW 调试** 寄存器组：JTAG 引脚 TDO/TDI/TMS/TCK/TEST；SBW: TEST + RST/NMI；使用要点：F5xx 支持 SBW 两线；G2 仅 SBW；JTAG 引脚可复用但需配置；限制条件：SBW 接线错误无法识别；RST 上拉/电容过大影响调试；调试时注意低功耗电流；初始化前先确认外设时钟/引脚复用与复位值。
12. **DMA / 低功耗** — 配置入口 DMACTL0-4、DMAxCTL/SA/DA/SZ；LPM0–LPM4（FR59 支持 LPM4.5）；DMA 可在 CPU 睡眠时搬运 ADC/UART 数据；LPM 模式关闭不同时钟域；边界条件：唤醒源必须运行在对应时钟域；进入 LPM 前关闭未用外设/引脚避免漏电；调试时先用最小寄存器读回/状态寄存器确认外设就绪。

## 对照表

| 外设/寄存器组 | 关键寄存器/地址/位域 | 配置/用法要点 | 易错与边界 |
| --- | --- | --- | --- |
| ADC10 / ADC12 | G2: ADC10CTL0/1、ADC10MEM、ADC10AE0、ADC10DTC；F5xx: ADC12CTL0-2、ADC12MEM0-15、ADC12MCTL | 10-bit（G2）/12-bit（F5xx/FR59）；参考电压 VCC/内部 1.5V/2.5V；采样时间与输入阻抗匹配 | 输入引脚需配置模拟功能（AE0/PxSEL）；未配置时读值异常；DTC/DMA 传输注意缓存 |
| 定时器 / RTC（F5xx） | RTCCTL01 / RTCSEC / RTCMIN / RTCHOUR / RTCDAY / RTCMON / RTCYEAR / RTCIV；Timer_B | 日历时钟；闹钟/校准；低功耗保持 | RTC 需要 LFXT1 或 VLO 参考；初始化需等待 RTCREADY；备份域/电池供电 |
| UCS（F5xx/FR59） | UCSCTL0–8；DCORSEL / SELM / SELS / SELA / DIVM / DIVS / DIVA / XT1/XT2 | 统一时钟系统；FLL 参考；DCO 频率范围选择；时钟故障标志 | 初始化顺序与超时处理；LFXT 起振等待；DCO 范围与目标频率计算 |
| USCI / eUSCI I2C | UCBxCTL1(UCTR/UCTXSTT/UCTXSTP)、UCBxI2CSA、UCBxI2COA、UCBxTXBUF/RXBUF | I2C 主机/从机；需外部 4.7kΩ 上拉；中断处理 NACK/仲裁丢失 | I2C 总线挂死需发 STOP/9 时钟恢复；F5xx I2C 与 SPI 共用 UCB 模块不能同时用 |
| USB（F5529/F6xx 等） | USBCTL / USBIEPCNF_x / USBIEPSIZXY_x / USBIEPBCNT_x / USBIEPBCT_x | USB 2.0 Full-Speed；端点/缓冲区描述符 | 仅部分型号带 USB；D+/D- 差分走线；USB 栈/描述符配置；供电与 ESD |
| DMA 控制器 | DMACTL0–4 / DMAxCTL / DMAxSA / DMAxDA / DMAxSZ | 可在 CPU 低功耗时搬运 ADC12/UART 数据；触发源选择 | DMA 通道有限；地址/大小需对齐；中断标志/传输完成配置 |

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
    // 备注：ADC10 / ADC12
}
#pragma vector = TIMER0_A0_VECTOR
__interrupt void timer_a_isr(void) { P1OUT ^= BIT0; }
```

## 使用与核验建议

排查 MSP430F6xx 的「ADC10 / ADC12」问题时，先对照本表确认 MSP430F6779 的默认态与硬件连接，再验证软件配置；不要一次修改多个寄存器/接线，修复后补一条回归测试防止复发。

## 易错点与边界条件

- 易错点：输入引脚需配置模拟功能（AE0/PxSEL）；未配置时读值异常；DTC/DMA 传输注意缓存。
- 边界条件：RTC 需要 LFXT1 或 VLO 参考；初始化需等待 RTCREADY；备份域/电池供电。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 MSP430F6xx 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 MSP430G2 LaunchPad 迁到 STM32L0 时：先核对目标平台 Pin Definitions/设备树中与「ADC10 / ADC12」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「ADC10 / ADC12」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

## 来源与口径

- TI MSP430F673x Datasheet SLAS731E, Pin Functions / LCD / SD24 / ADC12
- TI MSP430F5xx/6xx Family User's Guide SLAU208Q
- TI MSP430F6638 Datasheet SLAS680（按型号核对修订版）
- MSP430F6xx Reference Manual / TRM 外设寄存器章节（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：外设/寄存器 / r01-msp430f6xx-periph-011](./r01-msp430f6xx-periph-011.md)

---

**上一篇**：[MSP430F6xx 外设/寄存器速查表：USB（F5529/F6xx 等）（MSP430F67](./r01-msp430f6xx-periph-005.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[MSP430F6xx 外设/寄存器速查表：USCI/eUSCI I2C（MSP430F6638](./r01-msp430f6xx-periph-007.md)
