---
title: "Linux pinmux/设备树/工具工具链命令速查表：RK 烧录（rkdeveloptool）（Radxa Rock 3A (RK3568)）"
description: "Linux pinmux/设备树/工具工具链命令速查表：RK 烧录（rkdeveloptool）；适用 Radxa Rock 3A (RK3568) 与 libgpiod v2.x / gpiozero / i2c-tools / spidev / can-utils / dtc 1.7.x。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/工具链命令"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "工具链命令"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "Linux pinmux/设备树/工具 / Radxa Rock 3A (RK3568) / libgpiod v2.x / gpiozero / i2c-tools / spidev / can-utils / dtc 1.7.x"
sources:
  - "Linux kernel Documentation: gpio, pinctrl, devicetree, i2c, spi, serial（2026-12 核验）"
  - "Raspberry Pi / Rockchip / Allwinner / BeagleBone / Jetson 官方文档（2026-12 核验）"
  - "libgpiod v2.x Documentation & man pages (gpioinfo/gpioget/gpioset)"
  - "Linux pinmux/设备树/工具 官方 SDK/工具链文档与 CLI --help（2026-12 核验）"
---

# Linux pinmux/设备树/工具工具链命令速查表：RK 烧录（rkdeveloptool）（Radxa Rock 3A (RK3568)）

> **适用型号/版本**：Linux pinmux/设备树/工具（代表型号：Radxa Rock 3A (RK3568)）｜ **SDK/工具链**：libgpiod v2.x / gpiozero / i2c-tools / spidev / can-utils / dtc 1.7.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：Radxa Rock 3A (RK3568)（Linux pinmux/设备树/工具）
- 芯片/内核：ARM64/ARM32/RISC-V Linux 单板机（统一 libgpiod/设备树生态）
- 存储/SDK 版本：1–16 GB RAM；rootfs 在 microSD/eMMC/NVMe；libgpiod v2.x / gpiozero / i2c-tools / spidev / can-utils / dtc 1.7.x
- 文档版本：Linux kernel Documentation: gpio, pinctrl, devicetree, i2c, spi, serial（2026-12 核验）
- 表型/平台组：工具链命令（linux-sbc）
- 核验日期：2026-12-16

## 12 个核心要点

1. **RK 烧录（rkdeveloptool）**：命令 `rkdeveloptool ld && rkdeveloptool list && rkdeveloptool wl 0x0 image.img && rkdeveloptool rd`；适用/版本：rkdeveloptool 1.3；说明：Maskrom 模式进入方式按板卡；USB 权限/驱动；Loader/镜像与 DDR 匹配。
2. **PWM 配置** — 执行 `echo 0 > /sys/class/pwm/pwmchip0/export && echo 1000000 > /sys/class/pwm/pwmchip0/pwm0/period && echo 500000 > .../duty_cycle && echo 1 > .../enable`（Linux sysfs PWM）；操作要点：period 单位 ns；duty≤period；overlay/pinctrl 需先配置；Pi 5 差异；执行前确认端口/目标/权限与环境变量。
3. **BeagleBone pinmux**：`sudo config-pin -q P9.12 && sudo config-pin P9.12 gpio`；版本边界：beaglebone-universal-io；备注：P9/P8 引脚复用；gpio 编号公式；安装 universal-io；与 capemgr 冲突；失败时先看首个 error/日志，不要反复盲目重试。
4. **I2C 读写**：命令 `i2cget -y 1 0x3c 0x00 && i2cset -y 1 0x3c 0x00 0xAE`；适用/版本：i2c-tools 4.3；说明：寄存器地址/值；写后验证；eeprom 等页写；Remote I/O error 排查。
5. **读取 GPIO** — 执行 `gpioget gpiochip0 17`（libgpiod v2.x（较新语法））；操作要点：旧版 libgpiod v1 语法为 `gpioget gpiochip0 17` 类似，v2 需 `gpioget -c gpiochip0 17`；先 `gpioget --version`；执行前确认端口/目标/权限与环境变量。
6. **USB/串口权限**：`sudo usermod -aG dialout,i2c,spi,gpio $USER && newgrp dialout`；版本边界：Linux；备注：重新登录生效；udev 规则；不要长期 root 运行应用；失败时先看首个 error/日志，不要反复盲目重试。
7. **I2C 扫描**：命令 `i2cdetect -y 1`；适用/版本：i2c-tools 4.3；说明：需安装 i2c-tools；确认 overlay/设备树已启用 I2C；地址 0x3C 等；权限 i2c 组。
8. **树莓派启动/固件更新** — 执行 `sudo rpi-eeprom-update && sudo apt update && sudo apt full-upgrade`（Raspberry Pi OS）；操作要点：Pi 4/5 EEPROM 与 bootloader；Pi 5 引导链不同；更新前备份/确保供电；执行前确认端口/目标/权限与环境变量。
9. **串口交互**：`minicom -D /dev/ttyUSB0 -b 115200`；版本边界：minicom 2.9 / picocom 3.1；备注：USB-TTL 设备节点；退出 Ctrl+A Ctrl+Q（minicom）/Ctrl+A Ctrl+X（picocom）；失败时先看首个 error/日志，不要反复盲目重试。
10. **树莓派配置/overlay**：命令 `cat /boot/firmware/config.txt && dtoverlay -h pwm`；适用/版本：Raspberry Pi OS Bookworm+；说明：旧系统路径 /boot/config.txt；overlay 名称/参数；备份配置。
11. **串口配置/监控** — 执行 `stty -F /dev/ttyS0 115200 cs8 -cstopb -parenb raw -echo && cat /dev/ttyS0`（termios / coreutils）；操作要点：释放 console；TX/RX 交叉/GND；权限 dialout；3.3V TTL；执行前确认端口/目标/权限与环境变量。
12. **设备树反编译**：`dtc -I dtb -O dts /boot/firmware/overlays/my.dtbo -o my.dts`；版本边界：dtc 1.7.x；备注：检查 overlay/引脚复用/GPIO 极性；修改后重新编译部署并重启；失败时先看首个 error/日志，不要反复盲目重试。

