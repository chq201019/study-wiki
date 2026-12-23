---
title: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 移植/验证速查表：从全志 H3/H6/A64/D1 迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson：存储/NVS 与掉电保护（NanoPi R5S）"
description: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 移植/验证速查表：从全志 H3/H6/A64/D1 迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson：存储/NVS 与掉电保护；适用 NanoPi R5S 与 Debian / Ubuntu / Armbian / JetPack 6.x；libgpiod v2.x；config-pin / Jetson.GPIO。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/移植/验证"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "移植/验证"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson / NanoPi R5S / Debian / Ubuntu / Armbian / JetPack 6.x；libgpiod v2.x；config-pin / Jetson.GPIO"
sources:
  - "BeagleBone Black System Reference Manual Rev C（P8/P9 header & pinmux）"
  - "NVIDIA Jetson Linux Developer Guide & Jetson Orin Nano Carrier Board Spec（2026-12 核验）"
  - "LicheeRV Dock / NanoPi / Orange Pi Hardware Documentation（2026-12 核验）"
  - "源/目标平台官方 Migration Guide、Datasheet、Reference Manual 与 SDK 文档（2026-12 核验）"
---

# BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 移植/验证速查表：从全志 H3/H6/A64/D1 迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson：存储/NVS 与掉电保护（NanoPi R5S）

> **适用型号/版本**：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson（代表型号：NanoPi R5S）｜ **SDK/工具链**：Debian / Ubuntu / Armbian / JetPack 6.x；libgpiod v2.x；config-pin / Jetson.GPIO ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：NanoPi R5S（BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson）
- 芯片/内核：Cortex-A7/A53/A55/A76/A78 + RISC-V（按板卡）
- 存储/SDK 版本：512 MB–16 GB LPDDR/DDR；microSD / eMMC / NVMe 启动；Debian / Ubuntu / Armbian / JetPack 6.x；libgpiod v2.x；config-pin / Jetson.GPIO
- 文档版本：BeagleBone Black System Reference Manual Rev C（P8/P9 header & pinmux）
- 表型/平台组：移植/验证（linux-sbc）
- 核验日期：2026-12-16

## 12 个核心要点

