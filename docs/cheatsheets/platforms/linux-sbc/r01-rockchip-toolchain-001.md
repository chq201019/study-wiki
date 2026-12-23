---
title: "RK3568/RK3566/RK3588 工具链命令速查表：CAN 总线上线（Radxa Rock 3A (RK3568)）"
description: "RK3568/RK3566/RK3588 工具链命令速查表：CAN 总线上线；适用 Radxa Rock 3A (RK3568) 与 Debian 11/12 / Armbian / Rockchip Linux 5.10/6.1；libgpiod v2.x；rkdeveloptool。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/工具链命令"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "工具链命令"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "RK3568/RK3566/RK3588 / Radxa Rock 3A (RK3568) / Debian 11/12 / Armbian / Rockchip Linux 5.10/6.1；libgpiod v2.x；rkdeveloptool"
sources:
  - "Rockchip RK3568 Technical Reference Manual Part1/Part2（GPIO / IOMUX / PMU / 外设）"
  - "Rockchip RK3588 Technical Reference Manual（2026-12 核验版）"
  - "Rockchip Linux SDK Documentation: pinctrl, dts, rkdeveloptool"
  - "RK3568/RK3566/RK3588 官方 SDK/工具链文档与 CLI --help（2026-12 核验）"
---

# RK3568/RK3566/RK3588 工具链命令速查表：CAN 总线上线（Radxa Rock 3A (RK3568)）

> **适用型号/版本**：RK3568/RK3566/RK3588（代表型号：Radxa Rock 3A (RK3568)）｜ **SDK/工具链**：Debian 11/12 / Armbian / Rockchip Linux 5.10/6.1；libgpiod v2.x；rkdeveloptool ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：Radxa Rock 3A (RK3568)（RK3568/RK3566/RK3588）
- 芯片/内核：RK3568 4×Cortex-A55 2.0GHz；RK3588 4×A76 + 4×A55
- 存储/SDK 版本：2–16 GB LPDDR4/4X；eMMC / SPI NOR / microSD 启动；Debian 11/12 / Armbian / Rockchip Linux 5.10/6.1；libgpiod v2.x；rkdeveloptool
- 文档版本：Rockchip RK3568 Technical Reference Manual Part1/Part2（GPIO / IOMUX / PMU / 外设）
- 表型/平台组：工具链命令（linux-sbc）
- 核验日期：2026-12-16

## 12 个核心要点

1. **CAN 总线上线**：命令 `sudo ip link set can0 up type can bitrate 500000 && candump can0`；适用/版本：can-utils 2023.03；说明：需 CAN 控制器驱动/overlay（如 MCP2515）；120Ω 终端；bus-off 排查。
2. **SPI 回环测试** — 执行 `spidev_test -D /dev/spidev0.0 -v -s 1000000`（spidev-test / linux-tools）；操作要点：MOSI 短接 MISO 测试收发；-s 速率；设备节点不存在查 overlay；执行前确认端口/目标/权限与环境变量。
3. **串口配置/监控**：`stty -F /dev/ttyS0 115200 cs8 -cstopb -parenb raw -echo && cat /dev/ttyS0`；版本边界：termios / coreutils；备注：释放 console；TX/RX 交叉/GND；权限 dialout；3.3V TTL；失败时先看首个 error/日志，不要反复盲目重试。
4. **I2C 读写**：命令 `i2cget -y 1 0x3c 0x00 && i2cset -y 1 0x3c 0x00 0xAE`；适用/版本：i2c-tools 4.3；说明：寄存器地址/值；写后验证；eeprom 等页写；Remote I/O error 排查。
5. **镜像写卡** — 执行 `sudo dd if=image.img of=/dev/sdX bs=4M status=progress conv=fsync`（coreutils）；操作要点：确认设备名 `lsblk`；写错会覆盖系统盘；写完 sync/弹出；可用 Raspberry Pi Imager/balenaEtcher；执行前确认端口/目标/权限与环境变量。
6. **树莓派配置/overlay**：`cat /boot/firmware/config.txt && dtoverlay -h pwm`；版本边界：Raspberry Pi OS Bookworm+；备注：旧系统路径 /boot/config.txt；overlay 名称/参数；备份配置；失败时先看首个 error/日志，不要反复盲目重试。
7. **Linux 内核日志**：命令 `dmesg -w`；适用/版本：util-linux；说明：驱动 probe/引脚冲突/电源/USB 错误；Ctrl+C 退出；配合 `journalctl -k`。
8. **USB/串口权限** — 执行 `sudo usermod -aG dialout,i2c,spi,gpio $USER && newgrp dialout`（Linux）；操作要点：重新登录生效；udev 规则；不要长期 root 运行应用；执行前确认端口/目标/权限与环境变量。
9. **Jetson 引脚配置**：`sudo /opt/nvidia/jetson-io/jetson-io.py`；版本边界：JetPack 6.x；备注：载板 pinmux/overlay；Jetson.GPIO；重启生效；核对载板型号；失败时先看首个 error/日志，不要反复盲目重试。
10. **SSH/SCP 传输**：命令 `ssh pi@192.168.1.50 && scp app user@host:/home/user/`；适用/版本：OpenSSH 9.x；说明：首次连接确认指纹；密钥登录；主机 IP 用 `ip a`/路由器查；默认密码修改。
11. **查找 GPIO 名** — 执行 `gpiofind GPIO17`（libgpiod v2.x）；操作要点：按 line name 查找 chip/offset；设备树未命名则查 `gpioinfo`；执行前确认端口/目标/权限与环境变量。
12. **树莓派启动/固件更新**：`sudo rpi-eeprom-update && sudo apt update && sudo apt full-upgrade`；版本边界：Raspberry Pi OS；备注：Pi 4/5 EEPROM 与 bootloader；Pi 5 引导链不同；更新前备份/确保供电；失败时先看首个 error/日志，不要反复盲目重试。

