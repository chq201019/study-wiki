---
title: "RP2040 移植/验证速查表：从 RP2350 迁到 RP2040：调试/日志与错误码（Raspberry Pi Pico W）"
description: "RP2040 移植/验证速查表：从 RP2350 迁到 RP2040：调试/日志与错误码；适用 Raspberry Pi Pico W 与 pico-sdk v2.1.x / MicroPython v1.24.x / arduino-pico 4.x。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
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

# RP2040 移植/验证速查表：从 RP2350 迁到 RP2040：调试/日志与错误码（Raspberry Pi Pico W）

> **适用型号/版本**：RP2040（代表型号：Raspberry Pi Pico W）｜ **SDK/工具链**：pico-sdk v2.1.x / MicroPython v1.24.x / arduino-pico 4.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：Raspberry Pi Pico W（RP2040）
- 芯片/内核：双核 Cortex-M0+ 133 MHz
- 存储/SDK 版本：264 KB SRAM + 2 MB QSPI Flash（Pico）；无内部 Flash；pico-sdk v2.1.x / MicroPython v1.24.x / arduino-pico 4.x
- 文档版本：Raspberry Pi RP2040 Datasheet (2024 版), Chapter 2 Pinout / Chapter 3 PIO / Chapter 4 Peripherals
- 表型/平台组：移植/验证（rp2040-rp2350）
- 核验日期：2026-12-16

## 12 个核心要点

