---
title: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 移植/验证速查表：从树莓派 3/4/5/Zero 迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson：ADC/PWM 模拟外设（Jetson Orin Nano）"
description: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 移植/验证速查表：从树莓派 3/4/5/Zero 迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson：ADC/PWM 模拟外设；适用 Jetson Orin Nano 与 Debian / Ubuntu / Armbian / JetPack 6.x；libgpiod v2.x；config-pin / Jetson.GPIO。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/移植/验证"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "移植/验证"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson / Jetson Orin Nano / Debian / Ubuntu / Armbian / JetPack 6.x；libgpiod v2.x；config-pin / Jetson.GPIO"
sources:
  - "BeagleBone Black System Reference Manual Rev C（P8/P9 header & pinmux）"
  - "NVIDIA Jetson Linux Developer Guide & Jetson Orin Nano Carrier Board Spec（2026-12 核验）"
  - "LicheeRV Dock / NanoPi / Orange Pi Hardware Documentation（2026-12 核验）"
  - "源/目标平台官方 Migration Guide、Datasheet、Reference Manual 与 SDK 文档（2026-12 核验）"
---

# BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 移植/验证速查表：从树莓派 3/4/5/Zero 迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson：ADC/PWM 模拟外设（Jetson Orin Nano）

> **适用型号/版本**：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson（代表型号：Jetson Orin Nano）｜ **SDK/工具链**：Debian / Ubuntu / Armbian / JetPack 6.x；libgpiod v2.x；config-pin / Jetson.GPIO ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：Jetson Orin Nano（BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson）
- 芯片/内核：Cortex-A7/A53/A55/A76/A78 + RISC-V（按板卡）
- 存储/SDK 版本：512 MB–16 GB LPDDR/DDR；microSD / eMMC / NVMe 启动；Debian / Ubuntu / Armbian / JetPack 6.x；libgpiod v2.x；config-pin / Jetson.GPIO
- 文档版本：BeagleBone Black System Reference Manual Rev C（P8/P9 header & pinmux）
- 表型/平台组：移植/验证（linux-sbc）
- 核验日期：2026-12-16

## 12 个核心要点

