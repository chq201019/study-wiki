---
title: "Linux pinmux/设备树/工具工具链命令速查表：Jetson 引脚配置（Jetson Orin Nano）"
description: "Linux pinmux/设备树/工具工具链命令速查表：Jetson 引脚配置；适用 Jetson Orin Nano 与 libgpiod v2.x / gpiozero / i2c-tools / spidev / can-utils / dtc 1.7.x。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/工具链命令"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "工具链命令"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "Linux pinmux/设备树/工具 / Jetson Orin Nano / libgpiod v2.x / gpiozero / i2c-tools / spidev / can-utils / dtc 1.7.x"
sources:
  - "Linux kernel Documentation: gpio, pinctrl, devicetree, i2c, spi, serial（2026-12 核验）"
  - "Raspberry Pi / Rockchip / Allwinner / BeagleBone / Jetson 官方文档（2026-12 核验）"
  - "libgpiod v2.x Documentation & man pages (gpioinfo/gpioget/gpioset)"
  - "Linux pinmux/设备树/工具 官方 SDK/工具链文档与 CLI --help（2026-12 核验）"
---

# Linux pinmux/设备树/工具工具链命令速查表：Jetson 引脚配置（Jetson Orin Nano）

> **适用型号/版本**：Linux pinmux/设备树/工具（代表型号：Jetson Orin Nano）｜ **SDK/工具链**：libgpiod v2.x / gpiozero / i2c-tools / spidev / can-utils / dtc 1.7.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：Jetson Orin Nano（Linux pinmux/设备树/工具）
- 芯片/内核：ARM64/ARM32/RISC-V Linux 单板机（统一 libgpiod/设备树生态）
- 存储/SDK 版本：1–16 GB RAM；rootfs 在 microSD/eMMC/NVMe；libgpiod v2.x / gpiozero / i2c-tools / spidev / can-utils / dtc 1.7.x
- 文档版本：Linux kernel Documentation: gpio, pinctrl, devicetree, i2c, spi, serial（2026-12 核验）
- 表型/平台组：工具链命令（linux-sbc）
- 核验日期：2026-12-16

## 12 个核心要点

1. **Jetson 引脚配置**：命令 `sudo /opt/nvidia/jetson-io/jetson-io.py`；适用/版本：JetPack 6.x；说明：载板 pinmux/overlay；Jetson.GPIO；重启生效；核对载板型号。
2. **I2C 扫描** — 执行 `i2cdetect -y 1`（i2c-tools 4.3）；操作要点：需安装 i2c-tools；确认 overlay/设备树已启用 I2C；地址 0x3C 等；权限 i2c 组；执行前确认端口/目标/权限与环境变量。
3. **GPIO 总览**：`gpiodetect && gpioinfo`；版本边界：libgpiod v2.x；备注：查看 gpiochip 名称/每行 offset/名称/占用/方向；Pi 5 与 Pi 4 chip 名不同；失败时先看首个 error/日志，不要反复盲目重试。
4. **发送 CAN 帧**：命令 `cansend can0 123#1122334455667788`；适用/版本：can-utils 2023.03；说明：标准帧/扩展帧格式；`candump -L can0` 记录；波特率/终端。
5. **libgpiod v2 请求线** — 执行 `gpioget -c gpiochip0 17 && gpioset -c gpiochip0 17=1`（libgpiod v2.x）；操作要点：v1 语法不同（gpioset gpiochip0 17=1）；用 --help 确认；权限 gpiogroup；执行前确认端口/目标/权限与环境变量。
6. **USB/串口权限**：`sudo usermod -aG dialout,i2c,spi,gpio $USER && newgrp dialout`；版本边界：Linux；备注：重新登录生效；udev 规则；不要长期 root 运行应用；失败时先看首个 error/日志，不要反复盲目重试。
7. **设置 GPIO 输出**：命令 `gpioset gpiochip0 17=1`；适用/版本：libgpiod v2.x；说明：v2 语法可能为 `gpioset -c gpiochip0 17=1`；输出高阻/上下拉用 `-b pull-up` 等选项按版本。
8. **树莓派供电/降频状态** — 执行 `vcgencmd get_throttled && vcgencmd measure_volts`（Raspberry Pi OS）；操作要点：get_throttled 非 0 表示欠压/过热/降频；换足额电源/线缆/散热；执行前确认端口/目标/权限与环境变量。
9. **查看系统/CPU 温度**：`uname -a && cat /proc/cpuinfo | head -30 && cat /sys/class/thermal/thermal_zone0/temp`；版本边界：Linux；备注：温度单位为毫摄氏度（如 45000=45°C）；树莓派可用 `vcgencmd measure_temp`；失败时先看首个 error/日志，不要反复盲目重试。
10. **按树莓派启用 I2C/SPI**：命令 `sudo raspi-config nonint do_i2c 0 && sudo raspi-config nonint do_spi 0 && sudo reboot`；适用/版本：raspi-config（Raspberry Pi OS）；说明：也可手改 /boot/firmware/config.txt：dtparam=i2c_arm=on/spi=on；重启生效。
11. **树莓派启动/固件更新** — 执行 `sudo rpi-eeprom-update && sudo apt update && sudo apt full-upgrade`（Raspberry Pi OS）；操作要点：Pi 4/5 EEPROM 与 bootloader；Pi 5 引导链不同；更新前备份/确保供电；执行前确认端口/目标/权限与环境变量。
12. **RK 烧录（rkdeveloptool）**：`rkdeveloptool ld && rkdeveloptool list && rkdeveloptool wl 0x0 image.img && rkdeveloptool rd`；版本边界：rkdeveloptool 1.3；备注：Maskrom 模式进入方式按板卡；USB 权限/驱动；Loader/镜像与 DDR 匹配；失败时先看首个 error/日志，不要反复盲目重试。

