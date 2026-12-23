---
title: "RK3568/RK3566/RK3588 移植/验证速查表：从树莓派 3/4/5/Zero 迁到 RK3568/RK3566/RK3588：ADC/PWM 模拟外设（Radxa Rock 3A (RK3568)）"
description: "RK3568/RK3566/RK3588 移植/验证速查表：从树莓派 3/4/5/Zero 迁到 RK3568/RK3566/RK3588：ADC/PWM 模拟外设；适用 Radxa Rock 3A (RK3568) 与 Debian 11/12 / Armbian / Rockchip Linux 5.10/6.1；libgpiod v2.x；rkdeveloptool。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/移植/验证"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "移植/验证"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "RK3568/RK3566/RK3588 / Radxa Rock 3A (RK3568) / Debian 11/12 / Armbian / Rockchip Linux 5.10/6.1；libgpiod v2.x；rkdeveloptool"
sources:
  - "Rockchip RK3568 Technical Reference Manual Part1/Part2（GPIO / IOMUX / PMU / 外设）"
  - "Rockchip RK3588 Technical Reference Manual（2026-12 核验版）"
  - "Rockchip Linux SDK Documentation: pinctrl, dts, rkdeveloptool"
  - "源/目标平台官方 Migration Guide、Datasheet、Reference Manual 与 SDK 文档（2026-12 核验）"
---

# RK3568/RK3566/RK3588 移植/验证速查表：从树莓派 3/4/5/Zero 迁到 RK3568/RK3566/RK3588：ADC/PWM 模拟外设（Radxa Rock 3A (RK3568)）

> **适用型号/版本**：RK3568/RK3566/RK3588（代表型号：Radxa Rock 3A (RK3568)）｜ **SDK/工具链**：Debian 11/12 / Armbian / Rockchip Linux 5.10/6.1；libgpiod v2.x；rkdeveloptool ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：Radxa Rock 3A (RK3568)（RK3568/RK3566/RK3588）
- 芯片/内核：RK3568 4×Cortex-A55 2.0GHz；RK3588 4×A76 + 4×A55
- 存储/SDK 版本：2–16 GB LPDDR4/4X；eMMC / SPI NOR / microSD 启动；Debian 11/12 / Armbian / Rockchip Linux 5.10/6.1；libgpiod v2.x；rkdeveloptool
- 文档版本：Rockchip RK3568 Technical Reference Manual Part1/Part2（GPIO / IOMUX / PMU / 外设）
- 表型/平台组：移植/验证（linux-sbc）
- 核验日期：2026-12-16

## 12 个核心要点

