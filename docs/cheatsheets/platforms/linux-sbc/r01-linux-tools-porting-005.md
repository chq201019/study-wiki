---
title: "Linux pinmux/设备树/工具移植/验证速查表：从 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 迁到 Linux pinmux/设备树/工具：ADC/PWM 模拟外设（Jetson Orin Nano）"
description: "Linux pinmux/设备树/工具移植/验证速查表：从 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 迁到 Linux pinmux/设备树/工具：ADC/PWM 模拟外设；适用 Jetson Orin Nano 与 libgpiod v2.x / gpiozero / i2c-tools / spidev / can-utils / dtc 1.7.x。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/移植/验证"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "移植/验证"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "Linux pinmux/设备树/工具 / Jetson Orin Nano / libgpiod v2.x / gpiozero / i2c-tools / spidev / can-utils / dtc 1.7.x"
sources:
  - "Linux kernel Documentation: gpio, pinctrl, devicetree, i2c, spi, serial（2026-12 核验）"
  - "Raspberry Pi / Rockchip / Allwinner / BeagleBone / Jetson 官方文档（2026-12 核验）"
  - "libgpiod v2.x Documentation & man pages (gpioinfo/gpioget/gpioset)"
  - "源/目标平台官方 Migration Guide、Datasheet、Reference Manual 与 SDK 文档（2026-12 核验）"
---

# Linux pinmux/设备树/工具移植/验证速查表：从 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 迁到 Linux pinmux/设备树/工具：ADC/PWM 模拟外设（Jetson Orin Nano）

> **适用型号/版本**：Linux pinmux/设备树/工具（代表型号：Jetson Orin Nano）｜ **SDK/工具链**：libgpiod v2.x / gpiozero / i2c-tools / spidev / can-utils / dtc 1.7.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：Jetson Orin Nano（Linux pinmux/设备树/工具）
- 芯片/内核：ARM64/ARM32/RISC-V Linux 单板机（统一 libgpiod/设备树生态）
- 存储/SDK 版本：1–16 GB RAM；rootfs 在 microSD/eMMC/NVMe；libgpiod v2.x / gpiozero / i2c-tools / spidev / can-utils / dtc 1.7.x
- 文档版本：Linux kernel Documentation: gpio, pinctrl, devicetree, i2c, spi, serial（2026-12 核验）
- 表型/平台组：移植/验证（linux-sbc）
- 核验日期：2026-12-16

## 12 个核心要点

