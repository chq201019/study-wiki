---
title: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 工具链命令速查表：SPI 回环测试（Orange Pi 5）"
description: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 工具链命令速查表：SPI 回环测试；适用 Orange Pi 5 与 Debian / Ubuntu / Armbian / JetPack 6.x；libgpiod v2.x；config-pin / Jetson.GPIO。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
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

# BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 工具链命令速查表：SPI 回环测试（Orange Pi 5）

> **适用型号/版本**：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson（代表型号：Orange Pi 5）｜ **SDK/工具链**：Debian / Ubuntu / Armbian / JetPack 6.x；libgpiod v2.x；config-pin / Jetson.GPIO ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：Orange Pi 5（BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson）
- 芯片/内核：Cortex-A7/A53/A55/A76/A78 + RISC-V（按板卡）
- 存储/SDK 版本：512 MB–16 GB LPDDR/DDR；microSD / eMMC / NVMe 启动；Debian / Ubuntu / Armbian / JetPack 6.x；libgpiod v2.x；config-pin / Jetson.GPIO
- 文档版本：BeagleBone Black System Reference Manual Rev C（P8/P9 header & pinmux）
- 表型/平台组：工具链命令（linux-sbc）
- 核验日期：2026-12-16

## 12 个核心要点

1. **SPI 回环测试**：命令 `spidev_test -D /dev/spidev0.0 -v -s 1000000`；适用/版本：spidev-test / linux-tools；说明：MOSI 短接 MISO 测试收发；-s 速率；设备节点不存在查 overlay。
2. **SPI 配置查看** — 执行 `ls /dev/spidev* && dmesg | grep -i spi`（Linux）；操作要点：设备树 spidev 节点/CS；驱动 probe 日志；权限 spi 组；执行前确认端口/目标/权限与环境变量。
3. **镜像写卡**：`sudo dd if=image.img of=/dev/sdX bs=4M status=progress conv=fsync`；版本边界：coreutils；备注：确认设备名 `lsblk`；写错会覆盖系统盘；写完 sync/弹出；可用 Raspberry Pi Imager/balenaEtcher；失败时先看首个 error/日志，不要反复盲目重试。
4. **模块编译加载**：命令 `make -C /lib/modules/$(uname -r)/build M=$PWD modules && sudo insmod mydrv.ko && dmesg | tail`；适用/版本：Linux 内核头文件；说明：内核头文件需匹配运行内核；MODULE_LICENSE；insmod/rmmod；dmesg 查 probe。
5. **I2C 传输（i2ctransfer）** — 执行 `i2ctransfer -y 1 w1@0x3c 0x00 r2`（i2c-tools 4.3）；操作要点：组合写读；避免 i2cget 的 SMBus 限制；总线/地址/上拉；执行前确认端口/目标/权限与环境变量。
6. **SSH/SCP 传输**：`ssh pi@192.168.1.50 && scp app user@host:/home/user/`；版本边界：OpenSSH 9.x；备注：首次连接确认指纹；密钥登录；主机 IP 用 `ip a`/路由器查；默认密码修改；失败时先看首个 error/日志，不要反复盲目重试。
7. **设备树反编译**：命令 `dtc -I dtb -O dts /boot/firmware/overlays/my.dtbo -o my.dts`；适用/版本：dtc 1.7.x；说明：检查 overlay/引脚复用/GPIO 极性；修改后重新编译部署并重启。
8. **USB/串口权限** — 执行 `sudo usermod -aG dialout,i2c,spi,gpio $USER && newgrp dialout`（Linux）；操作要点：重新登录生效；udev 规则；不要长期 root 运行应用；执行前确认端口/目标/权限与环境变量。
9. **GPIO 总览**：`gpiodetect && gpioinfo`；版本边界：libgpiod v2.x；备注：查看 gpiochip 名称/每行 offset/名称/占用/方向；Pi 5 与 Pi 4 chip 名不同；失败时先看首个 error/日志，不要反复盲目重试。
10. **RK 烧录（rkdeveloptool）**：命令 `rkdeveloptool ld && rkdeveloptool list && rkdeveloptool wl 0x0 image.img && rkdeveloptool rd`；适用/版本：rkdeveloptool 1.3；说明：Maskrom 模式进入方式按板卡；USB 权限/驱动；Loader/镜像与 DDR 匹配。
11. **设置 GPIO 输出** — 执行 `gpioset gpiochip0 17=1`（libgpiod v2.x）；操作要点：v2 语法可能为 `gpioset -c gpiochip0 17=1`；输出高阻/上下拉用 `-b pull-up` 等选项按版本；执行前确认端口/目标/权限与环境变量。
12. **查看系统/CPU 温度**：`uname -a && cat /proc/cpuinfo | head -30 && cat /sys/class/thermal/thermal_zone0/temp`；版本边界：Linux；备注：温度单位为毫摄氏度（如 45000=45°C）；树莓派可用 `vcgencmd measure_temp`；失败时先看首个 error/日志，不要反复盲目重试。

