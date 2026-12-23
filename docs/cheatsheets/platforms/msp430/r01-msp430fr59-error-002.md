---
title: "MSP430FR59xx 错误码速查表：region 'rom' overflowed / section …（MSP430FR5994）"
description: "MSP430FR59xx 错误码速查表：region 'rom' overflowed / section …；适用 MSP430FR5994 与 TI CCS v12.x / MSP430-GCC 9.3.1.11 / Energia。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/错误码"
category: "硬件速查表"
platform: "msp430"
sheet_type: "错误码"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "MSP430FR59xx / MSP430FR5994 / TI CCS v12.x / MSP430-GCC 9.3.1.11 / Energia"
sources:
  - "TI MSP430FR5969 Datasheet SLAS704F, Pin Functions / FRAM / eUSCI / ADC12"
  - "TI MSP430FR58xx/59xx Family User's Guide SLAU367P"
  - "TI MSP-EXP430FR5969 LaunchPad User's Guide SLAU535"
  - "MSP430FR59xx 官方 Errata / Troubleshooting 与工具错误码文档（2026-12 核验）"
---

# MSP430FR59xx 错误码速查表：region 'rom' overflowed / section …（MSP430FR5994）

> **适用型号/版本**：MSP430FR59xx（代表型号：MSP430FR5994）｜ **SDK/工具链**：TI CCS v12.x / MSP430-GCC 9.3.1.11 / Energia ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：MSP430FR5994（MSP430FR59xx）
- 芯片/内核：16-bit RISC 16 MHz，FRAM 非易失存储
- 存储/SDK 版本：64 KB FRAM / 2 KB SRAM（FR5969）；256 KB FRAM / 8 KB SRAM（FR5994）；TI CCS v12.x / MSP430-GCC 9.3.1.11 / Energia
- 文档版本：TI MSP430FR5969 Datasheet SLAS704F, Pin Functions / FRAM / eUSCI / ADC12
- 表型/平台组：错误码（msp430）
- 核验日期：2026-12-16

## 12 个核心要点

