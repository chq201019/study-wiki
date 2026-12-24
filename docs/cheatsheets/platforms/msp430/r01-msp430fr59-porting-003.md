---
title: "MSP430FR59xx 移植/验证速查表：从 MSP430F6xx 迁到 MSP430FR59xx：UART/I2C/SPI 外设（MSP-EXP430FR5969 LaunchPad）"
description: "MSP430FR59xx 移植/验证速查表：从 MSP430F6xx 迁到 MSP430FR59xx：UART/I2C/SPI 外设；适用 MSP-EXP430FR5969 LaunchPad 与 TI CCS v12.x / MSP430-GCC 9.3.1.11 / Energia。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/移植/验证"
category: "硬件速查表"
platform: "msp430"
sheet_type: "移植/验证"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "MSP430FR59xx / MSP-EXP430FR5969 LaunchPad / TI CCS v12.x / MSP430-GCC 9.3.1.11 / Energia"
sources:
  - "TI MSP430FR5969 Datasheet SLAS704F, Pin Functions / FRAM / eUSCI / ADC12"
  - "TI MSP430FR58xx/59xx Family User's Guide SLAU367P"
  - "TI MSP-EXP430FR5969 LaunchPad User's Guide SLAU535"
  - "源/目标平台官方 Migration Guide、Datasheet、Reference Manual 与 SDK 文档（2026-12 核验）"
---

# MSP430FR59xx 移植/验证速查表：从 MSP430F6xx 迁到 MSP430FR59xx：UART/I2C/SPI 外设（MSP-EXP430FR5969 LaunchPad）

> **适用型号/版本**：MSP430FR59xx（代表型号：MSP-EXP430FR5969 LaunchPad）｜ **SDK/工具链**：TI CCS v12.x / MSP430-GCC 9.3.1.11 / Energia ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：MSP-EXP430FR5969 LaunchPad（MSP430FR59xx）
- 芯片/内核：16-bit RISC 16 MHz，FRAM 非易失存储
- 存储/SDK 版本：64 KB FRAM / 2 KB SRAM（FR5969）；256 KB FRAM / 8 KB SRAM（FR5994）；TI CCS v12.x / MSP430-GCC 9.3.1.11 / Energia
- 文档版本：TI MSP430FR5969 Datasheet SLAS704F, Pin Functions / FRAM / eUSCI / ADC12
- 表型/平台组：移植/验证（msp430）
- 核验日期：2026-12-16

## 12 个核心要点

