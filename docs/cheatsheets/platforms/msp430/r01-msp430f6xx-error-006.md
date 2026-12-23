---
title: "MSP430F6xx 错误码速查表：region 'rom' overflowed / section …（MSP430F6779）"
description: "MSP430F6xx 错误码速查表：region 'rom' overflowed / section …；适用 MSP430F6779 与 TI CCS v12.x / MSP430-GCC 9.3.1.11。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/错误码"
category: "硬件速查表"
platform: "msp430"
sheet_type: "错误码"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "MSP430F6xx / MSP430F6779 / TI CCS v12.x / MSP430-GCC 9.3.1.11"
sources:
  - "TI MSP430F673x Datasheet SLAS731E, Pin Functions / LCD / SD24 / ADC12"
  - "TI MSP430F5xx/6xx Family User's Guide SLAU208Q"
  - "TI MSP430F6638 Datasheet SLAS680（按型号核对修订版）"
  - "MSP430F6xx 官方 Errata / Troubleshooting 与工具错误码文档（2026-12 核验）"
---

# MSP430F6xx 错误码速查表：region 'rom' overflowed / section …（MSP430F6779）

> **适用型号/版本**：MSP430F6xx（代表型号：MSP430F6779）｜ **SDK/工具链**：TI CCS v12.x / MSP430-GCC 9.3.1.11 ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：MSP430F6779（MSP430F6xx）
- 芯片/内核：16-bit RISC 25 MHz（含 LCD 控制器与 SD24）
- 存储/SDK 版本：128–512 KB Flash / 8–32 KB RAM（按型号）；TI CCS v12.x / MSP430-GCC 9.3.1.11
- 文档版本：TI MSP430F673x Datasheet SLAS731E, Pin Functions / LCD / SD24 / ADC12
- 表型/平台组：错误码（msp430）
- 核验日期：2026-12-16

## 12 个核心要点

