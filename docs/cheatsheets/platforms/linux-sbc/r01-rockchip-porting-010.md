---
title: "RK3568/RK3566/RK3588 移植/验证速查表：从 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 迁到 Linux pinmux/设备树/工具：调试/日志与错误码（Orange Pi 3B (RK3566)）"
description: "RK3568/RK3566/RK3588 移植/验证速查表：从 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 迁到 Linux pinmux/设备树/工具：调试/日志与错误码；适用 Orange Pi 3B (RK3566) 与 Debian 11/12 / Armbian / Rockchip Linux 5.10/6.1；libgpiod v2.x；rkdeveloptool。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/移植/验证"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "移植/验证"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "RK3568/RK3566/RK3588 / Orange Pi 3B (RK3566) / Debian 11/12 / Armbian / Rockchip Linux 5.10/6.1；libgpiod v2.x；rkdeveloptool"
sources:
  - "Rockchip RK3568 Technical Reference Manual Part1/Part2（GPIO / IOMUX / PMU / 外设）"
  - "Rockchip RK3588 Technical Reference Manual（2026-12 核验版）"
  - "Rockchip Linux SDK Documentation: pinctrl, dts, rkdeveloptool"
  - "源/目标平台官方 Migration Guide、Datasheet、Reference Manual 与 SDK 文档（2026-12 核验）"
---

# RK3568/RK3566/RK3588 移植/验证速查表：从 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 迁到 Linux pinmux/设备树/工具：调试/日志与错误码（Orange Pi 3B (RK3566)）

> **适用型号/版本**：RK3568/RK3566/RK3588（代表型号：Orange Pi 3B (RK3566)）｜ **SDK/工具链**：Debian 11/12 / Armbian / Rockchip Linux 5.10/6.1；libgpiod v2.x；rkdeveloptool ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：Orange Pi 3B (RK3566)（RK3568/RK3566/RK3588）
- 芯片/内核：RK3568 4×Cortex-A55 2.0GHz；RK3588 4×A76 + 4×A55
- 存储/SDK 版本：2–16 GB LPDDR4/4X；eMMC / SPI NOR / microSD 启动；Debian 11/12 / Armbian / Rockchip Linux 5.10/6.1；libgpiod v2.x；rkdeveloptool
- 文档版本：Rockchip RK3568 Technical Reference Manual Part1/Part2（GPIO / IOMUX / PMU / 外设）
- 表型/平台组：移植/验证（linux-sbc）
- 核验日期：2026-12-16

## 12 个核心要点

