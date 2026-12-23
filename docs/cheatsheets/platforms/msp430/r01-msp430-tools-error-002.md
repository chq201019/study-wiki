---
title: "MSP430 工具与低功耗错误码速查表：I2C 通信失败/NACK（MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad）"
description: "MSP430 工具与低功耗错误码速查表：I2C 通信失败/NACK；适用 MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad 与 TI CCS v12.x / MSP430-GCC 9.3.1.11 / mspdebug 0.25 / MSP430Flasher 1.3。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/错误码"
category: "硬件速查表"
platform: "msp430"
sheet_type: "错误码"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "MSP430 工具与低功耗 / MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad / TI CCS v12.x / MSP430-GCC 9.3.1.11 / mspdebug 0.25 / MSP430Flasher 1.3"
sources:
  - "TI MSP430 Hardware Tools User's Guide SLAU278AF"
  - "TI MSP430x2xx / F5xx / FR58xx User's Guides（SLAU144J / SLAU208Q / SLAU367P）"
  - "TI MSP430-GCC 9.3.1.11 & mspdebug 0.25 Documentation"
  - "MSP430 工具与低功耗 官方 Errata / Troubleshooting 与工具错误码文档（2026-12 核验）"
---

# MSP430 工具与低功耗错误码速查表：I2C 通信失败/NACK（MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad）

> **适用型号/版本**：MSP430 工具与低功耗（代表型号：MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad）｜ **SDK/工具链**：TI CCS v12.x / MSP430-GCC 9.3.1.11 / mspdebug 0.25 / MSP430Flasher 1.3 ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad（MSP430 工具与低功耗）
- 芯片/内核：16-bit RISC 低功耗架构（统一 CCS/GCC + SBW 调试）
- 存储/SDK 版本：按目标型号（Flash/FRAM 与 RAM 不同）；TI CCS v12.x / MSP430-GCC 9.3.1.11 / mspdebug 0.25 / MSP430Flasher 1.3
- 文档版本：TI MSP430 Hardware Tools User's Guide SLAU278AF
- 表型/平台组：错误码（msp430）
- 核验日期：2026-12-16

## 12 个核心要点

