---
title: "全志 H3/H6/A64/D1 工具链命令速查表：树莓派启动/固件更新（Orange Pi 3 LTS (H6)）"
description: "全志 H3/H6/A64/D1 工具链命令速查表：树莓派启动/固件更新；适用 Orange Pi 3 LTS (H6) 与 Armbian / Debian / Tina Linux (D1) / OpenWrt；libgpiod v2.x；sunxi-fel。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/工具链命令"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "工具链命令"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "全志 H3/H6/A64/D1 / Orange Pi 3 LTS (H6) / Armbian / Debian / Tina Linux (D1) / OpenWrt；libgpiod v2.x；sunxi-fel"
sources:
  - "Allwinner H3/H6/A64 User Manual & Datasheet（GPIO / pinctrl / CCU）"
  - "Allwinner D1 User Manual（RISC-V，GPIO / pinctrl / 外设）"
  - "Linux kernel sunxi-pinctrl & Allwinner devicetree bindings"
  - "全志 H3/H6/A64/D1 官方 SDK/工具链文档与 CLI --help（2026-12 核验）"
---

# 全志 H3/H6/A64/D1 工具链命令速查表：树莓派启动/固件更新（Orange Pi 3 LTS (H6)）

> **适用型号/版本**：全志 H3/H6/A64/D1（代表型号：Orange Pi 3 LTS (H6)）｜ **SDK/工具链**：Armbian / Debian / Tina Linux (D1) / OpenWrt；libgpiod v2.x；sunxi-fel ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：Orange Pi 3 LTS (H6)（全志 H3/H6/A64/D1）
- 芯片/内核：Cortex-A7 (H3/A64) / A53 (H6) / RISC-V XuanTie C906 (D1)
- 存储/SDK 版本：512 MB–4 GB DDR3/LPDDR3；microSD / eMMC / SPI NOR 启动；Armbian / Debian / Tina Linux (D1) / OpenWrt；libgpiod v2.x；sunxi-fel
- 文档版本：Allwinner H3/H6/A64 User Manual & Datasheet（GPIO / pinctrl / CCU）
- 表型/平台组：工具链命令（linux-sbc）
- 核验日期：2026-12-16

## 12 个核心要点

1. **树莓派启动/固件更新**：命令 `sudo rpi-eeprom-update && sudo apt update && sudo apt full-upgrade`；适用/版本：Raspberry Pi OS；说明：Pi 4/5 EEPROM 与 bootloader；Pi 5 引导链不同；更新前备份/确保供电。
2. **SSH/SCP 传输** — 执行 `ssh pi@192.168.1.50 && scp app user@host:/home/user/`（OpenSSH 9.x）；操作要点：首次连接确认指纹；密钥登录；主机 IP 用 `ip a`/路由器查；默认密码修改；执行前确认端口/目标/权限与环境变量。
3. **Linux 内核日志**：`dmesg -w`；版本边界：util-linux；备注：驱动 probe/引脚冲突/电源/USB 错误；Ctrl+C 退出；配合 `journalctl -k`；失败时先看首个 error/日志，不要反复盲目重试。
4. **交叉编译**：命令 `aarch64-linux-gnu-gcc --version && aarch64-linux-gnu-gcc -O2 app.c -o app`；适用/版本：gcc-aarch64-linux-gnu 13.x；说明：目标架构（arm64/armhf/riscv64）；libc 版本匹配；静态/拷贝库。
5. **查看运行时设备树** — 执行 `ls /proc/device-tree/ && cat /proc/device-tree/model`（Linux）；操作要点：确认板卡 model/dtb 是否匹配；查看 gpio/pinctrl 节点 status；执行前确认端口/目标/权限与环境变量。
6. **GPIO 总览**：`gpiodetect && gpioinfo`；版本边界：libgpiod v2.x；备注：查看 gpiochip 名称/每行 offset/名称/占用/方向；Pi 5 与 Pi 4 chip 名不同；失败时先看首个 error/日志，不要反复盲目重试。
7. **SPI 回环测试**：命令 `spidev_test -D /dev/spidev0.0 -v -s 1000000`；适用/版本：spidev-test / linux-tools；说明：MOSI 短接 MISO 测试收发；-s 速率；设备节点不存在查 overlay。
8. **查找 GPIO 名** — 执行 `gpiofind GPIO17`（libgpiod v2.x）；操作要点：按 line name 查找 chip/offset；设备树未命名则查 `gpioinfo`；执行前确认端口/目标/权限与环境变量。
9. **I2C 扫描**：`i2cdetect -y 1`；版本边界：i2c-tools 4.3；备注：需安装 i2c-tools；确认 overlay/设备树已启用 I2C；地址 0x3C 等；权限 i2c 组；失败时先看首个 error/日志，不要反复盲目重试。
10. **查看系统/CPU 温度**：命令 `uname -a && cat /proc/cpuinfo | head -30 && cat /sys/class/thermal/thermal_zone0/temp`；适用/版本：Linux；说明：温度单位为毫摄氏度（如 45000=45°C）；树莓派可用 `vcgencmd measure_temp`。
11. **RK 烧录（rkdeveloptool）** — 执行 `rkdeveloptool ld && rkdeveloptool list && rkdeveloptool wl 0x0 image.img && rkdeveloptool rd`（rkdeveloptool 1.3）；操作要点：Maskrom 模式进入方式按板卡；USB 权限/驱动；Loader/镜像与 DDR 匹配；执行前确认端口/目标/权限与环境变量。
12. **读取 GPIO**：`gpioget gpiochip0 17`；版本边界：libgpiod v2.x（较新语法）；备注：旧版 libgpiod v1 语法为 `gpioget gpiochip0 17` 类似，v2 需 `gpioget -c gpiochip0 17`；先 `gpioget --version`；失败时先看首个 error/日志，不要反复盲目重试。

