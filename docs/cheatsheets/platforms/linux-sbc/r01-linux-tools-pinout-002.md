---
title: "Linux pinmux/设备树/工具引脚映射速查表：ADC / IIO（Radxa Rock 3A (RK3568)）"
description: "Linux pinmux/设备树/工具引脚映射速查表：ADC / IIO；适用 Radxa Rock 3A (RK3568) 与 libgpiod v2.x / gpiozero / i2c-tools / spidev / can-utils / dtc 1.7.x。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/引脚映射"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "引脚映射"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "Linux pinmux/设备树/工具 / Radxa Rock 3A (RK3568) / libgpiod v2.x / gpiozero / i2c-tools / spidev / can-utils / dtc 1.7.x"
sources:
  - "Linux kernel Documentation: gpio, pinctrl, devicetree, i2c, spi, serial（2026-12 核验）"
  - "Raspberry Pi / Rockchip / Allwinner / BeagleBone / Jetson 官方文档（2026-12 核验）"
  - "libgpiod v2.x Documentation & man pages (gpioinfo/gpioget/gpioset)"
  - "Linux pinmux/设备树/工具 Datasheet Pin Definitions / TRM GPIO 章节（2026-12 核验）"
---

# Linux pinmux/设备树/工具引脚映射速查表：ADC / IIO（Radxa Rock 3A (RK3568)）

> **适用型号/版本**：Linux pinmux/设备树/工具（代表型号：Radxa Rock 3A (RK3568)）｜ **SDK/工具链**：libgpiod v2.x / gpiozero / i2c-tools / spidev / can-utils / dtc 1.7.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：Radxa Rock 3A (RK3568)（Linux pinmux/设备树/工具）
- 芯片/内核：ARM64/ARM32/RISC-V Linux 单板机（统一 libgpiod/设备树生态）
- 存储/SDK 版本：1–16 GB RAM；rootfs 在 microSD/eMMC/NVMe；libgpiod v2.x / gpiozero / i2c-tools / spidev / can-utils / dtc 1.7.x
- 文档版本：Linux kernel Documentation: gpio, pinctrl, devicetree, i2c, spi, serial（2026-12 核验）
- 表型/平台组：引脚映射（linux-sbc）
- 核验日期：2026-12-16

## 12 个核心要点

1. **ADC / IIO**：复用/功能为 /sys/bus/iio/devices/iio:deviceN/in_voltageX_raw；电气与使用约束：读取 raw 后按 scale 换算电压；BBB ADC 最大 1.8V；外接 ADS1115 通过 I2C。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
2. **系统信息**（`uname -a`、`cat /proc/cpuinfo`、`vcgencmd`（仅树莓派））：非树莓派没有 vcgencmd；温度可读 `/sys/class/thermal/thermal_zone0/temp`（除以 1000）；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
3. **内核日志** 支持 `dmesg -w`、`journalctl -k -f`；边界条件：驱动 probe 失败/引脚冲突/pinctrl 错误第一时间看 dmesg；`lsmod` 查模块；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
4. **低功耗/唤醒（Linux pinmux/设备树/工具）**：复用/功能为统一注意：GPIO 3.3V 逻辑，外设 5V 信号需电平转换或确认 5V 容忍；电气与使用约束：核对睡眠模式关闭的时钟域/内存保持/唤醒源与唤醒时间；进入前处理未用外设与引脚上下拉；断开调试器/LED 实测休眠电流。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
5. **GPIO 3 (I2C1 SCL)**（RPi I2C1 SCL）：与 SDA 成对；长线降低 I2C 速率到 100kHz；用 `i2cdetect -y 1` 检查；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
6. **Flash/PSRAM/存储占用（Linux pinmux/设备树/工具）** 支持 1–16 GB RAM；rootfs 在 microSD/eMMC/NVMe；边界条件：模组内部 Flash/PSRAM 占用引脚禁止外接；核对分区表/链接脚本/擦写保护与启动偏移；Flash 写期间注意取指停顿/断电保护；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
7. **GPIO 12 / 13 / 18 / 19**：复用/功能为 PWM0/PWM1 或 PCM/SPI1 复用；电气与使用约束：树莓派 PWM 需 `dtoverlay=pwm` / `pwm-2chan`；Pi 5 由 RP1 管理，核对内核文档。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
8. **下载与调试接口（Linux pinmux/设备树/工具）**（config.txt / extlinux.conf / SSH / UART console）：记录 Linux pinmux/设备树/工具下载/调试引脚、电平与工具链（libgpiod v2.x / gpiozero / i2c-tools / spidev / can-utils / dtc 1.7.x）；保留测试点/排针与恢复路径；避免外围电路把 BOOT/复位脚拉错；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
9. **GPIO 14 / 15** 支持 UART0 TXD/RXD（树莓派）；边界条件：默认 console 可能占用；配置 `enable_uart=1` 并移除 `console=serial0,115200`；`/dev/serial0` 软链接；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
10. **电气与驱动能力（Linux pinmux/设备树/工具）**：复用/功能为 GPIO 电平/驱动电流/上下拉/开漏/耐压；电气与使用约束：GPIO 不可直接驱动电机/继电器/大电流 LED；用 MOSFET/三极管/驱动芯片，感性负载并续流二极管；5V 与 3.3V 模块间做电平转换并共地。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
11. **串口/SSH 文件传输**（`scp`、`rsync -avz`、`ssh`）：默认关闭密码登录前先配置 SSH key；主机名/IP 用 `ip a` 或路由器查看；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
12. **GPIO 4 / 17 / 27** 支持通用 GPIO（树莓派 40-pin 排针）；边界条件：libgpiod v2：`gpioget gpiochip0 4`、`gpioset gpiochip0 4=1`（具体 chip 名用 `gpiodetect` 查）；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。

