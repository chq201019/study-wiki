---
title: "树莓派 3/4/5/Zero 引脚映射速查表：GPIO11 (pin 23)（Raspberry Pi 4B (4/8GB)）"
description: "树莓派 3/4/5/Zero 引脚映射速查表：GPIO11 (pin 23)；适用 Raspberry Pi 4B (4/8GB) 与 Raspberry Pi OS Bookworm/Trixie 64-bit / kernel 6.6/6.12；libgpiod v2.x / gpiozero。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/引脚映射"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "引脚映射"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "树莓派 3/4/5/Zero / Raspberry Pi 4B (4/8GB) / Raspberry Pi OS Bookworm/Trixie 64-bit / kernel 6.6/6.12；libgpiod v2.x / gpiozero"
sources:
  - "Raspberry Pi Documentation: GPIO, Device Trees, config.txt（raspberrypi.com/documentation, 2026-12 核验）"
  - "BCM2711 ARM Peripherals Datasheet / BCM2712 & RP1 Documentation"
  - "Raspberry Pi OS Bookworm/Trixie Release Notes & Linux kernel 6.6/6.12 pinctrl docs"
  - "树莓派 3/4/5/Zero Datasheet Pin Definitions / TRM GPIO 章节（2026-12 核验）"
---

# 树莓派 3/4/5/Zero 引脚映射速查表：GPIO11 (pin 23)（Raspberry Pi 4B (4/8GB)）

> **适用型号/版本**：树莓派 3/4/5/Zero（代表型号：Raspberry Pi 4B (4/8GB)）｜ **SDK/工具链**：Raspberry Pi OS Bookworm/Trixie 64-bit / kernel 6.6/6.12；libgpiod v2.x / gpiozero ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：Raspberry Pi 4B (4/8GB)（树莓派 3/4/5/Zero）
- 芯片/内核：BCM2837 (A53) / BCM2711 (A72) / BCM2712 (A76) + RP1（Pi 5）
- 存储/SDK 版本：512 MB–8 GB LPDDR；启动介质 microSD / USB / NVMe（Pi 5）；Raspberry Pi OS Bookworm/Trixie 64-bit / kernel 6.6/6.12；libgpiod v2.x / gpiozero
- 文档版本：Raspberry Pi Documentation: GPIO, Device Trees, config.txt（raspberrypi.com/documentation, 2026-12 核验）
- 表型/平台组：引脚映射（linux-sbc）
- 核验日期：2026-12-16

## 12 个核心要点

1. **GPIO11 (pin 23)**：复用/功能为 SPI0 SCLK / GPIO；电气与使用约束：SPI 时钟；配置 dtoverlay=spi0-0cs/1cs 等注意 CE 引脚释放。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
2. **下载与调试接口（树莓派 3/4/5/Zero）**（/boot/firmware/config.txt / 无 SWD；SSH / UART console）：记录树莓派 3/4/5/Zero 下载/调试引脚、电平与工具链（Raspberry Pi OS Bookworm/Trixie 64-bit / kernel 6.6/6.12；libgpiod v2.x）；保留测试点/排针与恢复路径；避免外围电路把 BOOT/复位脚拉错；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
3. **GPIO21 (pin 40)** 支持 PCM_DOUT / SPI1 SCLK / GPIO；边界条件：SPI1 时钟；同为 3.3V；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
4. **GPIO9 (pin 21)**：复用/功能为 SPI0 MISO / GPIO；电气与使用约束：SPI 主入从出；3.3V 逻辑，5V SPI 设备需电平转换。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
5. **Pi 5 特有**（RP1 I/O 控制器、pinctrl 工具（如已安装）、新 gpiochip 命名）：Pi 5 的 GPIO 仍兼容 40-pin 排列，但底层芯片是 RP1；用 gpiodetect/gpioinfo 确认 chip 名；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
6. **Flash/PSRAM/存储占用（树莓派 3/4/5/Zero）** 支持 512 MB–8 GB LPDDR；启动介质 microSD / USB / NVMe（Pi 5）；边界条件：模组内部 Flash/PSRAM 占用引脚禁止外接；核对分区表/链接脚本/擦写保护与启动偏移；Flash 写期间注意取指停顿/断电保护；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
7. **电源与去耦（树莓派 3/4/5/Zero）**：复用/功能为 VDD/GND/VDDA/IO 电压域与去耦；电气与使用约束：GPIO 3.3V 逻辑，非 5V 容忍；40-pin 排针含 5V/3V3/GND；每路电源就近 100nF + 1uF/10uF；模拟/射频电源滤波；大电流外设独立供电并与主控共地。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
8. **GPIO23 (pin 16)**（GPIO / 通用）：3.3V；外接 5V 信号需分压/电平转换；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
9. **GPIO22 (pin 15)** 支持 GPIO / 通用；边界条件：常用普通 IO；可接按键/传感器（3.3V）；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
10. **GPIO5 (pin 29)**：复用/功能为 GPIO / I2C 按配置；电气与使用约束：通用 3.3V GPIO；需先通过 gpioinfo 查看是否被其他 driver 占用。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
11. **GPIO10 (pin 19)**（SPI0 MOSI / GPIO）：SPI 主出从入；高速时降低 SPI 时钟并缩短排线；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
12. **3V3 / 5V / GND** 支持电源与地（pin 1/2/4/6/9/14/17/20/25/30/34/39 等）；边界条件：3V3 来自板载稳压，电流有限（Pi 5 约 1A 级，查文档）；5V 引脚直连输入电源；外设共地；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。