1. **中断优先级与实时性**：源（树莓派 3/4/5/Zero）树莓派 3/4/5/Zero 中断/RTOS：Raspberry Pi OS Bookworm/Trixie 64-bit / kernel 6.6/6.12；libgpiod v2.x / gpiozero；目标（RK3568/RK3566/RK3588）RK3568/RK3566/RK3588 中断/RTOS：Debian 11/12 / Armbian / Rockchip Linux 5.10/6.1；libgpiod v2.x；rkdeveloptool；迁移动作/验收：重排中断优先级/向量表/分组；确认 ISR 时长与抖动；RTOS 下使用 FromISR/同步对象；测量最坏中断延迟与任务栈高水位。
2. **引脚复用表与原理图核对** — 树莓派 3/4/5/Zero 侧：树莓派 3/4/5/Zero 引脚示例：GPIO2 (pin 3)、GPIO3 (pin 5)、GPIO4 (pin 7)；RK3568/RK3566/RK3588 侧：RK3568/RK3566/RK3588 引脚示例：GPIO0_A0–GPIO0_D7、GPIO1_A0–GPIO1_D7、GPIO2_A0–GPIO2_D7；从树莓派 3/4/5/Zero 迁到 RK3568/RK3566/RK3588 时执行并验收：在原理图/引脚分配表逐脚标注目标复用功能、默认电平、上下拉与占用外设；交叉检查 strapping/BOOT/Flash/调试脚；评审后再改板/焊接。
3. **中断与定时器**：源（树莓派 3/4/5/Zero）树莓派 3/4/5/Zero：BCM2837 (A53) / BCM2711 (A72) / BCM2712 (A76) + RP1（Pi 5） 的中断/定时器体系；目标（RK3568/RK3566/RK3588）RK3568/RK3566/RK3588：RK3568 4×Cortex-A55 2.0GHz；RK3588 4×A76 + 4×A55 的中断/定时器体系；迁移动作/验收：重排向量表/优先级/清除标志方式；重配 Timer/PWM；中断服务保持短小，RTOS 下使用 FromISR/同步原语。
4. **电气与逻辑电平** — 树莓派 3/4/5/Zero 侧：树莓派 3/4/5/Zero：GPIO 3.3V 逻辑，非 5V 容忍；40-pin 排针含 5V/3V3/GND；RK3568/RK3566/RK3588 侧：RK3568/RK3566/RK3588：GPIO 3.3V 逻辑（非 5V 容忍）；板载 40-pin 排针按板卡原理图；从树莓派 3/4/5/Zero 迁到 RK3568/RK3566/RK3588 时执行并验收：列出 3.3V/5V、5V 容忍（FT）、开漏/上下拉与最大驱动电流差异；需要时加电平转换/分压/驱动管并共地。
5. **错误码与诊断**：源（树莓派 3/4/5/Zero）树莓派 3/4/5/Zero 示例：Permission denied: /dev/i2c-1 / dev/gpiochip0 / dev/spidev0.0；目标（RK3568/RK3566/RK3588）RK3568/RK3566/RK3588 示例：Permission denied: /dev/i2c-1 / dev/gpiochip0 / dev/spidev0.0；迁移动作/验收：建立错误码/现象对照表与诊断命令；先查供电/时钟/复位/引脚复用，再查协议与上层应用。
6. **低功耗与唤醒** — 树莓派 3/4/5/Zero 侧：树莓派 3/4/5/Zero：GPIO 3.3V 逻辑，非 5V 容忍；40-pin 排针含 5V/3V3/GND，按 SDK 低功耗模式配置；RK3568/RK3566/RK3588 侧：RK3568/RK3566/RK3588：GPIO 3.3V 逻辑（非 5V 容忍）；板载 40-pin 排针按板卡原理图，按 SDK 低功耗模式配置；从树莓派 3/4/5/Zero 迁到 RK3568/RK3566/RK3588 时执行并验收：列出 Sleep/Stop/Standby 或 LPM/dormant/System OFF 的时钟域、内存保持与唤醒源差异；实测 µA 电流与唤醒时间。
7. **存储与配置迁移**：源（树莓派 3/4/5/Zero）树莓派 3/4/5/Zero：512 MB–8 GB LPDDR；启动介质 microSD / USB / NVMe（Pi 5）；目标（RK3568/RK3566/RK3588）RK3568/RK3566/RK3588：2–16 GB LPDDR4/4X；eMMC / SPI NOR / microSD 启动；迁移动作/验收：迁移分区表/链接脚本/EEPROM/NVS/FRAM 布局；数据加版本号、CRC 与掉电保护；保留回滚/双备份。
8. **UART/I2C/SPI 外设参数** — 树莓派 3/4/5/Zero 侧：树莓派 3/4/5/Zero 外设示例：GPIO 字符设备（/dev/gpiochipN；libgpiod v2 API（gpiod_chip_open / line request）；/sys/class/gpio（旧））；pinctrl / pinmux（设备树 pinctrl 节点（rockchip,pins / sunxi-pins / brcm,pins）；config.txt/dtoverlay；config-pin（BBB））；RK3568/RK3566/RK3588 侧：RK3568/RK3566/RK3588 外设示例：GPIO 字符设备（/dev/gpiochipN；libgpiod v2 API（gpiod_chip_open / line request）；/sys/class/gpio（旧））；pinctrl / pinmux（设备树 pinctrl 节点（rockchip,pins / sunxi-pins / brcm,pins）；config.txt/dtoverlay；config-pin（BBB））；从树莓派 3/4/5/Zero 迁到 RK3568/RK3566/RK3588 时执行并验收：逐项对照波特率/时钟源、I2C 地址与上拉、SPI CPOL/CPHA/位宽/片选、DMA/中断/FIFO 深度；先回环或扫描验证再挂真实模块。
9. **DMA、缓存与内存**：源（树莓派 3/4/5/Zero）树莓派 3/4/5/Zero 内存/存储：512 MB–8 GB LPDDR；启动介质 microSD / USB / NVMe（Pi 5）；目标（RK3568/RK3566/RK3588）RK3568/RK3566/RK3588 内存/存储：2–16 GB LPDDR4/4X；eMMC / SPI NOR / microSD 启动；迁移动作/验收：核对 DMA 通道/请求映射、缓冲区对齐与可访问内存区域；有 Cache 的目标平台需 clean/invalidate；测量栈与堆余量。
10. **GPIO 上电默认态与输出驱动** — 树莓派 3/4/5/Zero 侧：树莓派 3/4/5/Zero 上电默认：GPIO 3.3V 逻辑，非 5V 容忍；40-pin 排针含 5V/3V3/GND；输出能力见数据手册；RK3568/RK3566/RK3588 侧：RK3568/RK3566/RK3588 上电默认：GPIO 3.3V 逻辑（非 5V 容忍）；板载 40-pin 排针按板卡原理图；输出能力见数据手册；从树莓派 3/4/5/Zero 迁到 RK3568/RK3566/RK3588 时执行并验收：列出复位后默认方向/电平、上下拉、驱动电流与 5V 容忍；外接继电器/MOSFET 加默认下拉防误动作；必要时加缓冲/电平转换。
11. **外设寄存器模型**：源（树莓派 3/4/5/Zero）源外设示例：GPIO 字符设备（/dev/gpiochipN；libgpiod v2 API（gpiod_chip_open / line request）；/sys/class/gpio（旧））；pinctrl / pinmux（设备树 pinctrl 节点（rockchip,pins / sunxi-pins / brcm,pins）；config.txt/dtoverlay；config-pin（BBB））；目标（RK3568/RK3566/RK3588）目标外设示例：GPIO 字符设备（/dev/gpiochipN；libgpiod v2 API（gpiod_chip_open / line request）；/sys/class/gpio（旧））；pinctrl / pinmux（设备树 pinctrl 节点（rockchip,pins / sunxi-pins / brcm,pins）；config.txt/dtoverlay；config-pin（BBB））；迁移动作/验收：用目标 HAL/LL 或 SDK 重建外设初始化；核对寄存器名/位域/时钟使能/复位值差异，不直接复制寄存器操作。
12. **量产与恢复路径** — 树莓派 3/4/5/Zero 侧：源平台：树莓派 3/4/5/Zero；RK3568/RK3566/RK3588 侧：目标平台：RK3568/RK3566/RK3588；从树莓派 3/4/5/Zero 迁到 RK3568/RK3566/RK3588 时执行并验收：锁定量产工具/固件版本/签名/读保护/熔丝/APPROTECT/RDP 配置；演练擦除/救砖/恢复与产线测试夹具。

