---
title: "树莓派 3/4/5/Zero 工具链命令速查表：镜像写卡（Raspberry Pi Zero W）"
description: "树莓派 3/4/5/Zero 工具链命令速查表：镜像写卡；适用 Raspberry Pi Zero W 与 Raspberry Pi OS Bookworm/Trixie 64-bit / kernel 6.6/6.12；libgpiod v2.x / gpiozero。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/工具链命令"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "工具链命令"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "树莓派 3/4/5/Zero / Raspberry Pi Zero W / Raspberry Pi OS Bookworm/Trixie 64-bit / kernel 6.6/6.12；libgpiod v2.x / gpiozero"
sources:
  - "Raspberry Pi Documentation: GPIO, Device Trees, config.txt（raspberrypi.com/documentation, 2026-12 核验）"
  - "BCM2711 ARM Peripherals Datasheet / BCM2712 & RP1 Documentation"
  - "Raspberry Pi OS Bookworm/Trixie Release Notes & Linux kernel 6.6/6.12 pinctrl docs"
  - "树莓派 3/4/5/Zero 官方 SDK/工具链文档与 CLI --help（2026-12 核验）"
---

# 树莓派 3/4/5/Zero 工具链命令速查表：镜像写卡（Raspberry Pi Zero W）

> **适用型号/版本**：树莓派 3/4/5/Zero（代表型号：Raspberry Pi Zero W）｜ **SDK/工具链**：Raspberry Pi OS Bookworm/Trixie 64-bit / kernel 6.6/6.12；libgpiod v2.x / gpiozero ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：Raspberry Pi Zero W（树莓派 3/4/5/Zero）
- 芯片/内核：BCM2837 (A53) / BCM2711 (A72) / BCM2712 (A76) + RP1（Pi 5）
- 存储/SDK 版本：512 MB–8 GB LPDDR；启动介质 microSD / USB / NVMe（Pi 5）；Raspberry Pi OS Bookworm/Trixie 64-bit / kernel 6.6/6.12；libgpiod v2.x / gpiozero
- 文档版本：Raspberry Pi Documentation: GPIO, Device Trees, config.txt（raspberrypi.com/documentation, 2026-12 核验）
- 表型/平台组：工具链命令（linux-sbc）
- 核验日期：2026-12-16

## 12 个核心要点

1. **镜像写卡**：命令 `sudo dd if=image.img of=/dev/sdX bs=4M status=progress conv=fsync`；适用/版本：coreutils；说明：确认设备名 `lsblk`；写错会覆盖系统盘；写完 sync/弹出；可用 Raspberry Pi Imager/balenaEtcher。
2. **RK 烧录（rkdeveloptool）** — 执行 `rkdeveloptool ld && rkdeveloptool list && rkdeveloptool wl 0x0 image.img && rkdeveloptool rd`（rkdeveloptool 1.3）；操作要点：Maskrom 模式进入方式按板卡；USB 权限/驱动；Loader/镜像与 DDR 匹配；执行前确认端口/目标/权限与环境变量。
3. **设备树反编译**：`dtc -I dtb -O dts /boot/firmware/overlays/my.dtbo -o my.dts`；版本边界：dtc 1.7.x；备注：检查 overlay/引脚复用/GPIO 极性；修改后重新编译部署并重启；失败时先看首个 error/日志，不要反复盲目重试。
4. **树莓派供电/降频状态**：命令 `vcgencmd get_throttled && vcgencmd measure_volts`；适用/版本：Raspberry Pi OS；说明：get_throttled 非 0 表示欠压/过热/降频；换足额电源/线缆/散热。
5. **按树莓派启用 I2C/SPI** — 执行 `sudo raspi-config nonint do_i2c 0 && sudo raspi-config nonint do_spi 0 && sudo reboot`（raspi-config（Raspberry Pi OS））；操作要点：也可手改 /boot/firmware/config.txt：dtparam=i2c_arm=on/spi=on；重启生效；执行前确认端口/目标/权限与环境变量。
6. **串口配置/监控**：`stty -F /dev/ttyS0 115200 cs8 -cstopb -parenb raw -echo && cat /dev/ttyS0`；版本边界：termios / coreutils；备注：释放 console；TX/RX 交叉/GND；权限 dialout；3.3V TTL；失败时先看首个 error/日志，不要反复盲目重试。
7. **树莓派 I2C 扫描**：命令 `sudo apt install -y i2c-tools && i2cdetect -y 1`；适用/版本：i2c-tools 4.3；说明：先启用 dtparam=i2c_arm=on；3.3V 上拉；地址 0x3C 等。
8. **树莓派设备树反编译** — 执行 `dtc -I dtb -O dts /boot/firmware/overlays/pwm.dtbo -o /tmp/pwm.dts`（dtc 1.7.x）；操作要点：检查 overlay 引脚/参数；修改后重新编译/部署；备份配置；执行前确认端口/目标/权限与环境变量。
9. **Linux 内核日志**：`dmesg -w`；版本边界：util-linux；备注：驱动 probe/引脚冲突/电源/USB 错误；Ctrl+C 退出；配合 `journalctl -k`；失败时先看首个 error/日志，不要反复盲目重试。
10. **GPIO 总览**：命令 `gpiodetect && gpioinfo`；适用/版本：libgpiod v2.x；说明：查看 gpiochip 名称/每行 offset/名称/占用/方向；Pi 5 与 Pi 4 chip 名不同。
11. **树莓派启动/固件更新** — 执行 `sudo rpi-eeprom-update && sudo apt update && sudo apt full-upgrade`（Raspberry Pi OS）；操作要点：Pi 4/5 EEPROM 与 bootloader；Pi 5 引导链不同；更新前备份/确保供电；执行前确认端口/目标/权限与环境变量。
12. **CAN 总线上线**：`sudo ip link set can0 up type can bitrate 500000 && candump can0`；版本边界：can-utils 2023.03；备注：需 CAN 控制器驱动/overlay（如 MCP2515）；120Ω 终端；bus-off 排查；失败时先看首个 error/日志，不要反复盲目重试。

