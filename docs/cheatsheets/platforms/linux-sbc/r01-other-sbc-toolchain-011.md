---
title: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 工具链命令速查表：SPI 配置查看（BeagleBone Black）"
description: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 工具链命令速查表：SPI 配置查看；适用 BeagleBone Black 与 Debian / Ubuntu / Armbian / JetPack 6.x；libgpiod v2.x；config-pin / Jetson.GPIO。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/工具链命令"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "工具链命令"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson / BeagleBone Black / Debian / Ubuntu / Armbian / JetPack 6.x；libgpiod v2.x；config-pin / Jetson.GPIO"
sources:
  - "BeagleBone Black System Reference Manual Rev C（P8/P9 header & pinmux）"
  - "NVIDIA Jetson Linux Developer Guide & Jetson Orin Nano Carrier Board Spec（2026-12 核验）"
  - "LicheeRV Dock / NanoPi / Orange Pi Hardware Documentation（2026-12 核验）"
  - "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 官方 SDK/工具链文档与 CLI --help（2026-12 核验）"
---

# BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 工具链命令速查表：SPI 配置查看（BeagleBone Black）

> **适用型号/版本**：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson（代表型号：BeagleBone Black）｜ **SDK/工具链**：Debian / Ubuntu / Armbian / JetPack 6.x；libgpiod v2.x；config-pin / Jetson.GPIO ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：BeagleBone Black（BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson）
- 芯片/内核：Cortex-A7/A53/A55/A76/A78 + RISC-V（按板卡）
- 存储/SDK 版本：512 MB–16 GB LPDDR/DDR；microSD / eMMC / NVMe 启动；Debian / Ubuntu / Armbian / JetPack 6.x；libgpiod v2.x；config-pin / Jetson.GPIO
- 文档版本：BeagleBone Black System Reference Manual Rev C（P8/P9 header & pinmux）
- 表型/平台组：工具链命令（linux-sbc）
- 核验日期：2026-12-16

## 12 个核心要点

1. **SPI 配置查看**：命令 `ls /dev/spidev* && dmesg | grep -i spi`；适用/版本：Linux；说明：设备树 spidev 节点/CS；驱动 probe 日志；权限 spi 组。
2. **交叉编译** — 执行 `aarch64-linux-gnu-gcc --version && aarch64-linux-gnu-gcc -O2 app.c -o app`（gcc-aarch64-linux-gnu 13.x）；操作要点：目标架构（arm64/armhf/riscv64）；libc 版本匹配；静态/拷贝库；执行前确认端口/目标/权限与环境变量。
3. **查看运行时设备树**：`ls /proc/device-tree/ && cat /proc/device-tree/model`；版本边界：Linux；备注：确认板卡 model/dtb 是否匹配；查看 gpio/pinctrl 节点 status；失败时先看首个 error/日志，不要反复盲目重试。
4. **RK 烧录（rkdeveloptool）**：命令 `rkdeveloptool ld && rkdeveloptool list && rkdeveloptool wl 0x0 image.img && rkdeveloptool rd`；适用/版本：rkdeveloptool 1.3；说明：Maskrom 模式进入方式按板卡；USB 权限/驱动；Loader/镜像与 DDR 匹配。
5. **串口交互** — 执行 `minicom -D /dev/ttyUSB0 -b 115200`（minicom 2.9 / picocom 3.1）；操作要点：USB-TTL 设备节点；退出 Ctrl+A Ctrl+Q（minicom）/Ctrl+A Ctrl+X（picocom）；执行前确认端口/目标/权限与环境变量。
6. **设备树反编译**：`dtc -I dtb -O dts /boot/firmware/overlays/my.dtbo -o my.dts`；版本边界：dtc 1.7.x；备注：检查 overlay/引脚复用/GPIO 极性；修改后重新编译部署并重启；失败时先看首个 error/日志，不要反复盲目重试。
7. **GPIO 总览**：命令 `gpiodetect && gpioinfo`；适用/版本：libgpiod v2.x；说明：查看 gpiochip 名称/每行 offset/名称/占用/方向；Pi 5 与 Pi 4 chip 名不同。
8. **I2C 读写** — 执行 `i2cget -y 1 0x3c 0x00 && i2cset -y 1 0x3c 0x00 0xAE`（i2c-tools 4.3）；操作要点：寄存器地址/值；写后验证；eeprom 等页写；Remote I/O error 排查；执行前确认端口/目标/权限与环境变量。
9. **查找 GPIO 名**：`gpiofind GPIO17`；版本边界：libgpiod v2.x；备注：按 line name 查找 chip/offset；设备树未命名则查 `gpioinfo`；失败时先看首个 error/日志，不要反复盲目重试。
10. **模块编译加载**：命令 `make -C /lib/modules/$(uname -r)/build M=$PWD modules && sudo insmod mydrv.ko && dmesg | tail`；适用/版本：Linux 内核头文件；说明：内核头文件需匹配运行内核；MODULE_LICENSE；insmod/rmmod；dmesg 查 probe。
11. **树莓派启动/固件更新** — 执行 `sudo rpi-eeprom-update && sudo apt update && sudo apt full-upgrade`（Raspberry Pi OS）；操作要点：Pi 4/5 EEPROM 与 bootloader；Pi 5 引导链不同；更新前备份/确保供电；执行前确认端口/目标/权限与环境变量。
12. **I2C 扫描**：`i2cdetect -y 1`；版本边界：i2c-tools 4.3；备注：需安装 i2c-tools；确认 overlay/设备树已启用 I2C；地址 0x3C 等；权限 i2c 组；失败时先看首个 error/日志，不要反复盲目重试。

