---
title: "RP2040 移植/验证速查表：从 RP2350 迁到 RP2040：时钟与延时（Raspberry Pi Pico W）"
description: "RP2040 移植/验证速查表：从 RP2350 迁到 RP2040：时钟与延时；适用 Raspberry Pi Pico W 与 pico-sdk v2.1.x / MicroPython v1.24.x / arduino-pico 4.x。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/rp2040-rp2350"
  - "sheet-type/移植/验证"
category: "硬件速查表"
platform: "rp2040-rp2350"
sheet_type: "移植/验证"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "RP2040 / Raspberry Pi Pico W / pico-sdk v2.1.x / MicroPython v1.24.x / arduino-pico 4.x"
sources:
  - "Raspberry Pi RP2040 Datasheet (2024 版), Chapter 2 Pinout / Chapter 3 PIO / Chapter 4 Peripherals"
  - "Raspberry Pi Pico Datasheet & Hardware Design with RP2040（2026-12 核验）"
  - "Raspberry Pi Pico Python SDK & pico-sdk v2.1.x Documentation"
  - "源/目标平台官方 Migration Guide、Datasheet、Reference Manual 与 SDK 文档（2026-12 核验）"
---

# RP2040 移植/验证速查表：从 RP2350 迁到 RP2040：时钟与延时（Raspberry Pi Pico W）

> **适用型号/版本**：RP2040（代表型号：Raspberry Pi Pico W）｜ **SDK/工具链**：pico-sdk v2.1.x / MicroPython v1.24.x / arduino-pico 4.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：Raspberry Pi Pico W（RP2040）
- 芯片/内核：双核 Cortex-M0+ 133 MHz
- 存储/SDK 版本：264 KB SRAM + 2 MB QSPI Flash（Pico）；无内部 Flash；pico-sdk v2.1.x / MicroPython v1.24.x / arduino-pico 4.x
- 文档版本：Raspberry Pi RP2040 Datasheet (2024 版), Chapter 2 Pinout / Chapter 3 PIO / Chapter 4 Peripherals
- 表型/平台组：移植/验证（rp2040-rp2350）
- 核验日期：2026-12-16

## 12 个核心要点

