---
title: "全志 H3/H6/A64/D1 工具链命令速查表：I2C 读写（Allwinner D1）"
description: "全志 H3/H6/A64/D1 工具链命令速查表：I2C 读写；适用 Allwinner D1 与 Armbian / Debian / Tina Linux (D1) / OpenWrt；libgpiod v2.x；sunxi-fel。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/工具链命令"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "工具链命令"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "全志 H3/H6/A64/D1 / Allwinner D1 / Armbian / Debian / Tina Linux (D1) / OpenWrt；libgpiod v2.x；sunxi-fel"
sources:
  - "Allwinner H3/H6/A64 User Manual & Datasheet（GPIO / pinctrl / CCU）"
  - "Allwinner D1 User Manual（RISC-V，GPIO / pinctrl / 外设）"
  - "Linux kernel sunxi-pinctrl & Allwinner devicetree bindings"
  - "全志 H3/H6/A64/D1 官方 SDK/工具链文档与 CLI --help（2026-12 核验）"
---

# 全志 H3/H6/A64/D1 工具链命令速查表：I2C 读写（Allwinner D1）

> **适用型号/版本**：全志 H3/H6/A64/D1（代表型号：Allwinner D1）｜ **SDK/工具链**：Armbian / Debian / Tina Linux (D1) / OpenWrt；libgpiod v2.x；sunxi-fel ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：Allwinner D1（全志 H3/H6/A64/D1）
- 芯片/内核：Cortex-A7 (H3/A64) / A53 (H6) / RISC-V XuanTie C906 (D1)
- 存储/SDK 版本：512 MB–4 GB DDR3/LPDDR3；microSD / eMMC / SPI NOR 启动；Armbian / Debian / Tina Linux (D1) / OpenWrt；libgpiod v2.x；sunxi-fel
- 文档版本：Allwinner H3/H6/A64 User Manual & Datasheet（GPIO / pinctrl / CCU）
- 表型/平台组：工具链命令（linux-sbc）
- 核验日期：2026-12-16

## 12 个核心要点

1. **I2C 读写**：命令 `i2cget -y 1 0x3c 0x00 && i2cset -y 1 0x3c 0x00 0xAE`；适用/版本：i2c-tools 4.3；说明：寄存器地址/值；写后验证；eeprom 等页写；Remote I/O error 排查。
2. **BeagleBone pinmux** — 执行 `sudo config-pin -q P9.12 && sudo config-pin P9.12 gpio`（beaglebone-universal-io）；操作要点：P9/P8 引脚复用；gpio 编号公式；安装 universal-io；与 capemgr 冲突；执行前确认端口/目标/权限与环境变量。
3. **系统服务**：`sudo systemctl daemon-reload && sudo systemctl enable --now myservice`；版本边界：systemd 255；备注：unit 文件路径/环境/用户/重启策略；`journalctl -u myservice -f` 查日志；失败时先看首个 error/日志，不要反复盲目重试。
4. **Jetson 引脚配置**：命令 `sudo /opt/nvidia/jetson-io/jetson-io.py`；适用/版本：JetPack 6.x；说明：载板 pinmux/overlay；Jetson.GPIO；重启生效；核对载板型号。
5. **交叉编译** — 执行 `aarch64-linux-gnu-gcc --version && aarch64-linux-gnu-gcc -O2 app.c -o app`（gcc-aarch64-linux-gnu 13.x）；操作要点：目标架构（arm64/armhf/riscv64）；libc 版本匹配；静态/拷贝库；执行前确认端口/目标/权限与环境变量。
6. **PWM 配置**：`echo 0 > /sys/class/pwm/pwmchip0/export && echo 1000000 > /sys/class/pwm/pwmchip0/pwm0/period && echo 500000 > .../duty_cycle && echo 1 > .../enable`；版本边界：Linux sysfs PWM；备注：period 单位 ns；duty≤period；overlay/pinctrl 需先配置；Pi 5 差异；失败时先看首个 error/日志，不要反复盲目重试。
7. **镜像写卡**：命令 `sudo dd if=image.img of=/dev/sdX bs=4M status=progress conv=fsync`；适用/版本：coreutils；说明：确认设备名 `lsblk`；写错会覆盖系统盘；写完 sync/弹出；可用 Raspberry Pi Imager/balenaEtcher。
8. **查看运行时设备树** — 执行 `ls /proc/device-tree/ && cat /proc/device-tree/model`（Linux）；操作要点：确认板卡 model/dtb 是否匹配；查看 gpio/pinctrl 节点 status；执行前确认端口/目标/权限与环境变量。
9. **SSH/SCP 传输**：`ssh pi@192.168.1.50 && scp app user@host:/home/user/`；版本边界：OpenSSH 9.x；备注：首次连接确认指纹；密钥登录；主机 IP 用 `ip a`/路由器查；默认密码修改；失败时先看首个 error/日志，不要反复盲目重试。
10. **树莓派配置/overlay**：命令 `cat /boot/firmware/config.txt && dtoverlay -h pwm`；适用/版本：Raspberry Pi OS Bookworm+；说明：旧系统路径 /boot/config.txt；overlay 名称/参数；备份配置。
11. **设备树反编译** — 执行 `dtc -I dtb -O dts /boot/firmware/overlays/my.dtbo -o my.dts`（dtc 1.7.x）；操作要点：检查 overlay/引脚复用/GPIO 极性；修改后重新编译部署并重启；执行前确认端口/目标/权限与环境变量。
12. **查看系统/CPU 温度**：`uname -a && cat /proc/cpuinfo | head -30 && cat /sys/class/thermal/thermal_zone0/temp`；版本边界：Linux；备注：温度单位为毫摄氏度（如 45000=45°C）；树莓派可用 `vcgencmd measure_temp`；失败时先看首个 error/日志，不要反复盲目重试。

