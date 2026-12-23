---
title: "树莓派 3/4/5/Zero 工具链命令速查表：SSH/SCP 传输（Raspberry Pi 4B (4/8GB)）"
description: "树莓派 3/4/5/Zero 工具链命令速查表：SSH/SCP 传输；适用 Raspberry Pi 4B (4/8GB) 与 Raspberry Pi OS Bookworm/Trixie 64-bit / kernel 6.6/6.12；libgpiod v2.x / gpiozero。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/工具链命令"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "工具链命令"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "树莓派 3/4/5/Zero / Raspberry Pi 4B (4/8GB) / Raspberry Pi OS Bookworm/Trixie 64-bit / kernel 6.6/6.12；libgpiod v2.x / gpiozero"
sources:
  - "Raspberry Pi Documentation: GPIO, Device Trees, config.txt（raspberrypi.com/documentation, 2026-12 核验）"
  - "BCM2711 ARM Peripherals Datasheet / BCM2712 & RP1 Documentation"
  - "Raspberry Pi OS Bookworm/Trixie Release Notes & Linux kernel 6.6/6.12 pinctrl docs"
  - "树莓派 3/4/5/Zero 官方 SDK/工具链文档与 CLI --help（2026-12 核验）"
---

# 树莓派 3/4/5/Zero 工具链命令速查表：SSH/SCP 传输（Raspberry Pi 4B (4/8GB)）

> **适用型号/版本**：树莓派 3/4/5/Zero（代表型号：Raspberry Pi 4B (4/8GB)）｜ **SDK/工具链**：Raspberry Pi OS Bookworm/Trixie 64-bit / kernel 6.6/6.12；libgpiod v2.x / gpiozero ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：Raspberry Pi 4B (4/8GB)（树莓派 3/4/5/Zero）
- 芯片/内核：BCM2837 (A53) / BCM2711 (A72) / BCM2712 (A76) + RP1（Pi 5）
- 存储/SDK 版本：512 MB–8 GB LPDDR；启动介质 microSD / USB / NVMe（Pi 5）；Raspberry Pi OS Bookworm/Trixie 64-bit / kernel 6.6/6.12；libgpiod v2.x / gpiozero
- 文档版本：Raspberry Pi Documentation: GPIO, Device Trees, config.txt（raspberrypi.com/documentation, 2026-12 核验）
- 表型/平台组：工具链命令（linux-sbc）
- 核验日期：2026-12-16

## 12 个核心要点

1. **SSH/SCP 传输**：命令 `ssh pi@192.168.1.50 && scp app user@host:/home/user/`；适用/版本：OpenSSH 9.x；说明：首次连接确认指纹；密钥登录；主机 IP 用 `ip a`/路由器查；默认密码修改。
2. **全志 FEL 工具** — 执行 `sunxi-fel info && sunxi-fel -v spl spl.bin && sunxi-fel uboot u-boot-sunxi-with-spl.bin`（sunxi-tools 1.4）；操作要点：FEL 模式按键/上电时序；USB OTG 连接与权限；D1 工具链不同；执行前确认端口/目标/权限与环境变量。
3. **树莓派 UART 释放 console**：`sudo sed -i 's/console=serial0,115200 //g' /boot/firmware/cmdline.txt && sudo reboot`；版本边界：Raspberry Pi OS Bookworm+；备注：备份 cmdline.txt；旧系统路径 /boot/cmdline.txt；enable_uart=1；重启生效；失败时先看首个 error/日志，不要反复盲目重试。
4. **PWM 配置**：命令 `echo 0 > /sys/class/pwm/pwmchip0/export && echo 1000000 > /sys/class/pwm/pwmchip0/pwm0/period && echo 500000 > .../duty_cycle && echo 1 > .../enable`；适用/版本：Linux sysfs PWM；说明：period 单位 ns；duty≤period；overlay/pinctrl 需先配置；Pi 5 差异。
5. **按树莓派启用 I2C/SPI** — 执行 `sudo raspi-config nonint do_i2c 0 && sudo raspi-config nonint do_spi 0 && sudo reboot`（raspi-config（Raspberry Pi OS））；操作要点：也可手改 /boot/firmware/config.txt：dtparam=i2c_arm=on/spi=on；重启生效；执行前确认端口/目标/权限与环境变量。
6. **读取 GPIO**：`gpioget gpiochip0 17`；版本边界：libgpiod v2.x（较新语法）；备注：旧版 libgpiod v1 语法为 `gpioget gpiochip0 17` 类似，v2 需 `gpioget -c gpiochip0 17`；先 `gpioget --version`；失败时先看首个 error/日志，不要反复盲目重试。
7. **树莓派启动/固件更新**：命令 `sudo rpi-eeprom-update && sudo apt update && sudo apt full-upgrade`；适用/版本：Raspberry Pi OS；说明：Pi 4/5 EEPROM 与 bootloader；Pi 5 引导链不同；更新前备份/确保供电。
8. **查看运行时设备树** — 执行 `ls /proc/device-tree/ && cat /proc/device-tree/model`（Linux）；操作要点：确认板卡 model/dtb 是否匹配；查看 gpio/pinctrl 节点 status；执行前确认端口/目标/权限与环境变量。
9. **SPI 回环测试**：`spidev_test -D /dev/spidev0.0 -v -s 1000000`；版本边界：spidev-test / linux-tools；备注：MOSI 短接 MISO 测试收发；-s 速率；设备节点不存在查 overlay；失败时先看首个 error/日志，不要反复盲目重试。
10. **libgpiod 版本/引脚**：命令 `gpiodetect && gpioinfo && gpioset --version`；适用/版本：libgpiod v2.x / v1.x；说明：版本语法不同；Pi 5 RP1 chip 名不同；gpioinfo 查占用。
11. **设置 GPIO 输出** — 执行 `gpioset gpiochip0 17=1`（libgpiod v2.x）；操作要点：v2 语法可能为 `gpioset -c gpiochip0 17=1`；输出高阻/上下拉用 `-b pull-up` 等选项按版本；执行前确认端口/目标/权限与环境变量。
12. **BeagleBone pinmux**：`sudo config-pin -q P9.12 && sudo config-pin P9.12 gpio`；版本边界：beaglebone-universal-io；备注：P9/P8 引脚复用；gpio 编号公式；安装 universal-io；与 capemgr 冲突；失败时先看首个 error/日志，不要反复盲目重试。