1. **UART/I2C/SPI 外设参数**：源（BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson）BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 外设示例：GPIO 字符设备（/dev/gpiochipN；libgpiod v2 API（gpiod_chip_open / line request）；/sys/class/gpio（旧））；pinctrl / pinmux（设备树 pinctrl 节点（rockchip,pins / sunxi-pins / brcm,pins）；config.txt/dtoverlay；config-pin（BBB））；目标（Linux pinmux/设备树/工具）Linux pinmux/设备树/工具外设示例：GPIO 字符设备（/dev/gpiochipN；libgpiod v2 API（gpiod_chip_open / line request）；/sys/class/gpio（旧））；pinctrl / pinmux（设备树 pinctrl 节点（rockchip,pins / sunxi-pins / brcm,pins）；config.txt/dtoverlay；config-pin（BBB））；迁移动作/验收：逐项对照波特率/时钟源、I2C 地址与上拉、SPI CPOL/CPHA/位宽/片选、DMA/中断/FIFO 深度；先回环或扫描验证再挂真实模块。
2. **启动配置与下载** — BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 侧：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 启动/调试：microSD / eMMC / UART、UART console / SSH；Linux pinmux/设备树/工具侧：Linux pinmux/设备树/工具启动/调试：config.txt / extlinux.conf、SSH / UART console；从 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 迁到 Linux pinmux/设备树/工具时执行并验收：迁移 BOOT/strapping/BOOTSEL/BOOT0/复位按键与测试点；烧录前备份原固件并确认能进入恢复模式。
3. **量产与恢复路径**：源（BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson）源平台：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson；目标（Linux pinmux/设备树/工具）目标平台：Linux pinmux/设备树/工具；迁移动作/验收：锁定量产工具/固件版本/签名/读保护/熔丝/APPROTECT/RDP 配置；演练擦除/救砖/恢复与产线测试夹具。
4. **外设寄存器模型** — BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 侧：源外设示例：GPIO 字符设备（/dev/gpiochipN；libgpiod v2 API（gpiod_chip_open / line request）；/sys/class/gpio（旧））；pinctrl / pinmux（设备树 pinctrl 节点（rockchip,pins / sunxi-pins / brcm,pins）；config.txt/dtoverlay；config-pin（BBB））；Linux pinmux/设备树/工具侧：目标外设示例：GPIO 字符设备（/dev/gpiochipN；libgpiod v2 API（gpiod_chip_open / line request）；/sys/class/gpio（旧））；pinctrl / pinmux（设备树 pinctrl 节点（rockchip,pins / sunxi-pins / brcm,pins）；config.txt/dtoverlay；config-pin（BBB））；从 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 迁到 Linux pinmux/设备树/工具时执行并验收：用目标 HAL/LL 或 SDK 重建外设初始化；核对寄存器名/位域/时钟使能/复位值差异，不直接复制寄存器操作。
5. **烧录与调试**：源（BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson）BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson：`gpioget gpiochip0 17`；目标（Linux pinmux/设备树/工具）Linux pinmux/设备树/工具：`gpioget gpiochip0 17`；迁移动作/验收：替换烧录器/调试探针/命令；确认目标供电、共地、SWD/ISP/UART 线序与驱动权限；保留恢复手段。
6. **中断与定时器** — BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 侧：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson：Cortex-A7/A53/A55/A76/A78 + RISC-V（按板卡） 的中断/定时器体系；Linux pinmux/设备树/工具侧：Linux pinmux/设备树/工具：ARM64/ARM32/RISC-V Linux 单板机（统一 libgpiod/设备树生态） 的中断/定时器体系；从 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 迁到 Linux pinmux/设备树/工具时执行并验收：重排向量表/优先级/清除标志方式；重配 Timer/PWM；中断服务保持短小，RTOS 下使用 FromISR/同步原语。
7. **中断优先级与实时性**：源（BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson）BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 中断/RTOS：Debian / Ubuntu / Armbian / JetPack 6.x；libgpiod v2.x；config-pin / Jetson.GPIO；目标（Linux pinmux/设备树/工具）Linux pinmux/设备树/工具中断/RTOS：libgpiod v2.x / gpiozero / i2c-tools / spidev / can-utils / dtc 1.7.x；迁移动作/验收：重排中断优先级/向量表/分组；确认 ISR 时长与抖动；RTOS 下使用 FromISR/同步对象；测量最坏中断延迟与任务栈高水位。
8. **RTC/低功耗时钟** — BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 侧：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson：Cortex-A7/A53/A55/A76/A78 + RISC-V（按板卡）；Linux pinmux/设备树/工具侧：Linux pinmux/设备树/工具：ARM64/ARM32/RISC-V Linux 单板机（统一 libgpiod/设备树生态）；从 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 迁到 Linux pinmux/设备树/工具时执行并验收：迁移 32.768kHz/高速晶振负载电容与起振等待；核对 RTC 备份域/电池、日历格式、唤醒周期与时钟故障标志；实测睡眠电流与唤醒时间。
9. **GPIO 与外设 API**：源（BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson）Shell 工具：libgpiod v2: gpioset -c gpiochip0 17=1 / v1: gpioset gpiochip0 17=1；目标（Linux pinmux/设备树/工具）Shell 工具：libgpiod v2: gpioset -c gpiochip0 17=1 / v1: gpioset gpiochip0 17=1；迁移动作/验收：先把 GPIO/UART/I2C/SPI 抽成板级接口，再逐项替换为 Shell 工具实现；保留统一超时/错误码。
10. **串口日志与可观测性** — BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 侧：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson：Debian / Ubuntu / Armbian / JetPack 6.x；libgpiod v2.x；config-pin / Jetson.GPIO；Linux pinmux/设备树/工具侧：Linux pinmux/设备树/工具：libgpiod v2.x / gpiozero / i2c-tools / spidev / can-utils / dtc 1.7.x；从 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 迁到 Linux pinmux/设备树/工具时执行并验收：统一日志级别/时间戳/后端（UART/RTT/USB）；保留启动日志；HardFault/panic 输出回溯与复位原因。
11. **GPIO 上电默认态与输出驱动**：源（BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson）BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 上电默认：GPIO 3.3V 逻辑（Jetson 载板按型号）；BeagleBone ADC 1.8V 最大；输出能力见数据手册；目标（Linux pinmux/设备树/工具）Linux pinmux/设备树/工具上电默认：统一注意：GPIO 3.3V 逻辑，外设 5V 信号需电平转换或确认 5V 容忍；输出能力见数据手册；迁移动作/验收：列出复位后默认方向/电平、上下拉、驱动电流与 5V 容忍；外接继电器/MOSFET 加默认下拉防误动作；必要时加缓冲/电平转换。
12. **串口与总线引脚** — BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 侧：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson：I2C P9_20（I2C1_SDA, BBB）/P9_19（I2C1_SCL, BBB），SPI P9_30（SPI1_MOSI, BBB）/P9_31（SPI1_SCLK, BBB），UART P9_24（UART1_TXD, BBB）/P9_26（UART1_RXD, BBB）；Linux pinmux/设备树/工具侧：Linux pinmux/设备树/工具：I2C I2C1（/dev/i2c-1）/I2C1（/dev/i2c-1），SPI SPI0 MOSI/SPI0 SCLK，UART UART TX/UART RX；从 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 迁到 Linux pinmux/设备树/工具时执行并验收：逐条总线先做回环/地址扫描验证；检查上拉 4.7kΩ、共地、3.3V 电平与引脚复用，确认无 strapping/Flash 占用冲突。

