---
title: "Linux pinmux/设备树/工具移植/验证速查表：从全志 H3/H6/A64/D1 迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson：时钟与延时（Radxa Rock 3A (RK3568)）"
description: "Linux pinmux/设备树/工具移植/验证速查表：从全志 H3/H6/A64/D1 迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson：时钟与延时；适用 Radxa Rock 3A (RK3568) 与 libgpiod v2.x / gpiozero / i2c-tools / spidev / can-utils / dtc 1.7.x。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/移植/验证"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "移植/验证"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "Linux pinmux/设备树/工具 / Radxa Rock 3A (RK3568) / libgpiod v2.x / gpiozero / i2c-tools / spidev / can-utils / dtc 1.7.x"
sources:
  - "Linux kernel Documentation: gpio, pinctrl, devicetree, i2c, spi, serial（2026-12 核验）"
  - "Raspberry Pi / Rockchip / Allwinner / BeagleBone / Jetson 官方文档（2026-12 核验）"
  - "libgpiod v2.x Documentation & man pages (gpioinfo/gpioget/gpioset)"
  - "源/目标平台官方 Migration Guide、Datasheet、Reference Manual 与 SDK 文档（2026-12 核验）"
---

# Linux pinmux/设备树/工具移植/验证速查表：从全志 H3/H6/A64/D1 迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson：时钟与延时（Radxa Rock 3A (RK3568)）

> **适用型号/版本**：Linux pinmux/设备树/工具（代表型号：Radxa Rock 3A (RK3568)）｜ **SDK/工具链**：libgpiod v2.x / gpiozero / i2c-tools / spidev / can-utils / dtc 1.7.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：Radxa Rock 3A (RK3568)（Linux pinmux/设备树/工具）
- 芯片/内核：ARM64/ARM32/RISC-V Linux 单板机（统一 libgpiod/设备树生态）
- 存储/SDK 版本：1–16 GB RAM；rootfs 在 microSD/eMMC/NVMe；libgpiod v2.x / gpiozero / i2c-tools / spidev / can-utils / dtc 1.7.x
- 文档版本：Linux kernel Documentation: gpio, pinctrl, devicetree, i2c, spi, serial（2026-12 核验）
- 表型/平台组：移植/验证（linux-sbc）
- 核验日期：2026-12-16

## 12 个核心要点

