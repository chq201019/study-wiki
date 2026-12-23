---
title: "Linux pinmux/设备树/工具工具链命令速查表：查看系统/CPU 温度（Orange Pi (Allwinner H3/H6)）"
description: "Linux pinmux/设备树/工具工具链命令速查表：查看系统/CPU 温度；适用 Orange Pi (Allwinner H3/H6) 与 libgpiod v2.x / gpiozero / i2c-tools / spidev / can-utils / dtc 1.7.x。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/工具链命令"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "工具链命令"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "Linux pinmux/设备树/工具 / Orange Pi (Allwinner H3/H6) / libgpiod v2.x / gpiozero / i2c-tools / spidev / can-utils / dtc 1.7.x"
sources:
  - "Linux kernel Documentation: gpio, pinctrl, devicetree, i2c, spi, serial（2026-12 核验）"
  - "Raspberry Pi / Rockchip / Allwinner / BeagleBone / Jetson 官方文档（2026-12 核验）"
  - "libgpiod v2.x Documentation & man pages (gpioinfo/gpioget/gpioset)"
  - "Linux pinmux/设备树/工具 官方 SDK/工具链文档与 CLI --help（2026-12 核验）"
---

# Linux pinmux/设备树/工具工具链命令速查表：查看系统/CPU 温度（Orange Pi (Allwinner H3/H6)）

> **适用型号/版本**：Linux pinmux/设备树/工具（代表型号：Orange Pi (Allwinner H3/H6)）｜ **SDK/工具链**：libgpiod v2.x / gpiozero / i2c-tools / spidev / can-utils / dtc 1.7.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：Orange Pi (Allwinner H3/H6)（Linux pinmux/设备树/工具）
- 芯片/内核：ARM64/ARM32/RISC-V Linux 单板机（统一 libgpiod/设备树生态）
- 存储/SDK 版本：1–16 GB RAM；rootfs 在 microSD/eMMC/NVMe；libgpiod v2.x / gpiozero / i2c-tools / spidev / can-utils / dtc 1.7.x
- 文档版本：Linux kernel Documentation: gpio, pinctrl, devicetree, i2c, spi, serial（2026-12 核验）
- 表型/平台组：工具链命令（linux-sbc）
- 核验日期：2026-12-16

## 12 个核心要点

1. **查看系统/CPU 温度**：命令 `uname -a && cat /proc/cpuinfo | head -30 && cat /sys/class/thermal/thermal_zone0/temp`；适用/版本：Linux；说明：温度单位为毫摄氏度（如 45000=45°C）；树莓派可用 `vcgencmd measure_temp`。
2. **GPIO 总览** — 执行 `gpiodetect && gpioinfo`（libgpiod v2.x）；操作要点：查看 gpiochip 名称/每行 offset/名称/占用/方向；Pi 5 与 Pi 4 chip 名不同；执行前确认端口/目标/权限与环境变量。
3. **树莓派供电/降频状态**：`vcgencmd get_throttled && vcgencmd measure_volts`；版本边界：Raspberry Pi OS；备注：get_throttled 非 0 表示欠压/过热/降频；换足额电源/线缆/散热；失败时先看首个 error/日志，不要反复盲目重试。
4. **设置 GPIO 输出**：命令 `gpioset gpiochip0 17=1`；适用/版本：libgpiod v2.x；说明：v2 语法可能为 `gpioset -c gpiochip0 17=1`；输出高阻/上下拉用 `-b pull-up` 等选项按版本。
5. **Jetson 引脚配置** — 执行 `sudo /opt/nvidia/jetson-io/jetson-io.py`（JetPack 6.x）；操作要点：载板 pinmux/overlay；Jetson.GPIO；重启生效；核对载板型号；执行前确认端口/目标/权限与环境变量。
6. **PWM 配置**：`echo 0 > /sys/class/pwm/pwmchip0/export && echo 1000000 > /sys/class/pwm/pwmchip0/pwm0/period && echo 500000 > .../duty_cycle && echo 1 > .../enable`；版本边界：Linux sysfs PWM；备注：period 单位 ns；duty≤period；overlay/pinctrl 需先配置；Pi 5 差异；失败时先看首个 error/日志，不要反复盲目重试。
7. **SPI 回环测试**：命令 `spidev_test -D /dev/spidev0.0 -v -s 1000000`；适用/版本：spidev-test / linux-tools；说明：MOSI 短接 MISO 测试收发；-s 速率；设备节点不存在查 overlay。
8. **USB/串口权限** — 执行 `sudo usermod -aG dialout,i2c,spi,gpio $USER && newgrp dialout`（Linux）；操作要点：重新登录生效；udev 规则；不要长期 root 运行应用；执行前确认端口/目标/权限与环境变量。
9. **SPI 配置查看**：`ls /dev/spidev* && dmesg | grep -i spi`；版本边界：Linux；备注：设备树 spidev 节点/CS；驱动 probe 日志；权限 spi 组；失败时先看首个 error/日志，不要反复盲目重试。
10. **I2C 总线检测**：命令 `i2cdetect -l && i2cdetect -y 1`；适用/版本：i2c-tools 4.3；说明：列出 adapter；总线号可能随内核/overlay 变化；不存在的设备显示 --。
11. **查找 GPIO 名** — 执行 `gpiofind GPIO17`（libgpiod v2.x）；操作要点：按 line name 查找 chip/offset；设备树未命名则查 `gpioinfo`；执行前确认端口/目标/权限与环境变量。
12. **CAN 总线上线**：`sudo ip link set can0 up type can bitrate 500000 && candump can0`；版本边界：can-utils 2023.03；备注：需 CAN 控制器驱动/overlay（如 MCP2515）；120Ω 终端；bus-off 排查；失败时先看首个 error/日志，不要反复盲目重试。

