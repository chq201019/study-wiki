---
title: "树莓派 3/4/5/Zero 工具链命令速查表：I2C 扫描（Raspberry Pi 5 (4/8GB)）"
description: "树莓派 3/4/5/Zero 工具链命令速查表：I2C 扫描；适用 Raspberry Pi 5 (4/8GB) 与 Raspberry Pi OS Bookworm/Trixie 64-bit / kernel 6.6/6.12；libgpiod v2.x / gpiozero。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/工具链命令"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "工具链命令"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "树莓派 3/4/5/Zero / Raspberry Pi 5 (4/8GB) / Raspberry Pi OS Bookworm/Trixie 64-bit / kernel 6.6/6.12；libgpiod v2.x / gpiozero"
sources:
  - "Raspberry Pi Documentation: GPIO, Device Trees, config.txt（raspberrypi.com/documentation, 2026-12 核验）"
  - "BCM2711 ARM Peripherals Datasheet / BCM2712 & RP1 Documentation"
  - "Raspberry Pi OS Bookworm/Trixie Release Notes & Linux kernel 6.6/6.12 pinctrl docs"
  - "树莓派 3/4/5/Zero 官方 SDK/工具链文档与 CLI --help（2026-12 核验）"
---

# 树莓派 3/4/5/Zero 工具链命令速查表：I2C 扫描（Raspberry Pi 5 (4/8GB)）

> **适用型号/版本**：树莓派 3/4/5/Zero（代表型号：Raspberry Pi 5 (4/8GB)）｜ **SDK/工具链**：Raspberry Pi OS Bookworm/Trixie 64-bit / kernel 6.6/6.12；libgpiod v2.x / gpiozero ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：Raspberry Pi 5 (4/8GB)（树莓派 3/4/5/Zero）
- 芯片/内核：BCM2837 (A53) / BCM2711 (A72) / BCM2712 (A76) + RP1（Pi 5）
- 存储/SDK 版本：512 MB–8 GB LPDDR；启动介质 microSD / USB / NVMe（Pi 5）；Raspberry Pi OS Bookworm/Trixie 64-bit / kernel 6.6/6.12；libgpiod v2.x / gpiozero
- 文档版本：Raspberry Pi Documentation: GPIO, Device Trees, config.txt（raspberrypi.com/documentation, 2026-12 核验）
- 表型/平台组：工具链命令（linux-sbc）
- 核验日期：2026-12-16

## 12 个核心要点

1. **I2C 扫描**：命令 `i2cdetect -y 1`；适用/版本：i2c-tools 4.3；说明：需安装 i2c-tools；确认 overlay/设备树已启用 I2C；地址 0x3C 等；权限 i2c 组。
2. **查看运行时设备树** — 执行 `ls /proc/device-tree/ && cat /proc/device-tree/model`（Linux）；操作要点：确认板卡 model/dtb 是否匹配；查看 gpio/pinctrl 节点 status；执行前确认端口/目标/权限与环境变量。
3. **树莓派启动/固件更新**：`sudo rpi-eeprom-update && sudo apt update && sudo apt full-upgrade`；版本边界：Raspberry Pi OS；备注：Pi 4/5 EEPROM 与 bootloader；Pi 5 引导链不同；更新前备份/确保供电；失败时先看首个 error/日志，不要反复盲目重试。
4. **树莓派 UART 释放 console**：命令 `sudo sed -i 's/console=serial0,115200 //g' /boot/firmware/cmdline.txt && sudo reboot`；适用/版本：Raspberry Pi OS Bookworm+；说明：备份 cmdline.txt；旧系统路径 /boot/cmdline.txt；enable_uart=1；重启生效。
5. **I2C 传输（i2ctransfer）** — 执行 `i2ctransfer -y 1 w1@0x3c 0x00 r2`（i2c-tools 4.3）；操作要点：组合写读；避免 i2cget 的 SMBus 限制；总线/地址/上拉；执行前确认端口/目标/权限与环境变量。
6. **I2C 读写**：`i2cget -y 1 0x3c 0x00 && i2cset -y 1 0x3c 0x00 0xAE`；版本边界：i2c-tools 4.3；备注：寄存器地址/值；写后验证；eeprom 等页写；Remote I/O error 排查；失败时先看首个 error/日志，不要反复盲目重试。
7. **按树莓派启用 I2C/SPI**：命令 `sudo raspi-config nonint do_i2c 0 && sudo raspi-config nonint do_spi 0 && sudo reboot`；适用/版本：raspi-config（Raspberry Pi OS）；说明：也可手改 /boot/firmware/config.txt：dtparam=i2c_arm=on/spi=on；重启生效。
8. **libgpiod 版本/引脚** — 执行 `gpiodetect && gpioinfo && gpioset --version`（libgpiod v2.x / v1.x）；操作要点：版本语法不同；Pi 5 RP1 chip 名不同；gpioinfo 查占用；执行前确认端口/目标/权限与环境变量。
9. **CAN 总线上线**：`sudo ip link set can0 up type can bitrate 500000 && candump can0`；版本边界：can-utils 2023.03；备注：需 CAN 控制器驱动/overlay（如 MCP2515）；120Ω 终端；bus-off 排查；失败时先看首个 error/日志，不要反复盲目重试。
10. **模块编译加载**：命令 `make -C /lib/modules/$(uname -r)/build M=$PWD modules && sudo insmod mydrv.ko && dmesg | tail`；适用/版本：Linux 内核头文件；说明：内核头文件需匹配运行内核；MODULE_LICENSE；insmod/rmmod；dmesg 查 probe。
11. **镜像写卡** — 执行 `sudo dd if=image.img of=/dev/sdX bs=4M status=progress conv=fsync`（coreutils）；操作要点：确认设备名 `lsblk`；写错会覆盖系统盘；写完 sync/弹出；可用 Raspberry Pi Imager/balenaEtcher；执行前确认端口/目标/权限与环境变量。
12. **查找 GPIO 名**：`gpiofind GPIO17`；版本边界：libgpiod v2.x；备注：按 line name 查找 chip/offset；设备树未命名则查 `gpioinfo`；失败时先看首个 error/日志，不要反复盲目重试。

