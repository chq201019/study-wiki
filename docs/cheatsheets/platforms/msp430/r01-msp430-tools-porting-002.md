---
title: "MSP430 工具与低功耗移植/验证速查表：从 MSP430F5529 迁到 MSP430FR59xx：时钟与延时（MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad）"
description: "MSP430 工具与低功耗移植/验证速查表：从 MSP430F5529 迁到 MSP430FR59xx：时钟与延时；适用 MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad 与 TI CCS v12.x / MSP430-GCC 9.3.1.11 / mspdebug 0.25 / MSP430Flasher 1.3。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/移植/验证"
category: "硬件速查表"
platform: "msp430"
sheet_type: "移植/验证"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "MSP430 工具与低功耗 / MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad / TI CCS v12.x / MSP430-GCC 9.3.1.11 / mspdebug 0.25 / MSP430Flasher 1.3"
sources:
  - "TI MSP430 Hardware Tools User's Guide SLAU278AF"
  - "TI MSP430x2xx / F5xx / FR58xx User's Guides（SLAU144J / SLAU208Q / SLAU367P）"
  - "TI MSP430-GCC 9.3.1.11 & mspdebug 0.25 Documentation"
  - "源/目标平台官方 Migration Guide、Datasheet、Reference Manual 与 SDK 文档（2026-12 核验）"
---

# MSP430 工具与低功耗移植/验证速查表：从 MSP430F5529 迁到 MSP430FR59xx：时钟与延时（MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad）

> **适用型号/版本**：MSP430 工具与低功耗（代表型号：MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad）｜ **SDK/工具链**：TI CCS v12.x / MSP430-GCC 9.3.1.11 / mspdebug 0.25 / MSP430Flasher 1.3 ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad（MSP430 工具与低功耗）
- 芯片/内核：16-bit RISC 低功耗架构（统一 CCS/GCC + SBW 调试）
- 存储/SDK 版本：按目标型号（Flash/FRAM 与 RAM 不同）；TI CCS v12.x / MSP430-GCC 9.3.1.11 / mspdebug 0.25 / MSP430Flasher 1.3
- 文档版本：TI MSP430 Hardware Tools User's Guide SLAU278AF
- 表型/平台组：移植/验证（msp430）
- 核验日期：2026-12-16

## 12 个核心要点

