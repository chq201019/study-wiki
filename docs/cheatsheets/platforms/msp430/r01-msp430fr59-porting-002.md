---
title: "MSP430FR59xx 移植/验证速查表：从 MSP430F5529 迁到 MSP430FR59xx：时钟与延时（MSP430FR5994）"
description: "MSP430FR59xx 移植/验证速查表：从 MSP430F5529 迁到 MSP430FR59xx：时钟与延时；适用 MSP430FR5994 与 TI CCS v12.x / MSP430-GCC 9.3.1.11 / Energia。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/移植/验证"
category: "硬件速查表"
platform: "msp430"
sheet_type: "移植/验证"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "MSP430FR59xx / MSP430FR5994 / TI CCS v12.x / MSP430-GCC 9.3.1.11 / Energia"
sources:
  - "TI MSP430FR5969 Datasheet SLAS704F, Pin Functions / FRAM / eUSCI / ADC12"
  - "TI MSP430FR58xx/59xx Family User's Guide SLAU367P"
  - "TI MSP-EXP430FR5969 LaunchPad User's Guide SLAU535"
  - "源/目标平台官方 Migration Guide、Datasheet、Reference Manual 与 SDK 文档（2026-12 核验）"
---

# MSP430FR59xx 移植/验证速查表：从 MSP430F5529 迁到 MSP430FR59xx：时钟与延时（MSP430FR5994）

> **适用型号/版本**：MSP430FR59xx（代表型号：MSP430FR5994）｜ **SDK/工具链**：TI CCS v12.x / MSP430-GCC 9.3.1.11 / Energia ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：MSP430FR5994（MSP430FR59xx）
- 芯片/内核：16-bit RISC 16 MHz，FRAM 非易失存储
- 存储/SDK 版本：64 KB FRAM / 2 KB SRAM（FR5969）；256 KB FRAM / 8 KB SRAM（FR5994）；TI CCS v12.x / MSP430-GCC 9.3.1.11 / Energia
- 文档版本：TI MSP430FR5969 Datasheet SLAS704F, Pin Functions / FRAM / eUSCI / ADC12
- 表型/平台组：移植/验证（msp430）
- 核验日期：2026-12-16

## 12 个核心要点

