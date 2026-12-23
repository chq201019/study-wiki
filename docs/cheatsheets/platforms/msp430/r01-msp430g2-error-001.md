---
title: "MSP430G2 LaunchPad 错误码速查表：mspdebug: could not open device / …（MSP-EXP430G2ET (MSP430G2553)）"
description: "MSP430G2 LaunchPad 错误码速查表：mspdebug: could not open device / …；适用 MSP-EXP430G2ET (MSP430G2553) 与 TI CCS v12.x / MSP430-GCC 9.3.1.11 / Energia 1.8.10E23。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/错误码"
category: "硬件速查表"
platform: "msp430"
sheet_type: "错误码"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "MSP430G2 LaunchPad / MSP-EXP430G2ET (MSP430G2553) / TI CCS v12.x / MSP430-GCC 9.3.1.11 / Energia 1.8.10E23"
sources:
  - "TI MSP430G2x53 Datasheet SLAS735J, Pin Functions / ADC10 / Timer_A / USCI"
  - "TI MSP430x2xx Family User's Guide SLAU144J, P1/P2 Registers & Clock System"
  - "TI MSP-EXP430G2ET LaunchPad User's Guide SLAU772"
  - "MSP430G2 LaunchPad 官方 Errata / Troubleshooting 与工具错误码文档（2026-12 核验）"
---

# MSP430G2 LaunchPad 错误码速查表：mspdebug: could not open device / …（MSP-EXP430G2ET (MSP430G2553)）

> **适用型号/版本**：MSP430G2 LaunchPad（代表型号：MSP-EXP430G2ET (MSP430G2553)）｜ **SDK/工具链**：TI CCS v12.x / MSP430-GCC 9.3.1.11 / Energia 1.8.10E23 ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：MSP-EXP430G2ET (MSP430G2553)（MSP430G2 LaunchPad）
- 芯片/内核：16-bit RISC 16 MHz（MSP430G2553）
- 存储/SDK 版本：16 KB Flash / 512 B RAM（G2553）；8 KB / 256 B（G2452）；TI CCS v12.x / MSP430-GCC 9.3.1.11 / Energia 1.8.10E23
- 文档版本：TI MSP430G2x53 Datasheet SLAS735J, Pin Functions / ADC10 / Timer_A / USCI
- 表型/平台组：错误码（msp430）
- 核验日期：2026-12-16

## 12 个核心要点

