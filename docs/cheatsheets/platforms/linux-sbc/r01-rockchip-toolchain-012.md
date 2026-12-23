---
title: "RK3568/RK3566/RK3588 工具链命令速查表：Linux 内核日志（Firefly ITX-3568JQ）"
description: "RK3568/RK3566/RK3588 工具链命令速查表：Linux 内核日志；适用 Firefly ITX-3568JQ 与 Debian 11/12 / Armbian / Rockchip Linux 5.10/6.1；libgpiod v2.x；rkdeveloptool。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/工具链命令"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "工具链命令"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "RK3568/RK3566/RK3588 / Firefly ITX-3568JQ / Debian 11/12 / Armbian / Rockchip Linux 5.10/6.1；libgpiod v2.x；rkdeveloptool"
sources:
  - "Rockchip RK3568 Technical Reference Manual Part1/Part2（GPIO / IOMUX / PMU / 外设）"
  - "Rockchip RK3588 Technical Reference Manual（2026-12 核验版）"
  - "Rockchip Linux SDK Documentation: pinctrl, dts, rkdeveloptool"
  - "RK3568/RK3566/RK3588 官方 SDK/工具链文档与 CLI --help（2026-12 核验）"
---

# RK3568/RK3566/RK3588 工具链命令速查表：Linux 内核日志（Firefly ITX-3568JQ）

> **适用型号/版本**：RK3568/RK3566/RK3588（代表型号：Firefly ITX-3568JQ）｜ **SDK/工具链**：Debian 11/12 / Armbian / Rockchip Linux 5.10/6.1；libgpiod v2.x；rkdeveloptool ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：Firefly ITX-3568JQ（RK3568/RK3566/RK3588）
- 芯片/内核：RK3568 4×Cortex-A55 2.0GHz；RK3588 4×A76 + 4×A55
- 存储/SDK 版本：2–16 GB LPDDR4/4X；eMMC / SPI NOR / microSD 启动；Debian 11/12 / Armbian / Rockchip Linux 5.10/6.1；libgpiod v2.x；rkdeveloptool
- 文档版本：Rockchip RK3568 Technical Reference Manual Part1/Part2（GPIO / IOMUX / PMU / 外设）
- 表型/平台组：工具链命令（linux-sbc）
- 核验日期：2026-12-16

## 12 个核心要点

1. **Linux 内核日志**：命令 `dmesg -w`；适用/版本：util-linux；说明：驱动 probe/引脚冲突/电源/USB 错误；Ctrl+C 退出；配合 `journalctl -k`。
2. **Jetson 引脚配置** — 执行 `sudo /opt/nvidia/jetson-io/jetson-io.py`（JetPack 6.x）；操作要点：载板 pinmux/overlay；Jetson.GPIO；重启生效；核对载板型号；执行前确认端口/目标/权限与环境变量。
3. **系统服务**：`sudo systemctl daemon-reload && sudo systemctl enable --now myservice`；版本边界：systemd 255；备注：unit 文件路径/环境/用户/重启策略；`journalctl -u myservice -f` 查日志；失败时先看首个 error/日志，不要反复盲目重试。
4. **I2C 扫描**：命令 `i2cdetect -y 1`；适用/版本：i2c-tools 4.3；说明：需安装 i2c-tools；确认 overlay/设备树已启用 I2C；地址 0x3C 等；权限 i2c 组。
5. **树莓派供电/降频状态** — 执行 `vcgencmd get_throttled && vcgencmd measure_volts`（Raspberry Pi OS）；操作要点：get_throttled 非 0 表示欠压/过热/降频；换足额电源/线缆/散热；执行前确认端口/目标/权限与环境变量。
6. **交叉编译**：`aarch64-linux-gnu-gcc --version && aarch64-linux-gnu-gcc -O2 app.c -o app`；版本边界：gcc-aarch64-linux-gnu 13.x；备注：目标架构（arm64/armhf/riscv64）；libc 版本匹配；静态/拷贝库；失败时先看首个 error/日志，不要反复盲目重试。
7. **树莓派配置/overlay**：命令 `cat /boot/firmware/config.txt && dtoverlay -h pwm`；适用/版本：Raspberry Pi OS Bookworm+；说明：旧系统路径 /boot/config.txt；overlay 名称/参数；备份配置。
8. **模块编译加载** — 执行 `make -C /lib/modules/$(uname -r)/build M=$PWD modules && sudo insmod mydrv.ko && dmesg | tail`（Linux 内核头文件）；操作要点：内核头文件需匹配运行内核；MODULE_LICENSE；insmod/rmmod；dmesg 查 probe；执行前确认端口/目标/权限与环境变量。
9. **设置 GPIO 输出**：`gpioset gpiochip0 17=1`；版本边界：libgpiod v2.x；备注：v2 语法可能为 `gpioset -c gpiochip0 17=1`；输出高阻/上下拉用 `-b pull-up` 等选项按版本；失败时先看首个 error/日志，不要反复盲目重试。
10. **串口配置/监控**：命令 `stty -F /dev/ttyS0 115200 cs8 -cstopb -parenb raw -echo && cat /dev/ttyS0`；适用/版本：termios / coreutils；说明：释放 console；TX/RX 交叉/GND；权限 dialout；3.3V TTL。
11. **全志 FEL 工具** — 执行 `sunxi-fel info && sunxi-fel -v spl spl.bin && sunxi-fel uboot u-boot-sunxi-with-spl.bin`（sunxi-tools 1.4）；操作要点：FEL 模式按键/上电时序；USB OTG 连接与权限；D1 工具链不同；执行前确认端口/目标/权限与环境变量。
12. **GPIO 总览**：`gpiodetect && gpioinfo`；版本边界：libgpiod v2.x；备注：查看 gpiochip 名称/每行 offset/名称/占用/方向；Pi 5 与 Pi 4 chip 名不同；失败时先看首个 error/日志，不要反复盲目重试。

