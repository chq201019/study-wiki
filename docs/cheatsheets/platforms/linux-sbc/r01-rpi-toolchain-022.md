---
title: "树莓派 3/4/5/Zero 工具链命令速查表：BeagleBone pinmux（Raspberry Pi 4B (4/8GB)）"
description: "树莓派 3/4/5/Zero 工具链命令速查表：BeagleBone pinmux；适用 Raspberry Pi 4B (4/8GB) 与 Raspberry Pi OS Bookworm/Trixie 64-bit / kernel 6.6/6.12；libgpiod v2.x / gpiozero。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/工具链命令"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "工具链命令"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "树莓派 3/4/5/Zero / Raspberry Pi 4B (4/8GB) / Raspberry Pi OS Bookworm/Trixie 64-bit / kernel 6.6/6.12；libgpiod v2.x / gpiozero"
sources:
  - "Raspberry Pi Documentation: GPIO, Device Trees, config.txt（raspberrypi.com/documentation, 2026-12 核验）"
  - "BCM2711 ARM Peripherals Datasheet / BCM2712 & RP1 Documentation"
  - "Raspberry Pi OS Bookworm/Trixie Release Notes & Linux kernel 6.6/6.12 pinctrl docs"
  - "树莓派 3/4/5/Zero 官方 SDK/工具链文档与 CLI --help（2026-12 核验）"
---

# 树莓派 3/4/5/Zero 工具链命令速查表：BeagleBone pinmux（Raspberry Pi 4B (4/8GB)）

> **适用型号/版本**：树莓派 3/4/5/Zero（代表型号：Raspberry Pi 4B (4/8GB)）｜ **SDK/工具链**：Raspberry Pi OS Bookworm/Trixie 64-bit / kernel 6.6/6.12；libgpiod v2.x / gpiozero ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：Raspberry Pi 4B (4/8GB)（树莓派 3/4/5/Zero）
- 芯片/内核：BCM2837 (A53) / BCM2711 (A72) / BCM2712 (A76) + RP1（Pi 5）
- 存储/SDK 版本：512 MB–8 GB LPDDR；启动介质 microSD / USB / NVMe（Pi 5）；Raspberry Pi OS Bookworm/Trixie 64-bit / kernel 6.6/6.12；libgpiod v2.x / gpiozero
- 文档版本：Raspberry Pi Documentation: GPIO, Device Trees, config.txt（raspberrypi.com/documentation, 2026-12 核验）
- 表型/平台组：工具链命令（linux-sbc）
- 核验日期：2026-12-16

## 12 个核心要点

1. **BeagleBone pinmux**：命令 `sudo config-pin -q P9.12 && sudo config-pin P9.12 gpio`；适用/版本：beaglebone-universal-io；说明：P9/P8 引脚复用；gpio 编号公式；安装 universal-io；与 capemgr 冲突。
2. **Jetson 引脚配置** — 执行 `sudo /opt/nvidia/jetson-io/jetson-io.py`（JetPack 6.x）；操作要点：载板 pinmux/overlay；Jetson.GPIO；重启生效；核对载板型号；执行前确认端口/目标/权限与环境变量。
3. **查看系统/CPU 温度**：`uname -a && cat /proc/cpuinfo | head -30 && cat /sys/class/thermal/thermal_zone0/temp`；版本边界：Linux；备注：温度单位为毫摄氏度（如 45000=45°C）；树莓派可用 `vcgencmd measure_temp`；失败时先看首个 error/日志，不要反复盲目重试。
4. **GPIO 总览**：命令 `gpiodetect && gpioinfo`；适用/版本：libgpiod v2.x；说明：查看 gpiochip 名称/每行 offset/名称/占用/方向；Pi 5 与 Pi 4 chip 名不同。
5. **串口配置/监控** — 执行 `stty -F /dev/ttyS0 115200 cs8 -cstopb -parenb raw -echo && cat /dev/ttyS0`（termios / coreutils）；操作要点：释放 console；TX/RX 交叉/GND；权限 dialout；3.3V TTL；执行前确认端口/目标/权限与环境变量。
6. **读取 GPIO**：`gpioget gpiochip0 17`；版本边界：libgpiod v2.x（较新语法）；备注：旧版 libgpiod v1 语法为 `gpioget gpiochip0 17` 类似，v2 需 `gpioget -c gpiochip0 17`；先 `gpioget --version`；失败时先看首个 error/日志，不要反复盲目重试。
7. **查看运行时设备树**：命令 `ls /proc/device-tree/ && cat /proc/device-tree/model`；适用/版本：Linux；说明：确认板卡 model/dtb 是否匹配；查看 gpio/pinctrl 节点 status。
8. **树莓派供电/降频状态** — 执行 `vcgencmd get_throttled && vcgencmd measure_volts`（Raspberry Pi OS）；操作要点：get_throttled 非 0 表示欠压/过热/降频；换足额电源/线缆/散热；执行前确认端口/目标/权限与环境变量。
9. **I2C 传输（i2ctransfer）**：`i2ctransfer -y 1 w1@0x3c 0x00 r2`；版本边界：i2c-tools 4.3；备注：组合写读；避免 i2cget 的 SMBus 限制；总线/地址/上拉；失败时先看首个 error/日志，不要反复盲目重试。
10. **SPI 配置查看**：命令 `ls /dev/spidev* && dmesg | grep -i spi`；适用/版本：Linux；说明：设备树 spidev 节点/CS；驱动 probe 日志；权限 spi 组。
11. **树莓派设备树反编译** — 执行 `dtc -I dtb -O dts /boot/firmware/overlays/pwm.dtbo -o /tmp/pwm.dts`（dtc 1.7.x）；操作要点：检查 overlay 引脚/参数；修改后重新编译/部署；备份配置；执行前确认端口/目标/权限与环境变量。
12. **CAN 总线上线**：`sudo ip link set can0 up type can bitrate 500000 && candump can0`；版本边界：can-utils 2023.03；备注：需 CAN 控制器驱动/overlay（如 MCP2515）；120Ω 终端；bus-off 排查；失败时先看首个 error/日志，不要反复盲目重试。

