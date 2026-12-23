---
title: "MSP430FR59xx 移植/验证速查表：从 MSP430F5529 迁到 MSP430FR59xx：GPIO 与引脚映射（MSP430FR5969）"
description: "MSP430FR59xx 移植/验证速查表：从 MSP430F5529 迁到 MSP430FR59xx：GPIO 与引脚映射；适用 MSP430FR5969 与 TI CCS v12.x / MSP430-GCC 9.3.1.11 / Energia。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/移植/验证"
category: "硬件速查表"
platform: "msp430"
sheet_type: "移植/验证"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "MSP430FR59xx / MSP430FR5969 / TI CCS v12.x / MSP430-GCC 9.3.1.11 / Energia"
sources:
  - "TI MSP430FR5969 Datasheet SLAS704F, Pin Functions / FRAM / eUSCI / ADC12"
  - "TI MSP430FR58xx/59xx Family User's Guide SLAU367P"
  - "TI MSP-EXP430FR5969 LaunchPad User's Guide SLAU535"
  - "源/目标平台官方 Migration Guide、Datasheet、Reference Manual 与 SDK 文档（2026-12 核验）"
---

# MSP430FR59xx 移植/验证速查表：从 MSP430F5529 迁到 MSP430FR59xx：GPIO 与引脚映射（MSP430FR5969）

> **适用型号/版本**：MSP430FR59xx（代表型号：MSP430FR5969）｜ **SDK/工具链**：TI CCS v12.x / MSP430-GCC 9.3.1.11 / Energia ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：MSP430FR5969（MSP430FR59xx）
- 芯片/内核：16-bit RISC 16 MHz，FRAM 非易失存储
- 存储/SDK 版本：64 KB FRAM / 2 KB SRAM（FR5969）；256 KB FRAM / 8 KB SRAM（FR5994）；TI CCS v12.x / MSP430-GCC 9.3.1.11 / Energia
- 文档版本：TI MSP430FR5969 Datasheet SLAS704F, Pin Functions / FRAM / eUSCI / ADC12
- 表型/平台组：移植/验证（msp430）
- 核验日期：2026-12-16

## 12 个核心要点

