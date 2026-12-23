---
title: "RK3568/RK3566/RK3588 工具链命令速查表：树莓派配置/overlay（Radxa Rock 3A (RK3568)）"
description: "RK3568/RK3566/RK3588 工具链命令速查表：树莓派配置/overlay；适用 Radxa Rock 3A (RK3568) 与 Debian 11/12 / Armbian / Rockchip Linux 5.10/6.1；libgpiod v2.x；rkdeveloptool。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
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

# RK3568/RK3566/RK3588 工具链命令速查表：树莓派配置/overlay（Radxa Rock 3A (RK3568)）

> **适用型号/版本**：RK3568/RK3566/RK3588（代表型号：Radxa Rock 3A (RK3568)）｜ **SDK/工具链**：Debian 11/12 / Armbian / Rockchip Linux 5.10/6.1；libgpiod v2.x；rkdeveloptool ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：Radxa Rock 3A (RK3568)（RK3568/RK3566/RK3588）
- 芯片/内核：RK3568 4×Cortex-A55 2.0GHz；RK3588 4×A76 + 4×A55
- 存储/SDK 版本：2–16 GB LPDDR4/4X；eMMC / SPI NOR / microSD 启动；Debian 11/12 / Armbian / Rockchip Linux 5.10/6.1；libgpiod v2.x；rkdeveloptool
- 文档版本：Rockchip RK3568 Technical Reference Manual Part1/Part2（GPIO / IOMUX / PMU / 外设）
- 表型/平台组：工具链命令（linux-sbc）
- 核验日期：2026-12-16

## 12 个核心要点

1. **树莓派配置/overlay**：命令 `cat /boot/firmware/config.txt && dtoverlay -h pwm`；适用/版本：Raspberry Pi OS Bookworm+；说明：旧系统路径 /boot/config.txt；overlay 名称/参数；备份配置。
2. **SSH/SCP 传输** — 执行 `ssh pi@192.168.1.50 && scp app user@host:/home/user/`（OpenSSH 9.x）；操作要点：首次连接确认指纹；密钥登录；主机 IP 用 `ip a`/路由器查；默认密码修改；执行前确认端口/目标/权限与环境变量。
3. **系统服务**：`sudo systemctl daemon-reload && sudo systemctl enable --now myservice`；版本边界：systemd 255；备注：unit 文件路径/环境/用户/重启策略；`journalctl -u myservice -f` 查日志；失败时先看首个 error/日志，不要反复盲目重试。
4. **串口交互**：命令 `minicom -D /dev/ttyUSB0 -b 115200`；适用/版本：minicom 2.9 / picocom 3.1；说明：USB-TTL 设备节点；退出 Ctrl+A Ctrl+Q（minicom）/Ctrl+A Ctrl+X（picocom）。
5. **镜像写卡** — 执行 `sudo dd if=image.img of=/dev/sdX bs=4M status=progress conv=fsync`（coreutils）；操作要点：确认设备名 `lsblk`；写错会覆盖系统盘；写完 sync/弹出；可用 Raspberry Pi Imager/balenaEtcher；执行前确认端口/目标/权限与环境变量。
6. **按树莓派启用 I2C/SPI**：`sudo raspi-config nonint do_i2c 0 && sudo raspi-config nonint do_spi 0 && sudo reboot`；版本边界：raspi-config（Raspberry Pi OS）；备注：也可手改 /boot/firmware/config.txt：dtparam=i2c_arm=on/spi=on；重启生效；失败时先看首个 error/日志，不要反复盲目重试。
7. **交叉编译**：命令 `aarch64-linux-gnu-gcc --version && aarch64-linux-gnu-gcc -O2 app.c -o app`；适用/版本：gcc-aarch64-linux-gnu 13.x；说明：目标架构（arm64/armhf/riscv64）；libc 版本匹配；静态/拷贝库。
8. **BeagleBone pinmux** — 执行 `sudo config-pin -q P9.12 && sudo config-pin P9.12 gpio`（beaglebone-universal-io）；操作要点：P9/P8 引脚复用；gpio 编号公式；安装 universal-io；与 capemgr 冲突；执行前确认端口/目标/权限与环境变量。
9. **查看系统/CPU 温度**：`uname -a && cat /proc/cpuinfo | head -30 && cat /sys/class/thermal/thermal_zone0/temp`；版本边界：Linux；备注：温度单位为毫摄氏度（如 45000=45°C）；树莓派可用 `vcgencmd measure_temp`；失败时先看首个 error/日志，不要反复盲目重试。
10. **查找 GPIO 名**：命令 `gpiofind GPIO17`；适用/版本：libgpiod v2.x；说明：按 line name 查找 chip/offset；设备树未命名则查 `gpioinfo`。
11. **Linux 内核日志** — 执行 `dmesg -w`（util-linux）；操作要点：驱动 probe/引脚冲突/电源/USB 错误；Ctrl+C 退出；配合 `journalctl -k`；执行前确认端口/目标/权限与环境变量。
12. **GPIO 总览**：`gpiodetect && gpioinfo`；版本边界：libgpiod v2.x；备注：查看 gpiochip 名称/每行 offset/名称/占用/方向；Pi 5 与 Pi 4 chip 名不同；失败时先看首个 error/日志，不要反复盲目重试。