1. **工具链构建**：源（RP2350）RP2350：`arm-none-eabi-gcc --version && cmake --version && ninja --version`；目标（RP2040）RP2040：`arm-none-eabi-gcc --version && cmake --version && ninja --version`；迁移动作/验收：固定 SDK/工具链版本；重建工程/CMake/Makefile/板级配置；CI 保存构建产物与 size 报告。
2. **时钟与主频** — RP2350 侧：RP2350：双核 Cortex-M33 或 RISC-V Hazard3 150 MHz；RP2040 侧：RP2040：双核 Cortex-M0+ 133 MHz；从 RP2350 迁到 RP2040 时执行并验收：按目标时钟树重配 PLL/分频/Flash latency；重算 UART 波特率、PWM 周期、定时器 tick 与软件延时。
3. **启动配置与下载**：源（RP2350）RP2350 启动/调试：BOOTSEL、SWDIO/SWCLK（调试排针）；目标（RP2040）RP2040 启动/调试：BOOTSEL、SWDIO/SWCLK（调试排针）；迁移动作/验收：迁移 BOOT/strapping/BOOTSEL/BOOT0/复位按键与测试点；烧录前备份原固件并确认能进入恢复模式。
4. **引脚复用表与原理图核对** — RP2350 侧：RP2350 引脚示例：GP0、GP1、GP2；RP2040 侧：RP2040 引脚示例：GP0、GP1、GP2；从 RP2350 迁到 RP2040 时执行并验收：在原理图/引脚分配表逐脚标注目标复用功能、默认电平、上下拉与占用外设；交叉检查 strapping/BOOT/Flash/调试脚；评审后再改板/焊接。
5. **外设寄存器模型**：源（RP2350）源外设示例：PIO 状态机（PIO_CTRL / PIO_TXF0–3 / PIO_RXF0–3 / PIO_INSTR_MEM0–31 / SMx_CLKDIV / SMx_EXECCTRL / SMx_SHIFTCTRL / SMx_PINCTRL）；GPIO 控制（GPIOx_CTRL（0x40014000+8*n）/ GPIO_OUT / GPIO_OE / GPIO_IN / GPIO_IRQ）；目标（RP2040）目标外设示例：PIO 状态机（PIO_CTRL / PIO_TXF0–3 / PIO_RXF0–3 / PIO_INSTR_MEM0–31 / SMx_CLKDIV / SMx_EXECCTRL / SMx_SHIFTCTRL / SMx_PINCTRL）；GPIO 控制（GPIOx_CTRL（0x40014000+8*n）/ GPIO_OUT / GPIO_OE / GPIO_IN / GPIO_IRQ）；迁移动作/验收：用目标 HAL/LL 或 SDK 重建外设初始化；核对寄存器名/位域/时钟使能/复位值差异，不直接复制寄存器操作。
6. **错误码与诊断** — RP2350 侧：RP2350 示例：UF2 file not recognized / 拖入后无反应；RP2040 侧：RP2040 示例：UF2 file not recognized / 拖入后无反应；从 RP2350 迁到 RP2040 时执行并验收：建立错误码/现象对照表与诊断命令；先查供电/时钟/复位/引脚复用，再查协议与上层应用。
7. **量产与恢复路径**：源（RP2350）源平台：RP2350；目标（RP2040）目标平台：RP2040；迁移动作/验收：锁定量产工具/固件版本/签名/读保护/熔丝/APPROTECT/RDP 配置；演练擦除/救砖/恢复与产线测试夹具。
8. **RTC/低功耗时钟** — RP2350 侧：RP2350：双核 Cortex-M33 或 RISC-V Hazard3 150 MHz；RP2040 侧：RP2040：双核 Cortex-M0+ 133 MHz；从 RP2350 迁到 RP2040 时执行并验收：迁移 32.768kHz/高速晶振负载电容与起振等待；核对 RTC 备份域/电池、日历格式、唤醒周期与时钟故障标志；实测睡眠电流与唤醒时间。
9. **GPIO 与外设 API**：源（RP2350）Pico SDK：Pico SDK: gpio_init(pin); gpio_set_dir(pin, GPIO_OUT); gpio_put(pin, 1)；目标（RP2040）Pico SDK：Pico SDK: gpio_init(pin); gpio_set_dir(pin, GPIO_OUT); gpio_put(pin, 1)；迁移动作/验收：先把 GPIO/UART/I2C/SPI 抽成板级接口，再逐项替换为 Pico SDK 实现；保留统一超时/错误码。
10. **GPIO 上电默认态与输出驱动** — RP2350 侧：RP2350 上电默认：3.3V 逻辑（GPIO 非 5V 容忍）；VSYS 1.8–5.5V；输出能力见数据手册；RP2040 侧：RP2040 上电默认：3.3V 逻辑（GPIO 非 5V 容忍）；VSYS 1.8–5.5V；输出能力见数据手册；从 RP2350 迁到 RP2040 时执行并验收：列出复位后默认方向/电平、上下拉、驱动电流与 5V 容忍；外接继电器/MOSFET 加默认下拉防误动作；必要时加缓冲/电平转换。
11. **DMA、缓存与内存**：源（RP2350）RP2350 内存/存储：520 KB SRAM + 4 MB QSPI Flash（Pico 2）；OTP 8 KB；目标（RP2040）RP2040 内存/存储：264 KB SRAM + 2 MB QSPI Flash（Pico）；无内部 Flash；迁移动作/验收：核对 DMA 通道/请求映射、缓冲区对齐与可访问内存区域；有 Cache 的目标平台需 clean/invalidate；测量栈与堆余量。
12. **低功耗与唤醒** — RP2350 侧：RP2350：3.3V 逻辑（GPIO 非 5V 容忍）；VSYS 1.8–5.5V，按 SDK 低功耗模式配置；RP2040 侧：RP2040：3.3V 逻辑（GPIO 非 5V 容忍）；VSYS 1.8–5.5V，按 SDK 低功耗模式配置；从 RP2350 迁到 RP2040 时执行并验收：列出 Sleep/Stop/Standby 或 LPM/dormant/System OFF 的时钟域、内存保持与唤醒源差异；实测 µA 电流与唤醒时间。

## 对照表

