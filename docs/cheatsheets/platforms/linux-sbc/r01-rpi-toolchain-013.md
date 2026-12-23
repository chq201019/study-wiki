---
title: "树莓派 3/4/5/Zero 工具链命令速查表：镜像写卡（Raspberry Pi 5 (4/8GB)）"
description: "树莓派 3/4/5/Zero 工具链命令速查表：镜像写卡；适用 Raspberry Pi 5 (4/8GB) 与 Raspberry Pi OS Bookworm/Trixie 64-bit / kernel 6.6/6.12；libgpiod v2.x / gpiozero。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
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

# 树莓派 3/4/5/Zero 工具链命令速查表：镜像写卡（Raspberry Pi 5 (4/8GB)）

> **适用型号/版本**：树莓派 3/4/5/Zero（代表型号：Raspberry Pi 5 (4/8GB)）｜ **SDK/工具链**：Raspberry Pi OS Bookworm/Trixie 64-bit / kernel 6.6/6.12；libgpiod v2.x / gpiozero ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：Raspberry Pi 5 (4/8GB)（树莓派 3/4/5/Zero）
- 芯片/内核：BCM2837 (A53) / BCM2711 (A72) / BCM2712 (A76) + RP1（Pi 5）
- 存储/SDK 版本：512 MB–8 GB LPDDR；启动介质 microSD / USB / NVMe（Pi 5）；Raspberry Pi OS Bookworm/Trixie 64-bit / kernel 6.6/6.12；libgpiod v2.x / gpiozero
- 文档版本：Raspberry Pi Documentation: GPIO, Device Trees, config.txt（raspberrypi.com/documentation, 2026-12 核验）
- 表型/平台组：工具链命令（linux-sbc）
- 核验日期：2026-12-16

## 12 个核心要点

1. **镜像写卡**：命令 `sudo dd if=image.img of=/dev/sdX bs=4M status=progress conv=fsync`；适用/版本：coreutils；说明：确认设备名 `lsblk`；写错会覆盖系统盘；写完 sync/弹出；可用 Raspberry Pi Imager/balenaEtcher。
2. **树莓派 I2C 扫描** — 执行 `sudo apt install -y i2c-tools && i2cdetect -y 1`（i2c-tools 4.3）；操作要点：先启用 dtparam=i2c_arm=on；3.3V 上拉；地址 0x3C 等；执行前确认端口/目标/权限与环境变量。
3. **SSH/SCP 传输**：`ssh pi@192.168.1.50 && scp app user@host:/home/user/`；版本边界：OpenSSH 9.x；备注：首次连接确认指纹；密钥登录；主机 IP 用 `ip a`/路由器查；默认密码修改；失败时先看首个 error/日志，不要反复盲目重试。
4. **I2C 读写**：命令 `i2cget -y 1 0x3c 0x00 && i2cset -y 1 0x3c 0x00 0xAE`；适用/版本：i2c-tools 4.3；说明：寄存器地址/值；写后验证；eeprom 等页写；Remote I/O error 排查。
5. **查看系统/CPU 温度** — 执行 `uname -a && cat /proc/cpuinfo | head -30 && cat /sys/class/thermal/thermal_zone0/temp`（Linux）；操作要点：温度单位为毫摄氏度（如 45000=45°C）；树莓派可用 `vcgencmd measure_temp`；执行前确认端口/目标/权限与环境变量。
6. **全志 FEL 工具**：`sunxi-fel info && sunxi-fel -v spl spl.bin && sunxi-fel uboot u-boot-sunxi-with-spl.bin`；版本边界：sunxi-tools 1.4；备注：FEL 模式按键/上电时序；USB OTG 连接与权限；D1 工具链不同；失败时先看首个 error/日志，不要反复盲目重试。
7. **Linux 内核日志**：命令 `dmesg -w`；适用/版本：util-linux；说明：驱动 probe/引脚冲突/电源/USB 错误；Ctrl+C 退出；配合 `journalctl -k`。
8. **SPI 配置查看** — 执行 `ls /dev/spidev* && dmesg | grep -i spi`（Linux）；操作要点：设备树 spidev 节点/CS；驱动 probe 日志；权限 spi 组；执行前确认端口/目标/权限与环境变量。
9. **BeagleBone pinmux**：`sudo config-pin -q P9.12 && sudo config-pin P9.12 gpio`；版本边界：beaglebone-universal-io；备注：P9/P8 引脚复用；gpio 编号公式；安装 universal-io；与 capemgr 冲突；失败时先看首个 error/日志，不要反复盲目重试。
10. **RK 烧录（rkdeveloptool）**：命令 `rkdeveloptool ld && rkdeveloptool list && rkdeveloptool wl 0x0 image.img && rkdeveloptool rd`；适用/版本：rkdeveloptool 1.3；说明：Maskrom 模式进入方式按板卡；USB 权限/驱动；Loader/镜像与 DDR 匹配。
11. **串口配置/监控** — 执行 `stty -F /dev/ttyS0 115200 cs8 -cstopb -parenb raw -echo && cat /dev/ttyS0`（termios / coreutils）；操作要点：释放 console；TX/RX 交叉/GND；权限 dialout；3.3V TTL；执行前确认端口/目标/权限与环境变量。
12. **Jetson 引脚配置**：`sudo /opt/nvidia/jetson-io/jetson-io.py`；版本边界：JetPack 6.x；备注：载板 pinmux/overlay；Jetson.GPIO；重启生效；核对载板型号；失败时先看首个 error/日志，不要反复盲目重试。

