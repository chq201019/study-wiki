---
title: "树莓派 3/4/5/Zero 工具链命令速查表：镜像写卡（Raspberry Pi Zero 2 W）"
description: "树莓派 3/4/5/Zero 工具链命令速查表：镜像写卡；适用 Raspberry Pi Zero 2 W 与 Raspberry Pi OS Bookworm/Trixie 64-bit / kernel 6.6/6.12；libgpiod v2.x / gpiozero。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/工具链命令"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "工具链命令"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "树莓派 3/4/5/Zero / Raspberry Pi Zero 2 W / Raspberry Pi OS Bookworm/Trixie 64-bit / kernel 6.6/6.12；libgpiod v2.x / gpiozero"
sources:
  - "Raspberry Pi Documentation: GPIO, Device Trees, config.txt（raspberrypi.com/documentation, 2026-12 核验）"
  - "BCM2711 ARM Peripherals Datasheet / BCM2712 & RP1 Documentation"
  - "Raspberry Pi OS Bookworm/Trixie Release Notes & Linux kernel 6.6/6.12 pinctrl docs"
  - "树莓派 3/4/5/Zero 官方 SDK/工具链文档与 CLI --help（2026-12 核验）"
---

# 树莓派 3/4/5/Zero 工具链命令速查表：镜像写卡（Raspberry Pi Zero 2 W）

> **适用型号/版本**：树莓派 3/4/5/Zero（代表型号：Raspberry Pi Zero 2 W）｜ **SDK/工具链**：Raspberry Pi OS Bookworm/Trixie 64-bit / kernel 6.6/6.12；libgpiod v2.x / gpiozero ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：Raspberry Pi Zero 2 W（树莓派 3/4/5/Zero）
- 芯片/内核：BCM2837 (A53) / BCM2711 (A72) / BCM2712 (A76) + RP1（Pi 5）
- 存储/SDK 版本：512 MB–8 GB LPDDR；启动介质 microSD / USB / NVMe（Pi 5）；Raspberry Pi OS Bookworm/Trixie 64-bit / kernel 6.6/6.12；libgpiod v2.x / gpiozero
- 文档版本：Raspberry Pi Documentation: GPIO, Device Trees, config.txt（raspberrypi.com/documentation, 2026-12 核验）
- 表型/平台组：工具链命令（linux-sbc）
- 核验日期：2026-12-16

## 12 个核心要点

1. **镜像写卡**：命令 `sudo dd if=image.img of=/dev/sdX bs=4M status=progress conv=fsync`；适用/版本：coreutils；说明：确认设备名 `lsblk`；写错会覆盖系统盘；写完 sync/弹出；可用 Raspberry Pi Imager/balenaEtcher。
2. **SPI 回环测试** — 执行 `spidev_test -D /dev/spidev0.0 -v -s 1000000`（spidev-test / linux-tools）；操作要点：MOSI 短接 MISO 测试收发；-s 速率；设备节点不存在查 overlay；执行前确认端口/目标/权限与环境变量。
3. **BeagleBone pinmux**：`sudo config-pin -q P9.12 && sudo config-pin P9.12 gpio`；版本边界：beaglebone-universal-io；备注：P9/P8 引脚复用；gpio 编号公式；安装 universal-io；与 capemgr 冲突；失败时先看首个 error/日志，不要反复盲目重试。
4. **查找 GPIO 名**：命令 `gpiofind GPIO17`；适用/版本：libgpiod v2.x；说明：按 line name 查找 chip/offset；设备树未命名则查 `gpioinfo`。
5. **PWM 配置** — 执行 `echo 0 > /sys/class/pwm/pwmchip0/export && echo 1000000 > /sys/class/pwm/pwmchip0/pwm0/period && echo 500000 > .../duty_cycle && echo 1 > .../enable`（Linux sysfs PWM）；操作要点：period 单位 ns；duty≤period；overlay/pinctrl 需先配置；Pi 5 差异；执行前确认端口/目标/权限与环境变量。
6. **I2C 扫描**：`i2cdetect -y 1`；版本边界：i2c-tools 4.3；备注：需安装 i2c-tools；确认 overlay/设备树已启用 I2C；地址 0x3C 等；权限 i2c 组；失败时先看首个 error/日志，不要反复盲目重试。
7. **SSH/SCP 传输**：命令 `ssh pi@192.168.1.50 && scp app user@host:/home/user/`；适用/版本：OpenSSH 9.x；说明：首次连接确认指纹；密钥登录；主机 IP 用 `ip a`/路由器查；默认密码修改。
8. **发送 CAN 帧** — 执行 `cansend can0 123#1122334455667788`（can-utils 2023.03）；操作要点：标准帧/扩展帧格式；`candump -L can0` 记录；波特率/终端；执行前确认端口/目标/权限与环境变量。
9. **树莓派供电/降频状态**：`vcgencmd get_throttled && vcgencmd measure_volts`；版本边界：Raspberry Pi OS；备注：get_throttled 非 0 表示欠压/过热/降频；换足额电源/线缆/散热；失败时先看首个 error/日志，不要反复盲目重试。
10. **I2C 传输（i2ctransfer）**：命令 `i2ctransfer -y 1 w1@0x3c 0x00 r2`；适用/版本：i2c-tools 4.3；说明：组合写读；避免 i2cget 的 SMBus 限制；总线/地址/上拉。
11. **查看运行时设备树** — 执行 `ls /proc/device-tree/ && cat /proc/device-tree/model`（Linux）；操作要点：确认板卡 model/dtb 是否匹配；查看 gpio/pinctrl 节点 status；执行前确认端口/目标/权限与环境变量。
12. **树莓派设备树反编译**：`dtc -I dtb -O dts /boot/firmware/overlays/pwm.dtbo -o /tmp/pwm.dts`；版本边界：dtc 1.7.x；备注：检查 overlay 引脚/参数；修改后重新编译/部署；备份配置；失败时先看首个 error/日志，不要反复盲目重试。