## 对照表

| 任务 | 命令 | 适用版本 | 备注/边界 |
| --- | --- | --- | --- |
| BeagleBone pinmux | sudo config-pin -q P9.12 && sudo config-pin P9.12 gpio | beaglebone-universal-io | P9/P8 引脚复用；gpio 编号公式；安装 universal-io；与 capemgr 冲突 |
| Jetson 引脚配置 | sudo /opt/nvidia/jetson-io/jetson-io.py | JetPack 6.x | 载板 pinmux/overlay；Jetson.GPIO；重启生效；核对载板型号 |
| 查看系统/CPU 温度 | uname -a && cat /proc/cpuinfo \| head -30 && cat /sys/class/thermal/thermal_zone0/temp | Linux | 温度单位为毫摄氏度（如 45000=45°C）；树莓派可用 'vcgencmd measure_temp' |
| GPIO 总览 | gpiodetect && gpioinfo | libgpiod v2.x | 查看 gpiochip 名称/每行 offset/名称/占用/方向；Pi 5 与 Pi 4 chip 名不同 |
| 串口配置/监控 | stty -F /dev/ttyS0 115200 cs8 -cstopb -parenb raw -echo && cat /dev/ttyS0 | termios / coreutils | 释放 console；TX/RX 交叉/GND；权限 dialout；3.3V TTL |
| 读取 GPIO | gpioget gpiochip0 17 | libgpiod v2.x（较新语法） | 旧版 libgpiod v1 语法为 'gpioget gpiochip0 17' 类似，v2 需 'gpioget -c gpiochip0 17'；先 'gpioget --version' |

## 命令 / 代码片段

```bash
# 树莓派 3/4/5/Zero 常用命令片段（按本表顺序执行）
# BeagleBone pinmux | beaglebone-universal-io
sudo config-pin -q P9.12 && sudo config-pin P9.12 gpio
# Jetson 引脚配置 | JetPack 6.x
sudo /opt/nvidia/jetson-io/jetson-io.py
# 查看系统/CPU 温度 | Linux
uname -a && cat /proc/cpuinfo | head -30 && cat /sys/class/thermal/thermal_zone0/temp
# GPIO 总览 | libgpiod v2.x
gpiodetect && gpioinfo
# 串口配置/监控 | termios / coreutils
stty -F /dev/ttyS0 115200 cs8 -cstopb -parenb raw -echo && cat /dev/ttyS0
```

## 使用与核验建议

在 Raspberry Pi 4B (4/8GB) 上落实「BeagleBone pinmux」时，建议先跑最小例程验证时钟与串口，再接入本表列出的外设/命令；遇到异常按「供电→时钟→复位/BOOT→引脚复用→电平→协议」顺序排除。

## 易错点与边界条件

- 易错点：P9/P8 引脚复用；gpio 编号公式；安装 universal-io；与 capemgr 冲突。
- 边界条件：载板 pinmux/overlay；Jetson.GPIO；重启生效；核对载板型号。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以树莓派 3/4/5/Zero 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 RK3568/RK3566/RK3588 迁到全志 H3/H6/A64/D1 时：先核对目标平台 Pin Definitions/设备树中与「BeagleBone pinmux」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「BeagleBone pinmux」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

## 来源与口径

- Raspberry Pi Documentation: GPIO, Device Trees, config.txt（raspberrypi.com/documentation, 2026-12 核验）
- BCM2711 ARM Peripherals Datasheet / BCM2712 & RP1 Documentation
- Raspberry Pi OS Bookworm/Trixie Release Notes & Linux kernel 6.6/6.12 pinctrl docs
- 树莓派 3/4/5/Zero 官方 SDK/工具链文档与 CLI --help（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：工具链命令 / r01-rpi-toolchain-021](./r01-rpi-toolchain-021.md)

---

**上一篇**：[树莓派 3/4/5/Zero 工具链命令速查表：Jetson 引脚配置（Raspberry Pi](./r01-rpi-toolchain-021.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[树莓派 3/4/5/Zero 工具链命令速查表：Jetson 引脚配置（Raspberry Pi](./r01-rpi-toolchain-023.md)
