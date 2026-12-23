---
title: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 工具链命令速查表：查看运行时设备树（BeagleBone Black）"
description: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 工具链命令速查表：查看运行时设备树；适用 BeagleBone Black 与 Debian / Ubuntu / Armbian / JetPack 6.x；libgpiod v2.x；config-pin / Jetson.GPIO。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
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

# BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 工具链命令速查表：查看运行时设备树（BeagleBone Black）

> **适用型号/版本**：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson（代表型号：BeagleBone Black）｜ **SDK/工具链**：Debian / Ubuntu / Armbian / JetPack 6.x；libgpiod v2.x；config-pin / Jetson.GPIO ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：BeagleBone Black（BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson）
- 芯片/内核：Cortex-A7/A53/A55/A76/A78 + RISC-V（按板卡）
- 存储/SDK 版本：512 MB–16 GB LPDDR/DDR；microSD / eMMC / NVMe 启动；Debian / Ubuntu / Armbian / JetPack 6.x；libgpiod v2.x；config-pin / Jetson.GPIO
- 文档版本：BeagleBone Black System Reference Manual Rev C（P8/P9 header & pinmux）
- 表型/平台组：工具链命令（linux-sbc）
- 核验日期：2026-12-16

## 12 个核心要点

1. **查看运行时设备树**：命令 `ls /proc/device-tree/ && cat /proc/device-tree/model`；适用/版本：Linux；说明：确认板卡 model/dtb 是否匹配；查看 gpio/pinctrl 节点 status。
2. **设备树反编译** — 执行 `dtc -I dtb -O dts /boot/firmware/overlays/my.dtbo -o my.dts`（dtc 1.7.x）；操作要点：检查 overlay/引脚复用/GPIO 极性；修改后重新编译部署并重启；执行前确认端口/目标/权限与环境变量。
3. **系统服务**：`sudo systemctl daemon-reload && sudo systemctl enable --now myservice`；版本边界：systemd 255；备注：unit 文件路径/环境/用户/重启策略；`journalctl -u myservice -f` 查日志；失败时先看首个 error/日志，不要反复盲目重试。
4. **树莓派启动/固件更新**：命令 `sudo rpi-eeprom-update && sudo apt update && sudo apt full-upgrade`；适用/版本：Raspberry Pi OS；说明：Pi 4/5 EEPROM 与 bootloader；Pi 5 引导链不同；更新前备份/确保供电。
5. **CAN 总线上线** — 执行 `sudo ip link set can0 up type can bitrate 500000 && candump can0`（can-utils 2023.03）；操作要点：需 CAN 控制器驱动/overlay（如 MCP2515）；120Ω 终端；bus-off 排查；执行前确认端口/目标/权限与环境变量。
6. **树莓派供电/降频状态**：`vcgencmd get_throttled && vcgencmd measure_volts`；版本边界：Raspberry Pi OS；备注：get_throttled 非 0 表示欠压/过热/降频；换足额电源/线缆/散热；失败时先看首个 error/日志，不要反复盲目重试。
7. **Linux 内核日志**：命令 `dmesg -w`；适用/版本：util-linux；说明：驱动 probe/引脚冲突/电源/USB 错误；Ctrl+C 退出；配合 `journalctl -k`。
8. **RK 烧录（rkdeveloptool）** — 执行 `rkdeveloptool ld && rkdeveloptool list && rkdeveloptool wl 0x0 image.img && rkdeveloptool rd`（rkdeveloptool 1.3）；操作要点：Maskrom 模式进入方式按板卡；USB 权限/驱动；Loader/镜像与 DDR 匹配；执行前确认端口/目标/权限与环境变量。
9. **I2C 传输（i2ctransfer）**：`i2ctransfer -y 1 w1@0x3c 0x00 r2`；版本边界：i2c-tools 4.3；备注：组合写读；避免 i2cget 的 SMBus 限制；总线/地址/上拉；失败时先看首个 error/日志，不要反复盲目重试。
10. **USB/串口权限**：命令 `sudo usermod -aG dialout,i2c,spi,gpio $USER && newgrp dialout`；适用/版本：Linux；说明：重新登录生效；udev 规则；不要长期 root 运行应用。
11. **查找 GPIO 名** — 执行 `gpiofind GPIO17`（libgpiod v2.x）；操作要点：按 line name 查找 chip/offset；设备树未命名则查 `gpioinfo`；执行前确认端口/目标/权限与环境变量。
12. **模块编译加载**：`make -C /lib/modules/$(uname -r)/build M=$PWD modules && sudo insmod mydrv.ko && dmesg | tail`；版本边界：Linux 内核头文件；备注：内核头文件需匹配运行内核；MODULE_LICENSE；insmod/rmmod；dmesg 查 probe；失败时先看首个 error/日志，不要反复盲目重试。