## 对照表

| 任务 | 命令 | 适用版本 | 备注/边界 |
| --- | --- | --- | --- |
| Jetson 引脚配置 | sudo /opt/nvidia/jetson-io/jetson-io.py | JetPack 6.x | 载板 pinmux/overlay；Jetson.GPIO；重启生效；核对载板型号 |
| I2C 扫描 | i2cdetect -y 1 | i2c-tools 4.3 | 需安装 i2c-tools；确认 overlay/设备树已启用 I2C；地址 0x3C 等；权限 i2c 组 |
| GPIO 总览 | gpiodetect && gpioinfo | libgpiod v2.x | 查看 gpiochip 名称/每行 offset/名称/占用/方向；Pi 5 与 Pi 4 chip 名不同 |
| 发送 CAN 帧 | cansend can0 123#1122334455667788 | can-utils 2023.03 | 标准帧/扩展帧格式；'candump -L can0' 记录；波特率/终端 |
| libgpiod v2 请求线 | gpioget -c gpiochip0 17 && gpioset -c gpiochip0 17=1 | libgpiod v2.x | v1 语法不同（gpioset gpiochip0 17=1）；用 --help 确认；权限 gpiogroup |
| USB/串口权限 | sudo usermod -aG dialout,i2c,spi,gpio \$USER && newgrp dialout | Linux | 重新登录生效；udev 规则；不要长期 root 运行应用 |

## 命令 / 代码片段

```bash
# Linux pinmux/设备树/工具 常用命令片段（按本表顺序执行）
# Jetson 引脚配置 | JetPack 6.x
sudo /opt/nvidia/jetson-io/jetson-io.py
# I2C 扫描 | i2c-tools 4.3
i2cdetect -y 1
# GPIO 总览 | libgpiod v2.x
gpiodetect && gpioinfo
# 发送 CAN 帧 | can-utils 2023.03
cansend can0 123#1122334455667788
# libgpiod v2 请求线 | libgpiod v2.x
gpioget -c gpiochip0 17 && gpioset -c gpiochip0 17=1
```

## 使用与核验建议

用于 Linux pinmux/设备树/工具项目评审时，可按「Jetson 引脚配置」逐条对照本表：每条给出设计依据/测试记录/责任人，并确认 Jetson Orin Nano 的引脚占用、电平与 SDK 版本一致后再冻结方案。

## 易错点与边界条件

- 易错点：载板 pinmux/overlay；Jetson.GPIO；重启生效；核对载板型号。
- 边界条件：需安装 i2c-tools；确认 overlay/设备树已启用 I2C；地址 0x3C 等；权限 i2c 组。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 Linux pinmux/设备树/工具对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 RK3568/RK3566/RK3588 迁到 Linux pinmux/设备树/工具时：先核对目标平台 Pin Definitions/设备树中与「Jetson 引脚配置」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「Jetson 引脚配置」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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

**上一篇**：[Linux pinmux/设备树/工具工具链命令速查表：设备树编译部署（BeagleBone](./r01-linux-tools-toolchain-004.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[Linux pinmux/设备树/工具工具链命令速查表：设置 GPIO 输出（Raspberr](./r01-linux-tools-toolchain-006.md)
