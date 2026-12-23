---
title: "MSP430G2 LaunchPad 错误码速查表：I2C 通信失败/NACK（MSP430G2452）"
description: "MSP430G2 LaunchPad 错误码速查表：I2C 通信失败/NACK；适用 MSP430G2452 与 TI CCS v12.x / MSP430-GCC 9.3.1.11 / Energia 1.8.10E23。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/错误码"
category: "硬件速查表"
platform: "msp430"
sheet_type: "错误码"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "MSP430G2 LaunchPad / MSP430G2452 / TI CCS v12.x / MSP430-GCC 9.3.1.11 / Energia 1.8.10E23"
sources:
  - "TI MSP430G2x53 Datasheet SLAS735J, Pin Functions / ADC10 / Timer_A / USCI"
  - "TI MSP430x2xx Family User's Guide SLAU144J, P1/P2 Registers & Clock System"
  - "TI MSP-EXP430G2ET LaunchPad User's Guide SLAU772"
  - "MSP430G2 LaunchPad 官方 Errata / Troubleshooting 与工具错误码文档（2026-12 核验）"
---

# MSP430G2 LaunchPad 错误码速查表：I2C 通信失败/NACK（MSP430G2452）

> **适用型号/版本**：MSP430G2 LaunchPad（代表型号：MSP430G2452）｜ **SDK/工具链**：TI CCS v12.x / MSP430-GCC 9.3.1.11 / Energia 1.8.10E23 ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：MSP430G2452（MSP430G2 LaunchPad）
- 芯片/内核：16-bit RISC 16 MHz（MSP430G2553）
- 存储/SDK 版本：16 KB Flash / 512 B RAM（G2553）；8 KB / 256 B（G2452）；TI CCS v12.x / MSP430-GCC 9.3.1.11 / Energia 1.8.10E23
- 文档版本：TI MSP430G2x53 Datasheet SLAS735J, Pin Functions / ADC10 / Timer_A / USCI
- 表型/平台组：错误码（msp430）
- 核验日期：2026-12-16

## 12 个核心要点