1. **GPIO 上电默认态与输出驱动**：源（全志 H3/H6/A64/D1）全志 H3/H6/A64/D1 上电默认：GPIO 3.3V 逻辑；板级排针按厂商原理图；部分引脚 1.8V 域；输出能力见数据手册；目标（BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson）BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 上电默认：GPIO 3.3V 逻辑（Jetson 载板按型号）；BeagleBone ADC 1.8V 最大；输出能力见数据手册；迁移动作/验收：列出复位后默认方向/电平、上下拉、驱动电流与 5V 容忍；外接继电器/MOSFET 加默认下拉防误动作；必要时加缓冲/电平转换。
2. **工具链构建** — 全志 H3/H6/A64/D1 侧：全志 H3/H6/A64/D1：`gpiodetect && gpioinfo`；BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 侧：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson：`gpiodetect && gpioinfo`；从全志 H3/H6/A64/D1 迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 时执行并验收：固定 SDK/工具链版本；重建工程/CMake/Makefile/板级配置；CI 保存构建产物与 size 报告。
3. **中断与定时器**：源（全志 H3/H6/A64/D1）全志 H3/H6/A64/D1：Cortex-A7 (H3/A64) / A53 (H6) / RISC-V XuanTie C906 (D1) 的中断/定时器体系；目标（BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson）BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson：Cortex-A7/A53/A55/A76/A78 + RISC-V（按板卡） 的中断/定时器体系；迁移动作/验收：重排向量表/优先级/清除标志方式；重配 Timer/PWM；中断服务保持短小，RTOS 下使用 FromISR/同步原语。
4. **串口与总线引脚** — 全志 H3/H6/A64/D1 侧：全志 H3/H6/A64/D1：I2C PA12（TWI1_SDA，按板卡）/PA11（TWI1_SCL，按板卡），SPI PC0（SPI0_MOSI）/PC2（SPI0_CLK），UART PA4（UART0_TX）/PA5（UART0_RX）；BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 侧：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson：I2C P9_20（I2C1_SDA, BBB）/P9_19（I2C1_SCL, BBB），SPI P9_30（SPI1_MOSI, BBB）/P9_31（SPI1_SCLK, BBB），UART P9_24（UART1_TXD, BBB）/P9_26（UART1_RXD, BBB）；从全志 H3/H6/A64/D1 迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 时执行并验收：逐条总线先做回环/地址扫描验证；检查上拉 4.7kΩ、共地、3.3V 电平与引脚复用，确认无 strapping/Flash 占用冲突。
5. **引脚复用表与原理图核对**：源（全志 H3/H6/A64/D1）全志 H3/H6/A64/D1 引脚示例：PA0–PA7、PA8–PA15、PB0–PB7；目标（BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson）BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 引脚示例：BeagleBone P9_12、BeagleBone P8_11、BeagleBone ADC P9_39–P9_33；迁移动作/验收：在原理图/引脚分配表逐脚标注目标复用功能、默认电平、上下拉与占用外设；交叉检查 strapping/BOOT/Flash/调试脚；评审后再改板/焊接。
6. **低功耗与唤醒** — 全志 H3/H6/A64/D1 侧：全志 H3/H6/A64/D1：GPIO 3.3V 逻辑；板级排针按厂商原理图；部分引脚 1.8V 域，按 SDK 低功耗模式配置；BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 侧：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson：GPIO 3.3V 逻辑（Jetson 载板按型号）；BeagleBone ADC 1.8V 最大，按 SDK 低功耗模式配置；从全志 H3/H6/A64/D1 迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 时执行并验收：列出 Sleep/Stop/Standby 或 LPM/dormant/System OFF 的时钟域、内存保持与唤醒源差异；实测 µA 电流与唤醒时间。
7. **ADC/PWM/定时器精度**：源（全志 H3/H6/A64/D1）全志 H3/H6/A64/D1：GPIO 3.3V 逻辑；板级排针按厂商原理图；部分引脚 1.8V 域；目标（BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson）BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson：GPIO 3.3V 逻辑（Jetson 载板按型号）；BeagleBone ADC 1.8V 最大；迁移动作/验收：核对 ADC 位数/通道/参考电压/采样时间与 PWM 时钟/分辨率/极性；用已知电压/占空比和示波器测量验收；更新换算公式与校准。
8. **串口日志与可观测性** — 全志 H3/H6/A64/D1 侧：全志 H3/H6/A64/D1：Armbian / Debian / Tina Linux (D1) / OpenWrt；libgpiod v2.x；sunxi-fel；BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 侧：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson：Debian / Ubuntu / Armbian / JetPack 6.x；libgpiod v2.x；config-pin / Jetson.GPIO；从全志 H3/H6/A64/D1 迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 时执行并验收：统一日志级别/时间戳/后端（UART/RTT/USB）；保留启动日志；HardFault/panic 输出回溯与复位原因。
9. **错误码与诊断**：源（全志 H3/H6/A64/D1）全志 H3/H6/A64/D1 示例：Permission denied: /dev/i2c-1 / dev/gpiochip0 / dev/spidev0.0；目标（BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson）BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 示例：Permission denied: /dev/i2c-1 / dev/gpiochip0 / dev/spidev0.0；迁移动作/验收：建立错误码/现象对照表与诊断命令；先查供电/时钟/复位/引脚复用，再查协议与上层应用。
10. **量产与恢复路径** — 全志 H3/H6/A64/D1 侧：源平台：全志 H3/H6/A64/D1；BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 侧：目标平台：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson；从全志 H3/H6/A64/D1 迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 时执行并验收：锁定量产工具/固件版本/签名/读保护/熔丝/APPROTECT/RDP 配置；演练擦除/救砖/恢复与产线测试夹具。
11. **存储与配置迁移**：源（全志 H3/H6/A64/D1）全志 H3/H6/A64/D1：512 MB–4 GB DDR3/LPDDR3；microSD / eMMC / SPI NOR 启动；目标（BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson）BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson：512 MB–16 GB LPDDR/DDR；microSD / eMMC / NVMe 启动；迁移动作/验收：迁移分区表/链接脚本/EEPROM/NVS/FRAM 布局；数据加版本号、CRC 与掉电保护；保留回滚/双备份。
12. **中断优先级与实时性** — 全志 H3/H6/A64/D1 侧：全志 H3/H6/A64/D1 中断/RTOS：Armbian / Debian / Tina Linux (D1) / OpenWrt；libgpiod v2.x；sunxi-fel；BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 侧：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 中断/RTOS：Debian / Ubuntu / Armbian / JetPack 6.x；libgpiod v2.x；config-pin / Jetson.GPIO；从全志 H3/H6/A64/D1 迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 时执行并验收：重排中断优先级/向量表/分组；确认 ISR 时长与抖动；RTOS 下使用 FromISR/同步对象；测量最坏中断延迟与任务栈高水位。