1. **region 'rom' overflowed / section .text will not fit**：可能原因：Flash/FRAM 容量超限或链接脚本不匹配；排查与修复：查看 `.map`/`msp430-elf-size`；裁剪代码/常量/库；G2 只有 16KB Flash/512B RAM；换大容量型号；确认链接脚本器件内存正确；边界/易误判：FR59 FRAM 容量与 Flash 烧录方式不同；不要忽略 RAM 使用，512B RAM 易栈溢出。
2. **SBW / JTAG 识别不到芯片** — 触发条件：TEST/RST 接反或缺失/复位电路电容大/上拉强/目标未上电；处理步骤：核对 TEST（SBWTDIO）与 RST/NMI（SBWTCK）；减少复位电容/上拉；目标独立供电并共地；降低调试速度（如果支持）；确认芯片型号；注意：不要把 SWDIO/SWCLK 接法套用到 MSP430；G2 仅 SBW；F5xx 支持 JTAG 或 SBW；先保留原始日志/错误码再修改。
3. **G2 上电程序不执行/端口初始化无效**：原因 WDT 默认开启/程序入口/复位电路/供电/代码链接地址/LED 极性；修复先停 WDT；用最小点灯例程验证；检查 3.3V 供电与复位电路；确认断点/烧录成功；查 LaunchPad LED 引脚（P1.0/P1.6 按板卡）；确认时钟默认设置；边界条件/易错：MSP430 复位后默认 MCLK/SMCLK 约 1MHz DCO；G2 LaunchPad LED/按键引脚按版本查 User Guide；若修复无效，回到供电、时钟、共地与接线四项复测。
4. **Flash 编程/擦除失败（F5xx 等）**：可能原因：未解锁/时钟分频/擦除中断/看门狗/地址错/电源；排查与修复：按用户指南顺序解锁 FCTL3、配置 FCTL2 时钟、擦除/写入；写期间关中断/看门狗；检查地址对齐与段范围；写后校验；边界/易误判：Flash 擦除时间长于 WDT 周期需处理；程序与中断向量存放于 Flash，写操作注意取指。
5. **I2C 通信失败/NACK** — 触发条件：地址错/上拉缺失/引脚映射/USCI 与 SPI 共用/时钟配置/总线挂死；处理步骤：确认 UCBx 引脚与上拉 4.7kΩ 到 3.3V；地址左移/右移差异；配置 USCI 为 I2C 模式（UCTR/UCMODE）；检查状态码/NACK 处理；总线恢复发 STOP；注意：G2 UCB0 可配置 SPI 或 I2C 但不能同时；F5xx eUSCI_B 配置寄存器和中断不同；先保留原始日志/错误码再修改。
6. **ADC 读数为 0/异常跳动**：原因模拟输入未使能 AE0/PxSEL/参考电压/采样时间/输入超范围/时钟；修复设置 ADC10AE0（G2）或端口模拟功能；配置参考（VCC/内部 1.5V/2.5V）；足够采样时间；输入 0–VCC 并加去耦；多次采样/校准；边界条件/易错：ADC10 首次转换需 25 周期稳定；F5xx ADC12 寄存器更多，注意采样定时与通道映射；若修复无效，回到供电、时钟、共地与接线四项复测。
7. **HardFault / 程序跑飞 / 启动失败**：可能原因：中断向量表/启动文件不匹配/栈溢出/未初始化 WDT/时钟故障/Flash 读取异常；排查与修复：确认链接脚本/启动文件与器件匹配；检查 `.stack` 大小与局部数组；停狗；检查 32.768k/晶振故障标志；用 GDB/mspdebug 单步复位向量；边界/易误判：G2/F5xx/FR59 向量表地址与中断数量不同；FRAM 器件需正确等待周期 FRCTL0。
8. **程序大小/优化后延时不准** — 触发条件：编译器优化/时钟频率/volatile 变量/空循环被优化；处理步骤：延时循环变量用 `volatile` 或使用定时器；按实际 MCLK/SMCLK 重算；查汇编/时钟配置；关键时序用硬件定时器；注意：默认 DCO 频率与校准值相关，不能假设固定 1MHz；优化等级 -O2 可能删除空循环；先保留原始日志/错误码再修改。
9. **msp430-elf-gcc: error: unrecognized command-line option / 找不到头文件**：原因 GCC 版本/器件头文件/环境变量/`-mmcu` 名称错；修复确认 `-mmcu=msp430g2553`/`msp430f5529`/`msp430fr5969` 名称正确；设置 `MSP430_GCC_INCLUDE_DIR`/`-I` 路径；使用 TI 提供的 GCC 包；边界条件/易错：TI MSP430-GCC 与系统 gcc 不同；器件名称大小写/后缀需查工具链支持列表；若修复无效，回到供电、时钟、共地与接线四项复测。
10. **芯片反复复位 / 不运行**：可能原因：看门狗默认开启未停（WDTCTL）/电源跌落/复位脚干扰/未初始化时钟/BSL 模式；排查与修复：启动代码先 `WDTCTL = WDTPW | WDTHOLD`；检查供电/去耦/复位电路；确认程序入口/中断向量地址；用 LED/示波器测复位线；确认未停在 BSL；边界/易误判：MSP430 上电默认 WDT 约 32ms 超时；不写停狗语句会无限复位；写 WDTCTL 必须带 0x5A00 密码。
11. **低功耗模式无法唤醒/电流仍很高** — 触发条件：唤醒中断未使能/时钟域关闭/引脚悬空或上拉/调试器连接/LED 耗电；处理步骤：确认唤醒源中断（GPIO/Timer/RTC）与时钟运行；配置 PxIES/PxIE 并清标志；未用引脚输出/上下拉；断开调试器与 LED；用 µA 表测电流；注意：LPM3/LPM4 关闭的时钟不同，UART 等需要 SMCLK 的外设在 LPM3 下停止；LPM4.5 唤醒方式特殊；先保留原始日志/错误码再修改。
12. **UART 乱码/收不到数据**：原因波特率（SMCLK/ACLK/BRW/MCTL）错/时钟未配置/引脚映射/电平；修复确认 SMCLK 频率与 UCAxBRW/MCTL 计算；核对 PxSEL 端口复用；TX/RX 交叉与共地；3.3V TTL；G2 USCI 与 F5xx eUSCI 寄存器不同；边界条件/易错：LaunchPad 虚拟串口需跳帽/驱动；时钟源不稳定/未起振会导致波特率偏差；芯片型号不同串口引脚不同；若修复无效，回到供电、时钟、共地与接线四项复测。

## 对照表

