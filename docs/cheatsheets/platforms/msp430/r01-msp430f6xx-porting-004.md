---
title: "MSP430F6xx 移植/验证速查表：从 MSP430G2 LaunchPad 迁到 MSP430F5529：中断与定时器（MSP430F67791）"
description: "MSP430F6xx 移植/验证速查表：从 MSP430G2 LaunchPad 迁到 MSP430F5529：中断与定时器；适用 MSP430F67791 与 TI CCS v12.x / MSP430-GCC 9.3.1.11。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/移植/验证"
category: "硬件速查表"
platform: "msp430"
sheet_type: "移植/验证"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "MSP430F6xx / MSP430F67791 / TI CCS v12.x / MSP430-GCC 9.3.1.11"
sources:
  - "TI MSP430F673x Datasheet SLAS731E, Pin Functions / LCD / SD24 / ADC12"
  - "TI MSP430F5xx/6xx Family User's Guide SLAU208Q"
  - "TI MSP430F6638 Datasheet SLAS680（按型号核对修订版）"
  - "源/目标平台官方 Migration Guide、Datasheet、Reference Manual 与 SDK 文档（2026-12 核验）"
---

# MSP430F6xx 移植/验证速查表：从 MSP430G2 LaunchPad 迁到 MSP430F5529：中断与定时器（MSP430F67791）

> **适用型号/版本**：MSP430F6xx（代表型号：MSP430F67791）｜ **SDK/工具链**：TI CCS v12.x / MSP430-GCC 9.3.1.11 ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：MSP430F67791（MSP430F6xx）
- 芯片/内核：16-bit RISC 25 MHz（含 LCD 控制器与 SD24）
- 存储/SDK 版本：128–512 KB Flash / 8–32 KB RAM（按型号）；TI CCS v12.x / MSP430-GCC 9.3.1.11
- 文档版本：TI MSP430F673x Datasheet SLAS731E, Pin Functions / LCD / SD24 / ADC12
- 表型/平台组：移植/验证（msp430）
- 核验日期：2026-12-16

## 12 个核心要点