1. **region 'rom' overflowed / section .text will not fit**：可能原因：Flash/FRAM 容量超限或链接脚本不匹配；排查与修复：查看 `.map`/`msp430-elf-size`；裁剪代码/常量/库；G2 只有 16KB Flash/512B RAM；换大容量型号；确认链接脚本器件内存正确；边界/易误判：FR59 FRAM 容量与 Flash 烧录方式不同；不要忽略 RAM 使用，512B RAM 易栈溢出。
2. **G2 上电程序不执行/端口初始化无效** — 触发条件：WDT 默认开启/程序入口/复位电路/供电/代码链接地址/LED 极性；处理步骤：先停 WDT；用最小点灯例程验证；检查 3.3V 供电与复位电路；确认断点/烧录成功；查 LaunchPad LED 引脚（P1.0/P1.6 按板卡）；确认时钟默认设置；注意：MSP430 复位后默认 MCLK/SMCLK 约 1MHz DCO；G2 LaunchPad LED/按键引脚按版本查 User Guide；先保留原始日志/错误码再修改。
3. **Flash 编程/擦除失败（F5xx 等）**：原因未解锁/时钟分频/擦除中断/看门狗/地址错/电源；修复按用户指南顺序解锁 FCTL3、配置 FCTL2 时钟、擦除/写入；写期间关中断/看门狗；检查地址对齐与段范围；写后校验；边界条件/易错：Flash 擦除时间长于 WDT 周期需处理；程序与中断向量存放于 Flash，写操作注意取指；若修复无效，回到供电、时钟、共地与接线四项复测。
4. **mspdebug: could not open device / no FET / Failed to connect to target**：可能原因：调试器驱动/权限/SBW 接线/目标供电/器件选错；排查与修复：确认 TEST/RST/VCC/GND 四线；安装 TI udev 规则/驱动；检查 LaunchPad 跳帽/供电；`mspdebug tilib` 驱动与 eZ-FET/MSP-FET 匹配；换 USB 口/线；边界/易误判：G2 LaunchPad 板载 eZ-FET 需隔离跳帽；调试器与目标共地；Windows 驱动需安装。
5. **SPI 通信错位/读回 0xFF** — 触发条件：CPOL/CPHA 模式/位序/时钟分频/CS 片选/引脚映射；处理步骤：核对从设备时序模式（UCCKPL/UCCKPH）；CS 用 GPIO 控制并上拉；降低 SPI 时钟；确认 UCBxCTL 配置与引脚复用；示波器/逻辑分析仪；注意：USCI/eUSCI SPI 与 I2C 共用模块；未正确配置 CS/模式会读回全 1；先保留原始日志/错误码再修改。
6. **SBW / JTAG 识别不到芯片**：原因 TEST/RST 接反或缺失/复位电路电容大/上拉强/目标未上电；修复核对 TEST（SBWTDIO）与 RST/NMI（SBWTCK）；减少复位电容/上拉；目标独立供电并共地；降低调试速度（如果支持）；确认芯片型号；边界条件/易错：不要把 SWDIO/SWCLK 接法套用到 MSP430；G2 仅 SBW；F5xx 支持 JTAG 或 SBW；若修复无效，回到供电、时钟、共地与接线四项复测。
7. **Timer_A PWM 无输出/占空比不对**：可能原因：输出模式/CCR 值/时钟源/引脚复用/定时器配置；排查与修复：核对 OUTMOD 模式（复位/置位/翻转/复位-置位等）；CCR0 周期与 CCRx 占空比；配置 PxSEL 输出复用；选择 SMCLK/ACLK；启动定时器；边界/易误判：G2 与 F5xx Timer_A 实例/引脚不同；输出模式配置不当可能一直为低/高。
8. **UART 乱码/收不到数据** — 触发条件：波特率（SMCLK/ACLK/BRW/MCTL）错/时钟未配置/引脚映射/电平；处理步骤：确认 SMCLK 频率与 UCAxBRW/MCTL 计算；核对 PxSEL 端口复用；TX/RX 交叉与共地；3.3V TTL；G2 USCI 与 F5xx eUSCI 寄存器不同；注意：LaunchPad 虚拟串口需跳帽/驱动；时钟源不稳定/未起振会导致波特率偏差；芯片型号不同串口引脚不同；先保留原始日志/错误码再修改。
9. **ADC 读数为 0/异常跳动**：原因模拟输入未使能 AE0/PxSEL/参考电压/采样时间/输入超范围/时钟；修复设置 ADC10AE0（G2）或端口模拟功能；配置参考（VCC/内部 1.5V/2.5V）；足够采样时间；输入 0–VCC 并加去耦；多次采样/校准；边界条件/易错：ADC10 首次转换需 25 周期稳定；F5xx ADC12 寄存器更多，注意采样定时与通道映射；若修复无效，回到供电、时钟、共地与接线四项复测。
10. **CCS 调试器连接失败/固件更新**：可能原因：CCS 版本/调试器固件/驱动/USB/目标供电/workspace 配置；排查与修复：更新 CCS/调试器固件（蓝板 eZ-FET 可能需要）；检查 USB 驱动；选对目标器件/连接类型；Linux udev 规则；重启 CCS/换 USB口；使用命令行 mspdebug 验证；边界/易误判：CCS 对旧 LaunchPad 固件版本有要求；Windows 驱动/杀毒软件有时阻塞；目标板单独供电可能反灌。
11. **HardFault / 程序跑飞 / 启动失败** — 触发条件：中断向量表/启动文件不匹配/栈溢出/未初始化 WDT/时钟故障/Flash 读取异常；处理步骤：确认链接脚本/启动文件与器件匹配；检查 `.stack` 大小与局部数组；停狗；检查 32.768k/晶振故障标志；用 GDB/mspdebug 单步复位向量；注意：G2/F5xx/FR59 向量表地址与中断数量不同；FRAM 器件需正确等待周期 FRCTL0；先保留原始日志/错误码再修改。
12. **FRAM 写入失败/数据丢失/复位（FR59xx）**：原因 FRCTL0 等待周期未配置/MPU 保护/写入期间掉电/代码在 FRAM 中写入冲突；修复按数据手册配置 FRCTL0.FRWTH（等待周期）；检查 MPU 边界；写入时禁止/处理中断与看门狗；数据加校验/双备份；确保供电稳定；边界条件/易错：FRAM 掉电保护与写入时序；MPU 越界访问会触发复位；不要在高频下零等待写 FRAM；若修复无效，回到供电、时钟、共地与接线四项复测。

## 对照表

