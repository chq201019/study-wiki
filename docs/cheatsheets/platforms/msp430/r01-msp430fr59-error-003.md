---
title: "MSP430FR59xx 错误码速查表：Device locked / Security fuse / BS…（MSP-EXP430FR5969 LaunchPad）"
description: "MSP430FR59xx 错误码速查表：Device locked / Security fuse / BS…；适用 MSP-EXP430FR5969 LaunchPad 与 TI CCS v12.x / MSP430-GCC 9.3.1.11 / Energia。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/错误码"
category: "硬件速查表"
platform: "msp430"
sheet_type: "错误码"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "MSP430FR59xx / MSP-EXP430FR5969 LaunchPad / TI CCS v12.x / MSP430-GCC 9.3.1.11 / Energia"
sources:
  - "TI MSP430FR5969 Datasheet SLAS704F, Pin Functions / FRAM / eUSCI / ADC12"
  - "TI MSP430FR58xx/59xx Family User's Guide SLAU367P"
  - "TI MSP-EXP430FR5969 LaunchPad User's Guide SLAU535"
  - "MSP430FR59xx 官方 Errata / Troubleshooting 与工具错误码文档（2026-12 核验）"
---

# MSP430FR59xx 错误码速查表：Device locked / Security fuse / BS…（MSP-EXP430FR5969 LaunchPad）

> **适用型号/版本**：MSP430FR59xx（代表型号：MSP-EXP430FR5969 LaunchPad）｜ **SDK/工具链**：TI CCS v12.x / MSP430-GCC 9.3.1.11 / Energia ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：MSP-EXP430FR5969 LaunchPad（MSP430FR59xx）
- 芯片/内核：16-bit RISC 16 MHz，FRAM 非易失存储
- 存储/SDK 版本：64 KB FRAM / 2 KB SRAM（FR5969）；256 KB FRAM / 8 KB SRAM（FR5994）；TI CCS v12.x / MSP430-GCC 9.3.1.11 / Energia
- 文档版本：TI MSP430FR5969 Datasheet SLAS704F, Pin Functions / FRAM / eUSCI / ADC12
- 表型/平台组：错误码（msp430）
- 核验日期：2026-12-16

## 12 个核心要点

