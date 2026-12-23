---
title: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 工具链命令速查表：读取 GPIO（LicheeRV Dock (D1)）"
description: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 工具链命令速查表：读取 GPIO；适用 LicheeRV Dock (D1) 与 Debian / Ubuntu / Armbian / JetPack 6.x；libgpiod v2.x；config-pin / Jetson.GPIO。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/工具链命令"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "工具链命令"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson / LicheeRV Dock (D1) / Debian / Ubuntu / Armbian / JetPack 6.x；libgpiod v2.x；config-pin / Jetson.GPIO"
sources:
  - "BeagleBone Black System Reference Manual Rev C（P8/P9 header & pinmux）"
  - "NVIDIA Jetson Linux Developer Guide & Jetson Orin Nano Carrier Board Spec（2026-12 核验）"
  - "LicheeRV Dock / NanoPi / Orange Pi Hardware Documentation（2026-12 核验）"
  - "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 官方 SDK/工具链文档与 CLI --help（2026-12 核验）"
---

# BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 工具链命令速查表：读取 GPIO（LicheeRV Dock (D1)）

> **适用型号/版本**：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson（代表型号：LicheeRV Dock (D1)）｜ **SDK/工具链**：Debian / Ubuntu / Armbian / JetPack 6.x；libgpiod v2.x；config-pin / Jetson.GPIO ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：LicheeRV Dock (D1)（BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson）
- 芯片/内核：Cortex-A7/A53/A55/A76/A78 + RISC-V（按板卡）
- 存储/SDK 版本：512 MB–16 GB LPDDR/DDR；microSD / eMMC / NVMe 启动；Debian / Ubuntu / Armbian / JetPack 6.x；libgpiod v2.x；config-pin / Jetson.GPIO
- 文档版本：BeagleBone Black System Reference Manual Rev C（P8/P9 header & pinmux）
- 表型/平台组：工具链命令（linux-sbc）
- 核验日期：2026-12-16

## 12 个核心要点

1. **读取 GPIO**：命令 `gpioget gpiochip0 17`；适用/版本：libgpiod v2.x（较新语法）；说明：旧版 libgpiod v1 语法为 `gpioget gpiochip0 17` 类似，v2 需 `gpioget -c gpiochip0 17`；先 `gpioget --version`。
2. **按树莓派启用 I2C/SPI** — 执行 `sudo raspi-config nonint do_i2c 0 && sudo raspi-config nonint do_spi 0 && sudo reboot`（raspi-config（Raspberry Pi OS））；操作要点：也可手改 /boot/firmware/config.txt：dtparam=i2c_arm=on/spi=on；重启生效；执行前确认端口/目标/权限与环境变量。
3. **查看系统/CPU 温度**：`uname -a && cat /proc/cpuinfo | head -30 && cat /sys/class/thermal/thermal_zone0/temp`；版本边界：Linux；备注：温度单位为毫摄氏度（如 45000=45°C）；树莓派可用 `vcgencmd measure_temp`；失败时先看首个 error/日志，不要反复盲目重试。
4. **交叉编译**：命令 `aarch64-linux-gnu-gcc --version && aarch64-linux-gnu-gcc -O2 app.c -o app`；适用/版本：gcc-aarch64-linux-gnu 13.x；说明：目标架构（arm64/armhf/riscv64）；libc 版本匹配；静态/拷贝库。
5. **设置 GPIO 输出** — 执行 `gpioset gpiochip0 17=1`（libgpiod v2.x）；操作要点：v2 语法可能为 `gpioset -c gpiochip0 17=1`；输出高阻/上下拉用 `-b pull-up` 等选项按版本；执行前确认端口/目标/权限与环境变量。
6. **查找 GPIO 名**：`gpiofind GPIO17`；版本边界：libgpiod v2.x；备注：按 line name 查找 chip/offset；设备树未命名则查 `gpioinfo`；失败时先看首个 error/日志，不要反复盲目重试。
7. **SPI 配置查看**：命令 `ls /dev/spidev* && dmesg | grep -i spi`；适用/版本：Linux；说明：设备树 spidev 节点/CS；驱动 probe 日志；权限 spi 组。
8. **Linux 内核日志** — 执行 `dmesg -w`（util-linux）；操作要点：驱动 probe/引脚冲突/电源/USB 错误；Ctrl+C 退出；配合 `journalctl -k`；执行前确认端口/目标/权限与环境变量。
9. **发送 CAN 帧**：`cansend can0 123#1122334455667788`；版本边界：can-utils 2023.03；备注：标准帧/扩展帧格式；`candump -L can0` 记录；波特率/终端；失败时先看首个 error/日志，不要反复盲目重试。
10. **串口配置/监控**：命令 `stty -F /dev/ttyS0 115200 cs8 -cstopb -parenb raw -echo && cat /dev/ttyS0`；适用/版本：termios / coreutils；说明：释放 console；TX/RX 交叉/GND；权限 dialout；3.3V TTL。
11. **RK 烧录（rkdeveloptool）** — 执行 `rkdeveloptool ld && rkdeveloptool list && rkdeveloptool wl 0x0 image.img && rkdeveloptool rd`（rkdeveloptool 1.3）；操作要点：Maskrom 模式进入方式按板卡；USB 权限/驱动；Loader/镜像与 DDR 匹配；执行前确认端口/目标/权限与环境变量。
12. **设备树反编译**：`dtc -I dtb -O dts /boot/firmware/overlays/my.dtbo -o my.dts`；版本边界：dtc 1.7.x；备注：检查 overlay/引脚复用/GPIO 极性；修改后重新编译部署并重启；失败时先看首个 error/日志，不要反复盲目重试。