## 对照表

| 任务 | 命令 | 适用版本 | 备注/边界 |
| --- | --- | --- | --- |
| 镜像写卡 | sudo dd if=image.img of=/dev/sdX bs=4M status=progress conv=fsync | coreutils | 确认设备名 'lsblk'；写错会覆盖系统盘；写完 sync/弹出；可用 Raspberry Pi Imager/balenaEtcher |
| SPI 回环测试 | spidev_test -D /dev/spidev0.0 -v -s 1000000 | spidev-test / linux-tools | MOSI 短接 MISO 测试收发；-s 速率；设备节点不存在查 overlay |
| BeagleBone pinmux | sudo config-pin -q P9.12 && sudo config-pin P9.12 gpio | beaglebone-universal-io | P9/P8 引脚复用；gpio 编号公式；安装 universal-io；与 capemgr 冲突 |
| 查找 GPIO 名 | gpiofind GPIO17 | libgpiod v2.x | 按 line name 查找 chip/offset；设备树未命名则查 'gpioinfo' |
| PWM 配置 | echo 0 > /sys/class/pwm/pwmchip0/export && echo 1000000 > /sys/class/pwm/pwmchip0/pwm0/period && echo 500000 > .../duty_cycle && echo 1 > .../enable | Linux sysfs PWM | period 单位 ns；duty≤period；overlay/pinctrl 需先配置；Pi 5 差异 |
| I2C 扫描 | i2cdetect -y 1 | i2c-tools 4.3 | 需安装 i2c-tools；确认 overlay/设备树已启用 I2C；地址 0x3C 等；权限 i2c 组 |

## 命令 / 代码片段

```bash
# 树莓派 3/4/5/Zero 常用命令片段（按本表顺序执行）
# 镜像写卡 | coreutils
sudo dd if=image.img of=/dev/sdX bs=4M status=progress conv=fsync
# SPI 回环测试 | spidev-test / linux-tools
spidev_test -D /dev/spidev0.0 -v -s 1000000
# BeagleBone pinmux | beaglebone-universal-io
sudo config-pin -q P9.12 && sudo config-pin P9.12 gpio
# 查找 GPIO 名 | libgpiod v2.x
gpiofind GPIO17
# PWM 配置 | Linux sysfs PWM
echo 0 > /sys/class/pwm/pwmchip0/export && echo 1000000 > /sys/class/pwm/pwmchip0/pwm0/period && echo 500000 > .../duty_cycle && echo 1 > .../enable
```

## 使用与核验建议

用于树莓派 3/4/5/Zero 项目评审时，可按「镜像写卡」逐条对照本表：每条给出设计依据/测试记录/责任人，并确认 Raspberry Pi Zero 2 W 的引脚占用、电平与 SDK 版本一致后再冻结方案。

## 易错点与边界条件

- 易错点：确认设备名 `lsblk`；写错会覆盖系统盘；写完 sync/弹出；可用 Raspberry Pi Imager/balenaEtcher。
- 边界条件：MOSI 短接 MISO 测试收发；-s 速率；设备节点不存在查 overlay。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以树莓派 3/4/5/Zero 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从全志 H3/H6/A64/D1 迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 时：先核对目标平台 Pin Definitions/设备树中与「镜像写卡」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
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
- [相关速查表：工具链命令 / r01-rpi-toolchain-002](./r01-rpi-toolchain-002.md)

---

**上一篇**：[树莓派 3/4/5/Zero 工具链命令速查表：Jetson 引脚配置（Raspberry Pi](./r01-rpi-toolchain-023.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[树莓派 3/4/5/Zero 模块接线速查表：旋转编码器/按键（Raspberry Pi 3B+](./r01-rpi-wiring-001.md)