1. **串口日志与可观测性**：源（MSP430F6xx）MSP430F6xx：TI CCS v12.x / MSP430-GCC 9.3.1.11；目标（MSP430FR59xx）MSP430FR59xx：TI CCS v12.x / MSP430-GCC 9.3.1.11 / Energia；迁移动作/验收：统一日志级别/时间戳/后端（UART/RTT/USB）；保留启动日志；HardFault/panic 输出回溯与复位原因。
2. **引脚复用表与原理图核对** — MSP430F6xx 侧：MSP430F6xx 引脚示例：P1.0–P1.7、P2.0–P2.7、P3.0–P3.7；MSP430FR59xx 侧：MSP430FR59xx 引脚示例：P1.0–P1.7、P2.0–P2.7、P3.0–P3.7；从 MSP430F6xx 迁到 MSP430FR59xx 时执行并验收：在原理图/引脚分配表逐脚标注目标复用功能、默认电平、上下拉与占用外设；交叉检查 strapping/BOOT/Flash/调试脚；评审后再改板/焊接。
3. **烧录与调试**：源（MSP430F6xx）MSP430F6xx：`msp430-elf-objcopy -O ihex main.elf main.hex`；目标（MSP430FR59xx）MSP430FR59xx：`msp430-elf-objcopy -O ihex main.elf main.hex`；迁移动作/验收：替换烧录器/调试探针/命令；确认目标供电、共地、SWD/ISP/UART 线序与驱动权限；保留恢复手段。
4. **GPIO 上电默认态与输出驱动** — MSP430F6xx 侧：MSP430F6xx 上电默认：1.8–3.6V；GPIO 3.3V 逻辑；部分引脚 5V 容忍（按数据手册）；输出能力见数据手册；MSP430FR59xx 侧：MSP430FR59xx 上电默认：1.8–3.6V；GPIO 3.3V 逻辑；FRAM 写入无需擦除；输出能力见数据手册；从 MSP430F6xx 迁到 MSP430FR59xx 时执行并验收：列出复位后默认方向/电平、上下拉、驱动电流与 5V 容忍；外接继电器/MOSFET 加默认下拉防误动作；必要时加缓冲/电平转换。
5. **工具链构建**：源（MSP430F6xx）MSP430F6xx：`msp430-elf-gcc -mmcu=msp430f6736 -O2 -Wall -I$MSP430_GCC_INCLUDE_DIR main.c -o main.elf`；目标（MSP430FR59xx）MSP430FR59xx：`msp430-elf-gcc -mmcu=msp430fr5969 -O2 -Wall -I$MSP430_GCC_INCLUDE_DIR main.c -o main.elf`；迁移动作/验收：固定 SDK/工具链版本；重建工程/CMake/Makefile/板级配置；CI 保存构建产物与 size 报告。
6. **存储与配置迁移** — MSP430F6xx 侧：MSP430F6xx：128–512 KB Flash / 8–32 KB RAM（按型号）；MSP430FR59xx 侧：MSP430FR59xx：64 KB FRAM / 2 KB SRAM（FR5969）；256 KB FRAM / 8 KB SRAM（FR5994）；从 MSP430F6xx 迁到 MSP430FR59xx 时执行并验收：迁移分区表/链接脚本/EEPROM/NVS/FRAM 布局；数据加版本号、CRC 与掉电保护；保留回滚/双备份。
7. **ADC/PWM/定时器精度**：源（MSP430F6xx）MSP430F6xx：1.8–3.6V；GPIO 3.3V 逻辑；部分引脚 5V 容忍（按数据手册）；目标（MSP430FR59xx）MSP430FR59xx：1.8–3.6V；GPIO 3.3V 逻辑；FRAM 写入无需擦除；迁移动作/验收：核对 ADC 位数/通道/参考电压/采样时间与 PWM 时钟/分辨率/极性；用已知电压/占空比和示波器测量验收；更新换算公式与校准。
8. **中断优先级与实时性** — MSP430F6xx 侧：MSP430F6xx 中断/RTOS：TI CCS v12.x / MSP430-GCC 9.3.1.11；MSP430FR59xx 侧：MSP430FR59xx 中断/RTOS：TI CCS v12.x / MSP430-GCC 9.3.1.11 / Energia；从 MSP430F6xx 迁到 MSP430FR59xx 时执行并验收：重排中断优先级/向量表/分组；确认 ISR 时长与抖动；RTOS 下使用 FromISR/同步对象；测量最坏中断延迟与任务栈高水位。
9. **回归验证与验收**：源（MSP430F6xx）源平台基线：MSP430F6xx；目标（MSP430FR59xx）目标平台：MSP430FR59xx；迁移动作/验收：按清单验收：点灯→串口→时钟→定时器→I2C/SPI/UART→ADC/PWM→DMA/低功耗→存储→OTA/恢复；每项给出可观测信号。
10. **错误码与诊断** — MSP430F6xx 侧：MSP430F6xx 示例：mspdebug: could not open device / no FET / Failed to connect to target；MSP430FR59xx 侧：MSP430FR59xx 示例：mspdebug: could not open device / no FET / Failed to connect to target；从 MSP430F6xx 迁到 MSP430FR59xx 时执行并验收：建立错误码/现象对照表与诊断命令；先查供电/时钟/复位/引脚复用，再查协议与上层应用。
11. **DMA、缓存与内存**：源（MSP430F6xx）MSP430F6xx 内存/存储：128–512 KB Flash / 8–32 KB RAM（按型号）；目标（MSP430FR59xx）MSP430FR59xx 内存/存储：64 KB FRAM / 2 KB SRAM（FR5969）；256 KB FRAM / 8 KB SRAM（FR5994）；迁移动作/验收：核对 DMA 通道/请求映射、缓冲区对齐与可访问内存区域；有 Cache 的目标平台需 clean/invalidate；测量栈与堆余量。
12. **UART/I2C/SPI 外设参数** — MSP430F6xx 侧：MSP430F6xx 外设示例：GPIO（PxDIR / PxOUT / PxIN / PxREN / PxDS / PxSEL / PxSEL2（按系列）/ PxIES / PxIE / PxIFG / PxIV）；时钟系统（G2）（DCOCTL / BCSCTL1 / BCSCTL2 / BCSCTL3；CALDCO_xMHZ / CALBC1_xMHZ）；MSP430FR59xx 侧：MSP430FR59xx 外设示例：GPIO（PxDIR / PxOUT / PxIN / PxREN / PxDS / PxSEL / PxSEL2（按系列）/ PxIES / PxIE / PxIFG / PxIV）；时钟系统（G2）（DCOCTL / BCSCTL1 / BCSCTL2 / BCSCTL3；CALDCO_xMHZ / CALBC1_xMHZ）；从 MSP430F6xx 迁到 MSP430FR59xx 时执行并验收：逐项对照波特率/时钟源、I2C 地址与上拉、SPI CPOL/CPHA/位宽/片选、DMA/中断/FIFO 深度；先回环或扫描验证再挂真实模块。

## 对照表

