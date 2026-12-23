---
title: "MSP430G2 LaunchPad 移植/验证速查表：从 MSP430G2 LaunchPad 迁到 MSP430F5529：ADC/PWM 模拟外设（MSP-EXP430G2ET (MSP430G2553)）"
description: "MSP430G2 LaunchPad 移植/验证速查表：从 MSP430G2 LaunchPad 迁到 MSP430F5529：ADC/PWM 模拟外设；适用 MSP-EXP430G2ET (MSP430G2553) 与 TI CCS v12.x / MSP430-GCC 9.3.1.11 / Energia 1.8.10E23。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/移植/验证"
category: "硬件速查表"
platform: "msp430"
sheet_type: "移植/验证"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "MSP430G2 LaunchPad / MSP-EXP430G2ET (MSP430G2553) / TI CCS v12.x / MSP430-GCC 9.3.1.11 / Energia 1.8.10E23"
sources:
  - "TI MSP430G2x53 Datasheet SLAS735J, Pin Functions / ADC10 / Timer_A / USCI"
  - "TI MSP430x2xx Family User's Guide SLAU144J, P1/P2 Registers & Clock System"
  - "TI MSP-EXP430G2ET LaunchPad User's Guide SLAU772"
  - "源/目标平台官方 Migration Guide、Datasheet、Reference Manual 与 SDK 文档（2026-12 核验）"
---

# MSP430G2 LaunchPad 移植/验证速查表：从 MSP430G2 LaunchPad 迁到 MSP430F5529：ADC/PWM 模拟外设（MSP-EXP430G2ET (MSP430G2553)）

> **适用型号/版本**：MSP430G2 LaunchPad（代表型号：MSP-EXP430G2ET (MSP430G2553)）｜ **SDK/工具链**：TI CCS v12.x / MSP430-GCC 9.3.1.11 / Energia 1.8.10E23 ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：MSP-EXP430G2ET (MSP430G2553)（MSP430G2 LaunchPad）
- 芯片/内核：16-bit RISC 16 MHz（MSP430G2553）
- 存储/SDK 版本：16 KB Flash / 512 B RAM（G2553）；8 KB / 256 B（G2452）；TI CCS v12.x / MSP430-GCC 9.3.1.11 / Energia 1.8.10E23
- 文档版本：TI MSP430G2x53 Datasheet SLAS735J, Pin Functions / ADC10 / Timer_A / USCI
- 表型/平台组：移植/验证（msp430）
- 核验日期：2026-12-16

## 12 个核心要点

