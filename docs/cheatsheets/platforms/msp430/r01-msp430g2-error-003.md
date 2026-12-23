---
title: "MSP430G2 LaunchPad 错误码速查表：UART 乱码/收不到数据（MSP430G2231）"
description: "MSP430G2 LaunchPad 错误码速查表：UART 乱码/收不到数据；适用 MSP430G2231 与 TI CCS v12.x / MSP430-GCC 9.3.1.11 / Energia 1.8.10E23。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/错误码"
category: "硬件速查表"
platform: "msp430"
sheet_type: "错误码"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "MSP430G2 LaunchPad / MSP430G2231 / TI CCS v12.x / MSP430-GCC 9.3.1.11 / Energia 1.8.10E23"
sources:
  - "TI MSP430G2x53 Datasheet SLAS735J, Pin Functions / ADC10 / Timer_A / USCI"
  - "TI MSP430x2xx Family User's Guide SLAU144J, P1/P2 Registers & Clock System"
  - "TI MSP-EXP430G2ET LaunchPad User's Guide SLAU772"
  - "MSP430G2 LaunchPad 官方 Errata / Troubleshooting 与工具错误码文档（2026-12 核验）"
---

# MSP430G2 LaunchPad 错误码速查表：UART 乱码/收不到数据（MSP430G2231）

> **适用型号/版本**：MSP430G2 LaunchPad（代表型号：MSP430G2231）｜ **SDK/工具链**：TI CCS v12.x / MSP430-GCC 9.3.1.11 / Energia 1.8.10E23 ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：MSP430G2231（MSP430G2 LaunchPad）
- 芯片/内核：16-bit RISC 16 MHz（MSP430G2553）
- 存储/SDK 版本：16 KB Flash / 512 B RAM（G2553）；8 KB / 256 B（G2452）；TI CCS v12.x / MSP430-GCC 9.3.1.11 / Energia 1.8.10E23
- 文档版本：TI MSP430G2x53 Datasheet SLAS735J, Pin Functions / ADC10 / Timer_A / USCI
- 表型/平台组：错误码（msp430）
- 核验日期：2026-12-16

## 12 个核心要点

