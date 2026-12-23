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
2. **SD24（F6xx）** 寄存器组：SD24CTL / SD24CCTLx / SD24MEMx；使用要点：24-bit ΣΔ ADC，适合电能计量/精密传感器；差分输入；限制条件：模拟前端滤波/基准；配置复杂；需校准与噪声评估；初始化前先确认外设时钟/引脚复用与复位值。
3. **FRAM / Flash** — 配置入口 FRAM: FRCTL0/FRCTL1、FRAM 直接地址；Flash: FCTL1-4 / FlashCtl（F5xx）；FRAM 可字节/字写无需擦除，但等待周期 FRWTH 与 MPU 保护需配置；Flash 写前解锁/擦除；边界条件：FRAM 越界 MPU 访问触发 SYSRSTIV/复位；Flash 擦除时间长，注意看门狗与中断；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
4. **ADC12（F5xx/FR59）**：关键寄存器/接口 ADC12CTL0–3 / ADC12MEM0–15 / ADC12MCTL0–15 / ADC12IFG / ADC12IV；配置与用法：12-bit SAR；多通道扫描；内部/外部参考；DMA/DTC 搬运；易错/边界：参考电压与采样时间；输入阻抗；ADC12 时钟不超过 datasheet 限制；通道映射。
5. **ADC10（G2）** 寄存器组：ADC10CTL0 / ADC10CTL1 / ADC10MEM / ADC10AE0 / ADC10DTC0/1；使用要点：10-bit SAR；8 通道；参考 VCC/1.5V/2.5V；采样时间；DTC 自动搬运；限制条件：ADC10AE0 使能模拟输入并关闭数字缓冲；输入电压 0–VCC；首次转换需校准/稳定；初始化前先确认外设时钟/引脚复用与复位值。
6. **定时器 / RTC（F5xx）** — 配置入口 RTCCTL01 / RTCSEC / RTCMIN / RTCHOUR / RTCDAY / RTCMON / RTCYEAR / RTCIV；Timer_B；日历时钟；闹钟/校准；低功耗保持；边界条件：RTC 需要 LFXT1 或 VLO 参考；初始化需等待 RTCREADY；备份域/电池供电；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
7. **JTAG / SBW 调试**：关键寄存器/接口 JTAG 引脚 TDO/TDI/TMS/TCK/TEST；SBW: TEST + RST/NMI；配置与用法：F5xx 支持 SBW 两线；G2 仅 SBW；JTAG 引脚可复用但需配置；易错/边界：SBW 接线错误无法识别；RST 上拉/电容过大影响调试；调试时注意低功耗电流。
8. **比较器 / 运放** 寄存器组：CACTL1 / CACTL2 / CAPD；OA0CTL0/1（F5xx）；使用要点：模拟比较器可低功耗监测阈值；内置运放用于传感器放大；限制条件：输入共模范围；参考选择；低功耗下比较器可唤醒；配置查用户指南；初始化前先确认外设时钟/引脚复用与复位值。
9. **USCI/eUSCI I2C** — 配置入口 UCBxCTL1(UCTR/UCTXSTT/UCTXSTP) / UCBxI2CSA / UCBxI2COA / UCBxTXBUF / UCBxRXBUF；I2C 主机/从机；地址配置；中断处理 NACK/仲裁丢失；边界条件：需外部上拉；与 SPI 共用模块；总线挂死恢复；F5xx 用 eUSCI_B；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
10. **WDT / 复位**：关键寄存器/接口 WDTCTL（WDTPW=0x5A00 + WDTHOLD/WDTISx/WDTSSEL/CNTCL）；配置与用法：上电默认 WDT 开启（约 32ms 级），程序需停狗或定时喂狗；PUC/POR/BOR 复位源可查；易错/边界：WDTCTL 写入必须带密码；写错立即复位；调试时停在断点 WDT 可能复位。
11. **DMA / 低功耗** 寄存器组：DMACTL0-4、DMAxCTL/SA/DA/SZ；LPM0–LPM4（FR59 支持 LPM4.5）；使用要点：DMA 可在 CPU 睡眠时搬运 ADC/UART 数据；LPM 模式关闭不同时钟域；限制条件：唤醒源必须运行在对应时钟域；进入 LPM 前关闭未用外设/引脚避免漏电；初始化前先确认外设时钟/引脚复用与复位值。
12. **ADC10 / ADC12** — 配置入口 G2: ADC10CTL0/1、ADC10MEM、ADC10AE0、ADC10DTC；F5xx: ADC12CTL0-2、ADC12MEM0-15、ADC12MCTL；10-bit（G2）/12-bit（F5xx/FR59）；参考电压 VCC/内部 1.5V/2.5V；采样时间与输入阻抗匹配；边界条件：输入引脚需配置模拟功能（AE0/PxSEL）；未配置时读值异常；DTC/DMA 传输注意缓存；调试时先用最小寄存器读回/状态寄存器确认外设就绪。