## 对照表

| 任务 | 命令 | 适用版本 | 备注/边界 |
| --- | --- | --- | --- |
| 读取 GPIO | gpioget gpiochip0 17 | libgpiod v2.x（较新语法） | 旧版 libgpiod v1 语法为 'gpioget gpiochip0 17' 类似，v2 需 'gpioget -c gpiochip0 17'；先 'gpioget --version' |
| 按树莓派启用 I2C/SPI | sudo raspi-config nonint do_i2c 0 && sudo raspi-config nonint do_spi 0 && sudo reboot | raspi-config（Raspberry Pi OS） | 也可手改 /boot/firmware/config.txt：dtparam=i2c_arm=on/spi=on；重启生效 |
| 查看系统/CPU 温度 | uname -a && cat /proc/cpuinfo \| head -30 && cat /sys/class/thermal/thermal_zone0/temp | Linux | 温度单位为毫摄氏度（如 45000=45°C）；树莓派可用 'vcgencmd measure_temp' |
| 交叉编译 | aarch64-linux-gnu-gcc --version && aarch64-linux-gnu-gcc -O2 app.c -o app | gcc-aarch64-linux-gnu 13.x | 目标架构（arm64/armhf/riscv64）；libc 版本匹配；静态/拷贝库 |
| 设置 GPIO 输出 | gpioset gpiochip0 17=1 | libgpiod v2.x | v2 语法可能为 'gpioset -c gpiochip0 17=1'；输出高阻/上下拉用 '-b pull-up' 等选项按版本 |
| 查找 GPIO 名 | gpiofind GPIO17 | libgpiod v2.x | 按 line name 查找 chip/offset；设备树未命名则查 'gpioinfo' |

## 命令 / 代码片段

```bash
# BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 常用命令片段（按本表顺序执行）
# 读取 GPIO | libgpiod v2.x（较新语法）
gpioget gpiochip0 17
# 按树莓派启用 I2C/SPI | raspi-config（Raspberry Pi OS）
sudo raspi-config nonint do_i2c 0 && sudo raspi-config nonint do_spi 0 && sudo reboot
# 查看系统/CPU 温度 | Linux
uname -a && cat /proc/cpuinfo | head -30 && cat /sys/class/thermal/thermal_zone0/temp
# 交叉编译 | gcc-aarch64-linux-gnu 13.x
aarch64-linux-gnu-gcc --version && aarch64-linux-gnu-gcc -O2 app.c -o app
# 设置 GPIO 输出 | libgpiod v2.x
gpioset gpiochip0 17=1
```

## 使用与核验建议

阅读顺序建议：先看 12 个核心要点建立 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson「读取 GPIO」边界，再查对照表定位引脚/寄存器/命令，最后按命令片段在 LicheeRV Dock (D1) 上小步验证并记录版本与日期。

## 易错点与边界条件

- 易错点：旧版 libgpiod v1 语法为 `gpioget gpiochip0 17` 类似，v2 需 `gpioget -c gpiochip0 17`；先 `gpioget --version`。
- 边界条件：也可手改 /boot/firmware/config.txt：dtparam=i2c_arm=on/spi=on；重启生效。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 迁到 Linux pinmux/设备树/工具时：先核对目标平台 Pin Definitions/设备树中与「读取 GPIO」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「读取 GPIO」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

## 来源与口径

- BeagleBone Black System Reference Manual Rev C（P8/P9 header & pinmux）
- NVIDIA Jetson Linux Developer Guide & Jetson Orin Nano Carrier Board Spec（2026-12 核验）
- LicheeRV Dock / NanoPi / Orange Pi Hardware Documentation（2026-12 核验）
- BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 官方 SDK/工具链文档与 CLI --help（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：工具链命令 / r01-other-sbc-toolchain-001](./r01-other-sbc-toolchain-001.md)

---

**上一篇**：[BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 工具链命令](./r01-other-sbc-toolchain-013.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 工具链命令](./r01-other-sbc-toolchain-015.md)