| 错误码/现象 | 可能原因 | 排查与修复 | 边界/易误判 |
| --- | --- | --- | --- |
| region 'rom' overflowed / section .text will not fit | Flash/FRAM 容量超限或链接脚本不匹配 | 查看 '.map'/'msp430-elf-size'；裁剪代码/常量/库；G2 只有 16KB Flash/512B RAM；换大容量型号；确认链接脚本器件内存正确 | FR59 FRAM 容量与 Flash 烧录方式不同；不要忽略 RAM 使用，512B RAM 易栈溢出 |
| SBW / JTAG 识别不到芯片 | TEST/RST 接反或缺失/复位电路电容大/上拉强/目标未上电 | 核对 TEST（SBWTDIO）与 RST/NMI（SBWTCK）；减少复位电容/上拉；目标独立供电并共地；降低调试速度（如果支持）；确认芯片型号 | 不要把 SWDIO/SWCLK 接法套用到 MSP430；G2 仅 SBW；F5xx 支持 JTAG 或 SBW |
| G2 上电程序不执行/端口初始化无效 | WDT 默认开启/程序入口/复位电路/供电/代码链接地址/LED 极性 | 先停 WDT；用最小点灯例程验证；检查 3.3V 供电与复位电路；确认断点/烧录成功；查 LaunchPad LED 引脚（P1.0/P1.6 按板卡）；确认时钟默认设置 | MSP430 复位后默认 MCLK/SMCLK 约 1MHz DCO；G2 LaunchPad LED/按键引脚按版本查 User Guide |
| Flash 编程/擦除失败（F5xx 等） | 未解锁/时钟分频/擦除中断/看门狗/地址错/电源 | 按用户指南顺序解锁 FCTL3、配置 FCTL2 时钟、擦除/写入；写期间关中断/看门狗；检查地址对齐与段范围；写后校验 | Flash 擦除时间长于 WDT 周期需处理；程序与中断向量存放于 Flash，写操作注意取指 |
| I2C 通信失败/NACK | 地址错/上拉缺失/引脚映射/USCI 与 SPI 共用/时钟配置/总线挂死 | 确认 UCBx 引脚与上拉 4.7kΩ 到 3.3V；地址左移/右移差异；配置 USCI 为 I2C 模式（UCTR/UCMODE）；检查状态码/NACK 处理；总线恢复发 STOP | G2 UCB0 可配置 SPI 或 I2C 但不能同时；F5xx eUSCI_B 配置寄存器和中断不同 |
| ADC 读数为 0/异常跳动 | 模拟输入未使能 AE0/PxSEL/参考电压/采样时间/输入超范围/时钟 | 设置 ADC10AE0（G2）或端口模拟功能；配置参考（VCC/内部 1.5V/2.5V）；足够采样时间；输入 0–VCC 并加去耦；多次采样/校准 | ADC10 首次转换需 25 周期稳定；F5xx ADC12 寄存器更多，注意采样定时与通道映射 |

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
    // 备注：region 'rom' overflowed / section …
}
#pragma vector = TIMER0_A0_VECTOR
__interrupt void timer_a_isr(void) { P1OUT ^= BIT0; }
```

## 使用与核验建议

本页聚焦 MSP430F6xx 的「region 'rom' overflowed / section …」：设计/调试阶段先核对数据手册对应章节与板卡原理图，保留 MSP430F6779 的调试与恢复入口；量产前对电气边界、错误码与命令版本做二次复核。

## 易错点与边界条件

- 易误判：FR59 FRAM 容量与 Flash 烧录方式不同；不要忽略 RAM 使用，512B RAM 易栈溢出。
- 边界条件：核对 TEST（SBWTDIO）与 RST/NMI（SBWTCK）；减少复位电容/上拉；目标独立供电并共地；降低调试速度（如果支持）；确认芯片型号。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 MSP430F6xx 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 MSP430F6xx 迁到 MSP430FR59xx 时：先核对目标平台 Pin Definitions/设备树中与「region 'rom' overflowed / section …」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「region 'rom' overflowed / section …」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

## 来源与口径

- TI MSP430F673x Datasheet SLAS731E, Pin Functions / LCD / SD24 / ADC12
- TI MSP430F5xx/6xx Family User's Guide SLAU208Q
- TI MSP430F6638 Datasheet SLAS680（按型号核对修订版）
- MSP430F6xx 官方 Errata / Troubleshooting 与工具错误码文档（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：错误码 / r01-msp430f6xx-error-001](./r01-msp430f6xx-error-001.md)

---

**上一篇**：[MSP430F6xx 错误码速查表：芯片反复复位 / 不运行（MSP430F6736](./r01-msp430f6xx-error-005.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[MSP430F6xx 错误码速查表：msp430-elf-gcc: error: unrecog](./r01-msp430f6xx-error-007.md)
