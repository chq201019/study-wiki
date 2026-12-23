---
title: "MSP430 工具与低功耗错误码速查表：SPI 通信错位/读回 0xFF（MSP430G2553 / F5529 / F6736 / FR5969）"
description: "MSP430 工具与低功耗错误码速查表：SPI 通信错位/读回 0xFF；适用 MSP430G2553 / F5529 / F6736 / FR5969 与 TI CCS v12.x / MSP430-GCC 9.3.1.11 / mspdebug 0.25 / MSP430Flasher 1.3。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/错误码"
category: "硬件速查表"
platform: "msp430"
sheet_type: "错误码"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "MSP430 工具与低功耗 / MSP430G2553 / F5529 / F6736 / FR5969 / TI CCS v12.x / MSP430-GCC 9.3.1.11 / mspdebug 0.25 / MSP430Flasher 1.3"
sources:
  - "TI MSP430 Hardware Tools User's Guide SLAU278AF"
  - "TI MSP430x2xx / F5xx / FR58xx User's Guides（SLAU144J / SLAU208Q / SLAU367P）"
  - "TI MSP430-GCC 9.3.1.11 & mspdebug 0.25 Documentation"
  - "MSP430 工具与低功耗 官方 Errata / Troubleshooting 与工具错误码文档（2026-12 核验）"
---

# MSP430 工具与低功耗错误码速查表：SPI 通信错位/读回 0xFF（MSP430G2553 / F5529 / F6736 / FR5969）

> **适用型号/版本**：MSP430 工具与低功耗（代表型号：MSP430G2553 / F5529 / F6736 / FR5969）｜ **SDK/工具链**：TI CCS v12.x / MSP430-GCC 9.3.1.11 / mspdebug 0.25 / MSP430Flasher 1.3 ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：MSP430G2553 / F5529 / F6736 / FR5969（MSP430 工具与低功耗）
- 芯片/内核：16-bit RISC 低功耗架构（统一 CCS/GCC + SBW 调试）
- 存储/SDK 版本：按目标型号（Flash/FRAM 与 RAM 不同）；TI CCS v12.x / MSP430-GCC 9.3.1.11 / mspdebug 0.25 / MSP430Flasher 1.3
- 文档版本：TI MSP430 Hardware Tools User's Guide SLAU278AF
- 表型/平台组：错误码（msp430）
- 核验日期：2026-12-16

## 12 个核心要点