## 对照表

| 引脚/焊盘 | 复用与功能 | 电气/约束 | 使用建议 |
| --- | --- | --- | --- |
| GPIO11 (pin 23) | SPI0 SCLK / GPIO | SPI 时钟；配置 dtoverlay=spi0-0cs/1cs 等注意 CE 引脚释放 | 按树莓派 3/4/5/Zero 数据手册确认默认功能/上下拉后使用 |
| 下载与调试接口（树莓派 3/4/5/Zero） | /boot/firmware/config.txt / 无 SWD；SSH / UART console | 记录树莓派 3/4/5/Zero 下载/调试引脚、电平与工具链（Raspberry Pi OS Bookworm/Trixie 64-bit / kernel 6.6/6.12；libgpiod v2.x）；保留测试点/排针与恢复路径；避免外围电路把 BOOT/复位脚拉错 | 按树莓派 3/4/5/Zero 数据手册确认默认功能/上下拉后使用 |
| GPIO21 (pin 40) | PCM_DOUT / SPI1 SCLK / GPIO | SPI1 时钟；同为 3.3V | 按树莓派 3/4/5/Zero 数据手册确认默认功能/上下拉后使用 |
| GPIO9 (pin 21) | SPI0 MISO / GPIO | SPI 主入从出；3.3V 逻辑，5V SPI 设备需电平转换 | 按树莓派 3/4/5/Zero 数据手册确认默认功能/上下拉后使用 |
| Pi 5 特有 | RP1 I/O 控制器、pinctrl 工具（如已安装）、新 gpiochip 命名 | Pi 5 的 GPIO 仍兼容 40-pin 排列，但底层芯片是 RP1；用 gpiodetect/gpioinfo 确认 chip 名 | 按树莓派 3/4/5/Zero 数据手册确认默认功能/上下拉后使用 |
| Flash/PSRAM/存储占用（树莓派 3/4/5/Zero） | 512 MB–8 GB LPDDR；启动介质 microSD / USB / NVMe（Pi 5） | 模组内部 Flash/PSRAM 占用引脚禁止外接；核对分区表/链接脚本/擦写保护与启动偏移；Flash 写期间注意取指停顿/断电保护 | 按树莓派 3/4/5/Zero 数据手册确认默认功能/上下拉后使用 |

## 命令 / 代码片段

```bash
# 树莓派 3/4/5/Zero 引脚与总线排查片段
gpiodetect
gpioinfo | head -40
i2cdetect -y 1 2>/dev/null || true
ls /dev/spidev* /dev/i2c-* 2>/dev/null || true
cat /proc/device-tree/model 2>/dev/null || true
# 备注：GPIO11 (pin 23)；修改 /boot/firmware/config.txt 或设备树 overlay 后需重启
```

## 使用与核验建议

把本表当作树莓派 3/4/5/Zero 的「GPIO11 (pin 23)」检查单：硬件上先查 Raspberry Pi 4B (4/8GB) 的引脚复用/电平与去耦，软件上再核对时钟、初始化顺序与错误处理，最后用逻辑分析仪或示波器复测。

## 易错点与边界条件

- 易错点：SPI 时钟；配置 dtoverlay=spi0-0cs/1cs 等注意 CE 引脚释放。
- 边界条件：记录树莓派 3/4/5/Zero 下载/调试引脚、电平与工具链（Raspberry Pi OS Bookworm/Trixie 64-bit / kernel 6.6/6.12；libgpiod v2.x）；保留测试点/排针与恢复路径；避免外围电路把 BOOT/复位脚拉错。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以树莓派 3/4/5/Zero 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 RK3568/RK3566/RK3588 迁到全志 H3/H6/A64/D1 时：先核对目标平台 Pin Definitions/设备树中与「GPIO11 (pin 23)」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「GPIO11 (pin 23)」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

## 来源与口径

- Raspberry Pi Documentation: GPIO, Device Trees, config.txt（raspberrypi.com/documentation, 2026-12 核验）
- BCM2711 ARM Peripherals Datasheet / BCM2712 & RP1 Documentation
- Raspberry Pi OS Bookworm/Trixie Release Notes & Linux kernel 6.6/6.12 pinctrl docs
- 树莓派 3/4/5/Zero Datasheet Pin Definitions / TRM GPIO 章节（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：引脚映射 / r01-rpi-pinout-011](./r01-rpi-pinout-011.md)

---

**上一篇**：[树莓派 3/4/5/Zero 引脚映射速查表：低功耗/唤醒（树莓派 3/4/5/Zero）（Ra](./r01-rpi-pinout-006.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[树莓派 3/4/5/Zero 引脚映射速查表：GPIO0/GPIO1 (pin 27/28)（R](./r01-rpi-pinout-008.md)