1. **引脚复用表与原理图核对**：源（MSP430F5529）MSP430F5529 引脚示例：P1.0–P1.7、P2.0–P2.7、P3.0–P3.7；目标（MSP430FR59xx）MSP430FR59xx 引脚示例：P1.0–P1.7、P2.0–P2.7、P3.0–P3.7；迁移动作/验收：在原理图/引脚分配表逐脚标注目标复用功能、默认电平、上下拉与占用外设；交叉检查 strapping/BOOT/Flash/调试脚；评审后再改板/焊接。
2. **DMA 通道与缓存一致性** — MSP430F5529 侧：MSP430F5529 存储/DMA：128 KB Flash / 8 KB RAM（F5529）；MSP430FR59xx 侧：MSP430FR59xx 存储/DMA：64 KB FRAM / 2 KB SRAM（FR5969）；256 KB FRAM / 8 KB SRAM（FR5994）；从 MSP430F5529 迁到 MSP430FR59xx 时执行并验收：核对 DMA 通道/请求/触发源、缓冲区地址对齐与可访问区域；有 Cache 的目标做 clean/invalidate；用轮询/中断结果对比 DMA 数据。
3. **错误码与诊断**：源（MSP430F5529）MSP430F5529 示例：mspdebug: could not open device / no FET / Failed to connect to target；目标（MSP430FR59xx）MSP430FR59xx 示例：mspdebug: could not open device / no FET / Failed to connect to target；迁移动作/验收：建立错误码/现象对照表与诊断命令；先查供电/时钟/复位/引脚复用，再查协议与上层应用。
4. **引脚/排针映射** — MSP430F5529 侧：源 MSP430F5529 代表引脚：P1.0–P1.7、P2.0–P2.7、P3.0–P3.7；MSP430FR59xx 侧：目标 MSP430FR59xx 代表引脚：P1.0–P1.7、P2.0–P2.7、P3.0–P3.7；从 MSP430F5529 迁到 MSP430FR59xx 时执行并验收：建立逐脚映射表：电源/地/复位/BOOT/调试脚先锁定，再映射通用 IO；目标复用选择按数据手册 Pin Definitions 与 TI MSP430FR5969 Datasheet SLAS704F, Pin Functions / FRAM / eUSCI / ADC12 复核。
5. **启动配置与下载**：源（MSP430F5529）MSP430F5529 启动/调试：RST/NMI（SBW）、SBW: TEST + RST/NMI；目标（MSP430FR59xx）MSP430FR59xx 启动/调试：RST/NMI（SBW）、SBW: TEST + RST/NMI；迁移动作/验收：迁移 BOOT/strapping/BOOTSEL/BOOT0/复位按键与测试点；烧录前备份原固件并确认能进入恢复模式。
6. **中断优先级与实时性** — MSP430F5529 侧：MSP430F5529 中断/RTOS：TI CCS v12.x / MSP430-GCC 9.3.1.11 / Energia 1.8.10E23；MSP430FR59xx 侧：MSP430FR59xx 中断/RTOS：TI CCS v12.x / MSP430-GCC 9.3.1.11 / Energia；从 MSP430F5529 迁到 MSP430FR59xx 时执行并验收：重排中断优先级/向量表/分组；确认 ISR 时长与抖动；RTOS 下使用 FromISR/同步对象；测量最坏中断延迟与任务栈高水位。
7. **串口与总线引脚**：源（MSP430F5529）MSP430F5529：I2C P4.2（UCB1SDA）/P4.1（UCB1SCL），SPI P3.0（UCB0SIMO）/P3.2（UCB0CLK），UART P4.4（UCA1TXD）/P4.5（UCA1RXD）；目标（MSP430FR59xx）MSP430FR59xx：I2C P1.6（UCB0SDA）/P1.7（UCB0SCL），SPI P1.6（UCB0SIMO）/P2.0（UCB0CLK），UART P2.1（UCA0TXD）/P2.0（UCA0RXD）；迁移动作/验收：逐条总线先做回环/地址扫描验证；检查上拉 4.7kΩ、共地、3.3V 电平与引脚复用，确认无 strapping/Flash 占用冲突。
8. **GPIO 上电默认态与输出驱动** — MSP430F5529 侧：MSP430F5529 上电默认：1.8–3.6V 目标；GPIO 3.3V 逻辑；LaunchPad 40-pin 排针；输出能力见数据手册；MSP430FR59xx 侧：MSP430FR59xx 上电默认：1.8–3.6V；GPIO 3.3V 逻辑；FRAM 写入无需擦除；输出能力见数据手册；从 MSP430F5529 迁到 MSP430FR59xx 时执行并验收：列出复位后默认方向/电平、上下拉、驱动电流与 5V 容忍；外接继电器/MOSFET 加默认下拉防误动作；必要时加缓冲/电平转换。
9. **存储与配置迁移**：源（MSP430F5529）MSP430F5529：128 KB Flash / 8 KB RAM（F5529）；目标（MSP430FR59xx）MSP430FR59xx：64 KB FRAM / 2 KB SRAM（FR5969）；256 KB FRAM / 8 KB SRAM（FR5994）；迁移动作/验收：迁移分区表/链接脚本/EEPROM/NVS/FRAM 布局；数据加版本号、CRC 与掉电保护；保留回滚/双备份。
10. **串口日志与可观测性** — MSP430F5529 侧：MSP430F5529：TI CCS v12.x / MSP430-GCC 9.3.1.11 / Energia 1.8.10E23；MSP430FR59xx 侧：MSP430FR59xx：TI CCS v12.x / MSP430-GCC 9.3.1.11 / Energia；从 MSP430F5529 迁到 MSP430FR59xx 时执行并验收：统一日志级别/时间戳/后端（UART/RTT/USB）；保留启动日志；HardFault/panic 输出回溯与复位原因。
11. **安全/量产配置与回归归档**：源（MSP430F5529）MSP430F5529：TI CCS v12.x / MSP430-GCC 9.3.1.11 / Energia 1.8.10E23；目标（MSP430FR59xx）MSP430FR59xx：TI CCS v12.x / MSP430-GCC 9.3.1.11 / Energia；迁移动作/验收：对比读保护/调试锁定/安全启动/密钥/熔丝配置差异，明确量产开放与锁定状态；归档迁移差异表、测试记录、固件版本与恢复说明。
12. **DMA、缓存与内存** — MSP430F5529 侧：MSP430F5529 内存/存储：128 KB Flash / 8 KB RAM（F5529）；MSP430FR59xx 侧：MSP430FR59xx 内存/存储：64 KB FRAM / 2 KB SRAM（FR5969）；256 KB FRAM / 8 KB SRAM（FR5994）；从 MSP430F5529 迁到 MSP430FR59xx 时执行并验收：核对 DMA 通道/请求映射、缓冲区对齐与可访问内存区域；有 Cache 的目标平台需 clean/invalidate；测量栈与堆余量。

## 对照表

