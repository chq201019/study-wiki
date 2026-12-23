---
title: "RP2350 移植/验证速查表：从 RP2040 迁到 RP2350：UART/I2C/SPI 外设（RP2350B）"
description: "RP2350 移植/验证速查表：从 RP2040 迁到 RP2350：UART/I2C/SPI 外设；适用 RP2350B 与 pico-sdk v2.1.x+ / MicroPython v1.25.x。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/rp2040-rp2350"
  - "sheet-type/移植/验证"
category: "硬件速查表"
platform: "rp2040-rp2350"
sheet_type: "移植/验证"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "RP2350 / RP2350B / pico-sdk v2.1.x+ / MicroPython v1.25.x"
sources:
  - "Raspberry Pi RP2350 Datasheet (2024-08 版), Pinout / PIO / HSTX / OTP / Security"
  - "Raspberry Pi Pico 2 Datasheet & Hardware Design with RP2350（2026-12 核验）"
  - "Raspberry Pi Pico SDK v2.1.x Documentation (RP2350 章节)"
  - "源/目标平台官方 Migration Guide、Datasheet、Reference Manual 与 SDK 文档（2026-12 核验）"
---

# RP2350 移植/验证速查表：从 RP2040 迁到 RP2350：UART/I2C/SPI 外设（RP2350B）

> **适用型号/版本**：RP2350（代表型号：RP2350B）｜ **SDK/工具链**：pico-sdk v2.1.x+ / MicroPython v1.25.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：RP2350B（RP2350）
- 芯片/内核：双核 Cortex-M33 或 RISC-V Hazard3 150 MHz
- 存储/SDK 版本：520 KB SRAM + 4 MB QSPI Flash（Pico 2）；OTP 8 KB；pico-sdk v2.1.x+ / MicroPython v1.25.x
- 文档版本：Raspberry Pi RP2350 Datasheet (2024-08 版), Pinout / PIO / HSTX / OTP / Security
- 表型/平台组：移植/验证（rp2040-rp2350）
- 核验日期：2026-12-16

## 12 个核心要点