1. **I2C 通信失败/NACK**：可能原因：地址错/上拉缺失/引脚映射/USCI 与 SPI 共用/时钟配置/总线挂死；排查与修复：确认 UCBx 引脚与上拉 4.7kΩ 到 3.3V；地址左移/右移差异；配置 USCI 为 I2C 模式（UCTR/UCMODE）；检查状态码/NACK 处理；总线恢复发 STOP；边界/易误判：G2 UCB0 可配置 SPI 或 I2C 但不能同时；F5xx eUSCI_B 配置寄存器和中断不同。
2. **看门狗复位循环** — 触发条件：WDTCTL 写错（缺密码）/未停狗/喂狗超时/低功耗下继续计数/调试暂停；处理步骤：所有 WDTCTL 写操作带 `WDTPW | ...`；上电尽早停狗或配置合适周期；喂狗及时；调试时配置 WDT 冻结/注意超时；检查复位源 SYSRSTIV；注意：写 WDTCTL 密码不对立即触发 PUC；默认 WDT 时钟约 32ms 级，初始化太慢就复位；先保留原始日志/错误码再修改。
3. **HardFault / 程序跑飞 / 启动失败**：原因中断向量表/启动文件不匹配/栈溢出/未初始化 WDT/时钟故障/Flash 读取异常；修复确认链接脚本/启动文件与器件匹配；检查 `.stack` 大小与局部数组；停狗；检查 32.768k/晶振故障标志；用 GDB/mspdebug 单步复位向量；边界条件/易错：G2/F5xx/FR59 向量表地址与中断数量不同；FRAM 器件需正确等待周期 FRCTL0；若修复无效，回到供电、时钟、共地与接线四项复测。
4. **ADC 读数为 0/异常跳动**：可能原因：模拟输入未使能 AE0/PxSEL/参考电压/采样时间/输入超范围/时钟；排查与修复：设置 ADC10AE0（G2）或端口模拟功能；配置参考（VCC/内部 1.5V/2.5V）；足够采样时间；输入 0–VCC 并加去耦；多次采样/校准；边界/易误判：ADC10 首次转换需 25 周期稳定；F5xx ADC12 寄存器更多，注意采样定时与通道映射。
5. **Timer_A PWM 无输出/占空比不对** — 触发条件：输出模式/CCR 值/时钟源/引脚复用/定时器配置；处理步骤：核对 OUTMOD 模式（复位/置位/翻转/复位-置位等）；CCR0 周期与 CCRx 占空比；配置 PxSEL 输出复用；选择 SMCLK/ACLK；启动定时器；注意：G2 与 F5xx Timer_A 实例/引脚不同；输出模式配置不当可能一直为低/高；先保留原始日志/错误码再修改。
6. **芯片反复复位 / 不运行**：原因看门狗默认开启未停（WDTCTL）/电源跌落/复位脚干扰/未初始化时钟/BSL 模式；修复启动代码先 `WDTCTL = WDTPW | WDTHOLD`；检查供电/去耦/复位电路；确认程序入口/中断向量地址；用 LED/示波器测复位线；确认未停在 BSL；边界条件/易错：MSP430 上电默认 WDT 约 32ms 超时；不写停狗语句会无限复位；写 WDTCTL 必须带 0x5A00 密码；若修复无效，回到供电、时钟、共地与接线四项复测。
7. **低功耗模式无法唤醒/电流仍很高**：可能原因：唤醒中断未使能/时钟域关闭/引脚悬空或上拉/调试器连接/LED 耗电；排查与修复：确认唤醒源中断（GPIO/Timer/RTC）与时钟运行；配置 PxIES/PxIE 并清标志；未用引脚输出/上下拉；断开调试器与 LED；用 µA 表测电流；边界/易误判：LPM3/LPM4 关闭的时钟不同，UART 等需要 SMCLK 的外设在 LPM3 下停止；LPM4.5 唤醒方式特殊。
8. **程序大小/优化后延时不准** — 触发条件：编译器优化/时钟频率/volatile 变量/空循环被优化；处理步骤：延时循环变量用 `volatile` 或使用定时器；按实际 MCLK/SMCLK 重算；查汇编/时钟配置；关键时序用硬件定时器；注意：默认 DCO 频率与校准值相关，不能假设固定 1MHz；优化等级 -O2 可能删除空循环；先保留原始日志/错误码再修改。
9. **FR59 LaunchPad 下载后运行异常**：原因 FRAM 等待周期/MPU/调试器/代码链接/电源/复位；修复检查 FRCTL0 等待周期按主频设置；MPU 边界不要覆盖代码/数据；确认链接脚本与器件匹配；用最小例程测试；测供电/去耦；检查复位源；边界条件/易错：FRAM 器件写入无需擦除但读等待周期必须配置；MPU 错误会触发系统复位；EnergyTrace/隔离跳帽；若修复无效，回到供电、时钟、共地与接线四项复测。
10. **SBW / JTAG 识别不到芯片**：可能原因：TEST/RST 接反或缺失/复位电路电容大/上拉强/目标未上电；排查与修复：核对 TEST（SBWTDIO）与 RST/NMI（SBWTCK）；减少复位电容/上拉；目标独立供电并共地；降低调试速度（如果支持）；确认芯片型号；边界/易误判：不要把 SWDIO/SWCLK 接法套用到 MSP430；G2 仅 SBW；F5xx 支持 JTAG 或 SBW。
11. **mspdebug: could not open device / no FET / Failed to connect to target** — 触发条件：调试器驱动/权限/SBW 接线/目标供电/器件选错；处理步骤：确认 TEST/RST/VCC/GND 四线；安装 TI udev 规则/驱动；检查 LaunchPad 跳帽/供电；`mspdebug tilib` 驱动与 eZ-FET/MSP-FET 匹配；换 USB 口/线；注意：G2 LaunchPad 板载 eZ-FET 需隔离跳帽；调试器与目标共地；Windows 驱动需安装；先保留原始日志/错误码再修改。
12. **msp430-elf-gcc: error: unrecognized command-line option / 找不到头文件**：原因 GCC 版本/器件头文件/环境变量/`-mmcu` 名称错；修复确认 `-mmcu=msp430g2553`/`msp430f5529`/`msp430fr5969` 名称正确；设置 `MSP430_GCC_INCLUDE_DIR`/`-I` 路径；使用 TI 提供的 GCC 包；边界条件/易错：TI MSP430-GCC 与系统 gcc 不同；器件名称大小写/后缀需查工具链支持列表；若修复无效，回到供电、时钟、共地与接线四项复测。

## 对照表