1. **UART/I2C/SPI 外设参数**：源（MSP430F5529）MSP430F5529 外设示例：GPIO（PxDIR / PxOUT / PxIN / PxREN / PxDS / PxSEL / PxSEL2（按系列）/ PxIES / PxIE / PxIFG / PxIV）；时钟系统（G2）（DCOCTL / BCSCTL1 / BCSCTL2 / BCSCTL3；CALDCO_xMHZ / CALBC1_xMHZ）；目标（MSP430FR59xx）MSP430FR59xx 外设示例：GPIO（PxDIR / PxOUT / PxIN / PxREN / PxDS / PxSEL / PxSEL2（按系列）/ PxIES / PxIE / PxIFG / PxIV）；时钟系统（G2）（DCOCTL / BCSCTL1 / BCSCTL2 / BCSCTL3；CALDCO_xMHZ / CALBC1_xMHZ）；迁移动作/验收：逐项对照波特率/时钟源、I2C 地址与上拉、SPI CPOL/CPHA/位宽/片选、DMA/中断/FIFO 深度；先回环或扫描验证再挂真实模块。
2. **电气与逻辑电平** — MSP430F5529 侧：MSP430F5529：1.8–3.6V 目标；GPIO 3.3V 逻辑；LaunchPad 40-pin 排针；MSP430FR59xx 侧：MSP430FR59xx：1.8–3.6V；GPIO 3.3V 逻辑；FRAM 写入无需擦除；从 MSP430F5529 迁到 MSP430FR59xx 时执行并验收：列出 3.3V/5V、5V 容忍（FT）、开漏/上下拉与最大驱动电流差异；需要时加电平转换/分压/驱动管并共地。
3. **错误码与诊断**：源（MSP430F5529）MSP430F5529 示例：mspdebug: could not open device / no FET / Failed to connect to target；目标（MSP430FR59xx）MSP430FR59xx 示例：mspdebug: could not open device / no FET / Failed to connect to target；迁移动作/验收：建立错误码/现象对照表与诊断命令；先查供电/时钟/复位/引脚复用，再查协议与上层应用。
4. **存储与配置迁移** — MSP430F5529 侧：MSP430F5529：128 KB Flash / 8 KB RAM（F5529）；MSP430FR59xx 侧：MSP430FR59xx：64 KB FRAM / 2 KB SRAM（FR5969）；256 KB FRAM / 8 KB SRAM（FR5994）；从 MSP430F5529 迁到 MSP430FR59xx 时执行并验收：迁移分区表/链接脚本/EEPROM/NVS/FRAM 布局；数据加版本号、CRC 与掉电保护；保留回滚/双备份。
5. **外设寄存器模型**：源（MSP430F5529）源外设示例：GPIO（PxDIR / PxOUT / PxIN / PxREN / PxDS / PxSEL / PxSEL2（按系列）/ PxIES / PxIE / PxIFG / PxIV）；时钟系统（G2）（DCOCTL / BCSCTL1 / BCSCTL2 / BCSCTL3；CALDCO_xMHZ / CALBC1_xMHZ）；目标（MSP430FR59xx）目标外设示例：GPIO（PxDIR / PxOUT / PxIN / PxREN / PxDS / PxSEL / PxSEL2（按系列）/ PxIES / PxIE / PxIFG / PxIV）；时钟系统（G2）（DCOCTL / BCSCTL1 / BCSCTL2 / BCSCTL3；CALDCO_xMHZ / CALBC1_xMHZ）；迁移动作/验收：用目标 HAL/LL 或 SDK 重建外设初始化；核对寄存器名/位域/时钟使能/复位值差异，不直接复制寄存器操作。
6. **时钟与主频** — MSP430F5529 侧：MSP430F5529：16-bit RISC 25 MHz，USB 2.0 Full-Speed；MSP430FR59xx 侧：MSP430FR59xx：16-bit RISC 16 MHz，FRAM 非易失存储；从 MSP430F5529 迁到 MSP430FR59xx 时执行并验收：按目标时钟树重配 PLL/分频/Flash latency；重算 UART 波特率、PWM 周期、定时器 tick 与软件延时。
7. **低功耗与唤醒**：源（MSP430F5529）MSP430F5529：1.8–3.6V 目标；GPIO 3.3V 逻辑；LaunchPad 40-pin 排针，按 SDK 低功耗模式配置；目标（MSP430FR59xx）MSP430FR59xx：1.8–3.6V；GPIO 3.3V 逻辑；FRAM 写入无需擦除，按 SDK 低功耗模式配置；迁移动作/验收：列出 Sleep/Stop/Standby 或 LPM/dormant/System OFF 的时钟域、内存保持与唤醒源差异；实测 µA 电流与唤醒时间。
8. **RTC/低功耗时钟** — MSP430F5529 侧：MSP430F5529：16-bit RISC 25 MHz，USB 2.0 Full-Speed；MSP430FR59xx 侧：MSP430FR59xx：16-bit RISC 16 MHz，FRAM 非易失存储；从 MSP430F5529 迁到 MSP430FR59xx 时执行并验收：迁移 32.768kHz/高速晶振负载电容与起振等待；核对 RTC 备份域/电池、日历格式、唤醒周期与时钟故障标志；实测睡眠电流与唤醒时间。
9. **量产与恢复路径**：源（MSP430F5529）源平台：MSP430F5529；目标（MSP430FR59xx）目标平台：MSP430FR59xx；迁移动作/验收：锁定量产工具/固件版本/签名/读保护/熔丝/APPROTECT/RDP 配置；演练擦除/救砖/恢复与产线测试夹具。
10. **DMA 通道与缓存一致性** — MSP430F5529 侧：MSP430F5529 存储/DMA：128 KB Flash / 8 KB RAM（F5529）；MSP430FR59xx 侧：MSP430FR59xx 存储/DMA：64 KB FRAM / 2 KB SRAM（FR5969）；256 KB FRAM / 8 KB SRAM（FR5994）；从 MSP430F5529 迁到 MSP430FR59xx 时执行并验收：核对 DMA 通道/请求/触发源、缓冲区地址对齐与可访问区域；有 Cache 的目标做 clean/invalidate；用轮询/中断结果对比 DMA 数据。
11. **串口日志与可观测性**：源（MSP430F5529）MSP430F5529：TI CCS v12.x / MSP430-GCC 9.3.1.11 / Energia 1.8.10E23；目标（MSP430FR59xx）MSP430FR59xx：TI CCS v12.x / MSP430-GCC 9.3.1.11 / Energia；迁移动作/验收：统一日志级别/时间戳/后端（UART/RTT/USB）；保留启动日志；HardFault/panic 输出回溯与复位原因。
12. **GPIO 与外设 API** — MSP430F5529 侧：Energia/Arduino：Energia/Arduino: pinMode(PIN, OUTPUT); digitalWrite(PIN, HIGH)；MSP430FR59xx 侧：Energia/Arduino：Energia/Arduino: pinMode(PIN, OUTPUT); digitalWrite(PIN, HIGH)；从 MSP430F5529 迁到 MSP430FR59xx 时执行并验收：先把 GPIO/UART/I2C/SPI 抽成板级接口，再逐项替换为 Energia/Arduino 实现；保留统一超时/错误码。

## 对照表

