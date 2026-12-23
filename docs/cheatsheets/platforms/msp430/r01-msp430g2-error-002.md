---
title: "MSP430G2 LaunchPad 错误码速查表：FR59 LaunchPad 下载后运行异常（MSP430G2452）"
description: "MSP430G2 LaunchPad 错误码速查表：FR59 LaunchPad 下载后运行异常；适用 MSP430G2452 与 TI CCS v12.x / MSP430-GCC 9.3.1.11 / Energia 1.8.10E23。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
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

# MSP430G2 LaunchPad 错误码速查表：FR59 LaunchPad 下载后运行异常（MSP430G2452）

> **适用型号/版本**：MSP430G2 LaunchPad（代表型号：MSP430G2452）｜ **SDK/工具链**：TI CCS v12.x / MSP430-GCC 9.3.1.11 / Energia 1.8.10E23 ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：MSP430G2452（MSP430G2 LaunchPad）
- 芯片/内核：16-bit RISC 16 MHz（MSP430G2553）
- 存储/SDK 版本：16 KB Flash / 512 B RAM（G2553）；8 KB / 256 B（G2452）；TI CCS v12.x / MSP430-GCC 9.3.1.11 / Energia 1.8.10E23
- 文档版本：TI MSP430G2x53 Datasheet SLAS735J, Pin Functions / ADC10 / Timer_A / USCI
- 表型/平台组：错误码（msp430）
- 核验日期：2026-12-16

## 12 个核心要点

