---
title: "树莓派 3/4/5/Zero 移植/验证速查表：从树莓派 3/4/5/Zero 迁到 RK3568/RK3566/RK3588：回归验证清单（Raspberry Pi 3B+）"
description: "树莓派 3/4/5/Zero 移植/验证速查表：从树莓派 3/4/5/Zero 迁到 RK3568/RK3566/RK3588：回归验证清单；适用 Raspberry Pi 3B+ 与 Raspberry Pi OS Bookworm/Trixie 64-bit / kernel 6.6/6.12；libgpiod v2.x / gpiozero。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/移植/验证"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "移植/验证"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "树莓派 3/4/5/Zero / Raspberry Pi 3B+ / Raspberry Pi OS Bookworm/Trixie 64-bit / kernel 6.6/6.12；libgpiod v2.x / gpiozero"
sources:
  - "Raspberry Pi Documentation: GPIO, Device Trees, config.txt（raspberrypi.com/documentation, 2026-12 核验）"
  - "BCM2711 ARM Peripherals Datasheet / BCM2712 & RP1 Documentation"
  - "Raspberry Pi OS Bookworm/Trixie Release Notes & Linux kernel 6.6/6.12 pinctrl docs"
  - "源/目标平台官方 Migration Guide、Datasheet、Reference Manual 与 SDK 文档（2026-12 核验）"
---

# 树莓派 3/4/5/Zero 移植/验证速查表：从树莓派 3/4/5/Zero 迁到 RK3568/RK3566/RK3588：回归验证清单（Raspberry Pi 3B+）

> **适用型号/版本**：树莓派 3/4/5/Zero（代表型号：Raspberry Pi 3B+）｜ **SDK/工具链**：Raspberry Pi OS Bookworm/Trixie 64-bit / kernel 6.6/6.12；libgpiod v2.x / gpiozero ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：Raspberry Pi 3B+（树莓派 3/4/5/Zero）
- 芯片/内核：BCM2837 (A53) / BCM2711 (A72) / BCM2712 (A76) + RP1（Pi 5）
- 存储/SDK 版本：512 MB–8 GB LPDDR；启动介质 microSD / USB / NVMe（Pi 5）；Raspberry Pi OS Bookworm/Trixie 64-bit / kernel 6.6/6.12；libgpiod v2.x / gpiozero
- 文档版本：Raspberry Pi Documentation: GPIO, Device Trees, config.txt（raspberrypi.com/documentation, 2026-12 核验）
- 表型/平台组：移植/验证（linux-sbc）
- 核验日期：2026-12-16

## 12 个核心要点