1. **引脚/排针映射**：源（全志 H3/H6/A64/D1）源全志 H3/H6/A64/D1 代表引脚：PA0–PA7、PA8–PA15、PB0–PB7；目标（BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson）目标 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 代表引脚：BeagleBone P9_12、BeagleBone P8_11、BeagleBone ADC P9_39–P9_33；迁移动作/验收：建立逐脚映射表：电源/地/复位/BOOT/调试脚先锁定，再映射通用 IO；目标复用选择按数据手册 Pin Definitions 与 BeagleBone Black System Reference Manual Rev C（P8/P9 header & pinmux） 复核。
2. **串口日志与可观测性** — 全志 H3/H6/A64/D1 侧：全志 H3/H6/A64/D1：Armbian / Debian / Tina Linux (D1) / OpenWrt；libgpiod v2.x；sunxi-fel；BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 侧：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson：Debian / Ubuntu / Armbian / JetPack 6.x；libgpiod v2.x；config-pin / Jetson.GPIO；从全志 H3/H6/A64/D1 迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 时执行并验收：统一日志级别/时间戳/后端（UART/RTT/USB）；保留启动日志；HardFault/panic 输出回溯与复位原因。
3. **低功耗与唤醒**：源（全志 H3/H6/A64/D1）全志 H3/H6/A64/D1：GPIO 3.3V 逻辑；板级排针按厂商原理图；部分引脚 1.8V 域，按 SDK 低功耗模式配置；目标（BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson）BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson：GPIO 3.3V 逻辑（Jetson 载板按型号）；BeagleBone ADC 1.8V 最大，按 SDK 低功耗模式配置；迁移动作/验收：列出 Sleep/Stop/Standby 或 LPM/dormant/System OFF 的时钟域、内存保持与唤醒源差异；实测 µA 电流与唤醒时间。
4. **GPIO 上电默认态与输出驱动** — 全志 H3/H6/A64/D1 侧：全志 H3/H6/A64/D1 上电默认：GPIO 3.3V 逻辑；板级排针按厂商原理图；部分引脚 1.8V 域；输出能力见数据手册；BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 侧：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 上电默认：GPIO 3.3V 逻辑（Jetson 载板按型号）；BeagleBone ADC 1.8V 最大；输出能力见数据手册；从全志 H3/H6/A64/D1 迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 时执行并验收：列出复位后默认方向/电平、上下拉、驱动电流与 5V 容忍；外接继电器/MOSFET 加默认下拉防误动作；必要时加缓冲/电平转换。
5. **烧录与调试**：源（全志 H3/H6/A64/D1）全志 H3/H6/A64/D1：`gpioget gpiochip0 17`；目标（BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson）BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson：`gpioget gpiochip0 17`；迁移动作/验收：替换烧录器/调试探针/命令；确认目标供电、共地、SWD/ISP/UART 线序与驱动权限；保留恢复手段。
6. **DMA、缓存与内存** — 全志 H3/H6/A64/D1 侧：全志 H3/H6/A64/D1 内存/存储：512 MB–4 GB DDR3/LPDDR3；microSD / eMMC / SPI NOR 启动；BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 侧：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 内存/存储：512 MB–16 GB LPDDR/DDR；microSD / eMMC / NVMe 启动；从全志 H3/H6/A64/D1 迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 时执行并验收：核对 DMA 通道/请求映射、缓冲区对齐与可访问内存区域；有 Cache 的目标平台需 clean/invalidate；测量栈与堆余量。
7. **中断与定时器**：源（全志 H3/H6/A64/D1）全志 H3/H6/A64/D1：Cortex-A7 (H3/A64) / A53 (H6) / RISC-V XuanTie C906 (D1) 的中断/定时器体系；目标（BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson）BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson：Cortex-A7/A53/A55/A76/A78 + RISC-V（按板卡） 的中断/定时器体系；迁移动作/验收：重排向量表/优先级/清除标志方式；重配 Timer/PWM；中断服务保持短小，RTOS 下使用 FromISR/同步原语。
8. **中断优先级与实时性** — 全志 H3/H6/A64/D1 侧：全志 H3/H6/A64/D1 中断/RTOS：Armbian / Debian / Tina Linux (D1) / OpenWrt；libgpiod v2.x；sunxi-fel；BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 侧：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 中断/RTOS：Debian / Ubuntu / Armbian / JetPack 6.x；libgpiod v2.x；config-pin / Jetson.GPIO；从全志 H3/H6/A64/D1 迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 时执行并验收：重排中断优先级/向量表/分组；确认 ISR 时长与抖动；RTOS 下使用 FromISR/同步对象；测量最坏中断延迟与任务栈高水位。
9. **错误码与诊断**：源（全志 H3/H6/A64/D1）全志 H3/H6/A64/D1 示例：Permission denied: /dev/i2c-1 / dev/gpiochip0 / dev/spidev0.0；目标（BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson）BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 示例：Permission denied: /dev/i2c-1 / dev/gpiochip0 / dev/spidev0.0；迁移动作/验收：建立错误码/现象对照表与诊断命令；先查供电/时钟/复位/引脚复用，再查协议与上层应用。
10. **启动配置与下载** — 全志 H3/H6/A64/D1 侧：全志 H3/H6/A64/D1 启动/调试：microSD / eMMC / FEL、UART0 console 115200 8N1；BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 侧：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 启动/调试：microSD / eMMC / UART、UART console / SSH；从全志 H3/H6/A64/D1 迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 时执行并验收：迁移 BOOT/strapping/BOOTSEL/BOOT0/复位按键与测试点；烧录前备份原固件并确认能进入恢复模式。
11. **DMA 通道与缓存一致性**：源（全志 H3/H6/A64/D1）全志 H3/H6/A64/D1 存储/DMA：512 MB–4 GB DDR3/LPDDR3；microSD / eMMC / SPI NOR 启动；目标（BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson）BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 存储/DMA：512 MB–16 GB LPDDR/DDR；microSD / eMMC / NVMe 启动；迁移动作/验收：核对 DMA 通道/请求/触发源、缓冲区地址对齐与可访问区域；有 Cache 的目标做 clean/invalidate；用轮询/中断结果对比 DMA 数据。
12. **UART/I2C/SPI 外设参数** — 全志 H3/H6/A64/D1 侧：全志 H3/H6/A64/D1 外设示例：GPIO 字符设备（/dev/gpiochipN；libgpiod v2 API（gpiod_chip_open / line request）；/sys/class/gpio（旧））；pinctrl / pinmux（设备树 pinctrl 节点（rockchip,pins / sunxi-pins / brcm,pins）；config.txt/dtoverlay；config-pin（BBB））；BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 侧：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 外设示例：GPIO 字符设备（/dev/gpiochipN；libgpiod v2 API（gpiod_chip_open / line request）；/sys/class/gpio（旧））；pinctrl / pinmux（设备树 pinctrl 节点（rockchip,pins / sunxi-pins / brcm,pins）；config.txt/dtoverlay；config-pin（BBB））；从全志 H3/H6/A64/D1 迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 时执行并验收：逐项对照波特率/时钟源、I2C 地址与上拉、SPI CPOL/CPHA/位宽/片选、DMA/中断/FIFO 深度；先回环或扫描验证再挂真实模块。