## 对照表

| 任务 | 命令 | 适用版本 | 备注/边界 |
| --- | --- | --- | --- |
| I2C 读写 | i2cget -y 1 0x3c 0x00 && i2cset -y 1 0x3c 0x00 0xAE | i2c-tools 4.3 | 寄存器地址/值；写后验证；eeprom 等页写；Remote I/O error 排查 |
| BeagleBone pinmux | sudo config-pin -q P9.12 && sudo config-pin P9.12 gpio | beaglebone-universal-io | P9/P8 引脚复用；gpio 编号公式；安装 universal-io；与 capemgr 冲突 |
| 系统服务 | sudo systemctl daemon-reload && sudo systemctl enable --now myservice | systemd 255 | unit 文件路径/环境/用户/重启策略；'journalctl -u myservice -f' 查日志 |
| Jetson 引脚配置 | sudo /opt/nvidia/jetson-io/jetson-io.py | JetPack 6.x | 载板 pinmux/overlay；Jetson.GPIO；重启生效；核对载板型号 |
| 交叉编译 | aarch64-linux-gnu-gcc --version && aarch64-linux-gnu-gcc -O2 app.c -o app | gcc-aarch64-linux-gnu 13.x | 目标架构（arm64/armhf/riscv64）；libc 版本匹配；静态/拷贝库 |
| PWM 配置 | echo 0 > /sys/class/pwm/pwmchip0/export && echo 1000000 > /sys/class/pwm/pwmchip0/pwm0/period && echo 500000 > .../duty_cycle && echo 1 > .../enable | Linux sysfs PWM | period 单位 ns；duty≤period；overlay/pinctrl 需先配置；Pi 5 差异 |

## 命令 / 代码片段

```bash
# 全志 H3/H6/A64/D1 常用命令片段（按本表顺序执行）
# I2C 读写 | i2c-tools 4.3
i2cget -y 1 0x3c 0x00 && i2cset -y 1 0x3c 0x00 0xAE
# BeagleBone pinmux | beaglebone-universal-io
sudo config-pin -q P9.12 && sudo config-pin P9.12 gpio
# 系统服务 | systemd 255
sudo systemctl daemon-reload && sudo systemctl enable --now myservice
# Jetson 引脚配置 | JetPack 6.x
sudo /opt/nvidia/jetson-io/jetson-io.py
# 交叉编译 | gcc-aarch64-linux-gnu 13.x
aarch64-linux-gnu-gcc --version && aarch64-linux-gnu-gcc -O2 app.c -o app
```

## 使用与核验建议

把本表与相邻的引脚映射/外设/错误码表配合使用：全志 H3/H6/A64/D1 的「I2C 读写」往往牵涉时钟、复用与电平三处约束，Allwinner D1 上板前请逐项核对并保存测量截图/日志摘要。

## 易错点与边界条件

- 易错点：寄存器地址/值；写后验证；eeprom 等页写；Remote I/O error 排查。
- 边界条件：P9/P8 引脚复用；gpio 编号公式；安装 universal-io；与 capemgr 冲突。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以全志 H3/H6/A64/D1 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 RK3568/RK3566/RK3588 迁到全志 H3/H6/A64/D1 时：先核对目标平台 Pin Definitions/设备树中与「I2C 读写」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「I2C 读写」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：工具链命令 / r01-allwinner-toolchain-008](./r01-allwinner-toolchain-008.md)

---

**上一篇**：[全志 H3/H6/A64/D1 工具链命令速查表：查找 GPIO 名（MangoPi MQ-R](./r01-allwinner-toolchain-009.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[全志 H3/H6/A64/D1 工具链命令速查表：I2C 传输（i2ctransfer）（Ora](./r01-allwinner-toolchain-011.md)