1. **启动配置与下载**：源（树莓派 3/4/5/Zero）树莓派 3/4/5/Zero 启动/调试：/boot/firmware/config.txt、无 SWD；SSH / UART console；目标（RK3568/RK3566/RK3588）RK3568/RK3566/RK3588 启动/调试：Maskrom / eMMC / SD、串口 debug UART2 1500000 8N1；迁移动作/验收：迁移 BOOT/strapping/BOOTSEL/BOOT0/复位按键与测试点；烧录前备份原固件并确认能进入恢复模式。
2. **中断与定时器** — 树莓派 3/4/5/Zero 侧：树莓派 3/4/5/Zero：BCM2837 (A53) / BCM2711 (A72) / BCM2712 (A76) + RP1（Pi 5） 的中断/定时器体系；RK3568/RK3566/RK3588 侧：RK3568/RK3566/RK3588：RK3568 4×Cortex-A55 2.0GHz；RK3588 4×A76 + 4×A55 的中断/定时器体系；从树莓派 3/4/5/Zero 迁到 RK3568/RK3566/RK3588 时执行并验收：重排向量表/优先级/清除标志方式；重配 Timer/PWM；中断服务保持短小，RTOS 下使用 FromISR/同步原语。
3. **UART/I2C/SPI 外设参数**：源（树莓派 3/4/5/Zero）树莓派 3/4/5/Zero 外设示例：GPIO 字符设备（/dev/gpiochipN；libgpiod v2 API（gpiod_chip_open / line request）；/sys/class/gpio（旧））；pinctrl / pinmux（设备树 pinctrl 节点（rockchip,pins / sunxi-pins / brcm,pins）；config.txt/dtoverlay；config-pin（BBB））；目标（RK3568/RK3566/RK3588）RK3568/RK3566/RK3588 外设示例：GPIO 字符设备（/dev/gpiochipN；libgpiod v2 API（gpiod_chip_open / line request）；/sys/class/gpio（旧））；pinctrl / pinmux（设备树 pinctrl 节点（rockchip,pins / sunxi-pins / brcm,pins）；config.txt/dtoverlay；config-pin（BBB））；迁移动作/验收：逐项对照波特率/时钟源、I2C 地址与上拉、SPI CPOL/CPHA/位宽/片选、DMA/中断/FIFO 深度；先回环或扫描验证再挂真实模块。
4. **错误码与诊断** — 树莓派 3/4/5/Zero 侧：树莓派 3/4/5/Zero 示例：Permission denied: /dev/i2c-1 / dev/gpiochip0 / dev/spidev0.0；RK3568/RK3566/RK3588 侧：RK3568/RK3566/RK3588 示例：Permission denied: /dev/i2c-1 / dev/gpiochip0 / dev/spidev0.0；从树莓派 3/4/5/Zero 迁到 RK3568/RK3566/RK3588 时执行并验收：建立错误码/现象对照表与诊断命令；先查供电/时钟/复位/引脚复用，再查协议与上层应用。
5. **烧录与调试**：源（树莓派 3/4/5/Zero）树莓派 3/4/5/Zero：`gpioget gpiochip0 17`；目标（RK3568/RK3566/RK3588）RK3568/RK3566/RK3588：`gpioget gpiochip0 17`；迁移动作/验收：替换烧录器/调试探针/命令；确认目标供电、共地、SWD/ISP/UART 线序与驱动权限；保留恢复手段。
6. **安全/量产配置与回归归档** — 树莓派 3/4/5/Zero 侧：树莓派 3/4/5/Zero：Raspberry Pi OS Bookworm/Trixie 64-bit / kernel 6.6/6.12；libgpiod v2.x / gpiozero；RK3568/RK3566/RK3588 侧：RK3568/RK3566/RK3588：Debian 11/12 / Armbian / Rockchip Linux 5.10/6.1；libgpiod v2.x；rkdeveloptool；从树莓派 3/4/5/Zero 迁到 RK3568/RK3566/RK3588 时执行并验收：对比读保护/调试锁定/安全启动/密钥/熔丝配置差异，明确量产开放与锁定状态；归档迁移差异表、测试记录、固件版本与恢复说明。
7. **DMA、缓存与内存**：源（树莓派 3/4/5/Zero）树莓派 3/4/5/Zero 内存/存储：512 MB–8 GB LPDDR；启动介质 microSD / USB / NVMe（Pi 5）；目标（RK3568/RK3566/RK3588）RK3568/RK3566/RK3588 内存/存储：2–16 GB LPDDR4/4X；eMMC / SPI NOR / microSD 启动；迁移动作/验收：核对 DMA 通道/请求映射、缓冲区对齐与可访问内存区域；有 Cache 的目标平台需 clean/invalidate；测量栈与堆余量。
8. **中断优先级与实时性** — 树莓派 3/4/5/Zero 侧：树莓派 3/4/5/Zero 中断/RTOS：Raspberry Pi OS Bookworm/Trixie 64-bit / kernel 6.6/6.12；libgpiod v2.x / gpiozero；RK3568/RK3566/RK3588 侧：RK3568/RK3566/RK3588 中断/RTOS：Debian 11/12 / Armbian / Rockchip Linux 5.10/6.1；libgpiod v2.x；rkdeveloptool；从树莓派 3/4/5/Zero 迁到 RK3568/RK3566/RK3588 时执行并验收：重排中断优先级/向量表/分组；确认 ISR 时长与抖动；RTOS 下使用 FromISR/同步对象；测量最坏中断延迟与任务栈高水位。
9. **电气与逻辑电平**：源（树莓派 3/4/5/Zero）树莓派 3/4/5/Zero：GPIO 3.3V 逻辑，非 5V 容忍；40-pin 排针含 5V/3V3/GND；目标（RK3568/RK3566/RK3588）RK3568/RK3566/RK3588：GPIO 3.3V 逻辑（非 5V 容忍）；板载 40-pin 排针按板卡原理图；迁移动作/验收：列出 3.3V/5V、5V 容忍（FT）、开漏/上下拉与最大驱动电流差异；需要时加电平转换/分压/驱动管并共地。
10. **时钟与主频** — 树莓派 3/4/5/Zero 侧：树莓派 3/4/5/Zero：BCM2837 (A53) / BCM2711 (A72) / BCM2712 (A76) + RP1（Pi 5）；RK3568/RK3566/RK3588 侧：RK3568/RK3566/RK3588：RK3568 4×Cortex-A55 2.0GHz；RK3588 4×A76 + 4×A55；从树莓派 3/4/5/Zero 迁到 RK3568/RK3566/RK3588 时执行并验收：按目标时钟树重配 PLL/分频/Flash latency；重算 UART 波特率、PWM 周期、定时器 tick 与软件延时。
11. **低功耗与唤醒**：源（树莓派 3/4/5/Zero）树莓派 3/4/5/Zero：GPIO 3.3V 逻辑，非 5V 容忍；40-pin 排针含 5V/3V3/GND，按 SDK 低功耗模式配置；目标（RK3568/RK3566/RK3588）RK3568/RK3566/RK3588：GPIO 3.3V 逻辑（非 5V 容忍）；板载 40-pin 排针按板卡原理图，按 SDK 低功耗模式配置；迁移动作/验收：列出 Sleep/Stop/Standby 或 LPM/dormant/System OFF 的时钟域、内存保持与唤醒源差异；实测 µA 电流与唤醒时间。
12. **存储与配置迁移** — 树莓派 3/4/5/Zero 侧：树莓派 3/4/5/Zero：512 MB–8 GB LPDDR；启动介质 microSD / USB / NVMe（Pi 5）；RK3568/RK3566/RK3588 侧：RK3568/RK3566/RK3588：2–16 GB LPDDR4/4X；eMMC / SPI NOR / microSD 启动；从树莓派 3/4/5/Zero 迁到 RK3568/RK3566/RK3588 时执行并验收：迁移分区表/链接脚本/EEPROM/NVS/FRAM 布局；数据加版本号、CRC 与掉电保护；保留回滚/双备份。