1. **DMA、缓存与内存**：源（MSP430G2 LaunchPad）MSP430G2 LaunchPad 内存/存储：16 KB Flash / 512 B RAM（G2553）；8 KB / 256 B（G2452）；目标（MSP430F5529）MSP430F5529 内存/存储：128 KB Flash / 8 KB RAM（F5529）；迁移动作/验收：核对 DMA 通道/请求映射、缓冲区对齐与可访问内存区域；有 Cache 的目标平台需 clean/invalidate；测量栈与堆余量。
2. **RTC/低功耗时钟** — MSP430G2 LaunchPad 侧：MSP430G2 LaunchPad：16-bit RISC 16 MHz（MSP430G2553）；MSP430F5529 侧：MSP430F5529：16-bit RISC 25 MHz，USB 2.0 Full-Speed；从 MSP430G2 LaunchPad 迁到 MSP430F5529 时执行并验收：迁移 32.768kHz/高速晶振负载电容与起振等待；核对 RTC 备份域/电池、日历格式、唤醒周期与时钟故障标志；实测睡眠电流与唤醒时间。
3. **UART/I2C/SPI 外设参数**：源（MSP430G2 LaunchPad）MSP430G2 LaunchPad 外设示例：GPIO（PxDIR / PxOUT / PxIN / PxREN / PxDS / PxSEL / PxSEL2（按系列）/ PxIES / PxIE / PxIFG / PxIV）；时钟系统（G2）（DCOCTL / BCSCTL1 / BCSCTL2 / BCSCTL3；CALDCO_xMHZ / CALBC1_xMHZ）；目标（MSP430F5529）MSP430F5529 外设示例：GPIO（PxDIR / PxOUT / PxIN / PxREN / PxDS / PxSEL / PxSEL2（按系列）/ PxIES / PxIE / PxIFG / PxIV）；时钟系统（G2）（DCOCTL / BCSCTL1 / BCSCTL2 / BCSCTL3；CALDCO_xMHZ / CALBC1_xMHZ）；迁移动作/验收：逐项对照波特率/时钟源、I2C 地址与上拉、SPI CPOL/CPHA/位宽/片选、DMA/中断/FIFO 深度；先回环或扫描验证再挂真实模块。
4. **引脚/排针映射** — MSP430G2 LaunchPad 侧：源 MSP430G2 LaunchPad 代表引脚：P1.0、P1.1、P1.2；MSP430F5529 侧：目标 MSP430F5529 代表引脚：P1.0–P1.7、P2.0–P2.7、P3.0–P3.7；从 MSP430G2 LaunchPad 迁到 MSP430F5529 时执行并验收：建立逐脚映射表：电源/地/复位/BOOT/调试脚先锁定，再映射通用 IO；目标复用选择按数据手册 Pin Definitions 与 TI MSP430F5529 Datasheet SLAS590M, Pin Functions / USB / ADC12 / Timer_A 复核。
5. **串口与总线引脚**：源（MSP430G2 LaunchPad）MSP430G2 LaunchPad：I2C P1.7（USCI_B0 SDA）/P1.6（USCI_B0 SCL），SPI P1.7（UCB0SIMO）/P1.5（UCB0CLK），UART P1.2（UCA0TXD）/P1.1（UCA0RXD）；目标（MSP430F5529）MSP430F5529：I2C P4.2（UCB1SDA）/P4.1（UCB1SCL），SPI P3.0（UCB0SIMO）/P3.2（UCB0CLK），UART P4.4（UCA1TXD）/P4.5（UCA1RXD）；迁移动作/验收：逐条总线先做回环/地址扫描验证；检查上拉 4.7kΩ、共地、3.3V 电平与引脚复用，确认无 strapping/Flash 占用冲突。
6. **引脚复用表与原理图核对** — MSP430G2 LaunchPad 侧：MSP430G2 LaunchPad 引脚示例：P1.0、P1.1、P1.2；MSP430F5529 侧：MSP430F5529 引脚示例：P1.0–P1.7、P2.0–P2.7、P3.0–P3.7；从 MSP430G2 LaunchPad 迁到 MSP430F5529 时执行并验收：在原理图/引脚分配表逐脚标注目标复用功能、默认电平、上下拉与占用外设；交叉检查 strapping/BOOT/Flash/调试脚；评审后再改板/焊接。
7. **电气与逻辑电平**：源（MSP430G2 LaunchPad）MSP430G2 LaunchPad：1.8–3.6V（目标）；LaunchPad 5V USB 经稳压；GPIO 3.3V 逻辑；目标（MSP430F5529）MSP430F5529：1.8–3.6V 目标；GPIO 3.3V 逻辑；LaunchPad 40-pin 排针；迁移动作/验收：列出 3.3V/5V、5V 容忍（FT）、开漏/上下拉与最大驱动电流差异；需要时加电平转换/分压/驱动管并共地。
8. **安全/量产配置与回归归档** — MSP430G2 LaunchPad 侧：MSP430G2 LaunchPad：TI CCS v12.x / MSP430-GCC 9.3.1.11 / Energia 1.8.10E23；MSP430F5529 侧：MSP430F5529：TI CCS v12.x / MSP430-GCC 9.3.1.11 / Energia 1.8.10E23；从 MSP430G2 LaunchPad 迁到 MSP430F5529 时执行并验收：对比读保护/调试锁定/安全启动/密钥/熔丝配置差异，明确量产开放与锁定状态；归档迁移差异表、测试记录、固件版本与恢复说明。
9. **中断优先级与实时性**：源（MSP430G2 LaunchPad）MSP430G2 LaunchPad 中断/RTOS：TI CCS v12.x / MSP430-GCC 9.3.1.11 / Energia 1.8.10E23；目标（MSP430F5529）MSP430F5529 中断/RTOS：TI CCS v12.x / MSP430-GCC 9.3.1.11 / Energia 1.8.10E23；迁移动作/验收：重排中断优先级/向量表/分组；确认 ISR 时长与抖动；RTOS 下使用 FromISR/同步对象；测量最坏中断延迟与任务栈高水位。
10. **启动配置与下载** — MSP430G2 LaunchPad 侧：MSP430G2 LaunchPad 启动/调试：RST/NMI（SBW）、SBW: TEST + RST/NMI；MSP430F5529 侧：MSP430F5529 启动/调试：RST/NMI（SBW）、SBW: TEST + RST/NMI；从 MSP430G2 LaunchPad 迁到 MSP430F5529 时执行并验收：迁移 BOOT/strapping/BOOTSEL/BOOT0/复位按键与测试点；烧录前备份原固件并确认能进入恢复模式。
11. **回归验证与验收**：源（MSP430G2 LaunchPad）源平台基线：MSP430G2 LaunchPad；目标（MSP430F5529）目标平台：MSP430F5529；迁移动作/验收：按清单验收：点灯→串口→时钟→定时器→I2C/SPI/UART→ADC/PWM→DMA/低功耗→存储→OTA/恢复；每项给出可观测信号。
12. **低功耗与唤醒** — MSP430G2 LaunchPad 侧：MSP430G2 LaunchPad：1.8–3.6V（目标）；LaunchPad 5V USB 经稳压；GPIO 3.3V 逻辑，按 SDK 低功耗模式配置；MSP430F5529 侧：MSP430F5529：1.8–3.6V 目标；GPIO 3.3V 逻辑；LaunchPad 40-pin 排针，按 SDK 低功耗模式配置；从 MSP430G2 LaunchPad 迁到 MSP430F5529 时执行并验收：列出 Sleep/Stop/Standby 或 LPM/dormant/System OFF 的时钟域、内存保持与唤醒源差异；实测 µA 电流与唤醒时间。

