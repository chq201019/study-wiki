---
title: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 工具链命令速查表：模块编译加载（Orange Pi 5）"
description: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 工具链命令速查表：模块编译加载；适用 Orange Pi 5 与 Debian / Ubuntu / Armbian / JetPack 6.x；libgpiod v2.x；config-pin / Jetson.GPIO。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/工具链命令"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "工具链命令"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson / Orange Pi 5 / Debian / Ubuntu / Armbian / JetPack 6.x；libgpiod v2.x；config-pin / Jetson.GPIO"
sources:
  - "BeagleBone Black System Reference Manual Rev C（P8/P9 header & pinmux）"
  - "NVIDIA Jetson Linux Developer Guide & Jetson Orin Nano Carrier Board Spec（2026-12 核验）"
  - "LicheeRV Dock / NanoPi / Orange Pi Hardware Documentation（2026-12 核验）"
  - "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 官方 SDK/工具链文档与 CLI --help（2026-12 核验）"
---

# BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 工具链命令速查表：模块编译加载（Orange Pi 5）

> **适用型号/版本**：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson（代表型号：Orange Pi 5）｜ **SDK/工具链**：Debian / Ubuntu / Armbian / JetPack 6.x；libgpiod v2.x；config-pin / Jetson.GPIO ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：Orange Pi 5（BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson）
- 芯片/内核：Cortex-A7/A53/A55/A76/A78 + RISC-V（按板卡）
- 存储/SDK 版本：512 MB–16 GB LPDDR/DDR；microSD / eMMC / NVMe 启动；Debian / Ubuntu / Armbian / JetPack 6.x；libgpiod v2.x；config-pin / Jetson.GPIO
- 文档版本：BeagleBone Black System Reference Manual Rev C（P8/P9 header & pinmux）
- 表型/平台组：工具链命令（linux-sbc）
- 核验日期：2026-12-16

## 12 个核心要点

1. **模块编译加载**：命令 `make -C /lib/modules/$(uname -r)/build M=$PWD modules && sudo insmod mydrv.ko && dmesg | tail`；适用/版本：Linux 内核头文件；说明：内核头文件需匹配运行内核；MODULE_LICENSE；insmod/rmmod；dmesg 查 probe。
2. **RK 烧录（rkdeveloptool）** — 执行 `rkdeveloptool ld && rkdeveloptool list && rkdeveloptool wl 0x0 image.img && rkdeveloptool rd`（rkdeveloptool 1.3）；操作要点：Maskrom 模式进入方式按板卡；USB 权限/驱动；Loader/镜像与 DDR 匹配；执行前确认端口/目标/权限与环境变量。
3. **SPI 回环测试**：`spidev_test -D /dev/spidev0.0 -v -s 1000000`；版本边界：spidev-test / linux-tools；备注：MOSI 短接 MISO 测试收发；-s 速率；设备节点不存在查 overlay；失败时先看首个 error/日志，不要反复盲目重试。
4. **I2C 传输（i2ctransfer）**：命令 `i2ctransfer -y 1 w1@0x3c 0x00 r2`；适用/版本：i2c-tools 4.3；说明：组合写读；避免 i2cget 的 SMBus 限制；总线/地址/上拉。
5. **系统服务** — 执行 `sudo systemctl daemon-reload && sudo systemctl enable --now myservice`（systemd 255）；操作要点：unit 文件路径/环境/用户/重启策略；`journalctl -u myservice -f` 查日志；执行前确认端口/目标/权限与环境变量。
6. **串口配置/监控**：`stty -F /dev/ttyS0 115200 cs8 -cstopb -parenb raw -echo && cat /dev/ttyS0`；版本边界：termios / coreutils；备注：释放 console；TX/RX 交叉/GND；权限 dialout；3.3V TTL；失败时先看首个 error/日志，不要反复盲目重试。
7. **树莓派启动/固件更新**：命令 `sudo rpi-eeprom-update && sudo apt update && sudo apt full-upgrade`；适用/版本：Raspberry Pi OS；说明：Pi 4/5 EEPROM 与 bootloader；Pi 5 引导链不同；更新前备份/确保供电。
8. **查看运行时设备树** — 执行 `ls /proc/device-tree/ && cat /proc/device-tree/model`（Linux）；操作要点：确认板卡 model/dtb 是否匹配；查看 gpio/pinctrl 节点 status；执行前确认端口/目标/权限与环境变量。
9. **全志 FEL 工具**：`sunxi-fel info && sunxi-fel -v spl spl.bin && sunxi-fel uboot u-boot-sunxi-with-spl.bin`；版本边界：sunxi-tools 1.4；备注：FEL 模式按键/上电时序；USB OTG 连接与权限；D1 工具链不同；失败时先看首个 error/日志，不要反复盲目重试。
10. **I2C 读写**：命令 `i2cget -y 1 0x3c 0x00 && i2cset -y 1 0x3c 0x00 0xAE`；适用/版本：i2c-tools 4.3；说明：寄存器地址/值；写后验证；eeprom 等页写；Remote I/O error 排查。
11. **发送 CAN 帧** — 执行 `cansend can0 123#1122334455667788`（can-utils 2023.03）；操作要点：标准帧/扩展帧格式；`candump -L can0` 记录；波特率/终端；执行前确认端口/目标/权限与环境变量。
12. **串口交互**：`minicom -D /dev/ttyUSB0 -b 115200`；版本边界：minicom 2.9 / picocom 3.1；备注：USB-TTL 设备节点；退出 Ctrl+A Ctrl+Q（minicom）/Ctrl+A Ctrl+X（picocom）；失败时先看首个 error/日志，不要反复盲目重试。