1. **ADC/PWM/定时器精度**：源（MSP430F5529）MSP430F5529：1.8–3.6V 目标；GPIO 3.3V 逻辑；LaunchPad 40-pin 排针；目标（MSP430FR59xx）MSP430FR59xx：1.8–3.6V；GPIO 3.3V 逻辑；FRAM 写入无需擦除；迁移动作/验收：核对 ADC 位数/通道/参考电压/采样时间与 PWM 时钟/分辨率/极性；用已知电压/占空比和示波器测量验收；更新换算公式与校准。
2. **存储与配置迁移** — MSP430F5529 侧：MSP430F5529：128 KB Flash / 8 KB RAM（F5529）；MSP430FR59xx 侧：MSP430FR59xx：64 KB FRAM / 2 KB SRAM（FR5969）；256 KB FRAM / 8 KB SRAM（FR5994）；从 MSP430F5529 迁到 MSP430FR59xx 时执行并验收：迁移分区表/链接脚本/EEPROM/NVS/FRAM 布局；数据加版本号、CRC 与掉电保护；保留回滚/双备份。
3. **串口与总线引脚**：源（MSP430F5529）MSP430F5529：I2C P4.2（UCB1SDA）/P4.1（UCB1SCL），SPI P3.0（UCB0SIMO）/P3.2（UCB0CLK），UART P4.4（UCA1TXD）/P4.5（UCA1RXD）；目标（MSP430FR59xx）MSP430FR59xx：I2C P1.6（UCB0SDA）/P1.7（UCB0SCL），SPI P1.6（UCB0SIMO）/P2.0（UCB0CLK），UART P2.1（UCA0TXD）/P2.0（UCA0RXD）；迁移动作/验收：逐条总线先做回环/地址扫描验证；检查上拉 4.7kΩ、共地、3.3V 电平与引脚复用，确认无 strapping/Flash 占用冲突。
4. **安全/量产配置与回归归档** — MSP430F5529 侧：MSP430F5529：TI CCS v12.x / MSP430-GCC 9.3.1.11 / Energia 1.8.10E23；MSP430FR59xx 侧：MSP430FR59xx：TI CCS v12.x / MSP430-GCC 9.3.1.11 / Energia；从 MSP430F5529 迁到 MSP430FR59xx 时执行并验收：对比读保护/调试锁定/安全启动/密钥/熔丝配置差异，明确量产开放与锁定状态；归档迁移差异表、测试记录、固件版本与恢复说明。
5. **低功耗与唤醒**：源（MSP430F5529）MSP430F5529：1.8–3.6V 目标；GPIO 3.3V 逻辑；LaunchPad 40-pin 排针，按 SDK 低功耗模式配置；目标（MSP430FR59xx）MSP430FR59xx：1.8–3.6V；GPIO 3.3V 逻辑；FRAM 写入无需擦除，按 SDK 低功耗模式配置；迁移动作/验收：列出 Sleep/Stop/Standby 或 LPM/dormant/System OFF 的时钟域、内存保持与唤醒源差异；实测 µA 电流与唤醒时间。
6. **引脚复用表与原理图核对** — MSP430F5529 侧：MSP430F5529 引脚示例：P1.0–P1.7、P2.0–P2.7、P3.0–P3.7；MSP430FR59xx 侧：MSP430FR59xx 引脚示例：P1.0–P1.7、P2.0–P2.7、P3.0–P3.7；从 MSP430F5529 迁到 MSP430FR59xx 时执行并验收：在原理图/引脚分配表逐脚标注目标复用功能、默认电平、上下拉与占用外设；交叉检查 strapping/BOOT/Flash/调试脚；评审后再改板/焊接。
7. **回归验证与验收**：源（MSP430F5529）源平台基线：MSP430F5529；目标（MSP430FR59xx）目标平台：MSP430FR59xx；迁移动作/验收：按清单验收：点灯→串口→时钟→定时器→I2C/SPI/UART→ADC/PWM→DMA/低功耗→存储→OTA/恢复；每项给出可观测信号。
8. **外设寄存器模型** — MSP430F5529 侧：源外设示例：GPIO（PxDIR / PxOUT / PxIN / PxREN / PxDS / PxSEL / PxSEL2（按系列）/ PxIES / PxIE / PxIFG / PxIV）；时钟系统（G2）（DCOCTL / BCSCTL1 / BCSCTL2 / BCSCTL3；CALDCO_xMHZ / CALBC1_xMHZ）；MSP430FR59xx 侧：目标外设示例：GPIO（PxDIR / PxOUT / PxIN / PxREN / PxDS / PxSEL / PxSEL2（按系列）/ PxIES / PxIE / PxIFG / PxIV）；时钟系统（G2）（DCOCTL / BCSCTL1 / BCSCTL2 / BCSCTL3；CALDCO_xMHZ / CALBC1_xMHZ）；从 MSP430F5529 迁到 MSP430FR59xx 时执行并验收：用目标 HAL/LL 或 SDK 重建外设初始化；核对寄存器名/位域/时钟使能/复位值差异，不直接复制寄存器操作。
9. **DMA、缓存与内存**：源（MSP430F5529）MSP430F5529 内存/存储：128 KB Flash / 8 KB RAM（F5529）；目标（MSP430FR59xx）MSP430FR59xx 内存/存储：64 KB FRAM / 2 KB SRAM（FR5969）；256 KB FRAM / 8 KB SRAM（FR5994）；迁移动作/验收：核对 DMA 通道/请求映射、缓冲区对齐与可访问内存区域；有 Cache 的目标平台需 clean/invalidate；测量栈与堆余量。
10. **串口日志与可观测性** — MSP430F5529 侧：MSP430F5529：TI CCS v12.x / MSP430-GCC 9.3.1.11 / Energia 1.8.10E23；MSP430FR59xx 侧：MSP430FR59xx：TI CCS v12.x / MSP430-GCC 9.3.1.11 / Energia；从 MSP430F5529 迁到 MSP430FR59xx 时执行并验收：统一日志级别/时间戳/后端（UART/RTT/USB）；保留启动日志；HardFault/panic 输出回溯与复位原因。
11. **DMA 通道与缓存一致性**：源（MSP430F5529）MSP430F5529 存储/DMA：128 KB Flash / 8 KB RAM（F5529）；目标（MSP430FR59xx）MSP430FR59xx 存储/DMA：64 KB FRAM / 2 KB SRAM（FR5969）；256 KB FRAM / 8 KB SRAM（FR5994）；迁移动作/验收：核对 DMA 通道/请求/触发源、缓冲区地址对齐与可访问区域；有 Cache 的目标做 clean/invalidate；用轮询/中断结果对比 DMA 数据。
12. **UART/I2C/SPI 外设参数** — MSP430F5529 侧：MSP430F5529 外设示例：GPIO（PxDIR / PxOUT / PxIN / PxREN / PxDS / PxSEL / PxSEL2（按系列）/ PxIES / PxIE / PxIFG / PxIV）；时钟系统（G2）（DCOCTL / BCSCTL1 / BCSCTL2 / BCSCTL3；CALDCO_xMHZ / CALBC1_xMHZ）；MSP430FR59xx 侧：MSP430FR59xx 外设示例：GPIO（PxDIR / PxOUT / PxIN / PxREN / PxDS / PxSEL / PxSEL2（按系列）/ PxIES / PxIE / PxIFG / PxIV）；时钟系统（G2）（DCOCTL / BCSCTL1 / BCSCTL2 / BCSCTL3；CALDCO_xMHZ / CALBC1_xMHZ）；从 MSP430F5529 迁到 MSP430FR59xx 时执行并验收：逐项对照波特率/时钟源、I2C 地址与上拉、SPI CPOL/CPHA/位宽/片选、DMA/中断/FIFO 深度；先回环或扫描验证再挂真实模块。