1. **Device locked / Security fuse / BSL required**：可能原因：JTAG/SBW 被锁（SBW 禁用/安全熔丝/BSL 模式）/引脚被配置；排查与修复：尝试 BSL 恢复（需要 RST/TEST 时序与 UART）；检查复位引脚是否被固件配成 GPIO/电容过大；请用 LaunchPad 例程验证；必要时用 MSP-FET/BSL 工具；边界/易误判：F5xx 复位脚被配置为 NMI/GPIO 或 JTAG 锁可能导致调试器无法连接；G2 可用 BSL。
2. **低功耗模式无法唤醒/电流仍很高** — 触发条件：唤醒中断未使能/时钟域关闭/引脚悬空或上拉/调试器连接/LED 耗电；处理步骤：确认唤醒源中断（GPIO/Timer/RTC）与时钟运行；配置 PxIES/PxIE 并清标志；未用引脚输出/上下拉；断开调试器与 LED；用 µA 表测电流；注意：LPM3/LPM4 关闭的时钟不同，UART 等需要 SMCLK 的外设在 LPM3 下停止；LPM4.5 唤醒方式特殊；先保留原始日志/错误码再修改。
3. **芯片反复复位 / 不运行**：原因看门狗默认开启未停（WDTCTL）/电源跌落/复位脚干扰/未初始化时钟/BSL 模式；修复启动代码先 `WDTCTL = WDTPW | WDTHOLD`；检查供电/去耦/复位电路；确认程序入口/中断向量地址；用 LED/示波器测复位线；确认未停在 BSL；边界条件/易错：MSP430 上电默认 WDT 约 32ms 超时；不写停狗语句会无限复位；写 WDTCTL 必须带 0x5A00 密码；若修复无效，回到供电、时钟、共地与接线四项复测。
4. **Flash 编程/擦除失败（F5xx 等）**：可能原因：未解锁/时钟分频/擦除中断/看门狗/地址错/电源；排查与修复：按用户指南顺序解锁 FCTL3、配置 FCTL2 时钟、擦除/写入；写期间关中断/看门狗；检查地址对齐与段范围；写后校验；边界/易误判：Flash 擦除时间长于 WDT 周期需处理；程序与中断向量存放于 Flash，写操作注意取指。
5. **看门狗复位循环** — 触发条件：WDTCTL 写错（缺密码）/未停狗/喂狗超时/低功耗下继续计数/调试暂停；处理步骤：所有 WDTCTL 写操作带 `WDTPW | ...`；上电尽早停狗或配置合适周期；喂狗及时；调试时配置 WDT 冻结/注意超时；检查复位源 SYSRSTIV；注意：写 WDTCTL 密码不对立即触发 PUC；默认 WDT 时钟约 32ms 级，初始化太慢就复位；先保留原始日志/错误码再修改。
6. **程序大小/优化后延时不准**：原因编译器优化/时钟频率/volatile 变量/空循环被优化；修复延时循环变量用 `volatile` 或使用定时器；按实际 MCLK/SMCLK 重算；查汇编/时钟配置；关键时序用硬件定时器；边界条件/易错：默认 DCO 频率与校准值相关，不能假设固定 1MHz；优化等级 -O2 可能删除空循环；若修复无效，回到供电、时钟、共地与接线四项复测。
7. **G2 上电程序不执行/端口初始化无效**：可能原因：WDT 默认开启/程序入口/复位电路/供电/代码链接地址/LED 极性；排查与修复：先停 WDT；用最小点灯例程验证；检查 3.3V 供电与复位电路；确认断点/烧录成功；查 LaunchPad LED 引脚（P1.0/P1.6 按板卡）；确认时钟默认设置；边界/易误判：MSP430 复位后默认 MCLK/SMCLK 约 1MHz DCO；G2 LaunchPad LED/按键引脚按版本查 User Guide。
8. **msp430-elf-gcc: error: unrecognized command-line option / 找不到头文件** — 触发条件：GCC 版本/器件头文件/环境变量/`-mmcu` 名称错；处理步骤：确认 `-mmcu=msp430g2553`/`msp430f5529`/`msp430fr5969` 名称正确；设置 `MSP430_GCC_INCLUDE_DIR`/`-I` 路径；使用 TI 提供的 GCC 包；注意：TI MSP430-GCC 与系统 gcc 不同；器件名称大小写/后缀需查工具链支持列表；先保留原始日志/错误码再修改。
9. **region 'rom' overflowed / section .text will not fit**：原因 Flash/FRAM 容量超限或链接脚本不匹配；修复查看 `.map`/`msp430-elf-size`；裁剪代码/常量/库；G2 只有 16KB Flash/512B RAM；换大容量型号；确认链接脚本器件内存正确；边界条件/易错：FR59 FRAM 容量与 Flash 烧录方式不同；不要忽略 RAM 使用，512B RAM 易栈溢出；若修复无效，回到供电、时钟、共地与接线四项复测。
10. **FRAM 写入失败/数据丢失/复位（FR59xx）**：可能原因：FRCTL0 等待周期未配置/MPU 保护/写入期间掉电/代码在 FRAM 中写入冲突；排查与修复：按数据手册配置 FRCTL0.FRWTH（等待周期）；检查 MPU 边界；写入时禁止/处理中断与看门狗；数据加校验/双备份；确保供电稳定；边界/易误判：FRAM 掉电保护与写入时序；MPU 越界访问会触发复位；不要在高频下零等待写 FRAM。
11. **CCS 调试器连接失败/固件更新** — 触发条件：CCS 版本/调试器固件/驱动/USB/目标供电/workspace 配置；处理步骤：更新 CCS/调试器固件（蓝板 eZ-FET 可能需要）；检查 USB 驱动；选对目标器件/连接类型；Linux udev 规则；重启 CCS/换 USB口；使用命令行 mspdebug 验证；注意：CCS 对旧 LaunchPad 固件版本有要求；Windows 驱动/杀毒软件有时阻塞；目标板单独供电可能反灌；先保留原始日志/错误码再修改。
12. **UART 乱码/收不到数据**：原因波特率（SMCLK/ACLK/BRW/MCTL）错/时钟未配置/引脚映射/电平；修复确认 SMCLK 频率与 UCAxBRW/MCTL 计算；核对 PxSEL 端口复用；TX/RX 交叉与共地；3.3V TTL；G2 USCI 与 F5xx eUSCI 寄存器不同；边界条件/易错：LaunchPad 虚拟串口需跳帽/驱动；时钟源不稳定/未起振会导致波特率偏差；芯片型号不同串口引脚不同；若修复无效，回到供电、时钟、共地与接线四项复测。

## 对照表

