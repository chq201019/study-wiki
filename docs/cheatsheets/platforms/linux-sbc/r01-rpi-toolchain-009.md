---
title: "树莓派 3/4/5/Zero 工具链命令速查表：SPI 配置查看（Raspberry Pi Zero 2 W）"
description: "树莓派 3/4/5/Zero 工具链命令速查表：SPI 配置查看；适用 Raspberry Pi Zero 2 W 与 Raspberry Pi OS Bookworm/Trixie 64-bit / kernel 6.6/6.12；libgpiod v2.x / gpiozero。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/工具链命令"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "工具链命令"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "树莓派 3/4/5/Zero / Raspberry Pi Zero 2 W / Raspberry Pi OS Bookworm/Trixie 64-bit / kernel 6.6/6.12；libgpiod v2.x / gpiozero"
sources:
  - "Raspberry Pi Documentation: GPIO, Device Trees, config.txt（raspberrypi.com/documentation, 2026-12 核验）"
  - "BCM2711 ARM Peripherals Datasheet / BCM2712 & RP1 Documentation"
  - "Raspberry Pi OS Bookworm/Trixie Release Notes & Linux kernel 6.6/6.12 pinctrl docs"
  - "树莓派 3/4/5/Zero 官方 SDK/工具链文档与 CLI --help（2026-12 核验）"
---

# 树莓派 3/4/5/Zero 工具链命令速查表：SPI 配置查看（Raspberry Pi Zero 2 W）

> **适用型号/版本**：树莓派 3/4/5/Zero（代表型号：Raspberry Pi Zero 2 W）｜ **SDK/工具链**：Raspberry Pi OS Bookworm/Trixie 64-bit / kernel 6.6/6.12；libgpiod v2.x / gpiozero ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：Raspberry Pi Zero 2 W（树莓派 3/4/5/Zero）
- 芯片/内核：BCM2837 (A53) / BCM2711 (A72) / BCM2712 (A76) + RP1（Pi 5）
- 存储/SDK 版本：512 MB–8 GB LPDDR；启动介质 microSD / USB / NVMe（Pi 5）；Raspberry Pi OS Bookworm/Trixie 64-bit / kernel 6.6/6.12；libgpiod v2.x / gpiozero
- 文档版本：Raspberry Pi Documentation: GPIO, Device Trees, config.txt（raspberrypi.com/documentation, 2026-12 核验）
- 表型/平台组：工具链命令（linux-sbc）
- 核验日期：2026-12-16

## 12 个核心要点

1. **SPI 配置查看**：命令 `ls /dev/spidev* && dmesg | grep -i spi`；适用/版本：Linux；说明：设备树 spidev 节点/CS；驱动 probe 日志；权限 spi 组。
2. **I2C 扫描** — 执行 `i2cdetect -y 1`（i2c-tools 4.3）；操作要点：需安装 i2c-tools；确认 overlay/设备树已启用 I2C；地址 0x3C 等；权限 i2c 组；执行前确认端口/目标/权限与环境变量。
3. **树莓派 UART 释放 console**：`sudo sed -i 's/console=serial0,115200 //g' /boot/firmware/cmdline.txt && sudo reboot`；版本边界：Raspberry Pi OS Bookworm+；备注：备份 cmdline.txt；旧系统路径 /boot/cmdline.txt；enable_uart=1；重启生效；失败时先看首个 error/日志，不要反复盲目重试。
4. **查找 GPIO 名**：命令 `gpiofind GPIO17`；适用/版本：libgpiod v2.x；说明：按 line name 查找 chip/offset；设备树未命名则查 `gpioinfo`。
5. **串口交互** — 执行 `minicom -D /dev/ttyUSB0 -b 115200`（minicom 2.9 / picocom 3.1）；操作要点：USB-TTL 设备节点；退出 Ctrl+A Ctrl+Q（minicom）/Ctrl+A Ctrl+X（picocom）；执行前确认端口/目标/权限与环境变量。
6. **树莓派供电/降频状态**：`vcgencmd get_throttled && vcgencmd measure_volts`；版本边界：Raspberry Pi OS；备注：get_throttled 非 0 表示欠压/过热/降频；换足额电源/线缆/散热；失败时先看首个 error/日志，不要反复盲目重试。
7. **设备树反编译**：命令 `dtc -I dtb -O dts /boot/firmware/overlays/my.dtbo -o my.dts`；适用/版本：dtc 1.7.x；说明：检查 overlay/引脚复用/GPIO 极性；修改后重新编译部署并重启。
8. **I2C 传输（i2ctransfer）** — 执行 `i2ctransfer -y 1 w1@0x3c 0x00 r2`（i2c-tools 4.3）；操作要点：组合写读；避免 i2cget 的 SMBus 限制；总线/地址/上拉；执行前确认端口/目标/权限与环境变量。
9. **查看系统/CPU 温度**：`uname -a && cat /proc/cpuinfo | head -30 && cat /sys/class/thermal/thermal_zone0/temp`；版本边界：Linux；备注：温度单位为毫摄氏度（如 45000=45°C）；树莓派可用 `vcgencmd measure_temp`；失败时先看首个 error/日志，不要反复盲目重试。
10. **读取 GPIO**：命令 `gpioget gpiochip0 17`；适用/版本：libgpiod v2.x（较新语法）；说明：旧版 libgpiod v1 语法为 `gpioget gpiochip0 17` 类似，v2 需 `gpioget -c gpiochip0 17`；先 `gpioget --version`。
11. **镜像写卡** — 执行 `sudo dd if=image.img of=/dev/sdX bs=4M status=progress conv=fsync`（coreutils）；操作要点：确认设备名 `lsblk`；写错会覆盖系统盘；写完 sync/弹出；可用 Raspberry Pi Imager/balenaEtcher；执行前确认端口/目标/权限与环境变量。
12. **设置 GPIO 输出**：`gpioset gpiochip0 17=1`；版本边界：libgpiod v2.x；备注：v2 语法可能为 `gpioset -c gpiochip0 17=1`；输出高阻/上下拉用 `-b pull-up` 等选项按版本；失败时先看首个 error/日志，不要反复盲目重试。