## 对照表

| 迁移项 | 源平台：全志 H3/H6/A64/D1 | 目标平台：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson | 迁移动作/验收 |
| --- | --- | --- | --- |
| GPIO 上电默认态与输出驱动 | 全志 H3/H6/A64/D1 上电默认：GPIO 3.3V 逻辑；板级排针按厂商原理图；部分引脚 1.8V 域；输出能力见数据手册 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 上电默认：GPIO 3.3V 逻辑（Jetson 载板按型号）；BeagleBone ADC 1.8V 最大；输出能力见数据手册 | 列出复位后默认方向/电平、上下拉、驱动电流与 5V 容忍；外接继电器/MOSFET 加默认下拉防误动作；必要时加缓冲/电平转换 |
| 工具链构建 | 全志 H3/H6/A64/D1：'gpiodetect && gpioinfo' | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson：'gpiodetect && gpioinfo' | 固定 SDK/工具链版本；重建工程/CMake/Makefile/板级配置；CI 保存构建产物与 size 报告 |
| 中断与定时器 | 全志 H3/H6/A64/D1：Cortex-A7 (H3/A64) / A53 (H6) / RISC-V XuanTie C906 (D1) 的中断/定时器体系 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson：Cortex-A7/A53/A55/A76/A78 + RISC-V（按板卡） 的中断/定时器体系 | 重排向量表/优先级/清除标志方式；重配 Timer/PWM；中断服务保持短小，RTOS 下使用 FromISR/同步原语 |
| 串口与总线引脚 | 全志 H3/H6/A64/D1：I2C PA12（TWI1_SDA，按板卡）/PA11（TWI1_SCL，按板卡），SPI PC0（SPI0_MOSI）/PC2（SPI0_CLK），UART PA4（UART0_TX）/PA5（UART0_RX） | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson：I2C P9_20（I2C1_SDA, BBB）/P9_19（I2C1_SCL, BBB），SPI P9_30（SPI1_MOSI, BBB）/P9_31（SPI1_SCLK, BBB），UART P9_24（UART1_TXD, BBB）/P9_26（UART1_RXD, BBB） | 逐条总线先做回环/地址扫描验证；检查上拉 4.7kΩ、共地、3.3V 电平与引脚复用，确认无 strapping/Flash 占用冲突 |
| 引脚复用表与原理图核对 | 全志 H3/H6/A64/D1 引脚示例：PA0–PA7、PA8–PA15、PB0–PB7 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 引脚示例：BeagleBone P9_12、BeagleBone P8_11、BeagleBone ADC P9_39–P9_33 | 在原理图/引脚分配表逐脚标注目标复用功能、默认电平、上下拉与占用外设；交叉检查 strapping/BOOT/Flash/调试脚；评审后再改板/焊接 |
| 低功耗与唤醒 | 全志 H3/H6/A64/D1：GPIO 3.3V 逻辑；板级排针按厂商原理图；部分引脚 1.8V 域，按 SDK 低功耗模式配置 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson：GPIO 3.3V 逻辑（Jetson 载板按型号）；BeagleBone ADC 1.8V 最大，按 SDK 低功耗模式配置 | 列出 Sleep/Stop/Standby 或 LPM/dormant/System OFF 的时钟域、内存保持与唤醒源差异；实测 µA 电流与唤醒时间 |