## 对照表

| 迁移项 | 源平台：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson | 目标平台：Linux pinmux/设备树/工具 | 迁移动作/验收 |
| --- | --- | --- | --- |
| UART/I2C/SPI 外设参数 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 外设示例：GPIO 字符设备（/dev/gpiochipN；libgpiod v2 API（gpiod_chip_open / line request）；/sys/class/gpio（旧））；pinctrl / pinmux（设备树 pinctrl 节点（rockchip,pins / sunxi-pins / brcm,pins）；config.txt/dtoverlay；config-pin（BBB）） | Linux pinmux/设备树/工具外设示例：GPIO 字符设备（/dev/gpiochipN；libgpiod v2 API（gpiod_chip_open / line request）；/sys/class/gpio（旧））；pinctrl / pinmux（设备树 pinctrl 节点（rockchip,pins / sunxi-pins / brcm,pins）；config.txt/dtoverlay；config-pin（BBB）） | 逐项对照波特率/时钟源、I2C 地址与上拉、SPI CPOL/CPHA/位宽/片选、DMA/中断/FIFO 深度；先回环或扫描验证再挂真实模块 |
| 启动配置与下载 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 启动/调试：microSD / eMMC / UART、UART console / SSH | Linux pinmux/设备树/工具启动/调试：config.txt / extlinux.conf、SSH / UART console | 迁移 BOOT/strapping/BOOTSEL/BOOT0/复位按键与测试点；烧录前备份原固件并确认能进入恢复模式 |
| 量产与恢复路径 | 源平台：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson | 目标平台：Linux pinmux/设备树/工具 | 锁定量产工具/固件版本/签名/读保护/熔丝/APPROTECT/RDP 配置；演练擦除/救砖/恢复与产线测试夹具 |
| 外设寄存器模型 | 源外设示例：GPIO 字符设备（/dev/gpiochipN；libgpiod v2 API（gpiod_chip_open / line request）；/sys/class/gpio（旧））；pinctrl / pinmux（设备树 pinctrl 节点（rockchip,pins / sunxi-pins / brcm,pins）；config.txt/dtoverlay；config-pin（BBB）） | 目标外设示例：GPIO 字符设备（/dev/gpiochipN；libgpiod v2 API（gpiod_chip_open / line request）；/sys/class/gpio（旧））；pinctrl / pinmux（设备树 pinctrl 节点（rockchip,pins / sunxi-pins / brcm,pins）；config.txt/dtoverlay；config-pin（BBB）） | 用目标 HAL/LL 或 SDK 重建外设初始化；核对寄存器名/位域/时钟使能/复位值差异，不直接复制寄存器操作 |
| 烧录与调试 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson：'gpioget gpiochip0 17' | Linux pinmux/设备树/工具：'gpioget gpiochip0 17' | 替换烧录器/调试探针/命令；确认目标供电、共地、SWD/ISP/UART 线序与驱动权限；保留恢复手段 |
| 中断与定时器 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson：Cortex-A7/A53/A55/A76/A78 + RISC-V（按板卡） 的中断/定时器体系 | Linux pinmux/设备树/工具：ARM64/ARM32/RISC-V Linux 单板机（统一 libgpiod/设备树生态） 的中断/定时器体系 | 重排向量表/优先级/清除标志方式；重配 Timer/PWM；中断服务保持短小，RTOS 下使用 FromISR/同步原语 |