## 对照表

| 外设/寄存器组 | 关键寄存器/地址/位域 | 配置/用法要点 | 易错与边界 |
| --- | --- | --- | --- |
| 低功耗模式 | LPM0 / LPM1 / LPM2 / LPM3 / LPM4（FR59 另有 LPM4.5） | 关闭 CPU/MCLK/SMCLK/DCO 等；唤醒时间不同；LPM4 仅保留最少唤醒源 | 唤醒中断必须开启并对应运行中的时钟源；进入前关闭未用外设/GPIO；测电流要去除调试器/LED |
| SD24（F6xx） | SD24CTL / SD24CCTLx / SD24MEMx | 24-bit ΣΔ ADC，适合电能计量/精密传感器；差分输入 | 模拟前端滤波/基准；配置复杂；需校准与噪声评估 |
| FRAM / Flash | FRAM: FRCTL0/FRCTL1、FRAM 直接地址；Flash: FCTL1-4 / FlashCtl（F5xx） | FRAM 可字节/字写无需擦除，但等待周期 FRWTH 与 MPU 保护需配置；Flash 写前解锁/擦除 | FRAM 越界 MPU 访问触发 SYSRSTIV/复位；Flash 擦除时间长，注意看门狗与中断 |
| ADC12（F5xx/FR59） | ADC12CTL0–3 / ADC12MEM0–15 / ADC12MCTL0–15 / ADC12IFG / ADC12IV | 12-bit SAR；多通道扫描；内部/外部参考；DMA/DTC 搬运 | 参考电压与采样时间；输入阻抗；ADC12 时钟不超过 datasheet 限制；通道映射 |
| ADC10（G2） | ADC10CTL0 / ADC10CTL1 / ADC10MEM / ADC10AE0 / ADC10DTC0/1 | 10-bit SAR；8 通道；参考 VCC/1.5V/2.5V；采样时间；DTC 自动搬运 | ADC10AE0 使能模拟输入并关闭数字缓冲；输入电压 0–VCC；首次转换需校准/稳定 |
| 定时器 / RTC（F5xx） | RTCCTL01 / RTCSEC / RTCMIN / RTCHOUR / RTCDAY / RTCMON / RTCYEAR / RTCIV；Timer_B | 日历时钟；闹钟/校准；低功耗保持 | RTC 需要 LFXT1 或 VLO 参考；初始化需等待 RTCREADY；备份域/电池供电 |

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

把本表当作 MSP430G2 LaunchPad 的「低功耗模式」检查单：硬件上先查 MSP-EXP430G2ET (MSP430G2553) 的引脚复用/电平与去耦，软件上再核对时钟、初始化顺序与错误处理，最后用逻辑分析仪或示波器复测。

## 易错点与边界条件

- 易错点：唤醒中断必须开启并对应运行中的时钟源；进入前关闭未用外设/GPIO；测电流要去除调试器/LED。
- 边界条件：模拟前端滤波/基准；配置复杂；需校准与噪声评估。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 MSP430G2 LaunchPad 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 MSP430G2 LaunchPad 迁到 MSP430F5529 时：先核对目标平台 Pin Definitions/设备树中与「低功耗模式」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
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
- [相关速查表：外设/寄存器 / r01-msp430g2-periph-009](./r01-msp430g2-periph-009.md)

---

**上一篇**：[MSP430G2 LaunchPad 外设/寄存器速查表：USCI / eUSCI I2C（MS](./r01-msp430g2-periph-004.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[MSP430G2 LaunchPad 外设/寄存器速查表：Timer_A / Timer_B（M](./r01-msp430g2-periph-006.md)