## 对照表

| 任务 | 命令 | 适用版本 | 备注/边界 |
| --- | --- | --- | --- |
| 查看运行时设备树 | ls /proc/device-tree/ && cat /proc/device-tree/model | Linux | 确认板卡 model/dtb 是否匹配；查看 gpio/pinctrl 节点 status |
| 设备树反编译 | dtc -I dtb -O dts /boot/firmware/overlays/my.dtbo -o my.dts | dtc 1.7.x | 检查 overlay/引脚复用/GPIO 极性；修改后重新编译部署并重启 |
| 系统服务 | sudo systemctl daemon-reload && sudo systemctl enable --now myservice | systemd 255 | unit 文件路径/环境/用户/重启策略；'journalctl -u myservice -f' 查日志 |
| 树莓派启动/固件更新 | sudo rpi-eeprom-update && sudo apt update && sudo apt full-upgrade | Raspberry Pi OS | Pi 4/5 EEPROM 与 bootloader；Pi 5 引导链不同；更新前备份/确保供电 |
| CAN 总线上线 | sudo ip link set can0 up type can bitrate 500000 && candump can0 | can-utils 2023.03 | 需 CAN 控制器驱动/overlay（如 MCP2515）；120Ω 终端；bus-off 排查 |
| 树莓派供电/降频状态 | vcgencmd get_throttled && vcgencmd measure_volts | Raspberry Pi OS | get_throttled 非 0 表示欠压/过热/降频；换足额电源/线缆/散热 |

## 命令 / 代码片段

```bash
# BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 常用命令片段（按本表顺序执行）
# 查看运行时设备树 | Linux
ls /proc/device-tree/ && cat /proc/device-tree/model
# 设备树反编译 | dtc 1.7.x
dtc -I dtb -O dts /boot/firmware/overlays/my.dtbo -o my.dts
# 系统服务 | systemd 255
sudo systemctl daemon-reload && sudo systemctl enable --now myservice
# 树莓派启动/固件更新 | Raspberry Pi OS
sudo rpi-eeprom-update && sudo apt update && sudo apt full-upgrade
# CAN 总线上线 | can-utils 2023.03
sudo ip link set can0 up type can bitrate 500000 && candump can0
```

## 使用与核验建议

把本表当作 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 的「查看运行时设备树」检查单：硬件上先查 BeagleBone Black 的引脚复用/电平与去耦，软件上再核对时钟、初始化顺序与错误处理，最后用逻辑分析仪或示波器复测。

## 易错点与边界条件

- 易错点：确认板卡 model/dtb 是否匹配；查看 gpio/pinctrl 节点 status。
- 边界条件：检查 overlay/引脚复用/GPIO 极性；修改后重新编译部署并重启。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 迁到 Linux pinmux/设备树/工具时：先核对目标平台 Pin Definitions/设备树中与「查看运行时设备树」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「查看运行时设备树」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：工具链命令 / r01-other-sbc-toolchain-006](./r01-other-sbc-toolchain-006.md)

---

**上一篇**：[BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 移植/验证](./r01-other-sbc-porting-010.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 工具链命令](./r01-other-sbc-toolchain-002.md)