1. **错误码与诊断**：源（RP2040）RP2040 示例：UF2 file not recognized / 拖入后无反应；目标（RP2350）RP2350 示例：UF2 file not recognized / 拖入后无反应；迁移动作/验收：建立错误码/现象对照表与诊断命令；先查供电/时钟/复位/引脚复用，再查协议与上层应用。
2. **DMA 通道与缓存一致性** — RP2040 侧：RP2040 存储/DMA：264 KB SRAM + 2 MB QSPI Flash（Pico）；无内部 Flash；RP2350 侧：RP2350 存储/DMA：520 KB SRAM + 4 MB QSPI Flash（Pico 2）；OTP 8 KB；从 RP2040 迁到 RP2350 时执行并验收：核对 DMA 通道/请求/触发源、缓冲区地址对齐与可访问区域；有 Cache 的目标做 clean/invalidate；用轮询/中断结果对比 DMA 数据。
3. **量产与恢复路径**：源（RP2040）源平台：RP2040；目标（RP2350）目标平台：RP2350；迁移动作/验收：锁定量产工具/固件版本/签名/读保护/熔丝/APPROTECT/RDP 配置；演练擦除/救砖/恢复与产线测试夹具。
4. **中断优先级与实时性** — RP2040 侧：RP2040 中断/RTOS：pico-sdk v2.1.x / MicroPython v1.24.x / arduino-pico 4.x；RP2350 侧：RP2350 中断/RTOS：pico-sdk v2.1.x+ / MicroPython v1.25.x；从 RP2040 迁到 RP2350 时执行并验收：重排中断优先级/向量表/分组；确认 ISR 时长与抖动；RTOS 下使用 FromISR/同步对象；测量最坏中断延迟与任务栈高水位。
5. **烧录与调试**：源（RP2040）RP2040：`git clone https://github.com/raspberrypi/pico-sdk.git && cd pico-sdk && git submodule update --init`；目标（RP2350）RP2350：`git clone https://github.com/raspberrypi/pico-sdk.git && cd pico-sdk && git submodule update --init`；迁移动作/验收：替换烧录器/调试探针/命令；确认目标供电、共地、SWD/ISP/UART 线序与驱动权限；保留恢复手段。
6. **GPIO 上电默认态与输出驱动** — RP2040 侧：RP2040 上电默认：3.3V 逻辑（GPIO 非 5V 容忍）；VSYS 1.8–5.5V；输出能力见数据手册；RP2350 侧：RP2350 上电默认：3.3V 逻辑（GPIO 非 5V 容忍）；VSYS 1.8–5.5V；输出能力见数据手册；从 RP2040 迁到 RP2350 时执行并验收：列出复位后默认方向/电平、上下拉、驱动电流与 5V 容忍；外接继电器/MOSFET 加默认下拉防误动作；必要时加缓冲/电平转换。
7. **DMA、缓存与内存**：源（RP2040）RP2040 内存/存储：264 KB SRAM + 2 MB QSPI Flash（Pico）；无内部 Flash；目标（RP2350）RP2350 内存/存储：520 KB SRAM + 4 MB QSPI Flash（Pico 2）；OTP 8 KB；迁移动作/验收：核对 DMA 通道/请求映射、缓冲区对齐与可访问内存区域；有 Cache 的目标平台需 clean/invalidate；测量栈与堆余量。
8. **存储与配置迁移** — RP2040 侧：RP2040：264 KB SRAM + 2 MB QSPI Flash（Pico）；无内部 Flash；RP2350 侧：RP2350：520 KB SRAM + 4 MB QSPI Flash（Pico 2）；OTP 8 KB；从 RP2040 迁到 RP2350 时执行并验收：迁移分区表/链接脚本/EEPROM/NVS/FRAM 布局；数据加版本号、CRC 与掉电保护；保留回滚/双备份。
9. **时钟与主频**：源（RP2040）RP2040：双核 Cortex-M0+ 133 MHz；目标（RP2350）RP2350：双核 Cortex-M33 或 RISC-V Hazard3 150 MHz；迁移动作/验收：按目标时钟树重配 PLL/分频/Flash latency；重算 UART 波特率、PWM 周期、定时器 tick 与软件延时。
10. **ADC/PWM/定时器精度** — RP2040 侧：RP2040：3.3V 逻辑（GPIO 非 5V 容忍）；VSYS 1.8–5.5V；RP2350 侧：RP2350：3.3V 逻辑（GPIO 非 5V 容忍）；VSYS 1.8–5.5V；从 RP2040 迁到 RP2350 时执行并验收：核对 ADC 位数/通道/参考电压/采样时间与 PWM 时钟/分辨率/极性；用已知电压/占空比和示波器测量验收；更新换算公式与校准。
11. **UART/I2C/SPI 外设参数**：源（RP2040）RP2040 外设示例：PIO 状态机（PIO_CTRL / PIO_TXF0–3 / PIO_RXF0–3 / PIO_INSTR_MEM0–31 / SMx_CLKDIV / SMx_EXECCTRL / SMx_SHIFTCTRL / SMx_PINCTRL）；GPIO 控制（GPIOx_CTRL（0x40014000+8*n）/ GPIO_OUT / GPIO_OE / GPIO_IN / GPIO_IRQ）；目标（RP2350）RP2350 外设示例：PIO 状态机（PIO_CTRL / PIO_TXF0–3 / PIO_RXF0–3 / PIO_INSTR_MEM0–31 / SMx_CLKDIV / SMx_EXECCTRL / SMx_SHIFTCTRL / SMx_PINCTRL）；GPIO 控制（GPIOx_CTRL（0x40014000+8*n）/ GPIO_OUT / GPIO_OE / GPIO_IN / GPIO_IRQ）；迁移动作/验收：逐项对照波特率/时钟源、I2C 地址与上拉、SPI CPOL/CPHA/位宽/片选、DMA/中断/FIFO 深度；先回环或扫描验证再挂真实模块。
12. **启动配置与下载** — RP2040 侧：RP2040 启动/调试：BOOTSEL、SWDIO/SWCLK（调试排针）；RP2350 侧：RP2350 启动/调试：BOOTSEL、SWDIO/SWCLK（调试排针）；从 RP2040 迁到 RP2350 时执行并验收：迁移 BOOT/strapping/BOOTSEL/BOOT0/复位按键与测试点；烧录前备份原固件并确认能进入恢复模式。

## 对照表