1. **存储与配置迁移**：源（BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson）BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson：512 MB–16 GB LPDDR/DDR；microSD / eMMC / NVMe 启动；目标（Linux pinmux/设备树/工具）Linux pinmux/设备树/工具：1–16 GB RAM；rootfs 在 microSD/eMMC/NVMe；迁移动作/验收：迁移分区表/链接脚本/EEPROM/NVS/FRAM 布局；数据加版本号、CRC 与掉电保护；保留回滚/双备份。
2. **串口日志与可观测性** — BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 侧：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson：Debian / Ubuntu / Armbian / JetPack 6.x；libgpiod v2.x；config-pin / Jetson.GPIO；Linux pinmux/设备树/工具侧：Linux pinmux/设备树/工具：libgpiod v2.x / gpiozero / i2c-tools / spidev / can-utils / dtc 1.7.x；从 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 迁到 Linux pinmux/设备树/工具时执行并验收：统一日志级别/时间戳/后端（UART/RTT/USB）；保留启动日志；HardFault/panic 输出回溯与复位原因。
3. **电气与逻辑电平**：源（BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson）BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson：GPIO 3.3V 逻辑（Jetson 载板按型号）；BeagleBone ADC 1.8V 最大；目标（Linux pinmux/设备树/工具）Linux pinmux/设备树/工具：统一注意：GPIO 3.3V 逻辑，外设 5V 信号需电平转换或确认 5V 容忍；迁移动作/验收：列出 3.3V/5V、5V 容忍（FT）、开漏/上下拉与最大驱动电流差异；需要时加电平转换/分压/驱动管并共地。
4. **外设寄存器模型** — BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 侧：源外设示例：GPIO 字符设备（/dev/gpiochipN；libgpiod v2 API（gpiod_chip_open / line request）；/sys/class/gpio（旧））；pinctrl / pinmux（设备树 pinctrl 节点（rockchip,pins / sunxi-pins / brcm,pins）；config.txt/dtoverlay；config-pin（BBB））；Linux pinmux/设备树/工具侧：目标外设示例：GPIO 字符设备（/dev/gpiochipN；libgpiod v2 API（gpiod_chip_open / line request）；/sys/class/gpio（旧））；pinctrl / pinmux（设备树 pinctrl 节点（rockchip,pins / sunxi-pins / brcm,pins）；config.txt/dtoverlay；config-pin（BBB））；从 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 迁到 Linux pinmux/设备树/工具时执行并验收：用目标 HAL/LL 或 SDK 重建外设初始化；核对寄存器名/位域/时钟使能/复位值差异，不直接复制寄存器操作。
5. **工具链构建**：源（BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson）BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson：`gpiodetect && gpioinfo`；目标（Linux pinmux/设备树/工具）Linux pinmux/设备树/工具：`gpiodetect && gpioinfo`；迁移动作/验收：固定 SDK/工具链版本；重建工程/CMake/Makefile/板级配置；CI 保存构建产物与 size 报告。
6. **DMA、缓存与内存** — BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 侧：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 内存/存储：512 MB–16 GB LPDDR/DDR；microSD / eMMC / NVMe 启动；Linux pinmux/设备树/工具侧：Linux pinmux/设备树/工具内存/存储：1–16 GB RAM；rootfs 在 microSD/eMMC/NVMe；从 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 迁到 Linux pinmux/设备树/工具时执行并验收：核对 DMA 通道/请求映射、缓冲区对齐与可访问内存区域；有 Cache 的目标平台需 clean/invalidate；测量栈与堆余量。
7. **回归验证与验收**：源（BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson）源平台基线：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson；目标（Linux pinmux/设备树/工具）目标平台：Linux pinmux/设备树/工具；迁移动作/验收：按清单验收：点灯→串口→时钟→定时器→I2C/SPI/UART→ADC/PWM→DMA/低功耗→存储→OTA/恢复；每项给出可观测信号。
8. **ADC/PWM/定时器精度** — BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 侧：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson：GPIO 3.3V 逻辑（Jetson 载板按型号）；BeagleBone ADC 1.8V 最大；Linux pinmux/设备树/工具侧：Linux pinmux/设备树/工具：统一注意：GPIO 3.3V 逻辑，外设 5V 信号需电平转换或确认 5V 容忍；从 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 迁到 Linux pinmux/设备树/工具时执行并验收：核对 ADC 位数/通道/参考电压/采样时间与 PWM 时钟/分辨率/极性；用已知电压/占空比和示波器测量验收；更新换算公式与校准。
9. **低功耗与唤醒**：源（BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson）BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson：GPIO 3.3V 逻辑（Jetson 载板按型号）；BeagleBone ADC 1.8V 最大，按 SDK 低功耗模式配置；目标（Linux pinmux/设备树/工具）Linux pinmux/设备树/工具：统一注意：GPIO 3.3V 逻辑，外设 5V 信号需电平转换或确认 5V 容忍，按 SDK 低功耗模式配置；迁移动作/验收：列出 Sleep/Stop/Standby 或 LPM/dormant/System OFF 的时钟域、内存保持与唤醒源差异；实测 µA 电流与唤醒时间。
10. **串口与总线引脚** — BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 侧：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson：I2C P9_20（I2C1_SDA, BBB）/P9_19（I2C1_SCL, BBB），SPI P9_30（SPI1_MOSI, BBB）/P9_31（SPI1_SCLK, BBB），UART P9_24（UART1_TXD, BBB）/P9_26（UART1_RXD, BBB）；Linux pinmux/设备树/工具侧：Linux pinmux/设备树/工具：I2C I2C1（/dev/i2c-1）/I2C1（/dev/i2c-1），SPI SPI0 MOSI/SPI0 SCLK，UART UART TX/UART RX；从 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 迁到 Linux pinmux/设备树/工具时执行并验收：逐条总线先做回环/地址扫描验证；检查上拉 4.7kΩ、共地、3.3V 电平与引脚复用，确认无 strapping/Flash 占用冲突。
11. **引脚复用表与原理图核对**：源（BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson）BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 引脚示例：BeagleBone P9_12、BeagleBone P8_11、BeagleBone ADC P9_39–P9_33；目标（Linux pinmux/设备树/工具）Linux pinmux/设备树/工具引脚示例：GPIO 2 (I2C1 SDA)、GPIO 3 (I2C1 SCL)、GPIO 4 / 17 / 27；迁移动作/验收：在原理图/引脚分配表逐脚标注目标复用功能、默认电平、上下拉与占用外设；交叉检查 strapping/BOOT/Flash/调试脚；评审后再改板/焊接。
12. **DMA 通道与缓存一致性** — BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 侧：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 存储/DMA：512 MB–16 GB LPDDR/DDR；microSD / eMMC / NVMe 启动；Linux pinmux/设备树/工具侧：Linux pinmux/设备树/工具存储/DMA：1–16 GB RAM；rootfs 在 microSD/eMMC/NVMe；从 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 迁到 Linux pinmux/设备树/工具时执行并验收：核对 DMA 通道/请求/触发源、缓冲区地址对齐与可访问区域；有 Cache 的目标做 clean/invalidate；用轮询/中断结果对比 DMA 数据。

## 对照表