## 对照表

| 任务 | 命令 | 适用版本 | 备注/边界 |
| --- | --- | --- | --- |
| SPI 回环测试 | spidev_test -D /dev/spidev0.0 -v -s 1000000 | spidev-test / linux-tools | MOSI 短接 MISO 测试收发；-s 速率；设备节点不存在查 overlay |
| SPI 配置查看 | ls /dev/spidev* && dmesg \| grep -i spi | Linux | 设备树 spidev 节点/CS；驱动 probe 日志；权限 spi 组 |
| 镜像写卡 | sudo dd if=image.img of=/dev/sdX bs=4M status=progress conv=fsync | coreutils | 确认设备名 'lsblk'；写错会覆盖系统盘；写完 sync/弹出；可用 Raspberry Pi Imager/balenaEtcher |
| 模块编译加载 | make -C /lib/modules/\$(uname -r)/build M=\$PWD modules && sudo insmod mydrv.ko && dmesg \| tail | Linux 内核头文件 | 内核头文件需匹配运行内核；MODULE_LICENSE；insmod/rmmod；dmesg 查 probe |
| I2C 传输（i2ctransfer） | i2ctransfer -y 1 w1@0x3c 0x00 r2 | i2c-tools 4.3 | 组合写读；避免 i2cget 的 SMBus 限制；总线/地址/上拉 |
| SSH/SCP 传输 | ssh pi@192.168.1.50 && scp app user@host:/home/user/ | OpenSSH 9.x | 首次连接确认指纹；密钥登录；主机 IP 用 'ip a'/路由器查；默认密码修改 |

## 命令 / 代码片段

```bash
# BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 常用命令片段（按本表顺序执行）
# SPI 回环测试 | spidev-test / linux-tools
spidev_test -D /dev/spidev0.0 -v -s 1000000
# SPI 配置查看 | Linux
ls /dev/spidev* && dmesg | grep -i spi
# 镜像写卡 | coreutils
sudo dd if=image.img of=/dev/sdX bs=4M status=progress conv=fsync
# 模块编译加载 | Linux 内核头文件
make -C /lib/modules/$(uname -r)/build M=$PWD modules && sudo insmod mydrv.ko && dmesg | tail
# I2C 传输（i2ctransfer） | i2c-tools 4.3
i2ctransfer -y 1 w1@0x3c 0x00 r2
```

## 使用与核验建议

在 Orange Pi 5 上落实「SPI 回环测试」时，建议先跑最小例程验证时钟与串口，再接入本表列出的外设/命令；遇到异常按「供电→时钟→复位/BOOT→引脚复用→电平→协议」顺序排除。

## 易错点与边界条件

- 易错点：MOSI 短接 MISO 测试收发；-s 速率；设备节点不存在查 overlay。
- 边界条件：设备树 spidev 节点/CS；驱动 probe 日志；权限 spi 组。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 迁到 Linux pinmux/设备树/工具时：先核对目标平台 Pin Definitions/设备树中与「SPI 回环测试」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「SPI 回环测试」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：工具链命令 / r01-other-sbc-toolchain-008](./r01-other-sbc-toolchain-008.md)

---

**上一篇**：[BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 工具链命令](./r01-other-sbc-toolchain-001.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 工具链命令](./r01-other-sbc-toolchain-003.md)