## 对照表

| 迁移项 | 源平台：树莓派 3/4/5/Zero | 目标平台：RK3568/RK3566/RK3588 | 迁移动作/验收 |
| --- | --- | --- | --- |
| 中断优先级与实时性 | 树莓派 3/4/5/Zero 中断/RTOS：Raspberry Pi OS Bookworm/Trixie 64-bit / kernel 6.6/6.12；libgpiod v2.x / gpiozero | RK3568/RK3566/RK3588 中断/RTOS：Debian 11/12 / Armbian / Rockchip Linux 5.10/6.1；libgpiod v2.x；rkdeveloptool | 重排中断优先级/向量表/分组；确认 ISR 时长与抖动；RTOS 下使用 FromISR/同步对象；测量最坏中断延迟与任务栈高水位 |
| 引脚复用表与原理图核对 | 树莓派 3/4/5/Zero 引脚示例：GPIO2 (pin 3)、GPIO3 (pin 5)、GPIO4 (pin 7) | RK3568/RK3566/RK3588 引脚示例：GPIO0_A0–GPIO0_D7、GPIO1_A0–GPIO1_D7、GPIO2_A0–GPIO2_D7 | 在原理图/引脚分配表逐脚标注目标复用功能、默认电平、上下拉与占用外设；交叉检查 strapping/BOOT/Flash/调试脚；评审后再改板/焊接 |
| 中断与定时器 | 树莓派 3/4/5/Zero：BCM2837 (A53) / BCM2711 (A72) / BCM2712 (A76) + RP1（Pi 5） 的中断/定时器体系 | RK3568/RK3566/RK3588：RK3568 4×Cortex-A55 2.0GHz；RK3588 4×A76 + 4×A55 的中断/定时器体系 | 重排向量表/优先级/清除标志方式；重配 Timer/PWM；中断服务保持短小，RTOS 下使用 FromISR/同步原语 |
| 电气与逻辑电平 | 树莓派 3/4/5/Zero：GPIO 3.3V 逻辑，非 5V 容忍；40-pin 排针含 5V/3V3/GND | RK3568/RK3566/RK3588：GPIO 3.3V 逻辑（非 5V 容忍）；板载 40-pin 排针按板卡原理图 | 列出 3.3V/5V、5V 容忍（FT）、开漏/上下拉与最大驱动电流差异；需要时加电平转换/分压/驱动管并共地 |
| 错误码与诊断 | 树莓派 3/4/5/Zero 示例：Permission denied: /dev/i2c-1 / dev/gpiochip0 / dev/spidev0.0 | RK3568/RK3566/RK3588 示例：Permission denied: /dev/i2c-1 / dev/gpiochip0 / dev/spidev0.0 | 建立错误码/现象对照表与诊断命令；先查供电/时钟/复位/引脚复用，再查协议与上层应用 |
| 低功耗与唤醒 | 树莓派 3/4/5/Zero：GPIO 3.3V 逻辑，非 5V 容忍；40-pin 排针含 5V/3V3/GND，按 SDK 低功耗模式配置 | RK3568/RK3566/RK3588：GPIO 3.3V 逻辑（非 5V 容忍）；板载 40-pin 排针按板卡原理图，按 SDK 低功耗模式配置 | 列出 Sleep/Stop/Standby 或 LPM/dormant/System OFF 的时钟域、内存保持与唤醒源差异；实测 µA 电流与唤醒时间 |