1. **FR59 LaunchPad 下载后运行异常**：可能原因：FRAM 等待周期/MPU/调试器/代码链接/电源/复位；排查与修复：检查 FRCTL0 等待周期按主频设置；MPU 边界不要覆盖代码/数据；确认链接脚本与器件匹配；用最小例程测试；测供电/去耦；检查复位源；边界/易误判：FRAM 器件写入无需擦除但读等待周期必须配置；MPU 错误会触发系统复位；EnergyTrace/隔离跳帽。
2. **region 'rom' overflowed / section .text will not fit** — 触发条件：Flash/FRAM 容量超限或链接脚本不匹配；处理步骤：查看 `.map`/`msp430-elf-size`；裁剪代码/常量/库；G2 只有 16KB Flash/512B RAM；换大容量型号；确认链接脚本器件内存正确；注意：FR59 FRAM 容量与 Flash 烧录方式不同；不要忽略 RAM 使用，512B RAM 易栈溢出；先保留原始日志/错误码再修改。
3. **UART 乱码/收不到数据**：原因波特率（SMCLK/ACLK/BRW/MCTL）错/时钟未配置/引脚映射/电平；修复确认 SMCLK 频率与 UCAxBRW/MCTL 计算；核对 PxSEL 端口复用；TX/RX 交叉与共地；3.3V TTL；G2 USCI 与 F5xx eUSCI 寄存器不同；边界条件/易错：LaunchPad 虚拟串口需跳帽/驱动；时钟源不稳定/未起振会导致波特率偏差；芯片型号不同串口引脚不同；若修复无效，回到供电、时钟、共地与接线四项复测。
4. **Flash 编程/擦除失败（F5xx 等）**：可能原因：未解锁/时钟分频/擦除中断/看门狗/地址错/电源；排查与修复：按用户指南顺序解锁 FCTL3、配置 FCTL2 时钟、擦除/写入；写期间关中断/看门狗；检查地址对齐与段范围；写后校验；边界/易误判：Flash 擦除时间长于 WDT 周期需处理；程序与中断向量存放于 Flash，写操作注意取指。
5. **SBW / JTAG 识别不到芯片** — 触发条件：TEST/RST 接反或缺失/复位电路电容大/上拉强/目标未上电；处理步骤：核对 TEST（SBWTDIO）与 RST/NMI（SBWTCK）；减少复位电容/上拉；目标独立供电并共地；降低调试速度（如果支持）；确认芯片型号；注意：不要把 SWDIO/SWCLK 接法套用到 MSP430；G2 仅 SBW；F5xx 支持 JTAG 或 SBW；先保留原始日志/错误码再修改。
6. **低功耗模式无法唤醒/电流仍很高**：原因唤醒中断未使能/时钟域关闭/引脚悬空或上拉/调试器连接/LED 耗电；修复确认唤醒源中断（GPIO/Timer/RTC）与时钟运行；配置 PxIES/PxIE 并清标志；未用引脚输出/上下拉；断开调试器与 LED；用 µA 表测电流；边界条件/易错：LPM3/LPM4 关闭的时钟不同，UART 等需要 SMCLK 的外设在 LPM3 下停止；LPM4.5 唤醒方式特殊；若修复无效，回到供电、时钟、共地与接线四项复测。
7. **SPI 通信错位/读回 0xFF**：可能原因：CPOL/CPHA 模式/位序/时钟分频/CS 片选/引脚映射；排查与修复：核对从设备时序模式（UCCKPL/UCCKPH）；CS 用 GPIO 控制并上拉；降低 SPI 时钟；确认 UCBxCTL 配置与引脚复用；示波器/逻辑分析仪；边界/易误判：USCI/eUSCI SPI 与 I2C 共用模块；未正确配置 CS/模式会读回全 1。
8. **Timer_A PWM 无输出/占空比不对** — 触发条件：输出模式/CCR 值/时钟源/引脚复用/定时器配置；处理步骤：核对 OUTMOD 模式（复位/置位/翻转/复位-置位等）；CCR0 周期与 CCRx 占空比；配置 PxSEL 输出复用；选择 SMCLK/ACLK；启动定时器；注意：G2 与 F5xx Timer_A 实例/引脚不同；输出模式配置不当可能一直为低/高；先保留原始日志/错误码再修改。
9. **msp430-elf-gcc: error: unrecognized command-line option / 找不到头文件**：原因 GCC 版本/器件头文件/环境变量/`-mmcu` 名称错；修复确认 `-mmcu=msp430g2553`/`msp430f5529`/`msp430fr5969` 名称正确；设置 `MSP430_GCC_INCLUDE_DIR`/`-I` 路径；使用 TI 提供的 GCC 包；边界条件/易错：TI MSP430-GCC 与系统 gcc 不同；器件名称大小写/后缀需查工具链支持列表；若修复无效，回到供电、时钟、共地与接线四项复测。
10. **看门狗复位循环**：可能原因：WDTCTL 写错（缺密码）/未停狗/喂狗超时/低功耗下继续计数/调试暂停；排查与修复：所有 WDTCTL 写操作带 `WDTPW | ...`；上电尽早停狗或配置合适周期；喂狗及时；调试时配置 WDT 冻结/注意超时；检查复位源 SYSRSTIV；边界/易误判：写 WDTCTL 密码不对立即触发 PUC；默认 WDT 时钟约 32ms 级，初始化太慢就复位。
11. **mspdebug: could not open device / no FET / Failed to connect to target** — 触发条件：调试器驱动/权限/SBW 接线/目标供电/器件选错；处理步骤：确认 TEST/RST/VCC/GND 四线；安装 TI udev 规则/驱动；检查 LaunchPad 跳帽/供电；`mspdebug tilib` 驱动与 eZ-FET/MSP-FET 匹配；换 USB 口/线；注意：G2 LaunchPad 板载 eZ-FET 需隔离跳帽；调试器与目标共地；Windows 驱动需安装；先保留原始日志/错误码再修改。
12. **G2 LaunchPad LED/按键引脚不生效**：原因不同版本 LaunchPad 引脚/跳帽不同；代码端口/方向错误；LED 极性；修复查 MSP-EXP430G2ET User's Guide 与原理图；确认 P1.0/P1.6/P1.3 实际连接；跳帽隔离；用万用表测引脚电平；边界条件/易错：G2 与 G2ET 板载外设引脚可能不同；调试器隔离跳帽影响虚拟串口/GPIO；若修复无效，回到供电、时钟、共地与接线四项复测。

## 对照表