## 对照表

| 迁移项 | 源平台：MSP430G2 LaunchPad | 目标平台：MSP430F5529 | 迁移动作/验收 |
| --- | --- | --- | --- |
| DMA、缓存与内存 | MSP430G2 LaunchPad 内存/存储：16 KB Flash / 512 B RAM（G2553）；8 KB / 256 B（G2452） | MSP430F5529 内存/存储：128 KB Flash / 8 KB RAM（F5529） | 核对 DMA 通道/请求映射、缓冲区对齐与可访问内存区域；有 Cache 的目标平台需 clean/invalidate；测量栈与堆余量 |
| RTC/低功耗时钟 | MSP430G2 LaunchPad：16-bit RISC 16 MHz（MSP430G2553） | MSP430F5529：16-bit RISC 25 MHz，USB 2.0 Full-Speed | 迁移 32.768kHz/高速晶振负载电容与起振等待；核对 RTC 备份域/电池、日历格式、唤醒周期与时钟故障标志；实测睡眠电流与唤醒时间 |
| UART/I2C/SPI 外设参数 | MSP430G2 LaunchPad 外设示例：GPIO（PxDIR / PxOUT / PxIN / PxREN / PxDS / PxSEL / PxSEL2（按系列）/ PxIES / PxIE / PxIFG / PxIV）；时钟系统（G2）（DCOCTL / BCSCTL1 / BCSCTL2 / BCSCTL3；CALDCO_xMHZ / CALBC1_xMHZ） | MSP430F5529 外设示例：GPIO（PxDIR / PxOUT / PxIN / PxREN / PxDS / PxSEL / PxSEL2（按系列）/ PxIES / PxIE / PxIFG / PxIV）；时钟系统（G2）（DCOCTL / BCSCTL1 / BCSCTL2 / BCSCTL3；CALDCO_xMHZ / CALBC1_xMHZ） | 逐项对照波特率/时钟源、I2C 地址与上拉、SPI CPOL/CPHA/位宽/片选、DMA/中断/FIFO 深度；先回环或扫描验证再挂真实模块 |
| 引脚/排针映射 | 源 MSP430G2 LaunchPad 代表引脚：P1.0、P1.1、P1.2 | 目标 MSP430F5529 代表引脚：P1.0–P1.7、P2.0–P2.7、P3.0–P3.7 | 建立逐脚映射表：电源/地/复位/BOOT/调试脚先锁定，再映射通用 IO；目标复用选择按数据手册 Pin Definitions 与 TI MSP430F5529 Datasheet SLAS590M, Pin Functions / USB / ADC12 / Timer_A 复核 |
| 串口与总线引脚 | MSP430G2 LaunchPad：I2C P1.7（USCI_B0 SDA）/P1.6（USCI_B0 SCL），SPI P1.7（UCB0SIMO）/P1.5（UCB0CLK），UART P1.2（UCA0TXD）/P1.1（UCA0RXD） | MSP430F5529：I2C P4.2（UCB1SDA）/P4.1（UCB1SCL），SPI P3.0（UCB0SIMO）/P3.2（UCB0CLK），UART P4.4（UCA1TXD）/P4.5（UCA1RXD） | 逐条总线先做回环/地址扫描验证；检查上拉 4.7kΩ、共地、3.3V 电平与引脚复用，确认无 strapping/Flash 占用冲突 |
| 引脚复用表与原理图核对 | MSP430G2 LaunchPad 引脚示例：P1.0、P1.1、P1.2 | MSP430F5529 引脚示例：P1.0–P1.7、P2.0–P2.7、P3.0–P3.7 | 在原理图/引脚分配表逐脚标注目标复用功能、默认电平、上下拉与占用外设；交叉检查 strapping/BOOT/Flash/调试脚；评审后再改板/焊接 |