## 对照表

| 任务 | 命令 | 适用版本 | 备注/边界 |
| --- | --- | --- | --- |
| RK 烧录（rkdeveloptool） | rkdeveloptool ld && rkdeveloptool list && rkdeveloptool wl 0x0 image.img && rkdeveloptool rd | rkdeveloptool 1.3 | Maskrom 模式进入方式按板卡；USB 权限/驱动；Loader/镜像与 DDR 匹配 |
| PWM 配置 | echo 0 > /sys/class/pwm/pwmchip0/export && echo 1000000 > /sys/class/pwm/pwmchip0/pwm0/period && echo 500000 > .../duty_cycle && echo 1 > .../enable | Linux sysfs PWM | period 单位 ns；duty≤period；overlay/pinctrl 需先配置；Pi 5 差异 |
| BeagleBone pinmux | sudo config-pin -q P9.12 && sudo config-pin P9.12 gpio | beaglebone-universal-io | P9/P8 引脚复用；gpio 编号公式；安装 universal-io；与 capemgr 冲突 |
| I2C 读写 | i2cget -y 1 0x3c 0x00 && i2cset -y 1 0x3c 0x00 0xAE | i2c-tools 4.3 | 寄存器地址/值；写后验证；eeprom 等页写；Remote I/O error 排查 |
| 读取 GPIO | gpioget gpiochip0 17 | libgpiod v2.x（较新语法） | 旧版 libgpiod v1 语法为 'gpioget gpiochip0 17' 类似，v2 需 'gpioget -c gpiochip0 17'；先 'gpioget --version' |
| USB/串口权限 | sudo usermod -aG dialout,i2c,spi,gpio \$USER && newgrp dialout | Linux | 重新登录生效；udev 规则；不要长期 root 运行应用 |

## 命令 / 代码片段

```bash
# Linux pinmux/设备树/工具 常用命令片段（按本表顺序执行）
# RK 烧录（rkdeveloptool） | rkdeveloptool 1.3
rkdeveloptool ld && rkdeveloptool list && rkdeveloptool wl 0x0 image.img && rkdeveloptool rd
# PWM 配置 | Linux sysfs PWM
echo 0 > /sys/class/pwm/pwmchip0/export && echo 1000000 > /sys/class/pwm/pwmchip0/pwm0/period && echo 500000 > .../duty_cycle && echo 1 > .../enable
# BeagleBone pinmux | beaglebone-universal-io
sudo config-pin -q P9.12 && sudo config-pin P9.12 gpio
# I2C 读写 | i2c-tools 4.3
i2cget -y 1 0x3c 0x00 && i2cset -y 1 0x3c 0x00 0xAE
# 读取 GPIO | libgpiod v2.x（较新语法）
gpioget gpiochip0 17
```

## 使用与核验建议

阅读顺序建议：先看 12 个核心要点建立 Linux pinmux/设备树/工具「RK 烧录（rkdeveloptool）」边界，再查对照表定位引脚/寄存器/命令，最后按命令片段在 Radxa Rock 3A (RK3568) 上小步验证并记录版本与日期。

## 易错点与边界条件

- 易错点：Maskrom 模式进入方式按板卡；USB 权限/驱动；Loader/镜像与 DDR 匹配。
- 边界条件：period 单位 ns；duty≤period；overlay/pinctrl 需先配置；Pi 5 差异。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 Linux pinmux/设备树/工具对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 迁到 Linux pinmux/设备树/工具时：先核对目标平台 Pin Definitions/设备树中与「RK 烧录（rkdeveloptool）」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「RK 烧录（rkdeveloptool）」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：工具链命令 / r01-linux-tools-toolchain-008](./r01-linux-tools-toolchain-008.md)

---

**上一篇**：[Linux pinmux/设备树/工具工具链命令速查表：设置 GPIO 输出（Raspberr](./r01-linux-tools-toolchain-006.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[Linux pinmux/设备树/工具工具链命令速查表：查看系统/CPU 温度（Orange](./r01-linux-tools-toolchain-008.md)