| 迁移项 | 源平台：RP2350 | 目标平台：RP2040 | 迁移动作/验收 |
| --- | --- | --- | --- |
| 工具链构建 | RP2350：'arm-none-eabi-gcc --version && cmake --version && ninja --version' | RP2040：'arm-none-eabi-gcc --version && cmake --version && ninja --version' | 固定 SDK/工具链版本；重建工程/CMake/Makefile/板级配置；CI 保存构建产物与 size 报告 |
| 时钟与主频 | RP2350：双核 Cortex-M33 或 RISC-V Hazard3 150 MHz | RP2040：双核 Cortex-M0+ 133 MHz | 按目标时钟树重配 PLL/分频/Flash latency；重算 UART 波特率、PWM 周期、定时器 tick 与软件延时 |
| 启动配置与下载 | RP2350 启动/调试：BOOTSEL、SWDIO/SWCLK（调试排针） | RP2040 启动/调试：BOOTSEL、SWDIO/SWCLK（调试排针） | 迁移 BOOT/strapping/BOOTSEL/BOOT0/复位按键与测试点；烧录前备份原固件并确认能进入恢复模式 |
| 引脚复用表与原理图核对 | RP2350 引脚示例：GP0、GP1、GP2 | RP2040 引脚示例：GP0、GP1、GP2 | 在原理图/引脚分配表逐脚标注目标复用功能、默认电平、上下拉与占用外设；交叉检查 strapping/BOOT/Flash/调试脚；评审后再改板/焊接 |
| 外设寄存器模型 | 源外设示例：PIO 状态机（PIO_CTRL / PIO_TXF0–3 / PIO_RXF0–3 / PIO_INSTR_MEM0–31 / SMx_CLKDIV / SMx_EXECCTRL / SMx_SHIFTCTRL / SMx_PINCTRL）；GPIO 控制（GPIOx_CTRL（0x40014000+8*n）/ GPIO_OUT / GPIO_OE / GPIO_IN / GPIO_IRQ） | 目标外设示例：PIO 状态机（PIO_CTRL / PIO_TXF0–3 / PIO_RXF0–3 / PIO_INSTR_MEM0–31 / SMx_CLKDIV / SMx_EXECCTRL / SMx_SHIFTCTRL / SMx_PINCTRL）；GPIO 控制（GPIOx_CTRL（0x40014000+8*n）/ GPIO_OUT / GPIO_OE / GPIO_IN / GPIO_IRQ） | 用目标 HAL/LL 或 SDK 重建外设初始化；核对寄存器名/位域/时钟使能/复位值差异，不直接复制寄存器操作 |
| 错误码与诊断 | RP2350 示例：UF2 file not recognized / 拖入后无反应 | RP2040 示例：UF2 file not recognized / 拖入后无反应 | 建立错误码/现象对照表与诊断命令；先查供电/时钟/复位/引脚复用，再查协议与上层应用 |

## 命令 / 代码片段

```bash
# 目标平台 bring-up / 迁移验证命令：RP2040
# 主题：从 RP2350 迁到 RP2040：时钟与延时
# 工具链检查（pico-sdk v2.1.x / GCC 13.x）
arm-none-eabi-gcc --version && cmake --version && ninja --version
# 获取 SDK/子模块（pico-sdk v2.1.x）
git clone https://github.com/raspberrypi/pico-sdk.git && cd pico-sdk && git submodule update --init
# CMake 配置（pico-sdk v2.1.x / CMake 3.25+）
cmake -B build -G Ninja -DPICO_BOARD=pico -DPICO_PLATFORM=rp2040
# 构建（pico-sdk v2.1.x）
cmake --build build -j
```

## 使用与核验建议

排查 RP2040 的「从 RP2350 迁到 RP2040：时钟与延时」问题时，先对照本表确认 Raspberry Pi Pico W 的默认态与硬件连接，再验证软件配置；不要一次修改多个寄存器/接线，修复后补一条回归测试防止复发。

## 易错点与边界条件

- 易错点：**工具链构建**：源（RP2350）RP2350：`arm-none-eabi-gcc --version && cmake --version && ninja --version`；目标（RP2040）RP2040：`arm-none-eabi-gcc --version && cmake --version &。
- 迁移边界：跨平台时先验证最小系统、时钟/电平/引脚复用与错误处理，再逐项搬外设；不要直接复制寄存器地址与位定义。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 RP2040 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移步骤（从 RP2350 迁到 RP2040）

- 从 RP2350 迁到 RP2040 的步骤 1：冻结源工程与测试基线，备份源固件、配置、所有引脚/时钟/外设表与当前可复现构建命令。
- 从 RP2350 迁到 RP2040 的步骤 2：做目标平台最小系统 bring-up（供电、复位、时钟、调试/串口），先跑通点灯与串口日志。
- 从 RP2350 迁到 RP2040 的步骤 3：按迁移对照表逐项替换引脚复用、时钟树、GPIO/总线/中断/定时器/DMA 与存储驱动，每改一项立即上板验证。
- 从 RP2350 迁到 RP2040 的步骤 4：重跑外设与边界测试（满负载/低功耗/掉电/错误注入），对比源平台指标并记录差异。
- 从 RP2350 迁到 RP2040 的步骤 5：锁定工具链/固件版本与下载恢复路径，评审迁移清单后归档回归报告。

## 来源与口径

- Raspberry Pi RP2040 Datasheet (2024 版), Chapter 2 Pinout / Chapter 3 PIO / Chapter 4 Peripherals
- Raspberry Pi Pico Datasheet & Hardware Design with RP2040（2026-12 核验）
- Raspberry Pi Pico Python SDK & pico-sdk v2.1.x Documentation
- 源/目标平台官方 Migration Guide、Datasheet、Reference Manual 与 SDK 文档（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：移植/验证 / r01-rp2040-porting-001](./r01-rp2040-porting-001.md)

---

**上一篇**：[RP2040 移植/验证速查表：从 RP2040 迁到 STM32F4：GPIO 与引脚映射（R](./r01-rp2040-porting-001.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[RP2040 移植/验证速查表：从 RP2040 迁到 ESP32-S3：UART/I2C/SP](./r01-rp2040-porting-003.md)