## 命令 / 代码片段

```bash
# 目标平台 bring-up / 迁移验证命令：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson
# 主题：从 全志 H3/H6/A64/D1 迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson：时钟与延时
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

本页聚焦 Linux pinmux/设备树/工具的「从全志 H3/H6/A64/D1 迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson：时钟与延时」：设计/调试阶段先核对数据手册对应章节与板卡原理图，保留 Radxa Rock 3A (RK3568) 的调试与恢复入口；量产前对电气边界、错误码与命令版本做二次复核。

## 易错点与边界条件

- 易错点：**GPIO 上电默认态与输出驱动**：源（全志 H3/H6/A64/D1）全志 H3/H6/A64/D1 上电默认：GPIO 3.3V 逻辑；板级排针按厂商原理图；部分引脚 1.8V 域；输出能力见数据手册；目标（BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson）BeagleBon。
- 迁移边界：跨平台时先验证最小系统、时钟/电平/引脚复用与错误处理，再逐项搬外设；不要直接复制寄存器地址与位定义。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 Linux pinmux/设备树/工具对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移步骤（从全志 H3/H6/A64/D1 迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson）

- 从全志 H3/H6/A64/D1 迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 的步骤 1：冻结源工程与测试基线，备份源固件、配置、所有引脚/时钟/外设表与当前可复现构建命令。
- 从全志 H3/H6/A64/D1 迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 的步骤 2：做目标平台最小系统 bring-up（供电、复位、时钟、调试/串口），先跑通点灯与串口日志。
- 从全志 H3/H6/A64/D1 迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 的步骤 3：按迁移对照表逐项替换引脚复用、时钟树、GPIO/总线/中断/定时器/DMA 与存储驱动，每改一项立即上板验证。
- 从全志 H3/H6/A64/D1 迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 的步骤 4：重跑外设与边界测试（满负载/低功耗/掉电/错误注入），对比源平台指标并记录差异。
- 从全志 H3/H6/A64/D1 迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 的步骤 5：锁定工具链/固件版本与下载恢复路径，评审迁移清单后归档回归报告。

## 来源与口径

- Linux kernel Documentation: gpio, pinctrl, devicetree, i2c, spi, serial（2026-12 核验）
- Raspberry Pi / Rockchip / Allwinner / BeagleBone / Jetson 官方文档（2026-12 核验）
- libgpiod v2.x Documentation & man pages (gpioinfo/gpioget/gpioset)
- 源/目标平台官方 Migration Guide、Datasheet、Reference Manual 与 SDK 文档（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：移植/验证 / r01-linux-tools-porting-001](./r01-linux-tools-porting-001.md)

---

**上一篇**：[Linux pinmux/设备树/工具移植/验证速查表：从 BeagleBone/Orange](./r01-linux-tools-porting-001.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[Linux pinmux/设备树/工具移植/验证速查表：从 RK3568/RK3566/RK3](./r01-linux-tools-porting-003.md)