1. **DMA、缓存与内存**：源（树莓派 3/4/5/Zero）树莓派 3/4/5/Zero 内存/存储：512 MB–8 GB LPDDR；启动介质 microSD / USB / NVMe（Pi 5）；目标（BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson）BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 内存/存储：512 MB–16 GB LPDDR/DDR；microSD / eMMC / NVMe 启动；迁移动作/验收：核对 DMA 通道/请求映射、缓冲区对齐与可访问内存区域；有 Cache 的目标平台需 clean/invalidate；测量栈与堆余量。
2. **中断优先级与实时性** — 树莓派 3/4/5/Zero 侧：树莓派 3/4/5/Zero 中断/RTOS：Raspberry Pi OS Bookworm/Trixie 64-bit / kernel 6.6/6.12；libgpiod v2.x / gpiozero；BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 侧：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 中断/RTOS：Debian / Ubuntu / Armbian / JetPack 6.x；libgpiod v2.x；config-pin / Jetson.GPIO；从树莓派 3/4/5/Zero 迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 时执行并验收：重排中断优先级/向量表/分组；确认 ISR 时长与抖动；RTOS 下使用 FromISR/同步对象；测量最坏中断延迟与任务栈高水位。
3. **中断与定时器**：源（树莓派 3/4/5/Zero）树莓派 3/4/5/Zero：BCM2837 (A53) / BCM2711 (A72) / BCM2712 (A76) + RP1（Pi 5） 的中断/定时器体系；目标（BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson）BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson：Cortex-A7/A53/A55/A76/A78 + RISC-V（按板卡） 的中断/定时器体系；迁移动作/验收：重排向量表/优先级/清除标志方式；重配 Timer/PWM；中断服务保持短小，RTOS 下使用 FromISR/同步原语。
4. **串口日志与可观测性** — 树莓派 3/4/5/Zero 侧：树莓派 3/4/5/Zero：Raspberry Pi OS Bookworm/Trixie 64-bit / kernel 6.6/6.12；libgpiod v2.x / gpiozero；BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 侧：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson：Debian / Ubuntu / Armbian / JetPack 6.x；libgpiod v2.x；config-pin / Jetson.GPIO；从树莓派 3/4/5/Zero 迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 时执行并验收：统一日志级别/时间戳/后端（UART/RTT/USB）；保留启动日志；HardFault/panic 输出回溯与复位原因。
5. **量产与恢复路径**：源（树莓派 3/4/5/Zero）源平台：树莓派 3/4/5/Zero；目标（BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson）目标平台：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson；迁移动作/验收：锁定量产工具/固件版本/签名/读保护/熔丝/APPROTECT/RDP 配置；演练擦除/救砖/恢复与产线测试夹具。
6. **DMA 通道与缓存一致性** — 树莓派 3/4/5/Zero 侧：树莓派 3/4/5/Zero 存储/DMA：512 MB–8 GB LPDDR；启动介质 microSD / USB / NVMe（Pi 5）；BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 侧：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 存储/DMA：512 MB–16 GB LPDDR/DDR；microSD / eMMC / NVMe 启动；从树莓派 3/4/5/Zero 迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 时执行并验收：核对 DMA 通道/请求/触发源、缓冲区地址对齐与可访问区域；有 Cache 的目标做 clean/invalidate；用轮询/中断结果对比 DMA 数据。
7. **错误码与诊断**：源（树莓派 3/4/5/Zero）树莓派 3/4/5/Zero 示例：Permission denied: /dev/i2c-1 / dev/gpiochip0 / dev/spidev0.0；目标（BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson）BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 示例：Permission denied: /dev/i2c-1 / dev/gpiochip0 / dev/spidev0.0；迁移动作/验收：建立错误码/现象对照表与诊断命令；先查供电/时钟/复位/引脚复用，再查协议与上层应用。
8. **低功耗与唤醒** — 树莓派 3/4/5/Zero 侧：树莓派 3/4/5/Zero：GPIO 3.3V 逻辑，非 5V 容忍；40-pin 排针含 5V/3V3/GND，按 SDK 低功耗模式配置；BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 侧：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson：GPIO 3.3V 逻辑（Jetson 载板按型号）；BeagleBone ADC 1.8V 最大，按 SDK 低功耗模式配置；从树莓派 3/4/5/Zero 迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 时执行并验收：列出 Sleep/Stop/Standby 或 LPM/dormant/System OFF 的时钟域、内存保持与唤醒源差异；实测 µA 电流与唤醒时间。
9. **烧录与调试**：源（树莓派 3/4/5/Zero）树莓派 3/4/5/Zero：`gpioget gpiochip0 17`；目标（BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson）BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson：`gpioget gpiochip0 17`；迁移动作/验收：替换烧录器/调试探针/命令；确认目标供电、共地、SWD/ISP/UART 线序与驱动权限；保留恢复手段。
10. **回归验证与验收** — 树莓派 3/4/5/Zero 侧：源平台基线：树莓派 3/4/5/Zero；BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 侧：目标平台：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson；从树莓派 3/4/5/Zero 迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 时执行并验收：按清单验收：点灯→串口→时钟→定时器→I2C/SPI/UART→ADC/PWM→DMA/低功耗→存储→OTA/恢复；每项给出可观测信号。
11. **存储与配置迁移**：源（树莓派 3/4/5/Zero）树莓派 3/4/5/Zero：512 MB–8 GB LPDDR；启动介质 microSD / USB / NVMe（Pi 5）；目标（BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson）BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson：512 MB–16 GB LPDDR/DDR；microSD / eMMC / NVMe 启动；迁移动作/验收：迁移分区表/链接脚本/EEPROM/NVS/FRAM 布局；数据加版本号、CRC 与掉电保护；保留回滚/双备份。
12. **电气与逻辑电平** — 树莓派 3/4/5/Zero 侧：树莓派 3/4/5/Zero：GPIO 3.3V 逻辑，非 5V 容忍；40-pin 排针含 5V/3V3/GND；BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 侧：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson：GPIO 3.3V 逻辑（Jetson 载板按型号）；BeagleBone ADC 1.8V 最大；从树莓派 3/4/5/Zero 迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 时执行并验收：列出 3.3V/5V、5V 容忍（FT）、开漏/上下拉与最大驱动电流差异；需要时加电平转换/分压/驱动管并共地。

## 对照表