| 错误码/现象 | 可能原因 | 排查与修复 | 边界/易误判 |
| --- | --- | --- | --- |
| I2C 通信失败/NACK | 地址错/上拉缺失/引脚映射/USCI 与 SPI 共用/时钟配置/总线挂死 | 确认 UCBx 引脚与上拉 4.7kΩ 到 3.3V；地址左移/右移差异；配置 USCI 为 I2C 模式（UCTR/UCMODE）；检查状态码/NACK 处理；总线恢复发 STOP | G2 UCB0 可配置 SPI 或 I2C 但不能同时；F5xx eUSCI_B 配置寄存器和中断不同 |
| 看门狗复位循环 | WDTCTL 写错（缺密码）/未停狗/喂狗超时/低功耗下继续计数/调试暂停 | 所有 WDTCTL 写操作带 'WDTPW \| ...'；上电尽早停狗或配置合适周期；喂狗及时；调试时配置 WDT 冻结/注意超时；检查复位源 SYSRSTIV | 写 WDTCTL 密码不对立即触发 PUC；默认 WDT 时钟约 32ms 级，初始化太慢就复位 |
| HardFault / 程序跑飞 / 启动失败 | 中断向量表/启动文件不匹配/栈溢出/未初始化 WDT/时钟故障/Flash 读取异常 | 确认链接脚本/启动文件与器件匹配；检查 '.stack' 大小与局部数组；停狗；检查 32.768k/晶振故障标志；用 GDB/mspdebug 单步复位向量 | G2/F5xx/FR59 向量表地址与中断数量不同；FRAM 器件需正确等待周期 FRCTL0 |
| ADC 读数为 0/异常跳动 | 模拟输入未使能 AE0/PxSEL/参考电压/采样时间/输入超范围/时钟 | 设置 ADC10AE0（G2）或端口模拟功能；配置参考（VCC/内部 1.5V/2.5V）；足够采样时间；输入 0–VCC 并加去耦；多次采样/校准 | ADC10 首次转换需 25 周期稳定；F5xx ADC12 寄存器更多，注意采样定时与通道映射 |
| Timer_A PWM 无输出/占空比不对 | 输出模式/CCR 值/时钟源/引脚复用/定时器配置 | 核对 OUTMOD 模式（复位/置位/翻转/复位-置位等）；CCR0 周期与 CCRx 占空比；配置 PxSEL 输出复用；选择 SMCLK/ACLK；启动定时器 | G2 与 F5xx Timer_A 实例/引脚不同；输出模式配置不当可能一直为低/高 |
| 芯片反复复位 / 不运行 | 看门狗默认开启未停（WDTCTL）/电源跌落/复位脚干扰/未初始化时钟/BSL 模式 | 启动代码先 'WDTCTL = WDTPW \| WDTHOLD'；检查供电/去耦/复位电路；确认程序入口/中断向量地址；用 LED/示波器测复位线；确认未停在 BSL | MSP430 上电默认 WDT 约 32ms 超时；不写停狗语句会无限复位；写 WDTCTL 必须带 0x5A00 密码 |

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
    // 备注：I2C 通信失败/NACK
}
#pragma vector = TIMER0_A0_VECTOR
__interrupt void timer_a_isr(void) { P1OUT ^= BIT0; }
```

## 使用与核验建议

把本表当作 MSP430 工具与低功耗的「I2C 通信失败/NACK」检查单：硬件上先查 MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad 的引脚复用/电平与去耦，软件上再核对时钟、初始化顺序与错误处理，最后用逻辑分析仪或示波器复测。

## 易错点与边界条件

- 易误判：G2 UCB0 可配置 SPI 或 I2C 但不能同时；F5xx eUSCI_B 配置寄存器和中断不同。
- 边界条件：所有 WDTCTL 写操作带 `WDTPW | ...`；上电尽早停狗或配置合适周期；喂狗及时；调试时配置 WDT 冻结/注意超时；检查复位源 SYSRSTIV。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 MSP430 工具与低功耗对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 MSP430G2 LaunchPad 迁到 MSP430FR59xx 时：先核对目标平台 Pin Definitions/设备树中与「I2C 通信失败/NACK」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「I2C 通信失败/NACK」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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

**上一篇**：[MSP430 工具与低功耗错误码速查表：SPI 通信错位/读回 0xFF（MSP430G255](./r01-msp430-tools-error-001.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[MSP430 工具与低功耗错误码速查表：UART 乱码/收不到数据（MSP430G2553 /](./r01-msp430-tools-error-003.md)