## 命令 / 代码片段

```bash
# 目标平台 bring-up / 迁移验证命令：MSP430F5529
# 主题：从 MSP430G2 LaunchPad 迁到 MSP430F5529：ADC/PWM 模拟外设
# GCC 编译（MSP430-GCC 9.3.1.11）
msp430-elf-gcc -mmcu=msp430f5529 -O2 -Wall -I$MSP430_GCC_INCLUDE_DIR main.c -o main.elf
# 生成 HEX（MSP430-GCC 9.3.1.11）
msp430-elf-objcopy -O ihex main.elf main.hex
# 查看大小（MSP430-GCC 9.3.1.11）
msp430-elf-size -A main.elf
# mspdebug 烧录（mspdebug 0.25 / TI MSP430 USB 驱动）
mspdebug tilib "prog main.hex"
```

## 使用与核验建议

本表用于 MSP430G2 LaunchPad 的「从 MSP430G2 LaunchPad 迁到 MSP430F5529：ADC/PWM 模拟外设」核对：先确认供电/共地与 MSP-EXP430G2ET (MSP430G2553) 的默认引脚状态，再按 12 个要点逐项打勾；每改一项只引入一个变量并记录测量结果。

## 易错点与边界条件

- 易错点：**DMA、缓存与内存**：源（MSP430G2 LaunchPad）MSP430G2 LaunchPad 内存/存储：16 KB Flash / 512 B RAM（G2553）；8 KB / 256 B（G2452）；目标（MSP430F5529）MSP430F5529 内存/存储：128 KB Flash / 8。
- 迁移边界：跨平台时先验证最小系统、时钟/电平/引脚复用与错误处理，再逐项搬外设；不要直接复制寄存器地址与位定义。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 MSP430G2 LaunchPad 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移步骤（从 MSP430G2 LaunchPad 迁到 MSP430F5529）

- 从 MSP430G2 LaunchPad 迁到 MSP430F5529 的步骤 1：冻结源工程与测试基线，备份源固件、配置、所有引脚/时钟/外设表与当前可复现构建命令。
- 从 MSP430G2 LaunchPad 迁到 MSP430F5529 的步骤 2：做目标平台最小系统 bring-up（供电、复位、时钟、调试/串口），先跑通点灯与串口日志。
- 从 MSP430G2 LaunchPad 迁到 MSP430F5529 的步骤 3：按迁移对照表逐项替换引脚复用、时钟树、GPIO/总线/中断/定时器/DMA 与存储驱动，每改一项立即上板验证。
- 从 MSP430G2 LaunchPad 迁到 MSP430F5529 的步骤 4：重跑外设与边界测试（满负载/低功耗/掉电/错误注入），对比源平台指标并记录差异。
- 从 MSP430G2 LaunchPad 迁到 MSP430F5529 的步骤 5：锁定工具链/固件版本与下载恢复路径，评审迁移清单后归档回归报告。

## 来源与口径

- TI MSP430G2x53 Datasheet SLAS735J, Pin Functions / ADC10 / Timer_A / USCI
- TI MSP430x2xx Family User's Guide SLAU144J, P1/P2 Registers & Clock System
- TI MSP-EXP430G2ET LaunchPad User's Guide SLAU772
- 源/目标平台官方 Migration Guide、Datasheet、Reference Manual 与 SDK 文档（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：移植/验证 / r01-msp430g2-porting-004](./r01-msp430g2-porting-004.md)

---

**上一篇**：[MSP430G2 LaunchPad 移植/验证速查表：从 MSP430G2 LaunchPad](./r01-msp430g2-porting-004.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[MSP430G2 LaunchPad 工具链命令速查表：反汇编（MSP-EXP430G2ET (](./r01-msp430g2-toolchain-001.md)