| 迁移项 | 源平台：树莓派 3/4/5/Zero | 目标平台：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson | 迁移动作/验收 |
| --- | --- | --- | --- |
| DMA、缓存与内存 | 树莓派 3/4/5/Zero 内存/存储：512 MB–8 GB LPDDR；启动介质 microSD / USB / NVMe（Pi 5） | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 内存/存储：512 MB–16 GB LPDDR/DDR；microSD / eMMC / NVMe 启动 | 核对 DMA 通道/请求映射、缓冲区对齐与可访问内存区域；有 Cache 的目标平台需 clean/invalidate；测量栈与堆余量 |
| 中断优先级与实时性 | 树莓派 3/4/5/Zero 中断/RTOS：Raspberry Pi OS Bookworm/Trixie 64-bit / kernel 6.6/6.12；libgpiod v2.x / gpiozero | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 中断/RTOS：Debian / Ubuntu / Armbian / JetPack 6.x；libgpiod v2.x；config-pin / Jetson.GPIO | 重排中断优先级/向量表/分组；确认 ISR 时长与抖动；RTOS 下使用 FromISR/同步对象；测量最坏中断延迟与任务栈高水位 |
| 中断与定时器 | 树莓派 3/4/5/Zero：BCM2837 (A53) / BCM2711 (A72) / BCM2712 (A76) + RP1（Pi 5） 的中断/定时器体系 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson：Cortex-A7/A53/A55/A76/A78 + RISC-V（按板卡） 的中断/定时器体系 | 重排向量表/优先级/清除标志方式；重配 Timer/PWM；中断服务保持短小，RTOS 下使用 FromISR/同步原语 |
| 串口日志与可观测性 | 树莓派 3/4/5/Zero：Raspberry Pi OS Bookworm/Trixie 64-bit / kernel 6.6/6.12；libgpiod v2.x / gpiozero | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson：Debian / Ubuntu / Armbian / JetPack 6.x；libgpiod v2.x；config-pin / Jetson.GPIO | 统一日志级别/时间戳/后端（UART/RTT/USB）；保留启动日志；HardFault/panic 输出回溯与复位原因 |
| 量产与恢复路径 | 源平台：树莓派 3/4/5/Zero | 目标平台：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson | 锁定量产工具/固件版本/签名/读保护/熔丝/APPROTECT/RDP 配置；演练擦除/救砖/恢复与产线测试夹具 |
| DMA 通道与缓存一致性 | 树莓派 3/4/5/Zero 存储/DMA：512 MB–8 GB LPDDR；启动介质 microSD / USB / NVMe（Pi 5） | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 存储/DMA：512 MB–16 GB LPDDR/DDR；microSD / eMMC / NVMe 启动 | 核对 DMA 通道/请求/触发源、缓冲区地址对齐与可访问区域；有 Cache 的目标做 clean/invalidate；用轮询/中断结果对比 DMA 数据 |

## 命令 / 代码片段

```bash
# 目标平台 bring-up / 迁移验证命令：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson
# 主题：从 树莓派 3/4/5/Zero 迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson：ADC/PWM 模拟外设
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

把本表与相邻的引脚映射/外设/错误码表配合使用：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 的「从树莓派 3/4/5/Zero 迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson：ADC/PWM 模拟外设」往往牵涉时钟、复用与电平三处约束，Jetson Orin Nano 上板前请逐项核对并保存测量截图/日志摘要。

## 易错点与边界条件

- 易错点：**DMA、缓存与内存**：源（树莓派 3/4/5/Zero）树莓派 3/4/5/Zero 内存/存储：512 MB–8 GB LPDDR；启动介质 microSD / USB / NVMe（Pi 5）；目标（BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson）BeagleBone/O。
- 迁移边界：跨平台时先验证最小系统、时钟/电平/引脚复用与错误处理，再逐项搬外设；不要直接复制寄存器地址与位定义。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移步骤（从树莓派 3/4/5/Zero 迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson）

- 从树莓派 3/4/5/Zero 迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 的步骤 1：冻结源工程与测试基线，备份源固件、配置、所有引脚/时钟/外设表与当前可复现构建命令。
- 从树莓派 3/4/5/Zero 迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 的步骤 2：做目标平台最小系统 bring-up（供电、复位、时钟、调试/串口），先跑通点灯与串口日志。
- 从树莓派 3/4/5/Zero 迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 的步骤 3：按迁移对照表逐项替换引脚复用、时钟树、GPIO/总线/中断/定时器/DMA 与存储驱动，每改一项立即上板验证。
- 从树莓派 3/4/5/Zero 迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 的步骤 4：重跑外设与边界测试（满负载/低功耗/掉电/错误注入），对比源平台指标并记录差异。
- 从树莓派 3/4/5/Zero 迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 的步骤 5：锁定工具链/固件版本与下载恢复路径，评审迁移清单后归档回归报告。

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
- [相关速查表：移植/验证 / r01-other-sbc-porting-007](./r01-other-sbc-porting-007.md)

---

**上一篇**：[BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 移植/验证](./r01-other-sbc-porting-004.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 移植/验证](./r01-other-sbc-porting-006.md)