## 对照表

| 迁移项 | 源平台：MSP430F5529 | 目标平台：MSP430FR59xx | 迁移动作/验收 |
| --- | --- | --- | --- |
| ADC/PWM/定时器精度 | MSP430F5529：1.8–3.6V 目标；GPIO 3.3V 逻辑；LaunchPad 40-pin 排针 | MSP430FR59xx：1.8–3.6V；GPIO 3.3V 逻辑；FRAM 写入无需擦除 | 核对 ADC 位数/通道/参考电压/采样时间与 PWM 时钟/分辨率/极性；用已知电压/占空比和示波器测量验收；更新换算公式与校准 |
| 存储与配置迁移 | MSP430F5529：128 KB Flash / 8 KB RAM（F5529） | MSP430FR59xx：64 KB FRAM / 2 KB SRAM（FR5969）；256 KB FRAM / 8 KB SRAM（FR5994） | 迁移分区表/链接脚本/EEPROM/NVS/FRAM 布局；数据加版本号、CRC 与掉电保护；保留回滚/双备份 |
| 串口与总线引脚 | MSP430F5529：I2C P4.2（UCB1SDA）/P4.1（UCB1SCL），SPI P3.0（UCB0SIMO）/P3.2（UCB0CLK），UART P4.4（UCA1TXD）/P4.5（UCA1RXD） | MSP430FR59xx：I2C P1.6（UCB0SDA）/P1.7（UCB0SCL），SPI P1.6（UCB0SIMO）/P2.0（UCB0CLK），UART P2.1（UCA0TXD）/P2.0（UCA0RXD） | 逐条总线先做回环/地址扫描验证；检查上拉 4.7kΩ、共地、3.3V 电平与引脚复用，确认无 strapping/Flash 占用冲突 |
| 安全/量产配置与回归归档 | MSP430F5529：TI CCS v12.x / MSP430-GCC 9.3.1.11 / Energia 1.8.10E23 | MSP430FR59xx：TI CCS v12.x / MSP430-GCC 9.3.1.11 / Energia | 对比读保护/调试锁定/安全启动/密钥/熔丝配置差异，明确量产开放与锁定状态；归档迁移差异表、测试记录、固件版本与恢复说明 |
| 低功耗与唤醒 | MSP430F5529：1.8–3.6V 目标；GPIO 3.3V 逻辑；LaunchPad 40-pin 排针，按 SDK 低功耗模式配置 | MSP430FR59xx：1.8–3.6V；GPIO 3.3V 逻辑；FRAM 写入无需擦除，按 SDK 低功耗模式配置 | 列出 Sleep/Stop/Standby 或 LPM/dormant/System OFF 的时钟域、内存保持与唤醒源差异；实测 µA 电流与唤醒时间 |
| 引脚复用表与原理图核对 | MSP430F5529 引脚示例：P1.0–P1.7、P2.0–P2.7、P3.0–P3.7 | MSP430FR59xx 引脚示例：P1.0–P1.7、P2.0–P2.7、P3.0–P3.7 | 在原理图/引脚分配表逐脚标注目标复用功能、默认电平、上下拉与占用外设；交叉检查 strapping/BOOT/Flash/调试脚；评审后再改板/焊接 |