1. **UART 乱码/收不到数据**：可能原因：波特率（SMCLK/ACLK/BRW/MCTL）错/时钟未配置/引脚映射/电平；排查与修复：确认 SMCLK 频率与 UCAxBRW/MCTL 计算；核对 PxSEL 端口复用；TX/RX 交叉与共地；3.3V TTL；G2 USCI 与 F5xx eUSCI 寄存器不同；边界/易误判：LaunchPad 虚拟串口需跳帽/驱动；时钟源不稳定/未起振会导致波特率偏差；芯片型号不同串口引脚不同。
2. **mspdebug: could not open device / no FET / Failed to connect to target** — 触发条件：调试器驱动/权限/SBW 接线/目标供电/器件选错；处理步骤：确认 TEST/RST/VCC/GND 四线；安装 TI udev 规则/驱动；检查 LaunchPad 跳帽/供电；`mspdebug tilib` 驱动与 eZ-FET/MSP-FET 匹配；换 USB 口/线；注意：G2 LaunchPad 板载 eZ-FET 需隔离跳帽；调试器与目标共地；Windows 驱动需安装；先保留原始日志/错误码再修改。
3. **SPI 通信错位/读回 0xFF**：原因 CPOL/CPHA 模式/位序/时钟分频/CS 片选/引脚映射；修复核对从设备时序模式（UCCKPL/UCCKPH）；CS 用 GPIO 控制并上拉；降低 SPI 时钟；确认 UCBxCTL 配置与引脚复用；示波器/逻辑分析仪；边界条件/易错：USCI/eUSCI SPI 与 I2C 共用模块；未正确配置 CS/模式会读回全 1；若修复无效，回到供电、时钟、共地与接线四项复测。
4. **region 'rom' overflowed / section .text will not fit**：可能原因：Flash/FRAM 容量超限或链接脚本不匹配；排查与修复：查看 `.map`/`msp430-elf-size`；裁剪代码/常量/库；G2 只有 16KB Flash/512B RAM；换大容量型号；确认链接脚本器件内存正确；边界/易误判：FR59 FRAM 容量与 Flash 烧录方式不同；不要忽略 RAM 使用，512B RAM 易栈溢出。
5. **FRAM 写入失败/数据丢失/复位（FR59xx）** — 触发条件：FRCTL0 等待周期未配置/MPU 保护/写入期间掉电/代码在 FRAM 中写入冲突；处理步骤：按数据手册配置 FRCTL0.FRWTH（等待周期）；检查 MPU 边界；写入时禁止/处理中断与看门狗；数据加校验/双备份；确保供电稳定；注意：FRAM 掉电保护与写入时序；MPU 越界访问会触发复位；不要在高频下零等待写 FRAM；先保留原始日志/错误码再修改。
6. **CCS 调试器连接失败/固件更新**：原因 CCS 版本/调试器固件/驱动/USB/目标供电/workspace 配置；修复更新 CCS/调试器固件（蓝板 eZ-FET 可能需要）；检查 USB 驱动；选对目标器件/连接类型；Linux udev 规则；重启 CCS/换 USB口；使用命令行 mspdebug 验证；边界条件/易错：CCS 对旧 LaunchPad 固件版本有要求；Windows 驱动/杀毒软件有时阻塞；目标板单独供电可能反灌；若修复无效，回到供电、时钟、共地与接线四项复测。
7. **芯片反复复位 / 不运行**：可能原因：看门狗默认开启未停（WDTCTL）/电源跌落/复位脚干扰/未初始化时钟/BSL 模式；排查与修复：启动代码先 `WDTCTL = WDTPW | WDTHOLD`；检查供电/去耦/复位电路；确认程序入口/中断向量地址；用 LED/示波器测复位线；确认未停在 BSL；边界/易误判：MSP430 上电默认 WDT 约 32ms 超时；不写停狗语句会无限复位；写 WDTCTL 必须带 0x5A00 密码。
8. **FR59 LaunchPad 下载后运行异常** — 触发条件：FRAM 等待周期/MPU/调试器/代码链接/电源/复位；处理步骤：检查 FRCTL0 等待周期按主频设置；MPU 边界不要覆盖代码/数据；确认链接脚本与器件匹配；用最小例程测试；测供电/去耦；检查复位源；注意：FRAM 器件写入无需擦除但读等待周期必须配置；MPU 错误会触发系统复位；EnergyTrace/隔离跳帽；先保留原始日志/错误码再修改。
9. **SBW / JTAG 识别不到芯片**：原因 TEST/RST 接反或缺失/复位电路电容大/上拉强/目标未上电；修复核对 TEST（SBWTDIO）与 RST/NMI（SBWTCK）；减少复位电容/上拉；目标独立供电并共地；降低调试速度（如果支持）；确认芯片型号；边界条件/易错：不要把 SWDIO/SWCLK 接法套用到 MSP430；G2 仅 SBW；F5xx 支持 JTAG 或 SBW；若修复无效，回到供电、时钟、共地与接线四项复测。
10. **程序大小/优化后延时不准**：可能原因：编译器优化/时钟频率/volatile 变量/空循环被优化；排查与修复：延时循环变量用 `volatile` 或使用定时器；按实际 MCLK/SMCLK 重算；查汇编/时钟配置；关键时序用硬件定时器；边界/易误判：默认 DCO 频率与校准值相关，不能假设固定 1MHz；优化等级 -O2 可能删除空循环。
11. **HardFault / 程序跑飞 / 启动失败** — 触发条件：中断向量表/启动文件不匹配/栈溢出/未初始化 WDT/时钟故障/Flash 读取异常；处理步骤：确认链接脚本/启动文件与器件匹配；检查 `.stack` 大小与局部数组；停狗；检查 32.768k/晶振故障标志；用 GDB/mspdebug 单步复位向量；注意：G2/F5xx/FR59 向量表地址与中断数量不同；FRAM 器件需正确等待周期 FRCTL0；先保留原始日志/错误码再修改。
12. **msp430-elf-gcc: error: unrecognized command-line option / 找不到头文件**：原因 GCC 版本/器件头文件/环境变量/`-mmcu` 名称错；修复确认 `-mmcu=msp430g2553`/`msp430f5529`/`msp430fr5969` 名称正确；设置 `MSP430_GCC_INCLUDE_DIR`/`-I` 路径；使用 TI 提供的 GCC 包；边界条件/易错：TI MSP430-GCC 与系统 gcc 不同；器件名称大小写/后缀需查工具链支持列表；若修复无效，回到供电、时钟、共地与接线四项复测。

## 对照表