1. **mspdebug: could not open device / no FET / Failed to connect to target**：可能原因：调试器驱动/权限/SBW 接线/目标供电/器件选错；排查与修复：确认 TEST/RST/VCC/GND 四线；安装 TI udev 规则/驱动；检查 LaunchPad 跳帽/供电；`mspdebug tilib` 驱动与 eZ-FET/MSP-FET 匹配；换 USB 口/线；边界/易误判：G2 LaunchPad 板载 eZ-FET 需隔离跳帽；调试器与目标共地；Windows 驱动需安装。
2. **SPI 通信错位/读回 0xFF** — 触发条件：CPOL/CPHA 模式/位序/时钟分频/CS 片选/引脚映射；处理步骤：核对从设备时序模式（UCCKPL/UCCKPH）；CS 用 GPIO 控制并上拉；降低 SPI 时钟；确认 UCBxCTL 配置与引脚复用；示波器/逻辑分析仪；注意：USCI/eUSCI SPI 与 I2C 共用模块；未正确配置 CS/模式会读回全 1；先保留原始日志/错误码再修改。
3. **FRAM 写入失败/数据丢失/复位（FR59xx）**：原因 FRCTL0 等待周期未配置/MPU 保护/写入期间掉电/代码在 FRAM 中写入冲突；修复按数据手册配置 FRCTL0.FRWTH（等待周期）；检查 MPU 边界；写入时禁止/处理中断与看门狗；数据加校验/双备份；确保供电稳定；边界条件/易错：FRAM 掉电保护与写入时序；MPU 越界访问会触发复位；不要在高频下零等待写 FRAM；若修复无效，回到供电、时钟、共地与接线四项复测。
4. **程序大小/优化后延时不准**：可能原因：编译器优化/时钟频率/volatile 变量/空循环被优化；排查与修复：延时循环变量用 `volatile` 或使用定时器；按实际 MCLK/SMCLK 重算；查汇编/时钟配置；关键时序用硬件定时器；边界/易误判：默认 DCO 频率与校准值相关，不能假设固定 1MHz；优化等级 -O2 可能删除空循环。
5. **msp430-elf-gcc: error: unrecognized command-line option / 找不到头文件** — 触发条件：GCC 版本/器件头文件/环境变量/`-mmcu` 名称错；处理步骤：确认 `-mmcu=msp430g2553`/`msp430f5529`/`msp430fr5969` 名称正确；设置 `MSP430_GCC_INCLUDE_DIR`/`-I` 路径；使用 TI 提供的 GCC 包；注意：TI MSP430-GCC 与系统 gcc 不同；器件名称大小写/后缀需查工具链支持列表；先保留原始日志/错误码再修改。
6. **Timer_A PWM 无输出/占空比不对**：原因输出模式/CCR 值/时钟源/引脚复用/定时器配置；修复核对 OUTMOD 模式（复位/置位/翻转/复位-置位等）；CCR0 周期与 CCRx 占空比；配置 PxSEL 输出复用；选择 SMCLK/ACLK；启动定时器；边界条件/易错：G2 与 F5xx Timer_A 实例/引脚不同；输出模式配置不当可能一直为低/高；若修复无效，回到供电、时钟、共地与接线四项复测。
7. **G2 LaunchPad LED/按键引脚不生效**：可能原因：不同版本 LaunchPad 引脚/跳帽不同；代码端口/方向错误；LED 极性；排查与修复：查 MSP-EXP430G2ET User's Guide 与原理图；确认 P1.0/P1.6/P1.3 实际连接；跳帽隔离；用万用表测引脚电平；边界/易误判：G2 与 G2ET 板载外设引脚可能不同；调试器隔离跳帽影响虚拟串口/GPIO。
8. **看门狗复位循环** — 触发条件：WDTCTL 写错（缺密码）/未停狗/喂狗超时/低功耗下继续计数/调试暂停；处理步骤：所有 WDTCTL 写操作带 `WDTPW | ...`；上电尽早停狗或配置合适周期；喂狗及时；调试时配置 WDT 冻结/注意超时；检查复位源 SYSRSTIV；注意：写 WDTCTL 密码不对立即触发 PUC；默认 WDT 时钟约 32ms 级，初始化太慢就复位；先保留原始日志/错误码再修改。
9. **G2 上电程序不执行/端口初始化无效**：原因 WDT 默认开启/程序入口/复位电路/供电/代码链接地址/LED 极性；修复先停 WDT；用最小点灯例程验证；检查 3.3V 供电与复位电路；确认断点/烧录成功；查 LaunchPad LED 引脚（P1.0/P1.6 按板卡）；确认时钟默认设置；边界条件/易错：MSP430 复位后默认 MCLK/SMCLK 约 1MHz DCO；G2 LaunchPad LED/按键引脚按版本查 User Guide；若修复无效，回到供电、时钟、共地与接线四项复测。
10. **FR59 LaunchPad 下载后运行异常**：可能原因：FRAM 等待周期/MPU/调试器/代码链接/电源/复位；排查与修复：检查 FRCTL0 等待周期按主频设置；MPU 边界不要覆盖代码/数据；确认链接脚本与器件匹配；用最小例程测试；测供电/去耦；检查复位源；边界/易误判：FRAM 器件写入无需擦除但读等待周期必须配置；MPU 错误会触发系统复位；EnergyTrace/隔离跳帽。
11. **SBW / JTAG 识别不到芯片** — 触发条件：TEST/RST 接反或缺失/复位电路电容大/上拉强/目标未上电；处理步骤：核对 TEST（SBWTDIO）与 RST/NMI（SBWTCK）；减少复位电容/上拉；目标独立供电并共地；降低调试速度（如果支持）；确认芯片型号；注意：不要把 SWDIO/SWCLK 接法套用到 MSP430；G2 仅 SBW；F5xx 支持 JTAG 或 SBW；先保留原始日志/错误码再修改。
12. **低功耗模式无法唤醒/电流仍很高**：原因唤醒中断未使能/时钟域关闭/引脚悬空或上拉/调试器连接/LED 耗电；修复确认唤醒源中断（GPIO/Timer/RTC）与时钟运行；配置 PxIES/PxIE 并清标志；未用引脚输出/上下拉；断开调试器与 LED；用 µA 表测电流；边界条件/易错：LPM3/LPM4 关闭的时钟不同，UART 等需要 SMCLK 的外设在 LPM3 下停止；LPM4.5 唤醒方式特殊；若修复无效，回到供电、时钟、共地与接线四项复测。

## 对照表