## 命令 / 代码片段

```bash
# 目标平台 bring-up / 迁移验证命令：RK3568/RK3566/RK3588
# 主题：从 树莓派 3/4/5/Zero 迁到 RK3568/RK3566/RK3588：ADC/PWM 模拟外设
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

本页聚焦 RK3568/RK3566/RK3588 的「从树莓派 3/4/5/Zero 迁到 RK3568/RK3566/RK3588：ADC/PWM 模拟外设」：设计/调试阶段先核对数据手册对应章节与板卡原理图，保留 Radxa Rock 3A (RK3568) 的调试与恢复入口；量产前对电气边界、错误码与命令版本做二次复核。

## 易错点与边界条件

- 易错点：**中断优先级与实时性**：源（树莓派 3/4/5/Zero）树莓派 3/4/5/Zero 中断/RTOS：Raspberry Pi OS Bookworm/Trixie 64-bit / kernel 6.6/6.12；libgpiod v2.x / gpiozero；目标（RK3568/RK3566/RK3588）。
- 迁移边界：跨平台时先验证最小系统、时钟/电平/引脚复用与错误处理，再逐项搬外设；不要直接复制寄存器地址与位定义。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 RK3568/RK3566/RK3588 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移步骤（从树莓派 3/4/5/Zero 迁到 RK3568/RK3566/RK3588）

- 从树莓派 3/4/5/Zero 迁到 RK3568/RK3566/RK3588 的步骤 1：冻结源工程与测试基线，备份源固件、配置、所有引脚/时钟/外设表与当前可复现构建命令。
- 从树莓派 3/4/5/Zero 迁到 RK3568/RK3566/RK3588 的步骤 2：做目标平台最小系统 bring-up（供电、复位、时钟、调试/串口），先跑通点灯与串口日志。
- 从树莓派 3/4/5/Zero 迁到 RK3568/RK3566/RK3588 的步骤 3：按迁移对照表逐项替换引脚复用、时钟树、GPIO/总线/中断/定时器/DMA 与存储驱动，每改一项立即上板验证。
- 从树莓派 3/4/5/Zero 迁到 RK3568/RK3566/RK3588 的步骤 4：重跑外设与边界测试（满负载/低功耗/掉电/错误注入），对比源平台指标并记录差异。
- 从树莓派 3/4/5/Zero 迁到 RK3568/RK3566/RK3588 的步骤 5：锁定工具链/固件版本与下载恢复路径，评审迁移清单后归档回归报告。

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
- [相关速查表：移植/验证 / r01-rockchip-porting-010](./r01-rockchip-porting-010.md)

---

**上一篇**：[RK3568/RK3566/RK3588 移植/验证速查表：从 BeagleBone/Orang](./r01-rockchip-porting-004.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[RK3568/RK3566/RK3588 移植/验证速查表：从 RK3568/RK3566/RK](./r01-rockchip-porting-006.md)
