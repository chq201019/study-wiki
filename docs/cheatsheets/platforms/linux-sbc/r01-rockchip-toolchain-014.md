---
title: "RK3568/RK3566/RK3588 工具链命令速查表：查看运行时设备树（Orange Pi 3B (RK3566)）"
description: "RK3568/RK3566/RK3588 工具链命令速查表：查看运行时设备树；适用 Orange Pi 3B (RK3566) 与 Debian 11/12 / Armbian / Rockchip Linux 5.10/6.1；libgpiod v2.x；rkdeveloptool。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/工具链命令"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "工具链命令"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "RK3568/RK3566/RK3588 / Orange Pi 3B (RK3566) / Debian 11/12 / Armbian / Rockchip Linux 5.10/6.1；libgpiod v2.x；rkdeveloptool"
sources:
  - "Rockchip RK3568 Technical Reference Manual Part1/Part2（GPIO / IOMUX / PMU / 外设）"
  - "Rockchip RK3588 Technical Reference Manual（2026-12 核验版）"
  - "Rockchip Linux SDK Documentation: pinctrl, dts, rkdeveloptool"
  - "RK3568/RK3566/RK3588 官方 SDK/工具链文档与 CLI --help（2026-12 核验）"
---

# RK3568/RK3566/RK3588 工具链命令速查表：查看运行时设备树（Orange Pi 3B (RK3566)）

> **适用型号/版本**：RK3568/RK3566/RK3588（代表型号：Orange Pi 3B (RK3566)）｜ **SDK/工具链**：Debian 11/12 / Armbian / Rockchip Linux 5.10/6.1；libgpiod v2.x；rkdeveloptool ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：Orange Pi 3B (RK3566)（RK3568/RK3566/RK3588）
- 芯片/内核：RK3568 4×Cortex-A55 2.0GHz；RK3588 4×A76 + 4×A55
- 存储/SDK 版本：2–16 GB LPDDR4/4X；eMMC / SPI NOR / microSD 启动；Debian 11/12 / Armbian / Rockchip Linux 5.10/6.1；libgpiod v2.x；rkdeveloptool
- 文档版本：Rockchip RK3568 Technical Reference Manual Part1/Part2（GPIO / IOMUX / PMU / 外设）
- 表型/平台组：工具链命令（linux-sbc）
- 核验日期：2026-12-16

## 12 个核心要点

1. **查看运行时设备树**：命令 `ls /proc/device-tree/ && cat /proc/device-tree/model`；适用/版本：Linux；说明：确认板卡 model/dtb 是否匹配；查看 gpio/pinctrl 节点 status。
2. **镜像写卡** — 执行 `sudo dd if=image.img of=/dev/sdX bs=4M status=progress conv=fsync`（coreutils）；操作要点：确认设备名 `lsblk`；写错会覆盖系统盘；写完 sync/弹出；可用 Raspberry Pi Imager/balenaEtcher；执行前确认端口/目标/权限与环境变量。
3. **查看系统/CPU 温度**：`uname -a && cat /proc/cpuinfo | head -30 && cat /sys/class/thermal/thermal_zone0/temp`；版本边界：Linux；备注：温度单位为毫摄氏度（如 45000=45°C）；树莓派可用 `vcgencmd measure_temp`；失败时先看首个 error/日志，不要反复盲目重试。
4. **串口交互**：命令 `minicom -D /dev/ttyUSB0 -b 115200`；适用/版本：minicom 2.9 / picocom 3.1；说明：USB-TTL 设备节点；退出 Ctrl+A Ctrl+Q（minicom）/Ctrl+A Ctrl+X（picocom）。
5. **模块编译加载** — 执行 `make -C /lib/modules/$(uname -r)/build M=$PWD modules && sudo insmod mydrv.ko && dmesg | tail`（Linux 内核头文件）；操作要点：内核头文件需匹配运行内核；MODULE_LICENSE；insmod/rmmod；dmesg 查 probe；执行前确认端口/目标/权限与环境变量。
6. **查找 GPIO 名**：`gpiofind GPIO17`；版本边界：libgpiod v2.x；备注：按 line name 查找 chip/offset；设备树未命名则查 `gpioinfo`；失败时先看首个 error/日志，不要反复盲目重试。
7. **GPIO 总览**：命令 `gpiodetect && gpioinfo`；适用/版本：libgpiod v2.x；说明：查看 gpiochip 名称/每行 offset/名称/占用/方向；Pi 5 与 Pi 4 chip 名不同。
8. **SPI 配置查看** — 执行 `ls /dev/spidev* && dmesg | grep -i spi`（Linux）；操作要点：设备树 spidev 节点/CS；驱动 probe 日志；权限 spi 组；执行前确认端口/目标/权限与环境变量。
9. **I2C 扫描**：`i2cdetect -y 1`；版本边界：i2c-tools 4.3；备注：需安装 i2c-tools；确认 overlay/设备树已启用 I2C；地址 0x3C 等；权限 i2c 组；失败时先看首个 error/日志，不要反复盲目重试。
10. **设置 GPIO 输出**：命令 `gpioset gpiochip0 17=1`；适用/版本：libgpiod v2.x；说明：v2 语法可能为 `gpioset -c gpiochip0 17=1`；输出高阻/上下拉用 `-b pull-up` 等选项按版本。
11. **Jetson 引脚配置** — 执行 `sudo /opt/nvidia/jetson-io/jetson-io.py`（JetPack 6.x）；操作要点：载板 pinmux/overlay；Jetson.GPIO；重启生效；核对载板型号；执行前确认端口/目标/权限与环境变量。
12. **树莓派配置/overlay**：`cat /boot/firmware/config.txt && dtoverlay -h pwm`；版本边界：Raspberry Pi OS Bookworm+；备注：旧系统路径 /boot/config.txt；overlay 名称/参数；备份配置；失败时先看首个 error/日志，不要反复盲目重试。