## 对照表

| 引脚/焊盘 | 复用与功能 | 电气/约束 | 使用建议 |
| --- | --- | --- | --- |
| ADC / IIO | /sys/bus/iio/devices/iio:deviceN/in_voltageX_raw | 读取 raw 后按 scale 换算电压；BBB ADC 最大 1.8V；外接 ADS1115 通过 I2C | 按 Linux pinmux/设备树/工具数据手册确认默认功能/上下拉后使用 |
| 系统信息 | 'uname -a'、'cat /proc/cpuinfo'、'vcgencmd'（仅树莓派） | 非树莓派没有 vcgencmd；温度可读 '/sys/class/thermal/thermal_zone0/temp'（除以 1000） | 按 Linux pinmux/设备树/工具数据手册确认默认功能/上下拉后使用 |
| 内核日志 | 'dmesg -w'、'journalctl -k -f' | 驱动 probe 失败/引脚冲突/pinctrl 错误第一时间看 dmesg；'lsmod' 查模块 | 按 Linux pinmux/设备树/工具数据手册确认默认功能/上下拉后使用 |
| 低功耗/唤醒（Linux pinmux/设备树/工具） | 统一注意：GPIO 3.3V 逻辑，外设 5V 信号需电平转换或确认 5V 容忍 | 核对睡眠模式关闭的时钟域/内存保持/唤醒源与唤醒时间；进入前处理未用外设与引脚上下拉；断开调试器/LED 实测休眠电流 | 按 Linux pinmux/设备树/工具数据手册确认默认功能/上下拉后使用 |
| GPIO 3 (I2C1 SCL) | RPi I2C1 SCL | 与 SDA 成对；长线降低 I2C 速率到 100kHz；用 'i2cdetect -y 1' 检查 | 按 Linux pinmux/设备树/工具数据手册确认默认功能/上下拉后使用 |
| Flash/PSRAM/存储占用（Linux pinmux/设备树/工具） | 1–16 GB RAM；rootfs 在 microSD/eMMC/NVMe | 模组内部 Flash/PSRAM 占用引脚禁止外接；核对分区表/链接脚本/擦写保护与启动偏移；Flash 写期间注意取指停顿/断电保护 | 按 Linux pinmux/设备树/工具数据手册确认默认功能/上下拉后使用 |

## 命令 / 代码片段

```bash
# Linux pinmux/设备树/工具 引脚与总线排查片段
gpiodetect
gpioinfo | head -40
i2cdetect -y 1 2>/dev/null || true
ls /dev/spidev* /dev/i2c-* 2>/dev/null || true
cat /proc/device-tree/model 2>/dev/null || true
# 备注：ADC / IIO；修改 /boot/firmware/config.txt 或设备树 overlay 后需重启
```

## 使用与核验建议

把本表与相邻的引脚映射/外设/错误码表配合使用：Linux pinmux/设备树/工具的「ADC / IIO」往往牵涉时钟、复用与电平三处约束，Radxa Rock 3A (RK3568) 上板前请逐项核对并保存测量截图/日志摘要。

## 易错点与边界条件

- 易错点：读取 raw 后按 scale 换算电压；BBB ADC 最大 1.8V；外接 ADS1115 通过 I2C。
- 边界条件：非树莓派没有 vcgencmd；温度可读 `/sys/class/thermal/thermal_zone0/temp`（除以 1000）。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 Linux pinmux/设备树/工具对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 迁到 Linux pinmux/设备树/工具时：先核对目标平台 Pin Definitions/设备树中与「ADC / IIO」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「ADC / IIO」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

## 来源与口径

- Linux kernel Documentation: gpio, pinctrl, devicetree, i2c, spi, serial（2026-12 核验）
- Raspberry Pi / Rockchip / Allwinner / BeagleBone / Jetson 官方文档（2026-12 核验）
- libgpiod v2.x Documentation & man pages (gpioinfo/gpioget/gpioset)
- Linux pinmux/设备树/工具 Datasheet Pin Definitions / TRM GPIO 章节（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：引脚映射 / r01-linux-tools-pinout-005](./r01-linux-tools-pinout-005.md)

---

**上一篇**：[Linux pinmux/设备树/工具引脚映射速查表：GPIO 2 (I2C1 SDA)（Ra](./r01-linux-tools-pinout-001.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[Linux pinmux/设备树/工具引脚映射速查表：SPI 设备（Orange Pi (Al](./r01-linux-tools-pinout-003.md)