| 错误码/现象 | 可能原因 | 排查与修复 | 边界/易误判 |
| --- | --- | --- | --- |
| FR59 LaunchPad 下载后运行异常 | FRAM 等待周期/MPU/调试器/代码链接/电源/复位 | 检查 FRCTL0 等待周期按主频设置；MPU 边界不要覆盖代码/数据；确认链接脚本与器件匹配；用最小例程测试；测供电/去耦；检查复位源 | FRAM 器件写入无需擦除但读等待周期必须配置；MPU 错误会触发系统复位；EnergyTrace/隔离跳帽 |
| region 'rom' overflowed / section .text will not fit | Flash/FRAM 容量超限或链接脚本不匹配 | 查看 '.map'/'msp430-elf-size'；裁剪代码/常量/库；G2 只有 16KB Flash/512B RAM；换大容量型号；确认链接脚本器件内存正确 | FR59 FRAM 容量与 Flash 烧录方式不同；不要忽略 RAM 使用，512B RAM 易栈溢出 |
| UART 乱码/收不到数据 | 波特率（SMCLK/ACLK/BRW/MCTL）错/时钟未配置/引脚映射/电平 | 确认 SMCLK 频率与 UCAxBRW/MCTL 计算；核对 PxSEL 端口复用；TX/RX 交叉与共地；3.3V TTL；G2 USCI 与 F5xx eUSCI 寄存器不同 | LaunchPad 虚拟串口需跳帽/驱动；时钟源不稳定/未起振会导致波特率偏差；芯片型号不同串口引脚不同 |
| Flash 编程/擦除失败（F5xx 等） | 未解锁/时钟分频/擦除中断/看门狗/地址错/电源 | 按用户指南顺序解锁 FCTL3、配置 FCTL2 时钟、擦除/写入；写期间关中断/看门狗；检查地址对齐与段范围；写后校验 | Flash 擦除时间长于 WDT 周期需处理；程序与中断向量存放于 Flash，写操作注意取指 |
| SBW / JTAG 识别不到芯片 | TEST/RST 接反或缺失/复位电路电容大/上拉强/目标未上电 | 核对 TEST（SBWTDIO）与 RST/NMI（SBWTCK）；减少复位电容/上拉；目标独立供电并共地；降低调试速度（如果支持）；确认芯片型号 | 不要把 SWDIO/SWCLK 接法套用到 MSP430；G2 仅 SBW；F5xx 支持 JTAG 或 SBW |
| 低功耗模式无法唤醒/电流仍很高 | 唤醒中断未使能/时钟域关闭/引脚悬空或上拉/调试器连接/LED 耗电 | 确认唤醒源中断（GPIO/Timer/RTC）与时钟运行；配置 PxIES/PxIE 并清标志；未用引脚输出/上下拉；断开调试器与 LED；用 µA 表测电流 | LPM3/LPM4 关闭的时钟不同，UART 等需要 SMCLK 的外设在 LPM3 下停止；LPM4.5 唤醒方式特殊 |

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
    // 备注：FR59 LaunchPad 下载后运行异常
}
#pragma vector = TIMER0_A0_VECTOR
__interrupt void timer_a_isr(void) { P1OUT ^= BIT0; }
```

## 使用与核验建议

用于 MSP430G2 LaunchPad 项目评审时，可按「FR59 LaunchPad 下载后运行异常」逐条对照本表：每条给出设计依据/测试记录/责任人，并确认 MSP430G2452 的引脚占用、电平与 SDK 版本一致后再冻结方案。

## 易错点与边界条件

- 易误判：FRAM 器件写入无需擦除但读等待周期必须配置；MPU 错误会触发系统复位；EnergyTrace/隔离跳帽。
- 边界条件：查看 `.map`/`msp430-elf-size`；裁剪代码/常量/库；G2 只有 16KB Flash/512B RAM；换大容量型号；确认链接脚本器件内存正确。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 MSP430G2 LaunchPad 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 MSP430G2 LaunchPad 迁到 MSP430F5529 时：先核对目标平台 Pin Definitions/设备树中与「FR59 LaunchPad 下载后运行异常」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「FR59 LaunchPad 下载后运行异常」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：错误码 / r01-msp430g2-error-001](./r01-msp430g2-error-001.md)

---

**上一篇**：[MSP430G2 LaunchPad 错误码速查表：mspdebug: could not op](./r01-msp430g2-error-001.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[MSP430G2 LaunchPad 错误码速查表：UART 乱码/收不到数据（MSP430G2](./r01-msp430g2-error-003.md)