## 对照表

| 任务 | 命令 | 适用版本 | 备注/边界 |
| --- | --- | --- | --- |
| 树莓派配置/overlay | cat /boot/firmware/config.txt && dtoverlay -h pwm | Raspberry Pi OS Bookworm+ | 旧系统路径 /boot/config.txt；overlay 名称/参数；备份配置 |
| SSH/SCP 传输 | ssh pi@192.168.1.50 && scp app user@host:/home/user/ | OpenSSH 9.x | 首次连接确认指纹；密钥登录；主机 IP 用 'ip a'/路由器查；默认密码修改 |
| 系统服务 | sudo systemctl daemon-reload && sudo systemctl enable --now myservice | systemd 255 | unit 文件路径/环境/用户/重启策略；'journalctl -u myservice -f' 查日志 |
| 串口交互 | minicom -D /dev/ttyUSB0 -b 115200 | minicom 2.9 / picocom 3.1 | USB-TTL 设备节点；退出 Ctrl+A Ctrl+Q（minicom）/Ctrl+A Ctrl+X（picocom） |
| 镜像写卡 | sudo dd if=image.img of=/dev/sdX bs=4M status=progress conv=fsync | coreutils | 确认设备名 'lsblk'；写错会覆盖系统盘；写完 sync/弹出；可用 Raspberry Pi Imager/balenaEtcher |
| 按树莓派启用 I2C/SPI | sudo raspi-config nonint do_i2c 0 && sudo raspi-config nonint do_spi 0 && sudo reboot | raspi-config（Raspberry Pi OS） | 也可手改 /boot/firmware/config.txt：dtparam=i2c_arm=on/spi=on；重启生效 |

## 命令 / 代码片段

```bash
# RK3568/RK3566/RK3588 常用命令片段（按本表顺序执行）
# 树莓派配置/overlay | Raspberry Pi OS Bookworm+
cat /boot/firmware/config.txt && dtoverlay -h pwm
# SSH/SCP 传输 | OpenSSH 9.x
ssh pi@192.168.1.50 && scp app user@host:/home/user/
# 系统服务 | systemd 255
sudo systemctl daemon-reload && sudo systemctl enable --now myservice
# 串口交互 | minicom 2.9 / picocom 3.1
minicom -D /dev/ttyUSB0 -b 115200
# 镜像写卡 | coreutils
sudo dd if=image.img of=/dev/sdX bs=4M status=progress conv=fsync
```

## 使用与核验建议

排查 RK3568/RK3566/RK3588 的「树莓派配置/overlay」问题时，先对照本表确认 Radxa Rock 3A (RK3568) 的默认态与硬件连接，再验证软件配置；不要一次修改多个寄存器/接线，修复后补一条回归测试防止复发。

## 易错点与边界条件

- 易错点：旧系统路径 /boot/config.txt；overlay 名称/参数；备份配置。
- 边界条件：首次连接确认指纹；密钥登录；主机 IP 用 `ip a`/路由器查；默认密码修改。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 RK3568/RK3566/RK3588 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从树莓派 3/4/5/Zero 迁到 RK3568/RK3566/RK3588 时：先核对目标平台 Pin Definitions/设备树中与「树莓派配置/overlay」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「树莓派配置/overlay」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：工具链命令 / r01-rockchip-toolchain-016](./r01-rockchip-toolchain-016.md)

---

**上一篇**：[RK3568/RK3566/RK3588 工具链命令速查表：SPI 回环测试（Firefly I](./r01-rockchip-toolchain-008.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[RK3568/RK3566/RK3588 工具链命令速查表：BeagleBone pinmux（](./r01-rockchip-toolchain-010.md)