## 对照表

| 任务 | 命令 | 适用版本 | 备注/边界 |
| --- | --- | --- | --- |
| SPI 配置查看 | ls /dev/spidev* && dmesg \| grep -i spi | Linux | 设备树 spidev 节点/CS；驱动 probe 日志；权限 spi 组 |
| 交叉编译 | aarch64-linux-gnu-gcc --version && aarch64-linux-gnu-gcc -O2 app.c -o app | gcc-aarch64-linux-gnu 13.x | 目标架构（arm64/armhf/riscv64）；libc 版本匹配；静态/拷贝库 |
| 查看运行时设备树 | ls /proc/device-tree/ && cat /proc/device-tree/model | Linux | 确认板卡 model/dtb 是否匹配；查看 gpio/pinctrl 节点 status |
| RK 烧录（rkdeveloptool） | rkdeveloptool ld && rkdeveloptool list && rkdeveloptool wl 0x0 image.img && rkdeveloptool rd | rkdeveloptool 1.3 | Maskrom 模式进入方式按板卡；USB 权限/驱动；Loader/镜像与 DDR 匹配 |
| 串口交互 | minicom -D /dev/ttyUSB0 -b 115200 | minicom 2.9 / picocom 3.1 | USB-TTL 设备节点；退出 Ctrl+A Ctrl+Q（minicom）/Ctrl+A Ctrl+X（picocom） |
| 设备树反编译 | dtc -I dtb -O dts /boot/firmware/overlays/my.dtbo -o my.dts | dtc 1.7.x | 检查 overlay/引脚复用/GPIO 极性；修改后重新编译部署并重启 |

## 命令 / 代码片段

```bash
# BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 常用命令片段（按本表顺序执行）
# SPI 配置查看 | Linux
ls /dev/spidev* && dmesg | grep -i spi
# 交叉编译 | gcc-aarch64-linux-gnu 13.x
aarch64-linux-gnu-gcc --version && aarch64-linux-gnu-gcc -O2 app.c -o app
# 查看运行时设备树 | Linux
ls /proc/device-tree/ && cat /proc/device-tree/model
# RK 烧录（rkdeveloptool） | rkdeveloptool 1.3
rkdeveloptool ld && rkdeveloptool list && rkdeveloptool wl 0x0 image.img && rkdeveloptool rd
# 串口交互 | minicom 2.9 / picocom 3.1
minicom -D /dev/ttyUSB0 -b 115200
```

## 使用与核验建议

本页聚焦 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 的「SPI 配置查看」：设计/调试阶段先核对数据手册对应章节与板卡原理图，保留 BeagleBone Black 的调试与恢复入口；量产前对电气边界、错误码与命令版本做二次复核。

## 易错点与边界条件

- 易错点：设备树 spidev 节点/CS；驱动 probe 日志；权限 spi 组。
- 边界条件：目标架构（arm64/armhf/riscv64）；libc 版本匹配；静态/拷贝库。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从全志 H3/H6/A64/D1 迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 时：先核对目标平台 Pin Definitions/设备树中与「SPI 配置查看」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「SPI 配置查看」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：工具链命令 / r01-other-sbc-toolchain-010](./r01-other-sbc-toolchain-010.md)

---

**上一篇**：[BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 工具链命令](./r01-other-sbc-toolchain-010.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 工具链命令](./r01-other-sbc-toolchain-012.md)