## 对照表

| 迁移项 | 源平台：树莓派 3/4/5/Zero | 目标平台：RK3568/RK3566/RK3588 | 迁移动作/验收 |
| --- | --- | --- | --- |
| 启动配置与下载 | 树莓派 3/4/5/Zero 启动/调试：/boot/firmware/config.txt、无 SWD；SSH / UART console | RK3568/RK3566/RK3588 启动/调试：Maskrom / eMMC / SD、串口 debug UART2 1500000 8N1 | 迁移 BOOT/strapping/BOOTSEL/BOOT0/复位按键与测试点；烧录前备份原固件并确认能进入恢复模式 |
| 中断与定时器 | 树莓派 3/4/5/Zero：BCM2837 (A53) / BCM2711 (A72) / BCM2712 (A76) + RP1（Pi 5） 的中断/定时器体系 | RK3568/RK3566/RK3588：RK3568 4×Cortex-A55 2.0GHz；RK3588 4×A76 + 4×A55 的中断/定时器体系 | 重排向量表/优先级/清除标志方式；重配 Timer/PWM；中断服务保持短小，RTOS 下使用 FromISR/同步原语 |
| UART/I2C/SPI 外设参数 | 树莓派 3/4/5/Zero 外设示例：GPIO 字符设备（/dev/gpiochipN；libgpiod v2 API（gpiod_chip_open / line request）；/sys/class/gpio（旧））；pinctrl / pinmux（设备树 pinctrl 节点（rockchip,pins / sunxi-pins / brcm,pins）；config.txt/dtoverlay；config-pin（BBB）） | RK3568/RK3566/RK3588 外设示例：GPIO 字符设备（/dev/gpiochipN；libgpiod v2 API（gpiod_chip_open / line request）；/sys/class/gpio（旧））；pinctrl / pinmux（设备树 pinctrl 节点（rockchip,pins / sunxi-pins / brcm,pins）；config.txt/dtoverlay；config-pin（BBB）） | 逐项对照波特率/时钟源、I2C 地址与上拉、SPI CPOL/CPHA/位宽/片选、DMA/中断/FIFO 深度；先回环或扫描验证再挂真实模块 |
| 错误码与诊断 | 树莓派 3/4/5/Zero 示例：Permission denied: /dev/i2c-1 / dev/gpiochip0 / dev/spidev0.0 | RK3568/RK3566/RK3588 示例：Permission denied: /dev/i2c-1 / dev/gpiochip0 / dev/spidev0.0 | 建立错误码/现象对照表与诊断命令；先查供电/时钟/复位/引脚复用，再查协议与上层应用 |
| 烧录与调试 | 树莓派 3/4/5/Zero：'gpioget gpiochip0 17' | RK3568/RK3566/RK3588：'gpioget gpiochip0 17' | 替换烧录器/调试探针/命令；确认目标供电、共地、SWD/ISP/UART 线序与驱动权限；保留恢复手段 |
| 安全/量产配置与回归归档 | 树莓派 3/4/5/Zero：Raspberry Pi OS Bookworm/Trixie 64-bit / kernel 6.6/6.12；libgpiod v2.x / gpiozero | RK3568/RK3566/RK3588：Debian 11/12 / Armbian / Rockchip Linux 5.10/6.1；libgpiod v2.x；rkdeveloptool | 对比读保护/调试锁定/安全启动/密钥/熔丝配置差异，明确量产开放与锁定状态；归档迁移差异表、测试记录、固件版本与恢复说明 |