## 对照表

| 迁移项 | 源平台：全志 H3/H6/A64/D1 | 目标平台：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson | 迁移动作/验收 |
| --- | --- | --- | --- |
| 引脚/排针映射 | 源全志 H3/H6/A64/D1 代表引脚：PA0–PA7、PA8–PA15、PB0–PB7 | 目标 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 代表引脚：BeagleBone P9_12、BeagleBone P8_11、BeagleBone ADC P9_39–P9_33 | 建立逐脚映射表：电源/地/复位/BOOT/调试脚先锁定，再映射通用 IO；目标复用选择按数据手册 Pin Definitions 与 BeagleBone Black System Reference Manual Rev C（P8/P9 header & pinmux） 复核 |
| 串口日志与可观测性 | 全志 H3/H6/A64/D1：Armbian / Debian / Tina Linux (D1) / OpenWrt；libgpiod v2.x；sunxi-fel | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson：Debian / Ubuntu / Armbian / JetPack 6.x；libgpiod v2.x；config-pin / Jetson.GPIO | 统一日志级别/时间戳/后端（UART/RTT/USB）；保留启动日志；HardFault/panic 输出回溯与复位原因 |
| 低功耗与唤醒 | 全志 H3/H6/A64/D1：GPIO 3.3V 逻辑；板级排针按厂商原理图；部分引脚 1.8V 域，按 SDK 低功耗模式配置 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson：GPIO 3.3V 逻辑（Jetson 载板按型号）；BeagleBone ADC 1.8V 最大，按 SDK 低功耗模式配置 | 列出 Sleep/Stop/Standby 或 LPM/dormant/System OFF 的时钟域、内存保持与唤醒源差异；实测 µA 电流与唤醒时间 |
| GPIO 上电默认态与输出驱动 | 全志 H3/H6/A64/D1 上电默认：GPIO 3.3V 逻辑；板级排针按厂商原理图；部分引脚 1.8V 域；输出能力见数据手册 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 上电默认：GPIO 3.3V 逻辑（Jetson 载板按型号）；BeagleBone ADC 1.8V 最大；输出能力见数据手册 | 列出复位后默认方向/电平、上下拉、驱动电流与 5V 容忍；外接继电器/MOSFET 加默认下拉防误动作；必要时加缓冲/电平转换 |
| 烧录与调试 | 全志 H3/H6/A64/D1：'gpioget gpiochip0 17' | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson：'gpioget gpiochip0 17' | 替换烧录器/调试探针/命令；确认目标供电、共地、SWD/ISP/UART 线序与驱动权限；保留恢复手段 |
| DMA、缓存与内存 | 全志 H3/H6/A64/D1 内存/存储：512 MB–4 GB DDR3/LPDDR3；microSD / eMMC / SPI NOR 启动 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 内存/存储：512 MB–16 GB LPDDR/DDR；microSD / eMMC / NVMe 启动 | 核对 DMA 通道/请求映射、缓冲区对齐与可访问内存区域；有 Cache 的目标平台需 clean/invalidate；测量栈与堆余量 |