## 对照表

| 任务 | 命令 | 适用版本 | 备注/边界 |
| --- | --- | --- | --- |
| 模块编译加载 | make -C /lib/modules/\$(uname -r)/build M=\$PWD modules && sudo insmod mydrv.ko && dmesg \| tail | Linux 内核头文件 | 内核头文件需匹配运行内核；MODULE_LICENSE；insmod/rmmod；dmesg 查 probe |
| RK 烧录（rkdeveloptool） | rkdeveloptool ld && rkdeveloptool list && rkdeveloptool wl 0x0 image.img && rkdeveloptool rd | rkdeveloptool 1.3 | Maskrom 模式进入方式按板卡；USB 权限/驱动；Loader/镜像与 DDR 匹配 |
| SPI 回环测试 | spidev_test -D /dev/spidev0.0 -v -s 1000000 | spidev-test / linux-tools | MOSI 短接 MISO 测试收发；-s 速率；设备节点不存在查 overlay |
| I2C 传输（i2ctransfer） | i2ctransfer -y 1 w1@0x3c 0x00 r2 | i2c-tools 4.3 | 组合写读；避免 i2cget 的 SMBus 限制；总线/地址/上拉 |
| 系统服务 | sudo systemctl daemon-reload && sudo systemctl enable --now myservice | systemd 255 | unit 文件路径/环境/用户/重启策略；'journalctl -u myservice -f' 查日志 |
| 串口配置/监控 | stty -F /dev/ttyS0 115200 cs8 -cstopb -parenb raw -echo && cat /dev/ttyS0 | termios / coreutils | 释放 console；TX/RX 交叉/GND；权限 dialout；3.3V TTL |

## 命令 / 代码片段

```bash
# BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 常用命令片段（按本表顺序执行）
# 模块编译加载 | Linux 内核头文件
make -C /lib/modules/$(uname -r)/build M=$PWD modules && sudo insmod mydrv.ko && dmesg | tail
# RK 烧录（rkdeveloptool） | rkdeveloptool 1.3
rkdeveloptool ld && rkdeveloptool list && rkdeveloptool wl 0x0 image.img && rkdeveloptool rd
# SPI 回环测试 | spidev-test / linux-tools
spidev_test -D /dev/spidev0.0 -v -s 1000000
# I2C 传输（i2ctransfer） | i2c-tools 4.3
i2ctransfer -y 1 w1@0x3c 0x00 r2
# 系统服务 | systemd 255
sudo systemctl daemon-reload && sudo systemctl enable --now myservice
```

## 使用与核验建议

用于 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 项目评审时，可按「模块编译加载」逐条对照本表：每条给出设计依据/测试记录/责任人，并确认 Orange Pi 5 的引脚占用、电平与 SDK 版本一致后再冻结方案。

## 易错点与边界条件

- 易错点：内核头文件需匹配运行内核；MODULE_LICENSE；insmod/rmmod；dmesg 查 probe。
- 边界条件：Maskrom 模式进入方式按板卡；USB 权限/驱动；Loader/镜像与 DDR 匹配。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从全志 H3/H6/A64/D1 迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 时：先核对目标平台 Pin Definitions/设备树中与「模块编译加载」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「模块编译加载」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

## 来源与口径

- BeagleBone Black System Reference Manual Rev C（P8/P9 header & pinmux）
- NVIDIA Jetson Linux Developer Guide & Jetson Orin Nano Carrier Board Spec（2026-12 核验）
- LicheeRV Dock / NanoPi / Orange Pi Hardware Documentation（2026-12 核验）
- BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 官方 SDK/工具链文档与 CLI --help（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：工具链命令 / r01-other-sbc-toolchain-013](./r01-other-sbc-toolchain-013.md)

---

**上一篇**：[BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 工具链命令](./r01-other-sbc-toolchain-011.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 工具链命令](./r01-other-sbc-toolchain-013.md)