## 对照表

| 任务 | 命令 | 适用版本 | 备注/边界 |
| --- | --- | --- | --- |
| 查看运行时设备树 | ls /proc/device-tree/ && cat /proc/device-tree/model | Linux | 确认板卡 model/dtb 是否匹配；查看 gpio/pinctrl 节点 status |
| 镜像写卡 | sudo dd if=image.img of=/dev/sdX bs=4M status=progress conv=fsync | coreutils | 确认设备名 'lsblk'；写错会覆盖系统盘；写完 sync/弹出；可用 Raspberry Pi Imager/balenaEtcher |
| 查看系统/CPU 温度 | uname -a && cat /proc/cpuinfo \| head -30 && cat /sys/class/thermal/thermal_zone0/temp | Linux | 温度单位为毫摄氏度（如 45000=45°C）；树莓派可用 'vcgencmd measure_temp' |
| 串口交互 | minicom -D /dev/ttyUSB0 -b 115200 | minicom 2.9 / picocom 3.1 | USB-TTL 设备节点；退出 Ctrl+A Ctrl+Q（minicom）/Ctrl+A Ctrl+X（picocom） |
| 模块编译加载 | make -C /lib/modules/\$(uname -r)/build M=\$PWD modules && sudo insmod mydrv.ko && dmesg \| tail | Linux 内核头文件 | 内核头文件需匹配运行内核；MODULE_LICENSE；insmod/rmmod；dmesg 查 probe |
| 查找 GPIO 名 | gpiofind GPIO17 | libgpiod v2.x | 按 line name 查找 chip/offset；设备树未命名则查 'gpioinfo' |

## 命令 / 代码片段

```bash
# RK3568/RK3566/RK3588 常用命令片段（按本表顺序执行）
# 查看运行时设备树 | Linux
ls /proc/device-tree/ && cat /proc/device-tree/model
# 镜像写卡 | coreutils
sudo dd if=image.img of=/dev/sdX bs=4M status=progress conv=fsync
# 查看系统/CPU 温度 | Linux
uname -a && cat /proc/cpuinfo | head -30 && cat /sys/class/thermal/thermal_zone0/temp
# 串口交互 | minicom 2.9 / picocom 3.1
minicom -D /dev/ttyUSB0 -b 115200
# 模块编译加载 | Linux 内核头文件
make -C /lib/modules/$(uname -r)/build M=$PWD modules && sudo insmod mydrv.ko && dmesg | tail
```

## 使用与核验建议

在 Orange Pi 3B (RK3566) 上落实「查看运行时设备树」时，建议先跑最小例程验证时钟与串口，再接入本表列出的外设/命令；遇到异常按「供电→时钟→复位/BOOT→引脚复用→电平→协议」顺序排除。

## 易错点与边界条件

- 易错点：确认板卡 model/dtb 是否匹配；查看 gpio/pinctrl 节点 status。
- 边界条件：确认设备名 `lsblk`；写错会覆盖系统盘；写完 sync/弹出；可用 Raspberry Pi Imager/balenaEtcher。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 RK3568/RK3566/RK3588 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 迁到 Linux pinmux/设备树/工具时：先核对目标平台 Pin Definitions/设备树中与「查看运行时设备树」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「查看运行时设备树」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：工具链命令 / r01-rockchip-toolchain-008](./r01-rockchip-toolchain-008.md)

---

**上一篇**：[RK3568/RK3566/RK3588 工具链命令速查表：全志 FEL 工具（Radxa Ro](./r01-rockchip-toolchain-013.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[RK3568/RK3566/RK3588 工具链命令速查表：串口配置/监控（Rock 5B (R](./r01-rockchip-toolchain-015.md)