## 命令 / 代码片段

```bash
# 目标平台 bring-up / 迁移验证命令：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson
# 主题：从 全志 H3/H6/A64/D1 迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson：存储/NVS 与掉电保护
# GPIO 总览（libgpiod v2.x）
gpiodetect && gpioinfo
# 读取 GPIO（libgpiod v2.x（较新语法））
gpioget gpiochip0 17
# 设置 GPIO 输出（libgpiod v2.x）
gpioset gpiochip0 17=1
# 查找 GPIO 名（libgpiod v2.x）
gpiofind GPIO17
```

## 使用与核验建议

在 NanoPi R5S 上落实「从全志 H3/H6/A64/D1 迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson：存储/NVS 与掉电保护」时，建议先跑最小例程验证时钟与串口，再接入本表列出的外设/命令；遇到异常按「供电→时钟→复位/BOOT→引脚复用→电平→协议」顺序排除。

## 易错点与边界条件

- 易错点：**引脚/排针映射**：源（全志 H3/H6/A64/D1）源全志 H3/H6/A64/D1 代表引脚：PA0–PA7、PA8–PA15、PB0–PB7；目标（BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson）目标 BeagleBone/OrangePi/NanoPi/Lichee。
- 迁移边界：跨平台时先验证最小系统、时钟/电平/引脚复用与错误处理，再逐项搬外设；不要直接复制寄存器地址与位定义。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移步骤（从全志 H3/H6/A64/D1 迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson）

- 从全志 H3/H6/A64/D1 迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 的步骤 1：冻结源工程与测试基线，备份源固件、配置、所有引脚/时钟/外设表与当前可复现构建命令。
- 从全志 H3/H6/A64/D1 迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 的步骤 2：做目标平台最小系统 bring-up（供电、复位、时钟、调试/串口），先跑通点灯与串口日志。
- 从全志 H3/H6/A64/D1 迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 的步骤 3：按迁移对照表逐项替换引脚复用、时钟树、GPIO/总线/中断/定时器/DMA 与存储驱动，每改一项立即上板验证。
- 从全志 H3/H6/A64/D1 迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 的步骤 4：重跑外设与边界测试（满负载/低功耗/掉电/错误注入），对比源平台指标并记录差异。
- 从全志 H3/H6/A64/D1 迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 的步骤 5：锁定工具链/固件版本与下载恢复路径，评审迁移清单后归档回归报告。

## 来源与口径

- BeagleBone Black System Reference Manual Rev C（P8/P9 header & pinmux）
- NVIDIA Jetson Linux Developer Guide & Jetson Orin Nano Carrier Board Spec（2026-12 核验）
- LicheeRV Dock / NanoPi / Orange Pi Hardware Documentation（2026-12 核验）
- 源/目标平台官方 Migration Guide、Datasheet、Reference Manual 与 SDK 文档（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：移植/验证 / r01-other-sbc-porting-003](./r01-other-sbc-porting-003.md)

---

**上一篇**：[BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 移植/验证](./r01-other-sbc-porting-007.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 移植/验证](./r01-other-sbc-porting-009.md)