| 迁移项 | 源平台：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson | 目标平台：Linux pinmux/设备树/工具 | 迁移动作/验收 |
| --- | --- | --- | --- |
| 存储与配置迁移 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson：512 MB–16 GB LPDDR/DDR；microSD / eMMC / NVMe 启动 | Linux pinmux/设备树/工具：1–16 GB RAM；rootfs 在 microSD/eMMC/NVMe | 迁移分区表/链接脚本/EEPROM/NVS/FRAM 布局；数据加版本号、CRC 与掉电保护；保留回滚/双备份 |
| 串口日志与可观测性 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson：Debian / Ubuntu / Armbian / JetPack 6.x；libgpiod v2.x；config-pin / Jetson.GPIO | Linux pinmux/设备树/工具：libgpiod v2.x / gpiozero / i2c-tools / spidev / can-utils / dtc 1.7.x | 统一日志级别/时间戳/后端（UART/RTT/USB）；保留启动日志；HardFault/panic 输出回溯与复位原因 |
| 电气与逻辑电平 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson：GPIO 3.3V 逻辑（Jetson 载板按型号）；BeagleBone ADC 1.8V 最大 | Linux pinmux/设备树/工具：统一注意：GPIO 3.3V 逻辑，外设 5V 信号需电平转换或确认 5V 容忍 | 列出 3.3V/5V、5V 容忍（FT）、开漏/上下拉与最大驱动电流差异；需要时加电平转换/分压/驱动管并共地 |
| 外设寄存器模型 | 源外设示例：GPIO 字符设备（/dev/gpiochipN；libgpiod v2 API（gpiod_chip_open / line request）；/sys/class/gpio（旧））；pinctrl / pinmux（设备树 pinctrl 节点（rockchip,pins / sunxi-pins / brcm,pins）；config.txt/dtoverlay；config-pin（BBB）） | 目标外设示例：GPIO 字符设备（/dev/gpiochipN；libgpiod v2 API（gpiod_chip_open / line request）；/sys/class/gpio（旧））；pinctrl / pinmux（设备树 pinctrl 节点（rockchip,pins / sunxi-pins / brcm,pins）；config.txt/dtoverlay；config-pin（BBB）） | 用目标 HAL/LL 或 SDK 重建外设初始化；核对寄存器名/位域/时钟使能/复位值差异，不直接复制寄存器操作 |
| 工具链构建 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson：'gpiodetect && gpioinfo' | Linux pinmux/设备树/工具：'gpiodetect && gpioinfo' | 固定 SDK/工具链版本；重建工程/CMake/Makefile/板级配置；CI 保存构建产物与 size 报告 |
| DMA、缓存与内存 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 内存/存储：512 MB–16 GB LPDDR/DDR；microSD / eMMC / NVMe 启动 | Linux pinmux/设备树/工具内存/存储：1–16 GB RAM；rootfs 在 microSD/eMMC/NVMe | 核对 DMA 通道/请求映射、缓冲区对齐与可访问内存区域；有 Cache 的目标平台需 clean/invalidate；测量栈与堆余量 |

## 命令 / 代码片段

```bash
# 目标平台 bring-up / 迁移验证命令：Linux pinmux/设备树/工具
# 主题：从 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 迁到 Linux pinmux/设备树/工具：ADC/PWM 模拟外设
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

阅读顺序建议：先看 12 个核心要点建立 Linux pinmux/设备树/工具「从 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 迁到 Linux pinmux/设备树/工具：ADC/PWM 模拟外设」边界，再查对照表定位引脚/寄存器/命令，最后按命令片段在 Jetson Orin Nano 上小步验证并记录版本与日期。

## 易错点与边界条件

- 易错点：**存储与配置迁移**：源（BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson）BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson：512 MB–16 GB LPDDR/DDR；microSD / eMMC / NVMe 启动；目标（Linux pin。
- 迁移边界：跨平台时先验证最小系统、时钟/电平/引脚复用与错误处理，再逐项搬外设；不要直接复制寄存器地址与位定义。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 Linux pinmux/设备树/工具对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移步骤（从 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 迁到 Linux pinmux/设备树/工具）

- 从 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 迁到 Linux pinmux/设备树/工具的步骤 1：冻结源工程与测试基线，备份源固件、配置、所有引脚/时钟/外设表与当前可复现构建命令。
- 从 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 迁到 Linux pinmux/设备树/工具的步骤 2：做目标平台最小系统 bring-up（供电、复位、时钟、调试/串口），先跑通点灯与串口日志。
- 从 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 迁到 Linux pinmux/设备树/工具的步骤 3：按迁移对照表逐项替换引脚复用、时钟树、GPIO/总线/中断/定时器/DMA 与存储驱动，每改一项立即上板验证。
- 从 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 迁到 Linux pinmux/设备树/工具的步骤 4：重跑外设与边界测试（满负载/低功耗/掉电/错误注入），对比源平台指标并记录差异。
- 从 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 迁到 Linux pinmux/设备树/工具的步骤 5：锁定工具链/固件版本与下载恢复路径，评审迁移清单后归档回归报告。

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
- [相关速查表：移植/验证 / r01-linux-tools-porting-003](./r01-linux-tools-porting-003.md)

---

**上一篇**：[Linux pinmux/设备树/工具移植/验证速查表：从 BeagleBone/Orange](./r01-linux-tools-porting-004.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[Linux pinmux/设备树/工具工具链命令速查表：libgpiod v2 请求线（Ras](./r01-linux-tools-toolchain-001.md)