1. **RTC/低功耗时钟**：源（RP2350）RP2350：双核 Cortex-M33 或 RISC-V Hazard3 150 MHz；目标（RP2040）RP2040：双核 Cortex-M0+ 133 MHz；迁移动作/验收：迁移 32.768kHz/高速晶振负载电容与起振等待；核对 RTC 备份域/电池、日历格式、唤醒周期与时钟故障标志；实测睡眠电流与唤醒时间。
2. **安全/量产配置与回归归档** — RP2350 侧：RP2350：pico-sdk v2.1.x+ / MicroPython v1.25.x；RP2040 侧：RP2040：pico-sdk v2.1.x / MicroPython v1.24.x / arduino-pico 4.x；从 RP2350 迁到 RP2040 时执行并验收：对比读保护/调试锁定/安全启动/密钥/熔丝配置差异，明确量产开放与锁定状态；归档迁移差异表、测试记录、固件版本与恢复说明。
3. **GPIO 上电默认态与输出驱动**：源（RP2350）RP2350 上电默认：3.3V 逻辑（GPIO 非 5V 容忍）；VSYS 1.8–5.5V；输出能力见数据手册；目标（RP2040）RP2040 上电默认：3.3V 逻辑（GPIO 非 5V 容忍）；VSYS 1.8–5.5V；输出能力见数据手册；迁移动作/验收：列出复位后默认方向/电平、上下拉、驱动电流与 5V 容忍；外接继电器/MOSFET 加默认下拉防误动作；必要时加缓冲/电平转换。
4. **启动配置与下载** — RP2350 侧：RP2350 启动/调试：BOOTSEL、SWDIO/SWCLK（调试排针）；RP2040 侧：RP2040 启动/调试：BOOTSEL、SWDIO/SWCLK（调试排针）；从 RP2350 迁到 RP2040 时执行并验收：迁移 BOOT/strapping/BOOTSEL/BOOT0/复位按键与测试点；烧录前备份原固件并确认能进入恢复模式。
5. **DMA、缓存与内存**：源（RP2350）RP2350 内存/存储：520 KB SRAM + 4 MB QSPI Flash（Pico 2）；OTP 8 KB；目标（RP2040）RP2040 内存/存储：264 KB SRAM + 2 MB QSPI Flash（Pico）；无内部 Flash；迁移动作/验收：核对 DMA 通道/请求映射、缓冲区对齐与可访问内存区域；有 Cache 的目标平台需 clean/invalidate；测量栈与堆余量。
6. **ADC/PWM/定时器精度** — RP2350 侧：RP2350：3.3V 逻辑（GPIO 非 5V 容忍）；VSYS 1.8–5.5V；RP2040 侧：RP2040：3.3V 逻辑（GPIO 非 5V 容忍）；VSYS 1.8–5.5V；从 RP2350 迁到 RP2040 时执行并验收：核对 ADC 位数/通道/参考电压/采样时间与 PWM 时钟/分辨率/极性；用已知电压/占空比和示波器测量验收；更新换算公式与校准。
7. **外设寄存器模型**：源（RP2350）源外设示例：PIO 状态机（PIO_CTRL / PIO_TXF0–3 / PIO_RXF0–3 / PIO_INSTR_MEM0–31 / SMx_CLKDIV / SMx_EXECCTRL / SMx_SHIFTCTRL / SMx_PINCTRL）；GPIO 控制（GPIOx_CTRL（0x40014000+8*n）/ GPIO_OUT / GPIO_OE / GPIO_IN / GPIO_IRQ）；目标（RP2040）目标外设示例：PIO 状态机（PIO_CTRL / PIO_TXF0–3 / PIO_RXF0–3 / PIO_INSTR_MEM0–31 / SMx_CLKDIV / SMx_EXECCTRL / SMx_SHIFTCTRL / SMx_PINCTRL）；GPIO 控制（GPIOx_CTRL（0x40014000+8*n）/ GPIO_OUT / GPIO_OE / GPIO_IN / GPIO_IRQ）；迁移动作/验收：用目标 HAL/LL 或 SDK 重建外设初始化；核对寄存器名/位域/时钟使能/复位值差异，不直接复制寄存器操作。
8. **中断与定时器** — RP2350 侧：RP2350：双核 Cortex-M33 或 RISC-V Hazard3 150 MHz 的中断/定时器体系；RP2040 侧：RP2040：双核 Cortex-M0+ 133 MHz 的中断/定时器体系；从 RP2350 迁到 RP2040 时执行并验收：重排向量表/优先级/清除标志方式；重配 Timer/PWM；中断服务保持短小，RTOS 下使用 FromISR/同步原语。
9. **存储与配置迁移**：源（RP2350）RP2350：520 KB SRAM + 4 MB QSPI Flash（Pico 2）；OTP 8 KB；目标（RP2040）RP2040：264 KB SRAM + 2 MB QSPI Flash（Pico）；无内部 Flash；迁移动作/验收：迁移分区表/链接脚本/EEPROM/NVS/FRAM 布局；数据加版本号、CRC 与掉电保护；保留回滚/双备份。
10. **低功耗与唤醒** — RP2350 侧：RP2350：3.3V 逻辑（GPIO 非 5V 容忍）；VSYS 1.8–5.5V，按 SDK 低功耗模式配置；RP2040 侧：RP2040：3.3V 逻辑（GPIO 非 5V 容忍）；VSYS 1.8–5.5V，按 SDK 低功耗模式配置；从 RP2350 迁到 RP2040 时执行并验收：列出 Sleep/Stop/Standby 或 LPM/dormant/System OFF 的时钟域、内存保持与唤醒源差异；实测 µA 电流与唤醒时间。
11. **引脚复用表与原理图核对**：源（RP2350）RP2350 引脚示例：GP0、GP1、GP2；目标（RP2040）RP2040 引脚示例：GP0、GP1、GP2；迁移动作/验收：在原理图/引脚分配表逐脚标注目标复用功能、默认电平、上下拉与占用外设；交叉检查 strapping/BOOT/Flash/调试脚；评审后再改板/焊接。
12. **烧录与调试** — RP2350 侧：RP2350：`git clone https://github.com/raspberrypi/pico-sdk.git && cd pico-sdk && git submodule update --init`；RP2040 侧：RP2040：`git clone https://github.com/raspberrypi/pico-sdk.git && cd pico-sdk && git submodule update --init`；从 RP2350 迁到 RP2040 时执行并验收：替换烧录器/调试探针/命令；确认目标供电、共地、SWD/ISP/UART 线序与驱动权限；保留恢复手段。

## 对照表