| 错误码/现象 | 可能原因 | 排查与修复 | 边界/易误判 |
| --- | --- | --- | --- |
| mspdebug: could not open device / no FET / Failed to connect to target | 调试器驱动/权限/SBW 接线/目标供电/器件选错 | 确认 TEST/RST/VCC/GND 四线；安装 TI udev 规则/驱动；检查 LaunchPad 跳帽/供电；'mspdebug tilib' 驱动与 eZ-FET/MSP-FET 匹配；换 USB 口/线 | G2 LaunchPad 板载 eZ-FET 需隔离跳帽；调试器与目标共地；Windows 驱动需安装 |
| SPI 通信错位/读回 0xFF | CPOL/CPHA 模式/位序/时钟分频/CS 片选/引脚映射 | 核对从设备时序模式（UCCKPL/UCCKPH）；CS 用 GPIO 控制并上拉；降低 SPI 时钟；确认 UCBxCTL 配置与引脚复用；示波器/逻辑分析仪 | USCI/eUSCI SPI 与 I2C 共用模块；未正确配置 CS/模式会读回全 1 |
| FRAM 写入失败/数据丢失/复位（FR59xx） | FRCTL0 等待周期未配置/MPU 保护/写入期间掉电/代码在 FRAM 中写入冲突 | 按数据手册配置 FRCTL0.FRWTH（等待周期）；检查 MPU 边界；写入时禁止/处理中断与看门狗；数据加校验/双备份；确保供电稳定 | FRAM 掉电保护与写入时序；MPU 越界访问会触发复位；不要在高频下零等待写 FRAM |
| 程序大小/优化后延时不准 | 编译器优化/时钟频率/volatile 变量/空循环被优化 | 延时循环变量用 'volatile' 或使用定时器；按实际 MCLK/SMCLK 重算；查汇编/时钟配置；关键时序用硬件定时器 | 默认 DCO 频率与校准值相关，不能假设固定 1MHz；优化等级 -O2 可能删除空循环 |
| msp430-elf-gcc: error: unrecognized command-line option / 找不到头文件 | GCC 版本/器件头文件/环境变量/'-mmcu' 名称错 | 确认 '-mmcu=msp430g2553'/'msp430f5529'/'msp430fr5969' 名称正确；设置 'MSP430_GCC_INCLUDE_DIR'/'-I' 路径；使用 TI 提供的 GCC 包 | TI MSP430-GCC 与系统 gcc 不同；器件名称大小写/后缀需查工具链支持列表 |
| Timer_A PWM 无输出/占空比不对 | 输出模式/CCR 值/时钟源/引脚复用/定时器配置 | 核对 OUTMOD 模式（复位/置位/翻转/复位-置位等）；CCR0 周期与 CCRx 占空比；配置 PxSEL 输出复用；选择 SMCLK/ACLK；启动定时器 | G2 与 F5xx Timer_A 实例/引脚不同；输出模式配置不当可能一直为低/高 |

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
    // 备注：mspdebug: could not open device / …
}
#pragma vector = TIMER0_A0_VECTOR
__interrupt void timer_a_isr(void) { P1OUT ^= BIT0; }
```

## 使用与核验建议

本页聚焦 MSP430G2 LaunchPad 的「mspdebug: could not open device / …」：设计/调试阶段先核对数据手册对应章节与板卡原理图，保留 MSP-EXP430G2ET (MSP430G2553) 的调试与恢复入口；量产前对电气边界、错误码与命令版本做二次复核。

## 易错点与边界条件

- 易误判：G2 LaunchPad 板载 eZ-FET 需隔离跳帽；调试器与目标共地；Windows 驱动需安装。
- 边界条件：核对从设备时序模式（UCCKPL/UCCKPH）；CS 用 GPIO 控制并上拉；降低 SPI 时钟；确认 UCBxCTL 配置与引脚复用；示波器/逻辑分析仪。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 MSP430G2 LaunchPad 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 MSP430G2 LaunchPad 迁到 MSP430F5529 时：先核对目标平台 Pin Definitions/设备树中与「mspdebug: could not open device / …」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「mspdebug: could not open device / …」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：错误码 / r01-msp430g2-error-006](./r01-msp430g2-error-006.md)

---

**上一篇**：[MSP430G2 LaunchPad API 对照速查表：DMA 传输（MSP430G2452](./r01-msp430g2-api-006.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[MSP430G2 LaunchPad 错误码速查表：FR59 LaunchPad 下载后运行异常](./r01-msp430g2-error-002.md)