| 错误码/现象 | 可能原因 | 排查与修复 | 边界/易误判 |
| --- | --- | --- | --- |
| Device locked / Security fuse / BSL required | JTAG/SBW 被锁（SBW 禁用/安全熔丝/BSL 模式）/引脚被配置 | 尝试 BSL 恢复（需要 RST/TEST 时序与 UART）；检查复位引脚是否被固件配成 GPIO/电容过大；请用 LaunchPad 例程验证；必要时用 MSP-FET/BSL 工具 | F5xx 复位脚被配置为 NMI/GPIO 或 JTAG 锁可能导致调试器无法连接；G2 可用 BSL |
| 低功耗模式无法唤醒/电流仍很高 | 唤醒中断未使能/时钟域关闭/引脚悬空或上拉/调试器连接/LED 耗电 | 确认唤醒源中断（GPIO/Timer/RTC）与时钟运行；配置 PxIES/PxIE 并清标志；未用引脚输出/上下拉；断开调试器与 LED；用 µA 表测电流 | LPM3/LPM4 关闭的时钟不同，UART 等需要 SMCLK 的外设在 LPM3 下停止；LPM4.5 唤醒方式特殊 |
| 芯片反复复位 / 不运行 | 看门狗默认开启未停（WDTCTL）/电源跌落/复位脚干扰/未初始化时钟/BSL 模式 | 启动代码先 'WDTCTL = WDTPW \| WDTHOLD'；检查供电/去耦/复位电路；确认程序入口/中断向量地址；用 LED/示波器测复位线；确认未停在 BSL | MSP430 上电默认 WDT 约 32ms 超时；不写停狗语句会无限复位；写 WDTCTL 必须带 0x5A00 密码 |
| Flash 编程/擦除失败（F5xx 等） | 未解锁/时钟分频/擦除中断/看门狗/地址错/电源 | 按用户指南顺序解锁 FCTL3、配置 FCTL2 时钟、擦除/写入；写期间关中断/看门狗；检查地址对齐与段范围；写后校验 | Flash 擦除时间长于 WDT 周期需处理；程序与中断向量存放于 Flash，写操作注意取指 |
| 看门狗复位循环 | WDTCTL 写错（缺密码）/未停狗/喂狗超时/低功耗下继续计数/调试暂停 | 所有 WDTCTL 写操作带 'WDTPW \| ...'；上电尽早停狗或配置合适周期；喂狗及时；调试时配置 WDT 冻结/注意超时；检查复位源 SYSRSTIV | 写 WDTCTL 密码不对立即触发 PUC；默认 WDT 时钟约 32ms 级，初始化太慢就复位 |
| 程序大小/优化后延时不准 | 编译器优化/时钟频率/volatile 变量/空循环被优化 | 延时循环变量用 'volatile' 或使用定时器；按实际 MCLK/SMCLK 重算；查汇编/时钟配置；关键时序用硬件定时器 | 默认 DCO 频率与校准值相关，不能假设固定 1MHz；优化等级 -O2 可能删除空循环 |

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
    // 备注：Device locked / Security fuse / BS…
}
#pragma vector = TIMER0_A0_VECTOR
__interrupt void timer_a_isr(void) { P1OUT ^= BIT0; }
```

## 使用与核验建议

在 MSP-EXP430FR5969 LaunchPad 上落实「Device locked / Security fuse / BS…」时，建议先跑最小例程验证时钟与串口，再接入本表列出的外设/命令；遇到异常按「供电→时钟→复位/BOOT→引脚复用→电平→协议」顺序排除。

## 易错点与边界条件

- 易误判：F5xx 复位脚被配置为 NMI/GPIO 或 JTAG 锁可能导致调试器无法连接；G2 可用 BSL。
- 边界条件：确认唤醒源中断（GPIO/Timer/RTC）与时钟运行；配置 PxIES/PxIE 并清标志；未用引脚输出/上下拉；断开调试器与 LED；用 µA 表测电流。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 MSP430FR59xx 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 MSP430G2 LaunchPad 迁到 STM32L0 时：先核对目标平台 Pin Definitions/设备树中与「Device locked / Security fuse / BS…」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「Device locked / Security fuse / BS…」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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

**上一篇**：[MSP430FR59xx 错误码速查表：region 'rom' overflowed / se](./r01-msp430fr59-error-002.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[MSP430FR59xx 外设/寄存器速查表：WDT / 复位（MSP430FR5969 · R](./r01-msp430fr59-periph-001.md)