## 命令 / 代码片段

```bash
# 目标平台 bring-up / 迁移验证命令：MSP430FR59xx
# 主题：从 MSP430F5529 迁到 MSP430FR59xx：GPIO 与引脚映射
# GCC 编译（MSP430-GCC 9.3.1.11）
msp430-elf-gcc -mmcu=msp430fr5969 -O2 -Wall -I$MSP430_GCC_INCLUDE_DIR main.c -o main.elf
# 生成 HEX（MSP430-GCC 9.3.1.11）
msp430-elf-objcopy -O ihex main.elf main.hex
# 查看大小（MSP430-GCC 9.3.1.11）
msp430-elf-size -A main.elf
# mspdebug 烧录（mspdebug 0.25 / TI MSP430 USB 驱动）
mspdebug tilib "prog main.hex"
```

## 使用与核验建议

把本表当作 MSP430FR59xx 的「从 MSP430F5529 迁到 MSP430FR59xx：GPIO 与引脚映射」检查单：硬件上先查 MSP430FR5969 的引脚复用/电平与去耦，软件上再核对时钟、初始化顺序与错误处理，最后用逻辑分析仪或示波器复测。

## 易错点与边界条件

- 易错点：**ADC/PWM/定时器精度**：源（MSP430F5529）MSP430F5529：1.8–3.6V 目标；GPIO 3.3V 逻辑；LaunchPad 40-pin 排针；目标（MSP430FR59xx）MSP430FR59xx：1.8–3.6V；GPIO 3.3V 逻辑；FRAM 写入无需擦除；迁移动作/验收：。
- 迁移边界：跨平台时先验证最小系统、时钟/电平/引脚复用与错误处理，再逐项搬外设；不要直接复制寄存器地址与位定义。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 MSP430FR59xx 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移步骤（从 MSP430F5529 迁到 MSP430FR59xx）

- 从 MSP430F5529 迁到 MSP430FR59xx 的步骤 1：冻结源工程与测试基线，备份源固件、配置、所有引脚/时钟/外设表与当前可复现构建命令。
- 从 MSP430F5529 迁到 MSP430FR59xx 的步骤 2：做目标平台最小系统 bring-up（供电、复位、时钟、调试/串口），先跑通点灯与串口日志。
- 从 MSP430F5529 迁到 MSP430FR59xx 的步骤 3：按迁移对照表逐项替换引脚复用、时钟树、GPIO/总线/中断/定时器/DMA 与存储驱动，每改一项立即上板验证。
- 从 MSP430F5529 迁到 MSP430FR59xx 的步骤 4：重跑外设与边界测试（满负载/低功耗/掉电/错误注入），对比源平台指标并记录差异。
- 从 MSP430F5529 迁到 MSP430FR59xx 的步骤 5：锁定工具链/固件版本与下载恢复路径，评审迁移清单后归档回归报告。

## 来源与口径

- TI MSP430FR5969 Datasheet SLAS704F, Pin Functions / FRAM / eUSCI / ADC12
- TI MSP430FR58xx/59xx Family User's Guide SLAU367P
- TI MSP-EXP430FR5969 LaunchPad User's Guide SLAU535
- 源/目标平台官方 Migration Guide、Datasheet、Reference Manual 与 SDK 文档（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：移植/验证 / r01-msp430fr59-porting-003](./r01-msp430fr59-porting-003.md)

---

**上一篇**：[MSP430FR59xx 引脚映射速查表：DMA / 低功耗（MSP430FR5969 · R0](./r01-msp430fr59-pinout-005.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[MSP430FR59xx 移植/验证速查表：从 MSP430F5529 迁到 MSP430FR5](./r01-msp430fr59-porting-002.md)