1. **RTC/低功耗时钟**：源（MSP430G2 LaunchPad）MSP430G2 LaunchPad：16-bit RISC 16 MHz（MSP430G2553）；目标（MSP430F5529）MSP430F5529：16-bit RISC 25 MHz，USB 2.0 Full-Speed；迁移动作/验收：迁移 32.768kHz/高速晶振负载电容与起振等待；核对 RTC 备份域/电池、日历格式、唤醒周期与时钟故障标志；实测睡眠电流与唤醒时间。
2. **DMA、缓存与内存** — MSP430G2 LaunchPad 侧：MSP430G2 LaunchPad 内存/存储：16 KB Flash / 512 B RAM（G2553）；8 KB / 256 B（G2452）；MSP430F5529 侧：MSP430F5529 内存/存储：128 KB Flash / 8 KB RAM（F5529）；从 MSP430G2 LaunchPad 迁到 MSP430F5529 时执行并验收：核对 DMA 通道/请求映射、缓冲区对齐与可访问内存区域；有 Cache 的目标平台需 clean/invalidate；测量栈与堆余量。
3. **错误码与诊断**：源（MSP430G2 LaunchPad）MSP430G2 LaunchPad 示例：mspdebug: could not open device / no FET / Failed to connect to target；目标（MSP430F5529）MSP430F5529 示例：mspdebug: could not open device / no FET / Failed to connect to target；迁移动作/验收：建立错误码/现象对照表与诊断命令；先查供电/时钟/复位/引脚复用，再查协议与上层应用。
4. **ADC/PWM/定时器精度** — MSP430G2 LaunchPad 侧：MSP430G2 LaunchPad：1.8–3.6V（目标）；LaunchPad 5V USB 经稳压；GPIO 3.3V 逻辑；MSP430F5529 侧：MSP430F5529：1.8–3.6V 目标；GPIO 3.3V 逻辑；LaunchPad 40-pin 排针；从 MSP430G2 LaunchPad 迁到 MSP430F5529 时执行并验收：核对 ADC 位数/通道/参考电压/采样时间与 PWM 时钟/分辨率/极性；用已知电压/占空比和示波器测量验收；更新换算公式与校准。
5. **低功耗与唤醒**：源（MSP430G2 LaunchPad）MSP430G2 LaunchPad：1.8–3.6V（目标）；LaunchPad 5V USB 经稳压；GPIO 3.3V 逻辑，按 SDK 低功耗模式配置；目标（MSP430F5529）MSP430F5529：1.8–3.6V 目标；GPIO 3.3V 逻辑；LaunchPad 40-pin 排针，按 SDK 低功耗模式配置；迁移动作/验收：列出 Sleep/Stop/Standby 或 LPM/dormant/System OFF 的时钟域、内存保持与唤醒源差异；实测 µA 电流与唤醒时间。
6. **串口与总线引脚** — MSP430G2 LaunchPad 侧：MSP430G2 LaunchPad：I2C P1.7（USCI_B0 SDA）/P1.6（USCI_B0 SCL），SPI P1.7（UCB0SIMO）/P1.5（UCB0CLK），UART P1.2（UCA0TXD）/P1.1（UCA0RXD）；MSP430F5529 侧：MSP430F5529：I2C P4.2（UCB1SDA）/P4.1（UCB1SCL），SPI P3.0（UCB0SIMO）/P3.2（UCB0CLK），UART P4.4（UCA1TXD）/P4.5（UCA1RXD）；从 MSP430G2 LaunchPad 迁到 MSP430F5529 时执行并验收：逐条总线先做回环/地址扫描验证；检查上拉 4.7kΩ、共地、3.3V 电平与引脚复用，确认无 strapping/Flash 占用冲突。
7. **时钟与主频**：源（MSP430G2 LaunchPad）MSP430G2 LaunchPad：16-bit RISC 16 MHz（MSP430G2553）；目标（MSP430F5529）MSP430F5529：16-bit RISC 25 MHz，USB 2.0 Full-Speed；迁移动作/验收：按目标时钟树重配 PLL/分频/Flash latency；重算 UART 波特率、PWM 周期、定时器 tick 与软件延时。
8. **外设寄存器模型** — MSP430G2 LaunchPad 侧：源外设示例：GPIO（PxDIR / PxOUT / PxIN / PxREN / PxDS / PxSEL / PxSEL2（按系列）/ PxIES / PxIE / PxIFG / PxIV）；时钟系统（G2）（DCOCTL / BCSCTL1 / BCSCTL2 / BCSCTL3；CALDCO_xMHZ / CALBC1_xMHZ）；MSP430F5529 侧：目标外设示例：GPIO（PxDIR / PxOUT / PxIN / PxREN / PxDS / PxSEL / PxSEL2（按系列）/ PxIES / PxIE / PxIFG / PxIV）；时钟系统（G2）（DCOCTL / BCSCTL1 / BCSCTL2 / BCSCTL3；CALDCO_xMHZ / CALBC1_xMHZ）；从 MSP430G2 LaunchPad 迁到 MSP430F5529 时执行并验收：用目标 HAL/LL 或 SDK 重建外设初始化；核对寄存器名/位域/时钟使能/复位值差异，不直接复制寄存器操作。
9. **回归验证与验收**：源（MSP430G2 LaunchPad）源平台基线：MSP430G2 LaunchPad；目标（MSP430F5529）目标平台：MSP430F5529；迁移动作/验收：按清单验收：点灯→串口→时钟→定时器→I2C/SPI/UART→ADC/PWM→DMA/低功耗→存储→OTA/恢复；每项给出可观测信号。
10. **启动配置与下载** — MSP430G2 LaunchPad 侧：MSP430G2 LaunchPad 启动/调试：RST/NMI（SBW）、SBW: TEST + RST/NMI；MSP430F5529 侧：MSP430F5529 启动/调试：RST/NMI（SBW）、SBW: TEST + RST/NMI；从 MSP430G2 LaunchPad 迁到 MSP430F5529 时执行并验收：迁移 BOOT/strapping/BOOTSEL/BOOT0/复位按键与测试点；烧录前备份原固件并确认能进入恢复模式。
11. **烧录与调试**：源（MSP430G2 LaunchPad）MSP430G2 LaunchPad：`msp430-elf-objcopy -O ihex main.elf main.hex`；目标（MSP430F5529）MSP430F5529：`msp430-elf-objcopy -O ihex main.elf main.hex`；迁移动作/验收：替换烧录器/调试探针/命令；确认目标供电、共地、SWD/ISP/UART 线序与驱动权限；保留恢复手段。
12. **电气与逻辑电平** — MSP430G2 LaunchPad 侧：MSP430G2 LaunchPad：1.8–3.6V（目标）；LaunchPad 5V USB 经稳压；GPIO 3.3V 逻辑；MSP430F5529 侧：MSP430F5529：1.8–3.6V 目标；GPIO 3.3V 逻辑；LaunchPad 40-pin 排针；从 MSP430G2 LaunchPad 迁到 MSP430F5529 时执行并验收：列出 3.3V/5V、5V 容忍（FT）、开漏/上下拉与最大驱动电流差异；需要时加电平转换/分压/驱动管并共地。