| 迁移项 | 源平台：RP2040 | 目标平台：RP2350 | 迁移动作/验收 |
| --- | --- | --- | --- |
| 错误码与诊断 | RP2040 示例：UF2 file not recognized / 拖入后无反应 | RP2350 示例：UF2 file not recognized / 拖入后无反应 | 建立错误码/现象对照表与诊断命令；先查供电/时钟/复位/引脚复用，再查协议与上层应用 |
| DMA 通道与缓存一致性 | RP2040 存储/DMA：264 KB SRAM + 2 MB QSPI Flash（Pico）；无内部 Flash | RP2350 存储/DMA：520 KB SRAM + 4 MB QSPI Flash（Pico 2）；OTP 8 KB | 核对 DMA 通道/请求/触发源、缓冲区地址对齐与可访问区域；有 Cache 的目标做 clean/invalidate；用轮询/中断结果对比 DMA 数据 |
| 量产与恢复路径 | 源平台：RP2040 | 目标平台：RP2350 | 锁定量产工具/固件版本/签名/读保护/熔丝/APPROTECT/RDP 配置；演练擦除/救砖/恢复与产线测试夹具 |
| 中断优先级与实时性 | RP2040 中断/RTOS：pico-sdk v2.1.x / MicroPython v1.24.x / arduino-pico 4.x | RP2350 中断/RTOS：pico-sdk v2.1.x+ / MicroPython v1.25.x | 重排中断优先级/向量表/分组；确认 ISR 时长与抖动；RTOS 下使用 FromISR/同步对象；测量最坏中断延迟与任务栈高水位 |
| 烧录与调试 | RP2040：'git clone https://github.com/raspberrypi/pico-sdk.git && cd pico-sdk && git submodule update --init' | RP2350：'git clone https://github.com/raspberrypi/pico-sdk.git && cd pico-sdk && git submodule update --init' | 替换烧录器/调试探针/命令；确认目标供电、共地、SWD/ISP/UART 线序与驱动权限；保留恢复手段 |
| GPIO 上电默认态与输出驱动 | RP2040 上电默认：3.3V 逻辑（GPIO 非 5V 容忍）；VSYS 1.8–5.5V；输出能力见数据手册 | RP2350 上电默认：3.3V 逻辑（GPIO 非 5V 容忍）；VSYS 1.8–5.5V；输出能力见数据手册 | 列出复位后默认方向/电平、上下拉、驱动电流与 5V 容忍；外接继电器/MOSFET 加默认下拉防误动作；必要时加缓冲/电平转换 |

## 命令 / 代码片段

```bash
# 目标平台 bring-up / 迁移验证命令：RP2350
# 主题：从 RP2040 迁到 RP2350：UART/I2C/SPI 外设
# 工具链检查（pico-sdk v2.1.x / GCC 13.x）
arm-none-eabi-gcc --version && cmake --version && ninja --version
# 获取 SDK/子模块（pico-sdk v2.1.x）
git clone https://github.com/raspberrypi/pico-sdk.git && cd pico-sdk && git submodule update --init
# CMake 配置（pico-sdk v2.1.x / CMake 3.25+）
cmake -B build -G Ninja -DPICO_BOARD=pico -DPICO_PLATFORM=rp2350
# 构建（pico-sdk v2.1.x）
cmake --build build -j
```

## 使用与核验建议

在 RP2350B 上落实「从 RP2040 迁到 RP2350：UART/I2C/SPI 外设」时，建议先跑最小例程验证时钟与串口，再接入本表列出的外设/命令；遇到异常按「供电→时钟→复位/BOOT→引脚复用→电平→协议」顺序排除。

## 易错点与边界条件

- 易错点：**错误码与诊断**：源（RP2040）RP2040 示例：UF2 file not recognized / 拖入后无反应；目标（RP2350）RP2350 示例：UF2 file not recognized / 拖入后无反应；迁移动作/验收：建立错误码/现象对照表与诊断命令；先查供电/时钟/复位/引脚复用，再查协。
- 迁移边界：跨平台时先验证最小系统、时钟/电平/引脚复用与错误处理，再逐项搬外设；不要直接复制寄存器地址与位定义。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 RP2350 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移步骤（从 RP2040 迁到 RP2350）

- 从 RP2040 迁到 RP2350 的步骤 1：冻结源工程与测试基线，备份源固件、配置、所有引脚/时钟/外设表与当前可复现构建命令。
- 从 RP2040 迁到 RP2350 的步骤 2：做目标平台最小系统 bring-up（供电、复位、时钟、调试/串口），先跑通点灯与串口日志。
- 从 RP2040 迁到 RP2350 的步骤 3：按迁移对照表逐项替换引脚复用、时钟树、GPIO/总线/中断/定时器/DMA 与存储驱动，每改一项立即上板验证。
- 从 RP2040 迁到 RP2350 的步骤 4：重跑外设与边界测试（满负载/低功耗/掉电/错误注入），对比源平台指标并记录差异。
- 从 RP2040 迁到 RP2350 的步骤 5：锁定工具链/固件版本与下载恢复路径，评审迁移清单后归档回归报告。

## 来源与口径

- Raspberry Pi RP2350 Datasheet (2024-08 版), Pinout / PIO / HSTX / OTP / Security
- Raspberry Pi Pico 2 Datasheet & Hardware Design with RP2350（2026-12 核验）
- Raspberry Pi Pico SDK v2.1.x Documentation (RP2350 章节)
- 源/目标平台官方 Migration Guide、Datasheet、Reference Manual 与 SDK 文档（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：移植/验证 / r01-rp2350-porting-002](./r01-rp2350-porting-002.md)

---

**上一篇**：[RP2350 移植/验证速查表：从 RP2350 迁到 RP2040：时钟与延时（Raspber](./r01-rp2350-porting-002.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[RP2350 移植/验证速查表：从 RP2040 迁到 STM32F4：中断与定时器（RP235](./r01-rp2350-porting-004.md)