| 迁移项 | 源平台：RP2350 | 目标平台：RP2040 | 迁移动作/验收 |
| --- | --- | --- | --- |
| RTC/低功耗时钟 | RP2350：双核 Cortex-M33 或 RISC-V Hazard3 150 MHz | RP2040：双核 Cortex-M0+ 133 MHz | 迁移 32.768kHz/高速晶振负载电容与起振等待；核对 RTC 备份域/电池、日历格式、唤醒周期与时钟故障标志；实测睡眠电流与唤醒时间 |
| 安全/量产配置与回归归档 | RP2350：pico-sdk v2.1.x+ / MicroPython v1.25.x | RP2040：pico-sdk v2.1.x / MicroPython v1.24.x / arduino-pico 4.x | 对比读保护/调试锁定/安全启动/密钥/熔丝配置差异，明确量产开放与锁定状态；归档迁移差异表、测试记录、固件版本与恢复说明 |
| GPIO 上电默认态与输出驱动 | RP2350 上电默认：3.3V 逻辑（GPIO 非 5V 容忍）；VSYS 1.8–5.5V；输出能力见数据手册 | RP2040 上电默认：3.3V 逻辑（GPIO 非 5V 容忍）；VSYS 1.8–5.5V；输出能力见数据手册 | 列出复位后默认方向/电平、上下拉、驱动电流与 5V 容忍；外接继电器/MOSFET 加默认下拉防误动作；必要时加缓冲/电平转换 |
| 启动配置与下载 | RP2350 启动/调试：BOOTSEL、SWDIO/SWCLK（调试排针） | RP2040 启动/调试：BOOTSEL、SWDIO/SWCLK（调试排针） | 迁移 BOOT/strapping/BOOTSEL/BOOT0/复位按键与测试点；烧录前备份原固件并确认能进入恢复模式 |
| DMA、缓存与内存 | RP2350 内存/存储：520 KB SRAM + 4 MB QSPI Flash（Pico 2）；OTP 8 KB | RP2040 内存/存储：264 KB SRAM + 2 MB QSPI Flash（Pico）；无内部 Flash | 核对 DMA 通道/请求映射、缓冲区对齐与可访问内存区域；有 Cache 的目标平台需 clean/invalidate；测量栈与堆余量 |
| ADC/PWM/定时器精度 | RP2350：3.3V 逻辑（GPIO 非 5V 容忍）；VSYS 1.8–5.5V | RP2040：3.3V 逻辑（GPIO 非 5V 容忍）；VSYS 1.8–5.5V | 核对 ADC 位数/通道/参考电压/采样时间与 PWM 时钟/分辨率/极性；用已知电压/占空比和示波器测量验收；更新换算公式与校准 |

## 命令 / 代码片段

```bash
# 目标平台 bring-up / 迁移验证命令：RP2040
# 主题：从 RP2350 迁到 RP2040：调试/日志与错误码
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

排查 RP2040 的「从 RP2350 迁到 RP2040：调试/日志与错误码」问题时，先对照本表确认 Raspberry Pi Pico W 的默认态与硬件连接，再验证软件配置；不要一次修改多个寄存器/接线，修复后补一条回归测试防止复发。

## 易错点与边界条件

- 易错点：**RTC/低功耗时钟**：源（RP2350）RP2350：双核 Cortex-M33 或 RISC-V Hazard3 150 MHz；目标（RP2040）RP2040：双核 Cortex-M0+ 133 MHz；迁移动作/验收：迁移 32.768kHz/高速晶振负载电容与起振等待；核对 RTC 备份域/电池、日历格。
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
- [相关速查表：移植/验证 / r01-rp2040-porting-006](./r01-rp2040-porting-006.md)

---

**上一篇**：[RP2040 移植/验证速查表：从 RP2040 迁到 STM32F4：工具链与烧录（RP204](./r01-rp2040-porting-009.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[RP2040 移植/验证速查表：从 RP2040 迁到 ESP32-S3：回归验证清单（RP20](./r01-rp2040-porting-011.md)