| 错误码/现象 | 可能原因 | 排查与修复 | 边界/易误判 |
| --- | --- | --- | --- |
| UART 乱码/收不到数据 | 波特率（SMCLK/ACLK/BRW/MCTL）错/时钟未配置/引脚映射/电平 | 确认 SMCLK 频率与 UCAxBRW/MCTL 计算；核对 PxSEL 端口复用；TX/RX 交叉与共地；3.3V TTL；G2 USCI 与 F5xx eUSCI 寄存器不同 | LaunchPad 虚拟串口需跳帽/驱动；时钟源不稳定/未起振会导致波特率偏差；芯片型号不同串口引脚不同 |
| mspdebug: could not open device / no FET / Failed to connect to target | 调试器驱动/权限/SBW 接线/目标供电/器件选错 | 确认 TEST/RST/VCC/GND 四线；安装 TI udev 规则/驱动；检查 LaunchPad 跳帽/供电；'mspdebug tilib' 驱动与 eZ-FET/MSP-FET 匹配；换 USB 口/线 | G2 LaunchPad 板载 eZ-FET 需隔离跳帽；调试器与目标共地；Windows 驱动需安装 |
| SPI 通信错位/读回 0xFF | CPOL/CPHA 模式/位序/时钟分频/CS 片选/引脚映射 | 核对从设备时序模式（UCCKPL/UCCKPH）；CS 用 GPIO 控制并上拉；降低 SPI 时钟；确认 UCBxCTL 配置与引脚复用；示波器/逻辑分析仪 | USCI/eUSCI SPI 与 I2C 共用模块；未正确配置 CS/模式会读回全 1 |
| region 'rom' overflowed / section .text will not fit | Flash/FRAM 容量超限或链接脚本不匹配 | 查看 '.map'/'msp430-elf-size'；裁剪代码/常量/库；G2 只有 16KB Flash/512B RAM；换大容量型号；确认链接脚本器件内存正确 | FR59 FRAM 容量与 Flash 烧录方式不同；不要忽略 RAM 使用，512B RAM 易栈溢出 |
| FRAM 写入失败/数据丢失/复位（FR59xx） | FRCTL0 等待周期未配置/MPU 保护/写入期间掉电/代码在 FRAM 中写入冲突 | 按数据手册配置 FRCTL0.FRWTH（等待周期）；检查 MPU 边界；写入时禁止/处理中断与看门狗；数据加校验/双备份；确保供电稳定 | FRAM 掉电保护与写入时序；MPU 越界访问会触发复位；不要在高频下零等待写 FRAM |
| CCS 调试器连接失败/固件更新 | CCS 版本/调试器固件/驱动/USB/目标供电/workspace 配置 | 更新 CCS/调试器固件（蓝板 eZ-FET 可能需要）；检查 USB 驱动；选对目标器件/连接类型；Linux udev 规则；重启 CCS/换 USB口；使用命令行 mspdebug 验证 | CCS 对旧 LaunchPad 固件版本有要求；Windows 驱动/杀毒软件有时阻塞；目标板单独供电可能反灌 |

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
    // 备注：UART 乱码/收不到数据
}
#pragma vector = TIMER0_A0_VECTOR
__interrupt void timer_a_isr(void) { P1OUT ^= BIT0; }
```

## 使用与核验建议

排查 MSP430G2 LaunchPad 的「UART 乱码/收不到数据」问题时，先对照本表确认 MSP430G2231 的默认态与硬件连接，再验证软件配置；不要一次修改多个寄存器/接线，修复后补一条回归测试防止复发。

## 易错点与边界条件

- 易误判：LaunchPad 虚拟串口需跳帽/驱动；时钟源不稳定/未起振会导致波特率偏差；芯片型号不同串口引脚不同。
- 边界条件：确认 TEST/RST/VCC/GND 四线；安装 TI udev 规则/驱动；检查 LaunchPad 跳帽/供电；`mspdebug tilib` 驱动与 eZ-FET/MSP-FET 匹配；换 USB 口/线。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 MSP430G2 LaunchPad 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 MSP430G2 LaunchPad 迁到 STM32L0 时：先核对目标平台 Pin Definitions/设备树中与「UART 乱码/收不到数据」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「UART 乱码/收不到数据」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：错误码 / r01-msp430g2-error-004](./r01-msp430g2-error-004.md)

---

**上一篇**：[MSP430G2 LaunchPad 错误码速查表：FR59 LaunchPad 下载后运行异常](./r01-msp430g2-error-002.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[MSP430G2 LaunchPad 错误码速查表：G2 上电程序不执行/端口初始化无效（MSP](./r01-msp430g2-error-004.md)