1. **I2C 通信失败/NACK**：可能原因：地址错/上拉缺失/引脚映射/USCI 与 SPI 共用/时钟配置/总线挂死；排查与修复：确认 UCBx 引脚与上拉 4.7kΩ 到 3.3V；地址左移/右移差异；配置 USCI 为 I2C 模式（UCTR/UCMODE）；检查状态码/NACK 处理；总线恢复发 STOP；边界/易误判：G2 UCB0 可配置 SPI 或 I2C 但不能同时；F5xx eUSCI_B 配置寄存器和中断不同。
2. **ADC 读数为 0/异常跳动** — 触发条件：模拟输入未使能 AE0/PxSEL/参考电压/采样时间/输入超范围/时钟；处理步骤：设置 ADC10AE0（G2）或端口模拟功能；配置参考（VCC/内部 1.5V/2.5V）；足够采样时间；输入 0–VCC 并加去耦；多次采样/校准；注意：ADC10 首次转换需 25 周期稳定；F5xx ADC12 寄存器更多，注意采样定时与通道映射；先保留原始日志/错误码再修改。
3. **Flash 编程/擦除失败（F5xx 等）**：原因未解锁/时钟分频/擦除中断/看门狗/地址错/电源；修复按用户指南顺序解锁 FCTL3、配置 FCTL2 时钟、擦除/写入；写期间关中断/看门狗；检查地址对齐与段范围；写后校验；边界条件/易错：Flash 擦除时间长于 WDT 周期需处理；程序与中断向量存放于 Flash，写操作注意取指；若修复无效，回到供电、时钟、共地与接线四项复测。
4. **Timer_A PWM 无输出/占空比不对**：可能原因：输出模式/CCR 值/时钟源/引脚复用/定时器配置；排查与修复：核对 OUTMOD 模式（复位/置位/翻转/复位-置位等）；CCR0 周期与 CCRx 占空比；配置 PxSEL 输出复用；选择 SMCLK/ACLK；启动定时器；边界/易误判：G2 与 F5xx Timer_A 实例/引脚不同；输出模式配置不当可能一直为低/高。
5. **Device locked / Security fuse / BSL required** — 触发条件：JTAG/SBW 被锁（SBW 禁用/安全熔丝/BSL 模式）/引脚被配置；处理步骤：尝试 BSL 恢复（需要 RST/TEST 时序与 UART）；检查复位引脚是否被固件配成 GPIO/电容过大；请用 LaunchPad 例程验证；必要时用 MSP-FET/BSL 工具；注意：F5xx 复位脚被配置为 NMI/GPIO 或 JTAG 锁可能导致调试器无法连接；G2 可用 BSL；先保留原始日志/错误码再修改。
6. **UART 乱码/收不到数据**：原因波特率（SMCLK/ACLK/BRW/MCTL）错/时钟未配置/引脚映射/电平；修复确认 SMCLK 频率与 UCAxBRW/MCTL 计算；核对 PxSEL 端口复用；TX/RX 交叉与共地；3.3V TTL；G2 USCI 与 F5xx eUSCI 寄存器不同；边界条件/易错：LaunchPad 虚拟串口需跳帽/驱动；时钟源不稳定/未起振会导致波特率偏差；芯片型号不同串口引脚不同；若修复无效，回到供电、时钟、共地与接线四项复测。
7. **SPI 通信错位/读回 0xFF**：可能原因：CPOL/CPHA 模式/位序/时钟分频/CS 片选/引脚映射；排查与修复：核对从设备时序模式（UCCKPL/UCCKPH）；CS 用 GPIO 控制并上拉；降低 SPI 时钟；确认 UCBxCTL 配置与引脚复用；示波器/逻辑分析仪；边界/易误判：USCI/eUSCI SPI 与 I2C 共用模块；未正确配置 CS/模式会读回全 1。
8. **msp430-elf-gcc: error: unrecognized command-line option / 找不到头文件** — 触发条件：GCC 版本/器件头文件/环境变量/`-mmcu` 名称错；处理步骤：确认 `-mmcu=msp430g2553`/`msp430f5529`/`msp430fr5969` 名称正确；设置 `MSP430_GCC_INCLUDE_DIR`/`-I` 路径；使用 TI 提供的 GCC 包；注意：TI MSP430-GCC 与系统 gcc 不同；器件名称大小写/后缀需查工具链支持列表；先保留原始日志/错误码再修改。
9. **CCS 调试器连接失败/固件更新**：原因 CCS 版本/调试器固件/驱动/USB/目标供电/workspace 配置；修复更新 CCS/调试器固件（蓝板 eZ-FET 可能需要）；检查 USB 驱动；选对目标器件/连接类型；Linux udev 规则；重启 CCS/换 USB口；使用命令行 mspdebug 验证；边界条件/易错：CCS 对旧 LaunchPad 固件版本有要求；Windows 驱动/杀毒软件有时阻塞；目标板单独供电可能反灌；若修复无效，回到供电、时钟、共地与接线四项复测。
10. **程序大小/优化后延时不准**：可能原因：编译器优化/时钟频率/volatile 变量/空循环被优化；排查与修复：延时循环变量用 `volatile` 或使用定时器；按实际 MCLK/SMCLK 重算；查汇编/时钟配置；关键时序用硬件定时器；边界/易误判：默认 DCO 频率与校准值相关，不能假设固定 1MHz；优化等级 -O2 可能删除空循环。
11. **HardFault / 程序跑飞 / 启动失败** — 触发条件：中断向量表/启动文件不匹配/栈溢出/未初始化 WDT/时钟故障/Flash 读取异常；处理步骤：确认链接脚本/启动文件与器件匹配；检查 `.stack` 大小与局部数组；停狗；检查 32.768k/晶振故障标志；用 GDB/mspdebug 单步复位向量；注意：G2/F5xx/FR59 向量表地址与中断数量不同；FRAM 器件需正确等待周期 FRCTL0；先保留原始日志/错误码再修改。
12. **G2 LaunchPad LED/按键引脚不生效**：原因不同版本 LaunchPad 引脚/跳帽不同；代码端口/方向错误；LED 极性；修复查 MSP-EXP430G2ET User's Guide 与原理图；确认 P1.0/P1.6/P1.3 实际连接；跳帽隔离；用万用表测引脚电平；边界条件/易错：G2 与 G2ET 板载外设引脚可能不同；调试器隔离跳帽影响虚拟串口/GPIO；若修复无效，回到供电、时钟、共地与接线四项复测。

## 对照表