## 对照表

| 任务 | 命令 | 适用版本 | 备注/边界 |
| --- | --- | --- | --- |
| 镜像写卡 | sudo dd if=image.img of=/dev/sdX bs=4M status=progress conv=fsync | coreutils | 确认设备名 'lsblk'；写错会覆盖系统盘；写完 sync/弹出；可用 Raspberry Pi Imager/balenaEtcher |
| RK 烧录（rkdeveloptool） | rkdeveloptool ld && rkdeveloptool list && rkdeveloptool wl 0x0 image.img && rkdeveloptool rd | rkdeveloptool 1.3 | Maskrom 模式进入方式按板卡；USB 权限/驱动；Loader/镜像与 DDR 匹配 |
| 设备树反编译 | dtc -I dtb -O dts /boot/firmware/overlays/my.dtbo -o my.dts | dtc 1.7.x | 检查 overlay/引脚复用/GPIO 极性；修改后重新编译部署并重启 |
| 树莓派供电/降频状态 | vcgencmd get_throttled && vcgencmd measure_volts | Raspberry Pi OS | get_throttled 非 0 表示欠压/过热/降频；换足额电源/线缆/散热 |
| 按树莓派启用 I2C/SPI | sudo raspi-config nonint do_i2c 0 && sudo raspi-config nonint do_spi 0 && sudo reboot | raspi-config（Raspberry Pi OS） | 也可手改 /boot/firmware/config.txt：dtparam=i2c_arm=on/spi=on；重启生效 |
| 串口配置/监控 | stty -F /dev/ttyS0 115200 cs8 -cstopb -parenb raw -echo && cat /dev/ttyS0 | termios / coreutils | 释放 console；TX/RX 交叉/GND；权限 dialout；3.3V TTL |

## 命令 / 代码片段

```bash
# 树莓派 3/4/5/Zero 常用命令片段（按本表顺序执行）
# 镜像写卡 | coreutils
sudo dd if=image.img of=/dev/sdX bs=4M status=progress conv=fsync
# RK 烧录（rkdeveloptool） | rkdeveloptool 1.3
rkdeveloptool ld && rkdeveloptool list && rkdeveloptool wl 0x0 image.img && rkdeveloptool rd
# 设备树反编译 | dtc 1.7.x
dtc -I dtb -O dts /boot/firmware/overlays/my.dtbo -o my.dts
# 树莓派供电/降频状态 | Raspberry Pi OS
vcgencmd get_throttled && vcgencmd measure_volts
# 按树莓派启用 I2C/SPI | raspi-config（Raspberry Pi OS）
sudo raspi-config nonint do_i2c 0 && sudo raspi-config nonint do_spi 0 && sudo reboot
```

## 使用与核验建议

阅读顺序建议：先看 12 个核心要点建立树莓派 3/4/5/Zero「镜像写卡」边界，再查对照表定位引脚/寄存器/命令，最后按命令片段在 Raspberry Pi Zero W 上小步验证并记录版本与日期。

## 易错点与边界条件

- 易错点：确认设备名 `lsblk`；写错会覆盖系统盘；写完 sync/弹出；可用 Raspberry Pi Imager/balenaEtcher。
- 边界条件：Maskrom 模式进入方式按板卡；USB 权限/驱动；Loader/镜像与 DDR 匹配。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以树莓派 3/4/5/Zero 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 RK3568/RK3566/RK3588 迁到全志 H3/H6/A64/D1 时：先核对目标平台 Pin Definitions/设备树中与「镜像写卡」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「镜像写卡」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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

**上一篇**：[树莓派 3/4/5/Zero 工具链命令速查表：SPI 配置查看（Raspberry Pi Ze](./r01-rpi-toolchain-009.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[树莓派 3/4/5/Zero 工具链命令速查表：按树莓派启用 I2C/SPI（Raspberry](./r01-rpi-toolchain-011.md)