## 对照表

| 任务 | 命令 | 适用版本 | 备注/边界 |
| --- | --- | --- | --- |
| CAN 总线上线 | sudo ip link set can0 up type can bitrate 500000 && candump can0 | can-utils 2023.03 | 需 CAN 控制器驱动/overlay（如 MCP2515）；120Ω 终端；bus-off 排查 |
| SPI 回环测试 | spidev_test -D /dev/spidev0.0 -v -s 1000000 | spidev-test / linux-tools | MOSI 短接 MISO 测试收发；-s 速率；设备节点不存在查 overlay |
| 串口配置/监控 | stty -F /dev/ttyS0 115200 cs8 -cstopb -parenb raw -echo && cat /dev/ttyS0 | termios / coreutils | 释放 console；TX/RX 交叉/GND；权限 dialout；3.3V TTL |
| I2C 读写 | i2cget -y 1 0x3c 0x00 && i2cset -y 1 0x3c 0x00 0xAE | i2c-tools 4.3 | 寄存器地址/值；写后验证；eeprom 等页写；Remote I/O error 排查 |
| 镜像写卡 | sudo dd if=image.img of=/dev/sdX bs=4M status=progress conv=fsync | coreutils | 确认设备名 'lsblk'；写错会覆盖系统盘；写完 sync/弹出；可用 Raspberry Pi Imager/balenaEtcher |
| 树莓派配置/overlay | cat /boot/firmware/config.txt && dtoverlay -h pwm | Raspberry Pi OS Bookworm+ | 旧系统路径 /boot/config.txt；overlay 名称/参数；备份配置 |

## 命令 / 代码片段

```bash
# RK3568/RK3566/RK3588 常用命令片段（按本表顺序执行）
# CAN 总线上线 | can-utils 2023.03
sudo ip link set can0 up type can bitrate 500000 && candump can0
# SPI 回环测试 | spidev-test / linux-tools
spidev_test -D /dev/spidev0.0 -v -s 1000000
# 串口配置/监控 | termios / coreutils
stty -F /dev/ttyS0 115200 cs8 -cstopb -parenb raw -echo && cat /dev/ttyS0
# I2C 读写 | i2c-tools 4.3
i2cget -y 1 0x3c 0x00 && i2cset -y 1 0x3c 0x00 0xAE
# 镜像写卡 | coreutils
sudo dd if=image.img of=/dev/sdX bs=4M status=progress conv=fsync
```

## 使用与核验建议

排查 RK3568/RK3566/RK3588 的「CAN 总线上线」问题时，先对照本表确认 Radxa Rock 3A (RK3568) 的默认态与硬件连接，再验证软件配置；不要一次修改多个寄存器/接线，修复后补一条回归测试防止复发。

## 易错点与边界条件

- 易错点：需 CAN 控制器驱动/overlay（如 MCP2515）；120Ω 终端；bus-off 排查。
- 边界条件：MOSI 短接 MISO 测试收发；-s 速率；设备节点不存在查 overlay。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 RK3568/RK3566/RK3588 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 RK3568/RK3566/RK3588 迁到 Linux pinmux/设备树/工具时：先核对目标平台 Pin Definitions/设备树中与「CAN 总线上线」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「CAN 总线上线」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

## 来源与口径

- Rockchip RK3568 Technical Reference Manual Part1/Part2（GPIO / IOMUX / PMU / 外设）
- Rockchip RK3588 Technical Reference Manual（2026-12 核验版）
- Rockchip Linux SDK Documentation: pinctrl, dts, rkdeveloptool
- RK3568/RK3566/RK3588 官方 SDK/工具链文档与 CLI --help（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：工具链命令 / r01-rockchip-toolchain-017](./r01-rockchip-toolchain-017.md)

---

**上一篇**：[RK3568/RK3566/RK3588 移植/验证速查表：从树莓派 3/4/5/Zero 迁](./r01-rockchip-porting-011.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[RK3568/RK3566/RK3588 工具链命令速查表：I2C 扫描（Orange Pi 3](./r01-rockchip-toolchain-002.md)