## 对照表

| 任务 | 命令 | 适用版本 | 备注/边界 |
| --- | --- | --- | --- |
| 查看系统/CPU 温度 | uname -a && cat /proc/cpuinfo \| head -30 && cat /sys/class/thermal/thermal_zone0/temp | Linux | 温度单位为毫摄氏度（如 45000=45°C）；树莓派可用 'vcgencmd measure_temp' |
| GPIO 总览 | gpiodetect && gpioinfo | libgpiod v2.x | 查看 gpiochip 名称/每行 offset/名称/占用/方向；Pi 5 与 Pi 4 chip 名不同 |
| 树莓派供电/降频状态 | vcgencmd get_throttled && vcgencmd measure_volts | Raspberry Pi OS | get_throttled 非 0 表示欠压/过热/降频；换足额电源/线缆/散热 |
| 设置 GPIO 输出 | gpioset gpiochip0 17=1 | libgpiod v2.x | v2 语法可能为 'gpioset -c gpiochip0 17=1'；输出高阻/上下拉用 '-b pull-up' 等选项按版本 |
| Jetson 引脚配置 | sudo /opt/nvidia/jetson-io/jetson-io.py | JetPack 6.x | 载板 pinmux/overlay；Jetson.GPIO；重启生效；核对载板型号 |
| PWM 配置 | echo 0 > /sys/class/pwm/pwmchip0/export && echo 1000000 > /sys/class/pwm/pwmchip0/pwm0/period && echo 500000 > .../duty_cycle && echo 1 > .../enable | Linux sysfs PWM | period 单位 ns；duty≤period；overlay/pinctrl 需先配置；Pi 5 差异 |

## 命令 / 代码片段

```bash
# Linux pinmux/设备树/工具 常用命令片段（按本表顺序执行）
# 查看系统/CPU 温度 | Linux
uname -a && cat /proc/cpuinfo | head -30 && cat /sys/class/thermal/thermal_zone0/temp
# GPIO 总览 | libgpiod v2.x
gpiodetect && gpioinfo
# 树莓派供电/降频状态 | Raspberry Pi OS
vcgencmd get_throttled && vcgencmd measure_volts
# 设置 GPIO 输出 | libgpiod v2.x
gpioset gpiochip0 17=1
# Jetson 引脚配置 | JetPack 6.x
sudo /opt/nvidia/jetson-io/jetson-io.py
```

## 使用与核验建议

把本表与相邻的引脚映射/外设/错误码表配合使用：Linux pinmux/设备树/工具的「查看系统/CPU 温度」往往牵涉时钟、复用与电平三处约束，Orange Pi (Allwinner H3/H6) 上板前请逐项核对并保存测量截图/日志摘要。

## 易错点与边界条件

- 易错点：温度单位为毫摄氏度（如 45000=45°C）；树莓派可用 `vcgencmd measure_temp`。
- 边界条件：查看 gpiochip 名称/每行 offset/名称/占用/方向；Pi 5 与 Pi 4 chip 名不同。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 Linux pinmux/设备树/工具对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 迁到 Linux pinmux/设备树/工具时：先核对目标平台 Pin Definitions/设备树中与「查看系统/CPU 温度」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「查看系统/CPU 温度」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：工具链命令 / r01-linux-tools-toolchain-002](./r01-linux-tools-toolchain-002.md)

---

**上一篇**：[Linux pinmux/设备树/工具工具链命令速查表：RK 烧录（rkdeveloptool](./r01-linux-tools-toolchain-007.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[Linux pinmux/设备树/工具模块接线速查表：SG90/MG996R 舵机（Raspb](./r01-linux-tools-wiring-001.md)