## 对照表

| 任务 | 命令 | 适用版本 | 备注/边界 |
| --- | --- | --- | --- |
| 树莓派启动/固件更新 | sudo rpi-eeprom-update && sudo apt update && sudo apt full-upgrade | Raspberry Pi OS | Pi 4/5 EEPROM 与 bootloader；Pi 5 引导链不同；更新前备份/确保供电 |
| SSH/SCP 传输 | ssh pi@192.168.1.50 && scp app user@host:/home/user/ | OpenSSH 9.x | 首次连接确认指纹；密钥登录；主机 IP 用 'ip a'/路由器查；默认密码修改 |
| Linux 内核日志 | dmesg -w | util-linux | 驱动 probe/引脚冲突/电源/USB 错误；Ctrl+C 退出；配合 'journalctl -k' |
| 交叉编译 | aarch64-linux-gnu-gcc --version && aarch64-linux-gnu-gcc -O2 app.c -o app | gcc-aarch64-linux-gnu 13.x | 目标架构（arm64/armhf/riscv64）；libc 版本匹配；静态/拷贝库 |
| 查看运行时设备树 | ls /proc/device-tree/ && cat /proc/device-tree/model | Linux | 确认板卡 model/dtb 是否匹配；查看 gpio/pinctrl 节点 status |
| GPIO 总览 | gpiodetect && gpioinfo | libgpiod v2.x | 查看 gpiochip 名称/每行 offset/名称/占用/方向；Pi 5 与 Pi 4 chip 名不同 |

## 命令 / 代码片段

```bash
# 全志 H3/H6/A64/D1 常用命令片段（按本表顺序执行）
# 树莓派启动/固件更新 | Raspberry Pi OS
sudo rpi-eeprom-update && sudo apt update && sudo apt full-upgrade
# SSH/SCP 传输 | OpenSSH 9.x
ssh pi@192.168.1.50 && scp app user@host:/home/user/
# Linux 内核日志 | util-linux
dmesg -w
# 交叉编译 | gcc-aarch64-linux-gnu 13.x
aarch64-linux-gnu-gcc --version && aarch64-linux-gnu-gcc -O2 app.c -o app
# 查看运行时设备树 | Linux
ls /proc/device-tree/ && cat /proc/device-tree/model
```

## 使用与核验建议

把本表与相邻的引脚映射/外设/错误码表配合使用：全志 H3/H6/A64/D1 的「树莓派启动/固件更新」往往牵涉时钟、复用与电平三处约束，Orange Pi 3 LTS (H6) 上板前请逐项核对并保存测量截图/日志摘要。

## 易错点与边界条件

- 易错点：Pi 4/5 EEPROM 与 bootloader；Pi 5 引导链不同；更新前备份/确保供电。
- 边界条件：首次连接确认指纹；密钥登录；主机 IP 用 `ip a`/路由器查；默认密码修改。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以全志 H3/H6/A64/D1 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 迁到 Linux pinmux/设备树/工具时：先核对目标平台 Pin Definitions/设备树中与「树莓派启动/固件更新」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「树莓派启动/固件更新」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

## 来源与口径

- Allwinner H3/H6/A64 User Manual & Datasheet（GPIO / pinctrl / CCU）
- Allwinner D1 User Manual（RISC-V，GPIO / pinctrl / 外设）
- Linux kernel sunxi-pinctrl & Allwinner devicetree bindings
- 全志 H3/H6/A64/D1 官方 SDK/工具链文档与 CLI --help（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：工具链命令 / r01-allwinner-toolchain-006](./r01-allwinner-toolchain-006.md)

---

**上一篇**：[全志 H3/H6/A64/D1 工具链命令速查表：SPI 配置查看（Orange Pi PC (](./r01-allwinner-toolchain-001.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[全志 H3/H6/A64/D1 工具链命令速查表：树莓派配置/overlay（Pine64 A6](./r01-allwinner-toolchain-003.md)