## 对照表

| 任务 | 命令 | 适用版本 | 备注/边界 |
| --- | --- | --- | --- |
| SPI 配置查看 | ls /dev/spidev* && dmesg \| grep -i spi | Linux | 设备树 spidev 节点/CS；驱动 probe 日志；权限 spi 组 |
| I2C 扫描 | i2cdetect -y 1 | i2c-tools 4.3 | 需安装 i2c-tools；确认 overlay/设备树已启用 I2C；地址 0x3C 等；权限 i2c 组 |
| 树莓派 UART 释放 console | sudo sed -i 's/console=serial0,115200 / g' /boot/firmware/cmdline.txt && sudo reboot | Raspberry Pi OS Bookworm+ | 备份 cmdline.txt；旧系统路径 /boot/cmdline.txt；enable_uart=1；重启生效 |
| 查找 GPIO 名 | gpiofind GPIO17 | libgpiod v2.x | 按 line name 查找 chip/offset；设备树未命名则查 'gpioinfo' |
| 串口交互 | minicom -D /dev/ttyUSB0 -b 115200 | minicom 2.9 / picocom 3.1 | USB-TTL 设备节点；退出 Ctrl+A Ctrl+Q（minicom）/Ctrl+A Ctrl+X（picocom） |
| 树莓派供电/降频状态 | vcgencmd get_throttled && vcgencmd measure_volts | Raspberry Pi OS | get_throttled 非 0 表示欠压/过热/降频；换足额电源/线缆/散热 |

## 命令 / 代码片段

```bash
# 树莓派 3/4/5/Zero 常用命令片段（按本表顺序执行）
# SPI 配置查看 | Linux
ls /dev/spidev* && dmesg | grep -i spi
# I2C 扫描 | i2c-tools 4.3
i2cdetect -y 1
# 树莓派 UART 释放 console | Raspberry Pi OS Bookworm+
sudo sed -i 's/console=serial0,115200 //g' /boot/firmware/cmdline.txt && sudo reboot
# 查找 GPIO 名 | libgpiod v2.x
gpiofind GPIO17
# 串口交互 | minicom 2.9 / picocom 3.1
minicom -D /dev/ttyUSB0 -b 115200
```

## 使用与核验建议

排查树莓派 3/4/5/Zero 的「SPI 配置查看」问题时，先对照本表确认 Raspberry Pi Zero 2 W 的默认态与硬件连接，再验证软件配置；不要一次修改多个寄存器/接线，修复后补一条回归测试防止复发。

## 易错点与边界条件

- 易错点：设备树 spidev 节点/CS；驱动 probe 日志；权限 spi 组。
- 边界条件：需安装 i2c-tools；确认 overlay/设备树已启用 I2C；地址 0x3C 等；权限 i2c 组。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以树莓派 3/4/5/Zero 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从树莓派 3/4/5/Zero 迁到 RK3568/RK3566/RK3588 时：先核对目标平台 Pin Definitions/设备树中与「SPI 配置查看」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「SPI 配置查看」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：工具链命令 / r01-rpi-toolchain-019](./r01-rpi-toolchain-019.md)

---

**上一篇**：[树莓派 3/4/5/Zero 工具链命令速查表：树莓派配置/overlay（Raspberry](./r01-rpi-toolchain-008.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[树莓派 3/4/5/Zero 工具链命令速查表：镜像写卡（Raspberry Pi Zero W](./r01-rpi-toolchain-010.md)