## 对照表

| 任务 | 命令 | 适用版本 | 备注/边界 |
| --- | --- | --- | --- |
| Linux 内核日志 | dmesg -w | util-linux | 驱动 probe/引脚冲突/电源/USB 错误；Ctrl+C 退出；配合 'journalctl -k' |
| Jetson 引脚配置 | sudo /opt/nvidia/jetson-io/jetson-io.py | JetPack 6.x | 载板 pinmux/overlay；Jetson.GPIO；重启生效；核对载板型号 |
| 系统服务 | sudo systemctl daemon-reload && sudo systemctl enable --now myservice | systemd 255 | unit 文件路径/环境/用户/重启策略；'journalctl -u myservice -f' 查日志 |
| I2C 扫描 | i2cdetect -y 1 | i2c-tools 4.3 | 需安装 i2c-tools；确认 overlay/设备树已启用 I2C；地址 0x3C 等；权限 i2c 组 |
| 树莓派供电/降频状态 | vcgencmd get_throttled && vcgencmd measure_volts | Raspberry Pi OS | get_throttled 非 0 表示欠压/过热/降频；换足额电源/线缆/散热 |
| 交叉编译 | aarch64-linux-gnu-gcc --version && aarch64-linux-gnu-gcc -O2 app.c -o app | gcc-aarch64-linux-gnu 13.x | 目标架构（arm64/armhf/riscv64）；libc 版本匹配；静态/拷贝库 |

## 命令 / 代码片段

```bash
# RK3568/RK3566/RK3588 常用命令片段（按本表顺序执行）
# Linux 内核日志 | util-linux
dmesg -w
# Jetson 引脚配置 | JetPack 6.x
sudo /opt/nvidia/jetson-io/jetson-io.py
# 系统服务 | systemd 255
sudo systemctl daemon-reload && sudo systemctl enable --now myservice
# I2C 扫描 | i2c-tools 4.3
i2cdetect -y 1
# 树莓派供电/降频状态 | Raspberry Pi OS
vcgencmd get_throttled && vcgencmd measure_volts
```

## 使用与核验建议

本表用于 RK3568/RK3566/RK3588 的「Linux 内核日志」核对：先确认供电/共地与 Firefly ITX-3568JQ 的默认引脚状态，再按 12 个要点逐项打勾；每改一项只引入一个变量并记录测量结果。

## 易错点与边界条件

- 易错点：驱动 probe/引脚冲突/电源/USB 错误；Ctrl+C 退出；配合 `journalctl -k`。
- 边界条件：载板 pinmux/overlay；Jetson.GPIO；重启生效；核对载板型号。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 RK3568/RK3566/RK3588 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从全志 H3/H6/A64/D1 迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 时：先核对目标平台 Pin Definitions/设备树中与「Linux 内核日志」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「Linux 内核日志」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：工具链命令 / r01-rockchip-toolchain-004](./r01-rockchip-toolchain-004.md)

---

**上一篇**：[RK3568/RK3566/RK3588 工具链命令速查表：I2C 扫描（Rock 5B (RK](./r01-rockchip-toolchain-011.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[RK3568/RK3566/RK3588 工具链命令速查表：全志 FEL 工具（Radxa Ro](./r01-rockchip-toolchain-013.md)
