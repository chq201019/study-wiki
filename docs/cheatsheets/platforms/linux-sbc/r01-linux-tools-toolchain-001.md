---
title: "Linux pinmux/设备树/工具工具链命令速查表：libgpiod v2 请求线（Raspberry Pi 4B/5）"
description: "Linux pinmux/设备树/工具工具链命令速查表：libgpiod v2 请求线；适用 Raspberry Pi 4B/5 与 libgpiod v2.x / gpiozero / i2c-tools / spidev / can-utils / dtc 1.7.x。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/工具链命令"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "工具链命令"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "Linux pinmux/设备树/工具 / Raspberry Pi 4B/5 / libgpiod v2.x / gpiozero / i2c-tools / spidev / can-utils / dtc 1.7.x"
sources:
  - "Linux kernel Documentation: gpio, pinctrl, devicetree, i2c, spi, serial（2026-12 核验）"
  - "Raspberry Pi / Rockchip / Allwinner / BeagleBone / Jetson 官方文档（2026-12 核验）"
  - "libgpiod v2.x Documentation & man pages (gpioinfo/gpioget/gpioset)"
  - "Linux pinmux/设备树/工具 官方 SDK/工具链文档与 CLI --help（2026-12 核验）"
---

# Linux pinmux/设备树/工具工具链命令速查表：libgpiod v2 请求线（Raspberry Pi 4B/5）

> **适用型号/版本**：Linux pinmux/设备树/工具（代表型号：Raspberry Pi 4B/5）｜ **SDK/工具链**：libgpiod v2.x / gpiozero / i2c-tools / spidev / can-utils / dtc 1.7.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：Raspberry Pi 4B/5（Linux pinmux/设备树/工具）
- 芯片/内核：ARM64/ARM32/RISC-V Linux 单板机（统一 libgpiod/设备树生态）
- 存储/SDK 版本：1–16 GB RAM；rootfs 在 microSD/eMMC/NVMe；libgpiod v2.x / gpiozero / i2c-tools / spidev / can-utils / dtc 1.7.x
- 文档版本：Linux kernel Documentation: gpio, pinctrl, devicetree, i2c, spi, serial（2026-12 核验）
- 表型/平台组：工具链命令（linux-sbc）
- 核验日期：2026-12-16

## 12 个核心要点

1. **libgpiod v2 请求线**：命令 `gpioget -c gpiochip0 17 && gpioset -c gpiochip0 17=1`；适用/版本：libgpiod v2.x；说明：v1 语法不同（gpioset gpiochip0 17=1）；用 --help 确认；权限 gpiogroup。
2. **GPIO 总览** — 执行 `gpiodetect && gpioinfo`（libgpiod v2.x）；操作要点：查看 gpiochip 名称/每行 offset/名称/占用/方向；Pi 5 与 Pi 4 chip 名不同；执行前确认端口/目标/权限与环境变量。
3. **I2C 传输（i2ctransfer）**：`i2ctransfer -y 1 w1@0x3c 0x00 r2`；版本边界：i2c-tools 4.3；备注：组合写读；避免 i2cget 的 SMBus 限制；总线/地址/上拉；失败时先看首个 error/日志，不要反复盲目重试。
4. **按树莓派启用 I2C/SPI**：命令 `sudo raspi-config nonint do_i2c 0 && sudo raspi-config nonint do_spi 0 && sudo reboot`；适用/版本：raspi-config（Raspberry Pi OS）；说明：也可手改 /boot/firmware/config.txt：dtparam=i2c_arm=on/spi=on；重启生效。
5. **读取 GPIO** — 执行 `gpioget gpiochip0 17`（libgpiod v2.x（较新语法））；操作要点：旧版 libgpiod v1 语法为 `gpioget gpiochip0 17` 类似，v2 需 `gpioget -c gpiochip0 17`；先 `gpioget --version`；执行前确认端口/目标/权限与环境变量。
6. **串口交互**：`minicom -D /dev/ttyUSB0 -b 115200`；版本边界：minicom 2.9 / picocom 3.1；备注：USB-TTL 设备节点；退出 Ctrl+A Ctrl+Q（minicom）/Ctrl+A Ctrl+X（picocom）；失败时先看首个 error/日志，不要反复盲目重试。
7. **SPI 配置查看**：命令 `ls /dev/spidev* && dmesg | grep -i spi`；适用/版本：Linux；说明：设备树 spidev 节点/CS；驱动 probe 日志；权限 spi 组。
8. **Linux 内核日志** — 执行 `dmesg -w`（util-linux）；操作要点：驱动 probe/引脚冲突/电源/USB 错误；Ctrl+C 退出；配合 `journalctl -k`；执行前确认端口/目标/权限与环境变量。
9. **串口配置/监控**：`stty -F /dev/ttyS0 115200 cs8 -cstopb -parenb raw -echo && cat /dev/ttyS0`；版本边界：termios / coreutils；备注：释放 console；TX/RX 交叉/GND；权限 dialout；3.3V TTL；失败时先看首个 error/日志，不要反复盲目重试。
10. **串口权限/udev**：命令 `sudo usermod -aG dialout,gpio,i2c,spi $USER && newgrp dialout`；适用/版本：Linux；说明：重新登录生效；udev 规则可指定设备组/权限；避免长期 root。
11. **模块编译加载** — 执行 `make -C /lib/modules/$(uname -r)/build M=$PWD modules && sudo insmod mydrv.ko && dmesg | tail`（Linux 内核头文件）；操作要点：内核头文件需匹配运行内核；MODULE_LICENSE；insmod/rmmod；dmesg 查 probe；执行前确认端口/目标/权限与环境变量。
12. **I2C 总线检测**：`i2cdetect -l && i2cdetect -y 1`；版本边界：i2c-tools 4.3；备注：列出 adapter；总线号可能随内核/overlay 变化；不存在的设备显示 --；失败时先看首个 error/日志，不要反复盲目重试。