## 对照表

| 迁移项 | 源平台：MSP430G2 LaunchPad | 目标平台：MSP430F5529 | 迁移动作/验收 |
| --- | --- | --- | --- |
| RTC/低功耗时钟 | MSP430G2 LaunchPad：16-bit RISC 16 MHz（MSP430G2553） | MSP430F5529：16-bit RISC 25 MHz，USB 2.0 Full-Speed | 迁移 32.768kHz/高速晶振负载电容与起振等待；核对 RTC 备份域/电池、日历格式、唤醒周期与时钟故障标志；实测睡眠电流与唤醒时间 |
| DMA、缓存与内存 | MSP430G2 LaunchPad 内存/存储：16 KB Flash / 512 B RAM（G2553）；8 KB / 256 B（G2452） | MSP430F5529 内存/存储：128 KB Flash / 8 KB RAM（F5529） | 核对 DMA 通道/请求映射、缓冲区对齐与可访问内存区域；有 Cache 的目标平台需 clean/invalidate；测量栈与堆余量 |
| 错误码与诊断 | MSP430G2 LaunchPad 示例：mspdebug: could not open device / no FET / Failed to connect to target | MSP430F5529 示例：mspdebug: could not open device / no FET / Failed to connect to target | 建立错误码/现象对照表与诊断命令；先查供电/时钟/复位/引脚复用，再查协议与上层应用 |
| ADC/PWM/定时器精度 | MSP430G2 LaunchPad：1.8–3.6V（目标）；LaunchPad 5V USB 经稳压；GPIO 3.3V 逻辑 | MSP430F5529：1.8–3.6V 目标；GPIO 3.3V 逻辑；LaunchPad 40-pin 排针 | 核对 ADC 位数/通道/参考电压/采样时间与 PWM 时钟/分辨率/极性；用已知电压/占空比和示波器测量验收；更新换算公式与校准 |
| 低功耗与唤醒 | MSP430G2 LaunchPad：1.8–3.6V（目标）；LaunchPad 5V USB 经稳压；GPIO 3.3V 逻辑，按 SDK 低功耗模式配置 | MSP430F5529：1.8–3.6V 目标；GPIO 3.3V 逻辑；LaunchPad 40-pin 排针，按 SDK 低功耗模式配置 | 列出 Sleep/Stop/Standby 或 LPM/dormant/System OFF 的时钟域、内存保持与唤醒源差异；实测 µA 电流与唤醒时间 |
| 串口与总线引脚 | MSP430G2 LaunchPad：I2C P1.7（USCI_B0 SDA）/P1.6（USCI_B0 SCL），SPI P1.7（UCB0SIMO）/P1.5（UCB0CLK），UART P1.2（UCA0TXD）/P1.1（UCA0RXD） | MSP430F5529：I2C P4.2（UCB1SDA）/P4.1（UCB1SCL），SPI P3.0（UCB0SIMO）/P3.2（UCB0CLK），UART P4.4（UCA1TXD）/P4.5（UCA1RXD） | 逐条总线先做回环/地址扫描验证；检查上拉 4.7kΩ、共地、3.3V 电平与引脚复用，确认无 strapping/Flash 占用冲突 |