1. **SPI 通信错位/读回 0xFF**：可能原因：CPOL/CPHA 模式/位序/时钟分频/CS 片选/引脚映射；排查与修复：核对从设备时序模式（UCCKPL/UCCKPH）；CS 用 GPIO 控制并上拉；降低 SPI 时钟；确认 UCBxCTL 配置与引脚复用；示波器/逻辑分析仪；边界/易误判：USCI/eUSCI SPI 与 I2C 共用模块；未正确配置 CS/模式会读回全 1。
2. **HardFault / 程序跑飞 / 启动失败** — 触发条件：中断向量表/启动文件不匹配/栈溢出/未初始化 WDT/时钟故障/Flash 读取异常；处理步骤：确认链接脚本/启动文件与器件匹配；检查 `.stack` 大小与局部数组；停狗；检查 32.768k/晶振故障标志；用 GDB/mspdebug 单步复位向量；注意：G2/F5xx/FR59 向量表地址与中断数量不同；FRAM 器件需正确等待周期 FRCTL0；先保留原始日志/错误码再修改。
3. **FR59 LaunchPad 下载后运行异常**：原因 FRAM 等待周期/MPU/调试器/代码链接/电源/复位；修复检查 FRCTL0 等待周期按主频设置；MPU 边界不要覆盖代码/数据；确认链接脚本与器件匹配；用最小例程测试；测供电/去耦；检查复位源；边界条件/易错：FRAM 器件写入无需擦除但读等待周期必须配置；MPU 错误会触发系统复位；EnergyTrace/隔离跳帽；若修复无效，回到供电、时钟、共地与接线四项复测。
4. **I2C 通信失败/NACK**：可能原因：地址错/上拉缺失/引脚映射/USCI 与 SPI 共用/时钟配置/总线挂死；排查与修复：确认 UCBx 引脚与上拉 4.7kΩ 到 3.3V；地址左移/右移差异；配置 USCI 为 I2C 模式（UCTR/UCMODE）；检查状态码/NACK 处理；总线恢复发 STOP；边界/易误判：G2 UCB0 可配置 SPI 或 I2C 但不能同时；F5xx eUSCI_B 配置寄存器和中断不同。
5. **Flash 编程/擦除失败（F5xx 等）** — 触发条件：未解锁/时钟分频/擦除中断/看门狗/地址错/电源；处理步骤：按用户指南顺序解锁 FCTL3、配置 FCTL2 时钟、擦除/写入；写期间关中断/看门狗；检查地址对齐与段范围；写后校验；注意：Flash 擦除时间长于 WDT 周期需处理；程序与中断向量存放于 Flash，写操作注意取指；先保留原始日志/错误码再修改。
6. **G2 上电程序不执行/端口初始化无效**：原因 WDT 默认开启/程序入口/复位电路/供电/代码链接地址/LED 极性；修复先停 WDT；用最小点灯例程验证；检查 3.3V 供电与复位电路；确认断点/烧录成功；查 LaunchPad LED 引脚（P1.0/P1.6 按板卡）；确认时钟默认设置；边界条件/易错：MSP430 复位后默认 MCLK/SMCLK 约 1MHz DCO；G2 LaunchPad LED/按键引脚按版本查 User Guide；若修复无效，回到供电、时钟、共地与接线四项复测。
7. **芯片反复复位 / 不运行**：可能原因：看门狗默认开启未停（WDTCTL）/电源跌落/复位脚干扰/未初始化时钟/BSL 模式；排查与修复：启动代码先 `WDTCTL = WDTPW | WDTHOLD`；检查供电/去耦/复位电路；确认程序入口/中断向量地址；用 LED/示波器测复位线；确认未停在 BSL；边界/易误判：MSP430 上电默认 WDT 约 32ms 超时；不写停狗语句会无限复位；写 WDTCTL 必须带 0x5A00 密码。
8. **看门狗复位循环** — 触发条件：WDTCTL 写错（缺密码）/未停狗/喂狗超时/低功耗下继续计数/调试暂停；处理步骤：所有 WDTCTL 写操作带 `WDTPW | ...`；上电尽早停狗或配置合适周期；喂狗及时；调试时配置 WDT 冻结/注意超时；检查复位源 SYSRSTIV；注意：写 WDTCTL 密码不对立即触发 PUC；默认 WDT 时钟约 32ms 级，初始化太慢就复位；先保留原始日志/错误码再修改。
9. **Device locked / Security fuse / BSL required**：原因 JTAG/SBW 被锁（SBW 禁用/安全熔丝/BSL 模式）/引脚被配置；修复尝试 BSL 恢复（需要 RST/TEST 时序与 UART）；检查复位引脚是否被固件配成 GPIO/电容过大；请用 LaunchPad 例程验证；必要时用 MSP-FET/BSL 工具；边界条件/易错：F5xx 复位脚被配置为 NMI/GPIO 或 JTAG 锁可能导致调试器无法连接；G2 可用 BSL；若修复无效，回到供电、时钟、共地与接线四项复测。
10. **FRAM 写入失败/数据丢失/复位（FR59xx）**：可能原因：FRCTL0 等待周期未配置/MPU 保护/写入期间掉电/代码在 FRAM 中写入冲突；排查与修复：按数据手册配置 FRCTL0.FRWTH（等待周期）；检查 MPU 边界；写入时禁止/处理中断与看门狗；数据加校验/双备份；确保供电稳定；边界/易误判：FRAM 掉电保护与写入时序；MPU 越界访问会触发复位；不要在高频下零等待写 FRAM。
11. **UART 乱码/收不到数据** — 触发条件：波特率（SMCLK/ACLK/BRW/MCTL）错/时钟未配置/引脚映射/电平；处理步骤：确认 SMCLK 频率与 UCAxBRW/MCTL 计算；核对 PxSEL 端口复用；TX/RX 交叉与共地；3.3V TTL；G2 USCI 与 F5xx eUSCI 寄存器不同；注意：LaunchPad 虚拟串口需跳帽/驱动；时钟源不稳定/未起振会导致波特率偏差；芯片型号不同串口引脚不同；先保留原始日志/错误码再修改。
12. **Timer_A PWM 无输出/占空比不对**：原因输出模式/CCR 值/时钟源/引脚复用/定时器配置；修复核对 OUTMOD 模式（复位/置位/翻转/复位-置位等）；CCR0 周期与 CCRx 占空比；配置 PxSEL 输出复用；选择 SMCLK/ACLK；启动定时器；边界条件/易错：G2 与 F5xx Timer_A 实例/引脚不同；输出模式配置不当可能一直为低/高；若修复无效，回到供电、时钟、共地与接线四项复测。

## 对照表