| 迁移项 | 源平台：MSP430F5529 | 目标平台：MSP430FR59xx | 迁移动作/验收 |
| --- | --- | --- | --- |
| UART/I2C/SPI 外设参数 | MSP430F5529 外设示例：GPIO（PxDIR / PxOUT / PxIN / PxREN / PxDS / PxSEL / PxSEL2（按系列）/ PxIES / PxIE / PxIFG / PxIV）；时钟系统（G2）（DCOCTL / BCSCTL1 / BCSCTL2 / BCSCTL3；CALDCO_xMHZ / CALBC1_xMHZ） | MSP430FR59xx 外设示例：GPIO（PxDIR / PxOUT / PxIN / PxREN / PxDS / PxSEL / PxSEL2（按系列）/ PxIES / PxIE / PxIFG / PxIV）；时钟系统（G2）（DCOCTL / BCSCTL1 / BCSCTL2 / BCSCTL3；CALDCO_xMHZ / CALBC1_xMHZ） | 逐项对照波特率/时钟源、I2C 地址与上拉、SPI CPOL/CPHA/位宽/片选、DMA/中断/FIFO 深度；先回环或扫描验证再挂真实模块 |
| 电气与逻辑电平 | MSP430F5529：1.8–3.6V 目标；GPIO 3.3V 逻辑；LaunchPad 40-pin 排针 | MSP430FR59xx：1.8–3.6V；GPIO 3.3V 逻辑；FRAM 写入无需擦除 | 列出 3.3V/5V、5V 容忍（FT）、开漏/上下拉与最大驱动电流差异；需要时加电平转换/分压/驱动管并共地 |
| 错误码与诊断 | MSP430F5529 示例：mspdebug: could not open device / no FET / Failed to connect to target | MSP430FR59xx 示例：mspdebug: could not open device / no FET / Failed to connect to target | 建立错误码/现象对照表与诊断命令；先查供电/时钟/复位/引脚复用，再查协议与上层应用 |
| 存储与配置迁移 | MSP430F5529：128 KB Flash / 8 KB RAM（F5529） | MSP430FR59xx：64 KB FRAM / 2 KB SRAM（FR5969）；256 KB FRAM / 8 KB SRAM（FR5994） | 迁移分区表/链接脚本/EEPROM/NVS/FRAM 布局；数据加版本号、CRC 与掉电保护；保留回滚/双备份 |
| 外设寄存器模型 | 源外设示例：GPIO（PxDIR / PxOUT / PxIN / PxREN / PxDS / PxSEL / PxSEL2（按系列）/ PxIES / PxIE / PxIFG / PxIV）；时钟系统（G2）（DCOCTL / BCSCTL1 / BCSCTL2 / BCSCTL3；CALDCO_xMHZ / CALBC1_xMHZ） | 目标外设示例：GPIO（PxDIR / PxOUT / PxIN / PxREN / PxDS / PxSEL / PxSEL2（按系列）/ PxIES / PxIE / PxIFG / PxIV）；时钟系统（G2）（DCOCTL / BCSCTL1 / BCSCTL2 / BCSCTL3；CALDCO_xMHZ / CALBC1_xMHZ） | 用目标 HAL/LL 或 SDK 重建外设初始化；核对寄存器名/位域/时钟使能/复位值差异，不直接复制寄存器操作 |
| 时钟与主频 | MSP430F5529：16-bit RISC 25 MHz，USB 2.0 Full-Speed | MSP430FR59xx：16-bit RISC 16 MHz，FRAM 非易失存储 | 按目标时钟树重配 PLL/分频/Flash latency；重算 UART 波特率、PWM 周期、定时器 tick 与软件延时 |

## 命令 / 代码片段

```bash
# 目标平台 bring-up / 迁移验证命令：MSP430FR59xx
# 主题：从 MSP430F5529 迁到 MSP430FR59xx：时钟与延时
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

在 MSP430FR5994 上落实「从 MSP430F5529 迁到 MSP430FR59xx：时钟与延时」时，建议先跑最小例程验证时钟与串口，再接入本表列出的外设/命令；遇到异常按「供电→时钟→复位/BOOT→引脚复用→电平→协议」顺序排除。

## 易错点与边界条件

- 易错点：**UART/I2C/SPI 外设参数**：源（MSP430F5529）MSP430F5529 外设示例：GPIO（PxDIR / PxOUT / PxIN / PxREN / PxDS / PxSEL / PxSEL2（按系列）/ PxIES / PxIE / PxIFG / PxIV）；时钟系统（G2）（DCOCT。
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

**上一篇**：[MSP430FR59xx 移植/验证速查表：从 MSP430F5529 迁到 MSP430FR5](./r01-msp430fr59-porting-001.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[MSP430FR59xx 移植/验证速查表：从 MSP430F6xx 迁到 MSP430FR59](./r01-msp430fr59-porting-003.md)