## 对照表

| 任务 | 命令 | 适用版本 | 备注/边界 |
| --- | --- | --- | --- |
| libgpiod v2 请求线 | gpioget -c gpiochip0 17 && gpioset -c gpiochip0 17=1 | libgpiod v2.x | v1 语法不同（gpioset gpiochip0 17=1）；用 --help 确认；权限 gpiogroup |
| GPIO 总览 | gpiodetect && gpioinfo | libgpiod v2.x | 查看 gpiochip 名称/每行 offset/名称/占用/方向；Pi 5 与 Pi 4 chip 名不同 |
| I2C 传输（i2ctransfer） | i2ctransfer -y 1 w1@0x3c 0x00 r2 | i2c-tools 4.3 | 组合写读；避免 i2cget 的 SMBus 限制；总线/地址/上拉 |
| 按树莓派启用 I2C/SPI | sudo raspi-config nonint do_i2c 0 && sudo raspi-config nonint do_spi 0 && sudo reboot | raspi-config（Raspberry Pi OS） | 也可手改 /boot/firmware/config.txt：dtparam=i2c_arm=on/spi=on；重启生效 |
| 读取 GPIO | gpioget gpiochip0 17 | libgpiod v2.x（较新语法） | 旧版 libgpiod v1 语法为 'gpioget gpiochip0 17' 类似，v2 需 'gpioget -c gpiochip0 17'；先 'gpioget --version' |
| 串口交互 | minicom -D /dev/ttyUSB0 -b 115200 | minicom 2.9 / picocom 3.1 | USB-TTL 设备节点；退出 Ctrl+A Ctrl+Q（minicom）/Ctrl+A Ctrl+X（picocom） |

## 命令 / 代码片段

```bash
# Linux pinmux/设备树/工具 常用命令片段（按本表顺序执行）
# libgpiod v2 请求线 | libgpiod v2.x
gpioget -c gpiochip0 17 && gpioset -c gpiochip0 17=1
# GPIO 总览 | libgpiod v2.x
gpiodetect && gpioinfo
# I2C 传输（i2ctransfer） | i2c-tools 4.3
i2ctransfer -y 1 w1@0x3c 0x00 r2
# 按树莓派启用 I2C/SPI | raspi-config（Raspberry Pi OS）
sudo raspi-config nonint do_i2c 0 && sudo raspi-config nonint do_spi 0 && sudo reboot
# 读取 GPIO | libgpiod v2.x（较新语法）
gpioget gpiochip0 17
```

## 使用与核验建议

本表用于 Linux pinmux/设备树/工具的「libgpiod v2 请求线」核对：先确认供电/共地与 Raspberry Pi 4B/5 的默认引脚状态，再按 12 个要点逐项打勾；每改一项只引入一个变量并记录测量结果。

## 易错点与边界条件

- 易错点：v1 语法不同（gpioset gpiochip0 17=1）；用 --help 确认；权限 gpiogroup。
- 边界条件：查看 gpiochip 名称/每行 offset/名称/占用/方向；Pi 5 与 Pi 4 chip 名不同。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 Linux pinmux/设备树/工具对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 RK3568/RK3566/RK3588 迁到 Linux pinmux/设备树/工具时：先核对目标平台 Pin Definitions/设备树中与「libgpiod v2 请求线」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「libgpiod v2 请求线」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

## 来源与口径

- Linux kernel Documentation: gpio, pinctrl, devicetree, i2c, spi, serial（2026-12 核验）
- Raspberry Pi / Rockchip / Allwinner / BeagleBone / Jetson 官方文档（2026-12 核验）
- libgpiod v2.x Documentation & man pages (gpioinfo/gpioget/gpioset)
- Linux pinmux/设备树/工具官方 SDK/工具链文档与 CLI --help（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：工具链命令 / r01-linux-tools-toolchain-003](./r01-linux-tools-toolchain-003.md)

---

**上一篇**：[Linux pinmux/设备树/工具移植/验证速查表：从 BeagleBone/Orange](./r01-linux-tools-porting-005.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[Linux pinmux/设备树/工具工具链命令速查表：系统服务（Radxa Rock 3A](./r01-linux-tools-toolchain-002.md)