## 命令 / 代码片段

```bash
# 目标平台 bring-up / 迁移验证命令：RK3568/RK3566/RK3588
# 主题：从 树莓派 3/4/5/Zero 迁到 RK3568/RK3566/RK3588：回归验证清单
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

把本表当作树莓派 3/4/5/Zero 的「从树莓派 3/4/5/Zero 迁到 RK3568/RK3566/RK3588：回归验证清单」检查单：硬件上先查 Raspberry Pi 3B+ 的引脚复用/电平与去耦，软件上再核对时钟、初始化顺序与错误处理，最后用逻辑分析仪或示波器复测。

## 易错点与边界条件

- 易错点：**启动配置与下载**：源（树莓派 3/4/5/Zero）树莓派 3/4/5/Zero 启动/调试：/boot/firmware/config.txt、无 SWD；SSH / UART console；目标（RK3568/RK3566/RK3588）RK3568/RK3566/RK3588 启动/调试：Maskrom。
- 迁移边界：跨平台时先验证最小系统、时钟/电平/引脚复用与错误处理，再逐项搬外设；不要直接复制寄存器地址与位定义。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以树莓派 3/4/5/Zero 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移步骤（从树莓派 3/4/5/Zero 迁到 RK3568/RK3566/RK3588）

- 从树莓派 3/4/5/Zero 迁到 RK3568/RK3566/RK3588 的步骤 1：冻结源工程与测试基线，备份源固件、配置、所有引脚/时钟/外设表与当前可复现构建命令。
- 从树莓派 3/4/5/Zero 迁到 RK3568/RK3566/RK3588 的步骤 2：做目标平台最小系统 bring-up（供电、复位、时钟、调试/串口），先跑通点灯与串口日志。
- 从树莓派 3/4/5/Zero 迁到 RK3568/RK3566/RK3588 的步骤 3：按迁移对照表逐项替换引脚复用、时钟树、GPIO/总线/中断/定时器/DMA 与存储驱动，每改一项立即上板验证。
- 从树莓派 3/4/5/Zero 迁到 RK3568/RK3566/RK3588 的步骤 4：重跑外设与边界测试（满负载/低功耗/掉电/错误注入），对比源平台指标并记录差异。
- 从树莓派 3/4/5/Zero 迁到 RK3568/RK3566/RK3588 的步骤 5：锁定工具链/固件版本与下载恢复路径，评审迁移清单后归档回归报告。

## 来源与口径

- Raspberry Pi Documentation: GPIO, Device Trees, config.txt（raspberrypi.com/documentation, 2026-12 核验）
- BCM2711 ARM Peripherals Datasheet / BCM2712 & RP1 Documentation
- Raspberry Pi OS Bookworm/Trixie Release Notes & Linux kernel 6.6/6.12 pinctrl docs
- 源/目标平台官方 Migration Guide、Datasheet、Reference Manual 与 SDK 文档（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：移植/验证 / r01-rpi-porting-005](./r01-rpi-porting-005.md)

---

**上一篇**：[树莓派 3/4/5/Zero 移植/验证速查表：从 BeagleBone/OrangePi/Na](./r01-rpi-porting-010.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[树莓派 3/4/5/Zero 移植/验证速查表：从 RK3568/RK3566/RK3588 迁](./r01-rpi-porting-012.md)