## 对照表

| 任务 | 命令 | 适用版本 | 备注/边界 |
| --- | --- | --- | --- |
| I2C 扫描 | i2cdetect -y 1 | i2c-tools 4.3 | 需安装 i2c-tools；确认 overlay/设备树已启用 I2C；地址 0x3C 等；权限 i2c 组 |
| 查看运行时设备树 | ls /proc/device-tree/ && cat /proc/device-tree/model | Linux | 确认板卡 model/dtb 是否匹配；查看 gpio/pinctrl 节点 status |
| 树莓派启动/固件更新 | sudo rpi-eeprom-update && sudo apt update && sudo apt full-upgrade | Raspberry Pi OS | Pi 4/5 EEPROM 与 bootloader；Pi 5 引导链不同；更新前备份/确保供电 |
| 树莓派 UART 释放 console | sudo sed -i 's/console=serial0,115200 / g' /boot/firmware/cmdline.txt && sudo reboot | Raspberry Pi OS Bookworm+ | 备份 cmdline.txt；旧系统路径 /boot/cmdline.txt；enable_uart=1；重启生效 |
| I2C 传输（i2ctransfer） | i2ctransfer -y 1 w1@0x3c 0x00 r2 | i2c-tools 4.3 | 组合写读；避免 i2cget 的 SMBus 限制；总线/地址/上拉 |
| I2C 读写 | i2cget -y 1 0x3c 0x00 && i2cset -y 1 0x3c 0x00 0xAE | i2c-tools 4.3 | 寄存器地址/值；写后验证；eeprom 等页写；Remote I/O error 排查 |

## 命令 / 代码片段

```bash
# 树莓派 3/4/5/Zero 常用命令片段（按本表顺序执行）
# I2C 扫描 | i2c-tools 4.3
i2cdetect -y 1
# 查看运行时设备树 | Linux
ls /proc/device-tree/ && cat /proc/device-tree/model
# 树莓派启动/固件更新 | Raspberry Pi OS
sudo rpi-eeprom-update && sudo apt update && sudo apt full-upgrade
# 树莓派 UART 释放 console | Raspberry Pi OS Bookworm+
sudo sed -i 's/console=serial0,115200 //g' /boot/firmware/cmdline.txt && sudo reboot
# I2C 传输（i2ctransfer） | i2c-tools 4.3
i2ctransfer -y 1 w1@0x3c 0x00 r2
```

## 使用与核验建议

把本表与相邻的引脚映射/外设/错误码表配合使用：树莓派 3/4/5/Zero 的「I2C 扫描」往往牵涉时钟、复用与电平三处约束，Raspberry Pi 5 (4/8GB) 上板前请逐项核对并保存测量截图/日志摘要。

## 易错点与边界条件

- 易错点：需安装 i2c-tools；确认 overlay/设备树已启用 I2C；地址 0x3C 等；权限 i2c 组。
- 边界条件：确认板卡 model/dtb 是否匹配；查看 gpio/pinctrl 节点 status。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以树莓派 3/4/5/Zero 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从树莓派 3/4/5/Zero 迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 时：先核对目标平台 Pin Definitions/设备树中与「I2C 扫描」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「I2C 扫描」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：工具链命令 / r01-rpi-toolchain-007](./r01-rpi-toolchain-007.md)

---

**上一篇**：[树莓派 3/4/5/Zero 工具链命令速查表：libgpiod 版本/引脚（Raspberry](./r01-rpi-toolchain-002.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[树莓派 3/4/5/Zero 工具链命令速查表：Linux 内核日志（Raspberry Pi](./r01-rpi-toolchain-004.md)
