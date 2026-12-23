---
title: "树莓派 3/4/5/Zero 工具链命令速查表：树莓派配置/overlay（Raspberry Pi 5 (4/8GB)）"
description: "树莓派 3/4/5/Zero 工具链命令速查表：树莓派配置/overlay；适用 Raspberry Pi 5 (4/8GB) 与 Raspberry Pi OS Bookworm/Trixie 64-bit / kernel 6.6/6.12；libgpiod v2.x / gpiozero。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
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

# 树莓派 3/4/5/Zero 工具链命令速查表：树莓派配置/overlay（Raspberry Pi 5 (4/8GB)）

> **适用型号/版本**：树莓派 3/4/5/Zero（代表型号：Raspberry Pi 5 (4/8GB)）｜ **SDK/工具链**：Raspberry Pi OS Bookworm/Trixie 64-bit / kernel 6.6/6.12；libgpiod v2.x / gpiozero ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：Raspberry Pi 5 (4/8GB)（树莓派 3/4/5/Zero）
- 芯片/内核：BCM2837 (A53) / BCM2711 (A72) / BCM2712 (A76) + RP1（Pi 5）
- 存储/SDK 版本：512 MB–8 GB LPDDR；启动介质 microSD / USB / NVMe（Pi 5）；Raspberry Pi OS Bookworm/Trixie 64-bit / kernel 6.6/6.12；libgpiod v2.x / gpiozero
- 文档版本：Raspberry Pi Documentation: GPIO, Device Trees, config.txt（raspberrypi.com/documentation, 2026-12 核验）
- 表型/平台组：工具链命令（linux-sbc）
- 核验日期：2026-12-16

## 12 个核心要点

1. **树莓派配置/overlay**：命令 `cat /boot/firmware/config.txt && dtoverlay -h pwm`；适用/版本：Raspberry Pi OS Bookworm+；说明：旧系统路径 /boot/config.txt；overlay 名称/参数；备份配置。
2. **串口交互** — 执行 `minicom -D /dev/ttyUSB0 -b 115200`（minicom 2.9 / picocom 3.1）；操作要点：USB-TTL 设备节点；退出 Ctrl+A Ctrl+Q（minicom）/Ctrl+A Ctrl+X（picocom）；执行前确认端口/目标/权限与环境变量。
3. **SPI 回环测试**：`spidev_test -D /dev/spidev0.0 -v -s 1000000`；版本边界：spidev-test / linux-tools；备注：MOSI 短接 MISO 测试收发；-s 速率；设备节点不存在查 overlay；失败时先看首个 error/日志，不要反复盲目重试。
4. **查看运行时设备树**：命令 `ls /proc/device-tree/ && cat /proc/device-tree/model`；适用/版本：Linux；说明：确认板卡 model/dtb 是否匹配；查看 gpio/pinctrl 节点 status。
5. **I2C 读写** — 执行 `i2cget -y 1 0x3c 0x00 && i2cset -y 1 0x3c 0x00 0xAE`（i2c-tools 4.3）；操作要点：寄存器地址/值；写后验证；eeprom 等页写；Remote I/O error 排查；执行前确认端口/目标/权限与环境变量。
6. **查看系统/CPU 温度**：`uname -a && cat /proc/cpuinfo | head -30 && cat /sys/class/thermal/thermal_zone0/temp`；版本边界：Linux；备注：温度单位为毫摄氏度（如 45000=45°C）；树莓派可用 `vcgencmd measure_temp`；失败时先看首个 error/日志，不要反复盲目重试。
7. **镜像写卡**：命令 `sudo dd if=image.img of=/dev/sdX bs=4M status=progress conv=fsync`；适用/版本：coreutils；说明：确认设备名 `lsblk`；写错会覆盖系统盘；写完 sync/弹出；可用 Raspberry Pi Imager/balenaEtcher。
8. **CAN 总线上线** — 执行 `sudo ip link set can0 up type can bitrate 500000 && candump can0`（can-utils 2023.03）；操作要点：需 CAN 控制器驱动/overlay（如 MCP2515）；120Ω 终端；bus-off 排查；执行前确认端口/目标/权限与环境变量。
9. **SSH/SCP 传输**：`ssh pi@192.168.1.50 && scp app user@host:/home/user/`；版本边界：OpenSSH 9.x；备注：首次连接确认指纹；密钥登录；主机 IP 用 `ip a`/路由器查；默认密码修改；失败时先看首个 error/日志，不要反复盲目重试。
10. **全志 FEL 工具**：命令 `sunxi-fel info && sunxi-fel -v spl spl.bin && sunxi-fel uboot u-boot-sunxi-with-spl.bin`；适用/版本：sunxi-tools 1.4；说明：FEL 模式按键/上电时序；USB OTG 连接与权限；D1 工具链不同。
11. **I2C 扫描** — 执行 `i2cdetect -y 1`（i2c-tools 4.3）；操作要点：需安装 i2c-tools；确认 overlay/设备树已启用 I2C；地址 0x3C 等；权限 i2c 组；执行前确认端口/目标/权限与环境变量。
12. **PWM 配置**：`echo 0 > /sys/class/pwm/pwmchip0/export && echo 1000000 > /sys/class/pwm/pwmchip0/pwm0/period && echo 500000 > .../duty_cycle && echo 1 > .../enable`；版本边界：Linux sysfs PWM；备注：period 单位 ns；duty≤period；overlay/pinctrl 需先配置；Pi 5 差异；失败时先看首个 error/日志，不要反复盲目重试。