| 迁移项 | 源平台：MSP430F5529 | 目标平台：MSP430FR59xx | 迁移动作/验收 |
| --- | --- | --- | --- |
| 引脚复用表与原理图核对 | MSP430F5529 引脚示例：P1.0–P1.7、P2.0–P2.7、P3.0–P3.7 | MSP430FR59xx 引脚示例：P1.0–P1.7、P2.0–P2.7、P3.0–P3.7 | 在原理图/引脚分配表逐脚标注目标复用功能、默认电平、上下拉与占用外设；交叉检查 strapping/BOOT/Flash/调试脚；评审后再改板/焊接 |
| DMA 通道与缓存一致性 | MSP430F5529 存储/DMA：128 KB Flash / 8 KB RAM（F5529） | MSP430FR59xx 存储/DMA：64 KB FRAM / 2 KB SRAM（FR5969）；256 KB FRAM / 8 KB SRAM（FR5994） | 核对 DMA 通道/请求/触发源、缓冲区地址对齐与可访问区域；有 Cache 的目标做 clean/invalidate；用轮询/中断结果对比 DMA 数据 |
| 错误码与诊断 | MSP430F5529 示例：mspdebug: could not open device / no FET / Failed to connect to target | MSP430FR59xx 示例：mspdebug: could not open device / no FET / Failed to connect to target | 建立错误码/现象对照表与诊断命令；先查供电/时钟/复位/引脚复用，再查协议与上层应用 |
| 引脚/排针映射 | 源 MSP430F5529 代表引脚：P1.0–P1.7、P2.0–P2.7、P3.0–P3.7 | 目标 MSP430FR59xx 代表引脚：P1.0–P1.7、P2.0–P2.7、P3.0–P3.7 | 建立逐脚映射表：电源/地/复位/BOOT/调试脚先锁定，再映射通用 IO；目标复用选择按数据手册 Pin Definitions 与 TI MSP430FR5969 Datasheet SLAS704F, Pin Functions / FRAM / eUSCI / ADC12 复核 |
| 启动配置与下载 | MSP430F5529 启动/调试：RST/NMI（SBW）、SBW: TEST + RST/NMI | MSP430FR59xx 启动/调试：RST/NMI（SBW）、SBW: TEST + RST/NMI | 迁移 BOOT/strapping/BOOTSEL/BOOT0/复位按键与测试点；烧录前备份原固件并确认能进入恢复模式 |
| 中断优先级与实时性 | MSP430F5529 中断/RTOS：TI CCS v12.x / MSP430-GCC 9.3.1.11 / Energia 1.8.10E23 | MSP430FR59xx 中断/RTOS：TI CCS v12.x / MSP430-GCC 9.3.1.11 / Energia | 重排中断优先级/向量表/分组；确认 ISR 时长与抖动；RTOS 下使用 FromISR/同步对象；测量最坏中断延迟与任务栈高水位 |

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

在 MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad 上落实「从 MSP430F5529 迁到 MSP430FR59xx：时钟与延时」时，建议先跑最小例程验证时钟与串口，再接入本表列出的外设/命令；遇到异常按「供电→时钟→复位/BOOT→引脚复用→电平→协议」顺序排除。

## 易错点与边界条件

- 易错点：**引脚复用表与原理图核对**：源（MSP430F5529）MSP430F5529 引脚示例：P1.0–P1.7、P2.0–P2.7、P3.0–P3.7；目标（MSP430FR59xx）MSP430FR59xx 引脚示例：P1.0–P1.7、P2.0–P2.7、P3.0–P3.7；迁移动作/验收：在原理图/引脚分配表逐。
- 迁移边界：跨平台时先验证最小系统、时钟/电平/引脚复用与错误处理，再逐项搬外设；不要直接复制寄存器地址与位定义。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 MSP430 工具与低功耗对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移步骤（从 MSP430F5529 迁到 MSP430FR59xx）

- 从 MSP430F5529 迁到 MSP430FR59xx 的步骤 1：冻结源工程与测试基线，备份源固件、配置、所有引脚/时钟/外设表与当前可复现构建命令。
- 从 MSP430F5529 迁到 MSP430FR59xx 的步骤 2：做目标平台最小系统 bring-up（供电、复位、时钟、调试/串口），先跑通点灯与串口日志。
- 从 MSP430F5529 迁到 MSP430FR59xx 的步骤 3：按迁移对照表逐项替换引脚复用、时钟树、GPIO/总线/中断/定时器/DMA 与存储驱动，每改一项立即上板验证。
- 从 MSP430F5529 迁到 MSP430FR59xx 的步骤 4：重跑外设与边界测试（满负载/低功耗/掉电/错误注入），对比源平台指标并记录差异。
- 从 MSP430F5529 迁到 MSP430FR59xx 的步骤 5：锁定工具链/固件版本与下载恢复路径，评审迁移清单后归档回归报告。

## 来源与口径

- TI MSP430 Hardware Tools User's Guide SLAU278AF
- TI MSP430x2xx / F5xx / FR58xx User's Guides（SLAU144J / SLAU208Q / SLAU367P）
- TI MSP430-GCC 9.3.1.11 & mspdebug 0.25 Documentation
- 源/目标平台官方 Migration Guide、Datasheet、Reference Manual 与 SDK 文档（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：移植/验证 / r01-msp430-tools-porting-001](./r01-msp430-tools-porting-001.md)

---

**上一篇**：[MSP430 工具与低功耗移植/验证速查表：从 MSP430G2 LaunchPad 迁到 S](./r01-msp430-tools-porting-001.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[MSP430 工具与低功耗移植/验证速查表：从 MSP430F6xx 迁到 MSP430FR5](./r01-msp430-tools-porting-003.md)