## 对照表

| 任务 | 命令 | 适用版本 | 备注/边界 |
| --- | --- | --- | --- |
| SSH/SCP 传输 | ssh pi@192.168.1.50 && scp app user@host:/home/user/ | OpenSSH 9.x | 首次连接确认指纹；密钥登录；主机 IP 用 'ip a'/路由器查；默认密码修改 |
| 全志 FEL 工具 | sunxi-fel info && sunxi-fel -v spl spl.bin && sunxi-fel uboot u-boot-sunxi-with-spl.bin | sunxi-tools 1.4 | FEL 模式按键/上电时序；USB OTG 连接与权限；D1 工具链不同 |
| 树莓派 UART 释放 console | sudo sed -i 's/console=serial0,115200 / g' /boot/firmware/cmdline.txt && sudo reboot | Raspberry Pi OS Bookworm+ | 备份 cmdline.txt；旧系统路径 /boot/cmdline.txt；enable_uart=1；重启生效 |
| PWM 配置 | echo 0 > /sys/class/pwm/pwmchip0/export && echo 1000000 > /sys/class/pwm/pwmchip0/pwm0/period && echo 500000 > .../duty_cycle && echo 1 > .../enable | Linux sysfs PWM | period 单位 ns；duty≤period；overlay/pinctrl 需先配置；Pi 5 差异 |
| 按树莓派启用 I2C/SPI | sudo raspi-config nonint do_i2c 0 && sudo raspi-config nonint do_spi 0 && sudo reboot | raspi-config（Raspberry Pi OS） | 也可手改 /boot/firmware/config.txt：dtparam=i2c_arm=on/spi=on；重启生效 |
| 读取 GPIO | gpioget gpiochip0 17 | libgpiod v2.x（较新语法） | 旧版 libgpiod v1 语法为 'gpioget gpiochip0 17' 类似，v2 需 'gpioget -c gpiochip0 17'；先 'gpioget --version' |

## 命令 / 代码片段

```bash
# 树莓派 3/4/5/Zero 常用命令片段（按本表顺序执行）
# SSH/SCP 传输 | OpenSSH 9.x
ssh pi@192.168.1.50 && scp app user@host:/home/user/
# 全志 FEL 工具 | sunxi-tools 1.4
sunxi-fel info && sunxi-fel -v spl spl.bin && sunxi-fel uboot u-boot-sunxi-with-spl.bin
# 树莓派 UART 释放 console | Raspberry Pi OS Bookworm+
sudo sed -i 's/console=serial0,115200 //g' /boot/firmware/cmdline.txt && sudo reboot
# PWM 配置 | Linux sysfs PWM
echo 0 > /sys/class/pwm/pwmchip0/export && echo 1000000 > /sys/class/pwm/pwmchip0/pwm0/period && echo 500000 > .../duty_cycle && echo 1 > .../enable
# 按树莓派启用 I2C/SPI | raspi-config（Raspberry Pi OS）
sudo raspi-config nonint do_i2c 0 && sudo raspi-config nonint do_spi 0 && sudo reboot
```

## 使用与核验建议

本页聚焦树莓派 3/4/5/Zero 的「SSH/SCP 传输」：设计/调试阶段先核对数据手册对应章节与板卡原理图，保留 Raspberry Pi 4B (4/8GB) 的调试与恢复入口；量产前对电气边界、错误码与命令版本做二次复核。

## 易错点与边界条件

- 易错点：首次连接确认指纹；密钥登录；主机 IP 用 `ip a`/路由器查；默认密码修改。
- 边界条件：FEL 模式按键/上电时序；USB OTG 连接与权限；D1 工具链不同。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以树莓派 3/4/5/Zero 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从树莓派 3/4/5/Zero 迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 时：先核对目标平台 Pin Definitions/设备树中与「SSH/SCP 传输」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「SSH/SCP 传输」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：工具链命令 / r01-rpi-toolchain-015](./r01-rpi-toolchain-015.md)

---

**上一篇**：[树莓派 3/4/5/Zero 工具链命令速查表：按树莓派启用 I2C/SPI（Raspberry](./r01-rpi-toolchain-006.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[树莓派 3/4/5/Zero 工具链命令速查表：树莓派配置/overlay（Raspberry](./r01-rpi-toolchain-008.md)