| 错误码/现象 | 可能原因 | 排查与修复 | 边界/易误判 |
| --- | --- | --- | --- |
| region 'rom' overflowed / section .text will not fit | Flash/FRAM 容量超限或链接脚本不匹配 | 查看 '.map'/'msp430-elf-size'；裁剪代码/常量/库；G2 只有 16KB Flash/512B RAM；换大容量型号；确认链接脚本器件内存正确 | FR59 FRAM 容量与 Flash 烧录方式不同；不要忽略 RAM 使用，512B RAM 易栈溢出 |
| G2 上电程序不执行/端口初始化无效 | WDT 默认开启/程序入口/复位电路/供电/代码链接地址/LED 极性 | 先停 WDT；用最小点灯例程验证；检查 3.3V 供电与复位电路；确认断点/烧录成功；查 LaunchPad LED 引脚（P1.0/P1.6 按板卡）；确认时钟默认设置 | MSP430 复位后默认 MCLK/SMCLK 约 1MHz DCO；G2 LaunchPad LED/按键引脚按版本查 User Guide |
| Flash 编程/擦除失败（F5xx 等） | 未解锁/时钟分频/擦除中断/看门狗/地址错/电源 | 按用户指南顺序解锁 FCTL3、配置 FCTL2 时钟、擦除/写入；写期间关中断/看门狗；检查地址对齐与段范围；写后校验 | Flash 擦除时间长于 WDT 周期需处理；程序与中断向量存放于 Flash，写操作注意取指 |
| mspdebug: could not open device / no FET / Failed to connect to target | 调试器驱动/权限/SBW 接线/目标供电/器件选错 | 确认 TEST/RST/VCC/GND 四线；安装 TI udev 规则/驱动；检查 LaunchPad 跳帽/供电；'mspdebug tilib' 驱动与 eZ-FET/MSP-FET 匹配；换 USB 口/线 | G2 LaunchPad 板载 eZ-FET 需隔离跳帽；调试器与目标共地；Windows 驱动需安装 |
| SPI 通信错位/读回 0xFF | CPOL/CPHA 模式/位序/时钟分频/CS 片选/引脚映射 | 核对从设备时序模式（UCCKPL/UCCKPH）；CS 用 GPIO 控制并上拉；降低 SPI 时钟；确认 UCBxCTL 配置与引脚复用；示波器/逻辑分析仪 | USCI/eUSCI SPI 与 I2C 共用模块；未正确配置 CS/模式会读回全 1 |
| SBW / JTAG 识别不到芯片 | TEST/RST 接反或缺失/复位电路电容大/上拉强/目标未上电 | 核对 TEST（SBWTDIO）与 RST/NMI（SBWTCK）；减少复位电容/上拉；目标独立供电并共地；降低调试速度（如果支持）；确认芯片型号 | 不要把 SWDIO/SWCLK 接法套用到 MSP430；G2 仅 SBW；F5xx 支持 JTAG 或 SBW |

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
    // 备注：region 'rom' overflowed / section …
}
#pragma vector = TIMER0_A0_VECTOR
__interrupt void timer_a_isr(void) { P1OUT ^= BIT0; }
```

## 使用与核验建议

把本表当作 MSP430FR59xx 的「region 'rom' overflowed / section …」检查单：硬件上先查 MSP430FR5994 的引脚复用/电平与去耦，软件上再核对时钟、初始化顺序与错误处理，最后用逻辑分析仪或示波器复测。

## 易错点与边界条件

- 易误判：FR59 FRAM 容量与 Flash 烧录方式不同；不要忽略 RAM 使用，512B RAM 易栈溢出。
- 边界条件：先停 WDT；用最小点灯例程验证；检查 3.3V 供电与复位电路；确认断点/烧录成功；查 LaunchPad LED 引脚（P1.0/P1.6 按板卡）；确认时钟默认设置。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 MSP430FR59xx 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 MSP430G2 LaunchPad 迁到 MSP430FR59xx 时：先核对目标平台 Pin Definitions/设备树中与「region 'rom' overflowed / section …」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「region 'rom' overflowed / section …」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

## 来源与口径

- TI MSP430FR5969 Datasheet SLAS704F, Pin Functions / FRAM / eUSCI / ADC12
- TI MSP430FR58xx/59xx Family User's Guide SLAU367P
- TI MSP-EXP430FR5969 LaunchPad User's Guide SLAU535
- MSP430FR59xx 官方 Errata / Troubleshooting 与工具错误码文档（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：错误码 / r01-msp430fr59-error-001](./r01-msp430fr59-error-001.md)

---

**上一篇**：[MSP430FR59xx 错误码速查表：I2C 通信失败/NACK（MSP430FR5969](./r01-msp430fr59-error-001.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[MSP430FR59xx 错误码速查表：Device locked / Security fus](./r01-msp430fr59-error-003.md)