## 命令 / 代码片段

```bash
# 目标平台 bring-up / 迁移验证命令：Linux pinmux/设备树/工具
# 主题：从 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 迁到 Linux pinmux/设备树/工具：调试/日志与错误码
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

本表用于 RK3568/RK3566/RK3588 的「从 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 迁到 Linux pinmux/设备树/工具：调试/日志与错误码」核对：先确认供电/共地与 Orange Pi 3B (RK3566) 的默认引脚状态，再按 12 个要点逐项打勾；每改一项只引入一个变量并记录测量结果。

## 易错点与边界条件

- 易错点：**UART/I2C/SPI 外设参数**：源（BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson）BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 外设示例：GPIO 字符设备（/dev/gpiochipN；libgpiod v2 API（gpio。
- 迁移边界：跨平台时先验证最小系统、时钟/电平/引脚复用与错误处理，再逐项搬外设；不要直接复制寄存器地址与位定义。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 RK3568/RK3566/RK3588 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移步骤（从 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 迁到 Linux pinmux/设备树/工具）

- 从 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 迁到 Linux pinmux/设备树/工具的步骤 1：冻结源工程与测试基线，备份源固件、配置、所有引脚/时钟/外设表与当前可复现构建命令。
- 从 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 迁到 Linux pinmux/设备树/工具的步骤 2：做目标平台最小系统 bring-up（供电、复位、时钟、调试/串口），先跑通点灯与串口日志。
- 从 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 迁到 Linux pinmux/设备树/工具的步骤 3：按迁移对照表逐项替换引脚复用、时钟树、GPIO/总线/中断/定时器/DMA 与存储驱动，每改一项立即上板验证。
- 从 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 迁到 Linux pinmux/设备树/工具的步骤 4：重跑外设与边界测试（满负载/低功耗/掉电/错误注入），对比源平台指标并记录差异。
- 从 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 迁到 Linux pinmux/设备树/工具的步骤 5：锁定工具链/固件版本与下载恢复路径，评审迁移清单后归档回归报告。

## 来源与口径

- Rockchip RK3568 Technical Reference Manual Part1/Part2（GPIO / IOMUX / PMU / 外设）
- Rockchip RK3588 Technical Reference Manual（2026-12 核验版）
- Rockchip Linux SDK Documentation: pinctrl, dts, rkdeveloptool
- 源/目标平台官方 Migration Guide、Datasheet、Reference Manual 与 SDK 文档（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：移植/验证 / r01-rockchip-porting-009](./r01-rockchip-porting-009.md)

---

**上一篇**：[RK3568/RK3566/RK3588 移植/验证速查表：从 RK3568/RK3566/RK](./r01-rockchip-porting-009.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[RK3568/RK3566/RK3588 移植/验证速查表：从树莓派 3/4/5/Zero 迁](./r01-rockchip-porting-011.md)