## 对照表

| 任务 | 命令 | 适用版本 | 备注/边界 |
| --- | --- | --- | --- |
| 树莓派配置/overlay | cat /boot/firmware/config.txt && dtoverlay -h pwm | Raspberry Pi OS Bookworm+ | 旧系统路径 /boot/config.txt；overlay 名称/参数；备份配置 |
| 串口交互 | minicom -D /dev/ttyUSB0 -b 115200 | minicom 2.9 / picocom 3.1 | USB-TTL 设备节点；退出 Ctrl+A Ctrl+Q（minicom）/Ctrl+A Ctrl+X（picocom） |
| SPI 回环测试 | spidev_test -D /dev/spidev0.0 -v -s 1000000 | spidev-test / linux-tools | MOSI 短接 MISO 测试收发；-s 速率；设备节点不存在查 overlay |
| 查看运行时设备树 | ls /proc/device-tree/ && cat /proc/device-tree/model | Linux | 确认板卡 model/dtb 是否匹配；查看 gpio/pinctrl 节点 status |
| I2C 读写 | i2cget -y 1 0x3c 0x00 && i2cset -y 1 0x3c 0x00 0xAE | i2c-tools 4.3 | 寄存器地址/值；写后验证；eeprom 等页写；Remote I/O error 排查 |
| 查看系统/CPU 温度 | uname -a && cat /proc/cpuinfo \| head -30 && cat /sys/class/thermal/thermal_zone0/temp | Linux | 温度单位为毫摄氏度（如 45000=45°C）；树莓派可用 'vcgencmd measure_temp' |

## 命令 / 代码片段

```bash
# 树莓派 3/4/5/Zero 常用命令片段（按本表顺序执行）
# 树莓派配置/overlay | Raspberry Pi OS Bookworm+
cat /boot/firmware/config.txt && dtoverlay -h pwm
# 串口交互 | minicom 2.9 / picocom 3.1
minicom -D /dev/ttyUSB0 -b 115200
# SPI 回环测试 | spidev-test / linux-tools
spidev_test -D /dev/spidev0.0 -v -s 1000000
# 查看运行时设备树 | Linux
ls /proc/device-tree/ && cat /proc/device-tree/model
# I2C 读写 | i2c-tools 4.3
i2cget -y 1 0x3c 0x00 && i2cset -y 1 0x3c 0x00 0xAE
```

## 使用与核验建议

用于树莓派 3/4/5/Zero 项目评审时，可按「树莓派配置/overlay」逐条对照本表：每条给出设计依据/测试记录/责任人，并确认 Raspberry Pi 5 (4/8GB) 的引脚占用、电平与 SDK 版本一致后再冻结方案。

## 易错点与边界条件

- 易错点：旧系统路径 /boot/config.txt；overlay 名称/参数；备份配置。
- 边界条件：USB-TTL 设备节点；退出 Ctrl+A Ctrl+Q（minicom）/Ctrl+A Ctrl+X（picocom）。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以树莓派 3/4/5/Zero 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 迁到 Linux pinmux/设备树/工具时：先核对目标平台 Pin Definitions/设备树中与「树莓派配置/overlay」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「树莓派配置/overlay」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：工具链命令 / r01-rpi-toolchain-017](./r01-rpi-toolchain-017.md)

---

**上一篇**：[树莓派 3/4/5/Zero 工具链命令速查表：SSH/SCP 传输（Raspberry Pi](./r01-rpi-toolchain-007.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[树莓派 3/4/5/Zero 工具链命令速查表：SPI 配置查看（Raspberry Pi Ze](./r01-rpi-toolchain-009.md)