## 对照表

| 任务 | 命令 | 适用版本 | 备注/边界 |
| --- | --- | --- | --- |
| 镜像写卡 | sudo dd if=image.img of=/dev/sdX bs=4M status=progress conv=fsync | coreutils | 确认设备名 'lsblk'；写错会覆盖系统盘；写完 sync/弹出；可用 Raspberry Pi Imager/balenaEtcher |
| 树莓派 I2C 扫描 | sudo apt install -y i2c-tools && i2cdetect -y 1 | i2c-tools 4.3 | 先启用 dtparam=i2c_arm=on；3.3V 上拉；地址 0x3C 等 |
| SSH/SCP 传输 | ssh pi@192.168.1.50 && scp app user@host:/home/user/ | OpenSSH 9.x | 首次连接确认指纹；密钥登录；主机 IP 用 'ip a'/路由器查；默认密码修改 |
| I2C 读写 | i2cget -y 1 0x3c 0x00 && i2cset -y 1 0x3c 0x00 0xAE | i2c-tools 4.3 | 寄存器地址/值；写后验证；eeprom 等页写；Remote I/O error 排查 |
| 查看系统/CPU 温度 | uname -a && cat /proc/cpuinfo \| head -30 && cat /sys/class/thermal/thermal_zone0/temp | Linux | 温度单位为毫摄氏度（如 45000=45°C）；树莓派可用 'vcgencmd measure_temp' |
| 全志 FEL 工具 | sunxi-fel info && sunxi-fel -v spl spl.bin && sunxi-fel uboot u-boot-sunxi-with-spl.bin | sunxi-tools 1.4 | FEL 模式按键/上电时序；USB OTG 连接与权限；D1 工具链不同 |

## 命令 / 代码片段

```bash
# 树莓派 3/4/5/Zero 常用命令片段（按本表顺序执行）
# 镜像写卡 | coreutils
sudo dd if=image.img of=/dev/sdX bs=4M status=progress conv=fsync
# 树莓派 I2C 扫描 | i2c-tools 4.3
sudo apt install -y i2c-tools && i2cdetect -y 1
# SSH/SCP 传输 | OpenSSH 9.x
ssh pi@192.168.1.50 && scp app user@host:/home/user/
# I2C 读写 | i2c-tools 4.3
i2cget -y 1 0x3c 0x00 && i2cset -y 1 0x3c 0x00 0xAE
# 查看系统/CPU 温度 | Linux
uname -a && cat /proc/cpuinfo | head -30 && cat /sys/class/thermal/thermal_zone0/temp
```

## 使用与核验建议

把本表当作树莓派 3/4/5/Zero 的「镜像写卡」检查单：硬件上先查 Raspberry Pi 5 (4/8GB) 的引脚复用/电平与去耦，软件上再核对时钟、初始化顺序与错误处理，最后用逻辑分析仪或示波器复测。

## 易错点与边界条件

- 易错点：确认设备名 `lsblk`；写错会覆盖系统盘；写完 sync/弹出；可用 Raspberry Pi Imager/balenaEtcher。
- 边界条件：先启用 dtparam=i2c_arm=on；3.3V 上拉；地址 0x3C 等。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以树莓派 3/4/5/Zero 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从树莓派 3/4/5/Zero 迁到 RK3568/RK3566/RK3588 时：先核对目标平台 Pin Definitions/设备树中与「镜像写卡」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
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
- [相关速查表：工具链命令 / r01-rpi-toolchain-003](./r01-rpi-toolchain-003.md)

---

**上一篇**：[树莓派 3/4/5/Zero 工具链命令速查表：RK 烧录（rkdeveloptool）（Ras](./r01-rpi-toolchain-012.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[树莓派 3/4/5/Zero 工具链命令速查表：树莓派设备树反编译（Raspberry Pi Z](./r01-rpi-toolchain-014.md)