| 错误码/现象 | 可能原因 | 排查与修复 | 边界/易误判 |
| --- | --- | --- | --- |
| I2C 通信失败/NACK | 地址错/上拉缺失/引脚映射/USCI 与 SPI 共用/时钟配置/总线挂死 | 确认 UCBx 引脚与上拉 4.7kΩ 到 3.3V；地址左移/右移差异；配置 USCI 为 I2C 模式（UCTR/UCMODE）；检查状态码/NACK 处理；总线恢复发 STOP | G2 UCB0 可配置 SPI 或 I2C 但不能同时；F5xx eUSCI_B 配置寄存器和中断不同 |
| ADC 读数为 0/异常跳动 | 模拟输入未使能 AE0/PxSEL/参考电压/采样时间/输入超范围/时钟 | 设置 ADC10AE0（G2）或端口模拟功能；配置参考（VCC/内部 1.5V/2.5V）；足够采样时间；输入 0–VCC 并加去耦；多次采样/校准 | ADC10 首次转换需 25 周期稳定；F5xx ADC12 寄存器更多，注意采样定时与通道映射 |
| Flash 编程/擦除失败（F5xx 等） | 未解锁/时钟分频/擦除中断/看门狗/地址错/电源 | 按用户指南顺序解锁 FCTL3、配置 FCTL2 时钟、擦除/写入；写期间关中断/看门狗；检查地址对齐与段范围；写后校验 | Flash 擦除时间长于 WDT 周期需处理；程序与中断向量存放于 Flash，写操作注意取指 |
| Timer_A PWM 无输出/占空比不对 | 输出模式/CCR 值/时钟源/引脚复用/定时器配置 | 核对 OUTMOD 模式（复位/置位/翻转/复位-置位等）；CCR0 周期与 CCRx 占空比；配置 PxSEL 输出复用；选择 SMCLK/ACLK；启动定时器 | G2 与 F5xx Timer_A 实例/引脚不同；输出模式配置不当可能一直为低/高 |
| Device locked / Security fuse / BSL required | JTAG/SBW 被锁（SBW 禁用/安全熔丝/BSL 模式）/引脚被配置 | 尝试 BSL 恢复（需要 RST/TEST 时序与 UART）；检查复位引脚是否被固件配成 GPIO/电容过大；请用 LaunchPad 例程验证；必要时用 MSP-FET/BSL 工具 | F5xx 复位脚被配置为 NMI/GPIO 或 JTAG 锁可能导致调试器无法连接；G2 可用 BSL |
| UART 乱码/收不到数据 | 波特率（SMCLK/ACLK/BRW/MCTL）错/时钟未配置/引脚映射/电平 | 确认 SMCLK 频率与 UCAxBRW/MCTL 计算；核对 PxSEL 端口复用；TX/RX 交叉与共地；3.3V TTL；G2 USCI 与 F5xx eUSCI 寄存器不同 | LaunchPad 虚拟串口需跳帽/驱动；时钟源不稳定/未起振会导致波特率偏差；芯片型号不同串口引脚不同 |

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
    // 备注：I2C 通信失败/NACK
}
#pragma vector = TIMER0_A0_VECTOR
__interrupt void timer_a_isr(void) { P1OUT ^= BIT0; }
```

## 使用与核验建议

本表用于 MSP430G2 LaunchPad 的「I2C 通信失败/NACK」核对：先确认供电/共地与 MSP430G2452 的默认引脚状态，再按 12 个要点逐项打勾；每改一项只引入一个变量并记录测量结果。

## 易错点与边界条件

- 易误判：G2 UCB0 可配置 SPI 或 I2C 但不能同时；F5xx eUSCI_B 配置寄存器和中断不同。
- 边界条件：设置 ADC10AE0（G2）或端口模拟功能；配置参考（VCC/内部 1.5V/2.5V）；足够采样时间；输入 0–VCC 并加去耦；多次采样/校准。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 MSP430G2 LaunchPad 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 MSP430G2 LaunchPad 迁到 STM32L0 时：先核对目标平台 Pin Definitions/设备树中与「I2C 通信失败/NACK」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「I2C 通信失败/NACK」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

## 来源与口径

- TI MSP430G2x53 Datasheet SLAS735J, Pin Functions / ADC10 / Timer_A / USCI
- TI MSP430x2xx Family User's Guide SLAU144J, P1/P2 Registers & Clock System
- TI MSP-EXP430G2ET LaunchPad User's Guide SLAU772
- MSP430G2 LaunchPad 官方 Errata / Troubleshooting 与工具错误码文档（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：错误码 / r01-msp430g2-error-003](./r01-msp430g2-error-003.md)

---

**上一篇**：[MSP430G2 LaunchPad 错误码速查表：SPI 通信错位/读回 0xFF（MSP-E](./r01-msp430g2-error-005.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[MSP430G2 LaunchPad 错误码速查表：CCS 调试器连接失败/固件更新（MSP43](./r01-msp430g2-error-007.md)