| 错误码/现象 | 可能原因 | 排查与修复 | 边界/易误判 |
| --- | --- | --- | --- |
| SPI 通信错位/读回 0xFF | CPOL/CPHA 模式/位序/时钟分频/CS 片选/引脚映射 | 核对从设备时序模式（UCCKPL/UCCKPH）；CS 用 GPIO 控制并上拉；降低 SPI 时钟；确认 UCBxCTL 配置与引脚复用；示波器/逻辑分析仪 | USCI/eUSCI SPI 与 I2C 共用模块；未正确配置 CS/模式会读回全 1 |
| HardFault / 程序跑飞 / 启动失败 | 中断向量表/启动文件不匹配/栈溢出/未初始化 WDT/时钟故障/Flash 读取异常 | 确认链接脚本/启动文件与器件匹配；检查 '.stack' 大小与局部数组；停狗；检查 32.768k/晶振故障标志；用 GDB/mspdebug 单步复位向量 | G2/F5xx/FR59 向量表地址与中断数量不同；FRAM 器件需正确等待周期 FRCTL0 |
| FR59 LaunchPad 下载后运行异常 | FRAM 等待周期/MPU/调试器/代码链接/电源/复位 | 检查 FRCTL0 等待周期按主频设置；MPU 边界不要覆盖代码/数据；确认链接脚本与器件匹配；用最小例程测试；测供电/去耦；检查复位源 | FRAM 器件写入无需擦除但读等待周期必须配置；MPU 错误会触发系统复位；EnergyTrace/隔离跳帽 |
| I2C 通信失败/NACK | 地址错/上拉缺失/引脚映射/USCI 与 SPI 共用/时钟配置/总线挂死 | 确认 UCBx 引脚与上拉 4.7kΩ 到 3.3V；地址左移/右移差异；配置 USCI 为 I2C 模式（UCTR/UCMODE）；检查状态码/NACK 处理；总线恢复发 STOP | G2 UCB0 可配置 SPI 或 I2C 但不能同时；F5xx eUSCI_B 配置寄存器和中断不同 |
| Flash 编程/擦除失败（F5xx 等） | 未解锁/时钟分频/擦除中断/看门狗/地址错/电源 | 按用户指南顺序解锁 FCTL3、配置 FCTL2 时钟、擦除/写入；写期间关中断/看门狗；检查地址对齐与段范围；写后校验 | Flash 擦除时间长于 WDT 周期需处理；程序与中断向量存放于 Flash，写操作注意取指 |
| G2 上电程序不执行/端口初始化无效 | WDT 默认开启/程序入口/复位电路/供电/代码链接地址/LED 极性 | 先停 WDT；用最小点灯例程验证；检查 3.3V 供电与复位电路；确认断点/烧录成功；查 LaunchPad LED 引脚（P1.0/P1.6 按板卡）；确认时钟默认设置 | MSP430 复位后默认 MCLK/SMCLK 约 1MHz DCO；G2 LaunchPad LED/按键引脚按版本查 User Guide |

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
    // 备注：SPI 通信错位/读回 0xFF
}
#pragma vector = TIMER0_A0_VECTOR
__interrupt void timer_a_isr(void) { P1OUT ^= BIT0; }
```

## 使用与核验建议

本表用于 MSP430 工具与低功耗的「SPI 通信错位/读回 0xFF」核对：先确认供电/共地与 MSP430G2553 / F5529 / F6736 / FR5969 的默认引脚状态，再按 12 个要点逐项打勾；每改一项只引入一个变量并记录测量结果。

## 易错点与边界条件

- 易误判：USCI/eUSCI SPI 与 I2C 共用模块；未正确配置 CS/模式会读回全 1。
- 边界条件：确认链接脚本/启动文件与器件匹配；检查 `.stack` 大小与局部数组；停狗；检查 32.768k/晶振故障标志；用 GDB/mspdebug 单步复位向量。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 MSP430 工具与低功耗对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 MSP430G2 LaunchPad 迁到 MSP430F5529 时：先核对目标平台 Pin Definitions/设备树中与「SPI 通信错位/读回 0xFF」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「SPI 通信错位/读回 0xFF」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

## 来源与口径

- TI MSP430 Hardware Tools User's Guide SLAU278AF
- TI MSP430x2xx / F5xx / FR58xx User's Guides（SLAU144J / SLAU208Q / SLAU367P）
- TI MSP430-GCC 9.3.1.11 & mspdebug 0.25 Documentation
- MSP430 工具与低功耗官方 Errata / Troubleshooting 与工具错误码文档（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：错误码 / r01-msp430-tools-error-003](./r01-msp430-tools-error-003.md)

---

**上一篇**：[MSP430 工具与低功耗 API 对照速查表：ADC 读取（MSP-EXP430G2ET /](./r01-msp430-tools-api-004.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[MSP430 工具与低功耗错误码速查表：I2C 通信失败/NACK（MSP-EXP430G2E](./r01-msp430-tools-error-002.md)