## 命令 / 代码片段

```bash
# 目标平台 bring-up / 迁移验证命令：MSP430F5529
# 主题：从 MSP430G2 LaunchPad 迁到 MSP430F5529：中断与定时器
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

在 MSP430F67791 上落实「从 MSP430G2 LaunchPad 迁到 MSP430F5529：中断与定时器」时，建议先跑最小例程验证时钟与串口，再接入本表列出的外设/命令；遇到异常按「供电→时钟→复位/BOOT→引脚复用→电平→协议」顺序排除。

## 易错点与边界条件

- 易错点：**RTC/低功耗时钟**：源（MSP430G2 LaunchPad）MSP430G2 LaunchPad：16-bit RISC 16 MHz（MSP430G2553）；目标（MSP430F5529）MSP430F5529：16-bit RISC 25 MHz，USB 2.0 Full-Speed；迁移动作/验收：迁。
- 迁移边界：跨平台时先验证最小系统、时钟/电平/引脚复用与错误处理，再逐项搬外设；不要直接复制寄存器地址与位定义。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 MSP430F6xx 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移步骤（从 MSP430G2 LaunchPad 迁到 MSP430F5529）

- 从 MSP430G2 LaunchPad 迁到 MSP430F5529 的步骤 1：冻结源工程与测试基线，备份源固件、配置、所有引脚/时钟/外设表与当前可复现构建命令。
- 从 MSP430G2 LaunchPad 迁到 MSP430F5529 的步骤 2：做目标平台最小系统 bring-up（供电、复位、时钟、调试/串口），先跑通点灯与串口日志。
- 从 MSP430G2 LaunchPad 迁到 MSP430F5529 的步骤 3：按迁移对照表逐项替换引脚复用、时钟树、GPIO/总线/中断/定时器/DMA 与存储驱动，每改一项立即上板验证。
- 从 MSP430G2 LaunchPad 迁到 MSP430F5529 的步骤 4：重跑外设与边界测试（满负载/低功耗/掉电/错误注入），对比源平台指标并记录差异。
- 从 MSP430G2 LaunchPad 迁到 MSP430F5529 的步骤 5：锁定工具链/固件版本与下载恢复路径，评审迁移清单后归档回归报告。

## 来源与口径

- TI MSP430F673x Datasheet SLAS731E, Pin Functions / LCD / SD24 / ADC12
- TI MSP430F5xx/6xx Family User's Guide SLAU208Q
- TI MSP430F6638 Datasheet SLAS680（按型号核对修订版）
- 源/目标平台官方 Migration Guide、Datasheet、Reference Manual 与 SDK 文档（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：移植/验证 / r01-msp430f6xx-porting-002](./r01-msp430f6xx-porting-002.md)

---

**上一篇**：[MSP430F6xx 移植/验证速查表：从 MSP430F6xx 迁到 MSP430FR59xx](./r01-msp430f6xx-porting-003.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[MSP430F6xx 移植/验证速查表：从 MSP430F6xx 迁到 MSP430FR59xx](./r01-msp430f6xx-porting-005.md)