| 迁移项 | 源平台：MSP430F6xx | 目标平台：MSP430FR59xx | 迁移动作/验收 |
| --- | --- | --- | --- |
| 串口日志与可观测性 | MSP430F6xx：TI CCS v12.x / MSP430-GCC 9.3.1.11 | MSP430FR59xx：TI CCS v12.x / MSP430-GCC 9.3.1.11 / Energia | 统一日志级别/时间戳/后端（UART/RTT/USB）；保留启动日志；HardFault/panic 输出回溯与复位原因 |
| 引脚复用表与原理图核对 | MSP430F6xx 引脚示例：P1.0–P1.7、P2.0–P2.7、P3.0–P3.7 | MSP430FR59xx 引脚示例：P1.0–P1.7、P2.0–P2.7、P3.0–P3.7 | 在原理图/引脚分配表逐脚标注目标复用功能、默认电平、上下拉与占用外设；交叉检查 strapping/BOOT/Flash/调试脚；评审后再改板/焊接 |
| 烧录与调试 | MSP430F6xx：'msp430-elf-objcopy -O ihex main.elf main.hex' | MSP430FR59xx：'msp430-elf-objcopy -O ihex main.elf main.hex' | 替换烧录器/调试探针/命令；确认目标供电、共地、SWD/ISP/UART 线序与驱动权限；保留恢复手段 |
| GPIO 上电默认态与输出驱动 | MSP430F6xx 上电默认：1.8–3.6V；GPIO 3.3V 逻辑；部分引脚 5V 容忍（按数据手册）；输出能力见数据手册 | MSP430FR59xx 上电默认：1.8–3.6V；GPIO 3.3V 逻辑；FRAM 写入无需擦除；输出能力见数据手册 | 列出复位后默认方向/电平、上下拉、驱动电流与 5V 容忍；外接继电器/MOSFET 加默认下拉防误动作；必要时加缓冲/电平转换 |
| 工具链构建 | MSP430F6xx：'msp430-elf-gcc -mmcu=msp430f6736 -O2 -Wall -I\$MSP430_GCC_INCLUDE_DIR main.c -o main.elf' | MSP430FR59xx：'msp430-elf-gcc -mmcu=msp430fr5969 -O2 -Wall -I\$MSP430_GCC_INCLUDE_DIR main.c -o main.elf' | 固定 SDK/工具链版本；重建工程/CMake/Makefile/板级配置；CI 保存构建产物与 size 报告 |
| 存储与配置迁移 | MSP430F6xx：128–512 KB Flash / 8–32 KB RAM（按型号） | MSP430FR59xx：64 KB FRAM / 2 KB SRAM（FR5969）；256 KB FRAM / 8 KB SRAM（FR5994） | 迁移分区表/链接脚本/EEPROM/NVS/FRAM 布局；数据加版本号、CRC 与掉电保护；保留回滚/双备份 |

## 命令 / 代码片段

```bash
# 目标平台 bring-up / 迁移验证命令：MSP430FR59xx
# 主题：从 MSP430F6xx 迁到 MSP430FR59xx：UART/I2C/SPI 外设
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

本页聚焦 MSP430FR59xx 的「从 MSP430F6xx 迁到 MSP430FR59xx：UART/I2C/SPI 外设」：设计/调试阶段先核对数据手册对应章节与板卡原理图，保留 MSP-EXP430FR5969 LaunchPad 的调试与恢复入口；量产前对电气边界、错误码与命令版本做二次复核。

## 易错点与边界条件

- 易错点：**串口日志与可观测性**：源（MSP430F6xx）MSP430F6xx：TI CCS v12.x / MSP430-GCC 9.3.1.11；目标（MSP430FR59xx）MSP430FR59xx：TI CCS v12.x / MSP430-GCC 9.3.1.11 / Energia；迁移动作/验收：统一日志级。
- 迁移边界：跨平台时先验证最小系统、时钟/电平/引脚复用与错误处理，再逐项搬外设；不要直接复制寄存器地址与位定义。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 MSP430FR59xx 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移步骤（从 MSP430F6xx 迁到 MSP430FR59xx）

- 从 MSP430F6xx 迁到 MSP430FR59xx 的步骤 1：冻结源工程与测试基线，备份源固件、配置、所有引脚/时钟/外设表与当前可复现构建命令。
- 从 MSP430F6xx 迁到 MSP430FR59xx 的步骤 2：做目标平台最小系统 bring-up（供电、复位、时钟、调试/串口），先跑通点灯与串口日志。
- 从 MSP430F6xx 迁到 MSP430FR59xx 的步骤 3：按迁移对照表逐项替换引脚复用、时钟树、GPIO/总线/中断/定时器/DMA 与存储驱动，每改一项立即上板验证。
- 从 MSP430F6xx 迁到 MSP430FR59xx 的步骤 4：重跑外设与边界测试（满负载/低功耗/掉电/错误注入），对比源平台指标并记录差异。
- 从 MSP430F6xx 迁到 MSP430FR59xx 的步骤 5：锁定工具链/固件版本与下载恢复路径，评审迁移清单后归档回归报告。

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
- [相关速查表：移植/验证 / r01-msp430fr59-porting-002](./r01-msp430fr59-porting-002.md)

---

**上一篇**：[MSP430FR59xx 移植/验证速查表：从 MSP430F5529 迁到 MSP430FR5](./r01-msp430fr59-porting-002.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[MSP430FR59xx 工具链命令速查表：GCC 编译（MSP430FR5969 ·](./r01-msp430fr59-toolchain-001.md)
