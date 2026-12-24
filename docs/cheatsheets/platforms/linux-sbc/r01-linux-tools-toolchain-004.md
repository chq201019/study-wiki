---
title: "Linux pinmux/设备树/工具工具链命令速查表：设备树编译部署（BeagleBone Black）"
description: "Linux pinmux/设备树/工具工具链命令速查表：设备树编译部署；适用 BeagleBone Black 与 libgpiod v2.x / gpiozero / i2c-tools / spidev / can-utils / dtc 1.7.x。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/工具链命令"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "工具链命令"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "Linux pinmux/设备树/工具 / BeagleBone Black / libgpiod v2.x / gpiozero / i2c-tools / spidev / can-utils / dtc 1.7.x"
sources:
  - "Linux kernel Documentation: gpio, pinctrl, devicetree, i2c, spi, serial（2026-12 核验）"
  - "Raspberry Pi / Rockchip / Allwinner / BeagleBone / Jetson 官方文档（2026-12 核验）"
  - "libgpiod v2.x Documentation & man pages (gpioinfo/gpioget/gpioset)"
  - "Linux pinmux/设备树/工具 官方 SDK/工具链文档与 CLI --help（2026-12 核验）"
---

# Linux pinmux/设备树/工具工具链命令速查表：设备树编译部署（BeagleBone Black）

> **适用型号/版本**：Linux pinmux/设备树/工具（代表型号：BeagleBone Black）｜ **SDK/工具链**：libgpiod v2.x / gpiozero / i2c-tools / spidev / can-utils / dtc 1.7.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：BeagleBone Black（Linux pinmux/设备树/工具）
- 芯片/内核：ARM64/ARM32/RISC-V Linux 单板机（统一 libgpiod/设备树生态）
- 存储/SDK 版本：1–16 GB RAM；rootfs 在 microSD/eMMC/NVMe；libgpiod v2.x / gpiozero / i2c-tools / spidev / can-utils / dtc 1.7.x
- 文档版本：Linux kernel Documentation: gpio, pinctrl, devicetree, i2c, spi, serial（2026-12 核验）
- 表型/平台组：工具链命令（linux-sbc）
- 核验日期：2026-12-16

## 12 个核心要点

1. **设备树编译部署**：命令 `cpp -nostdinc -I include -undef -x assembler-with-cpp board.dts | dtc -I dts -O dtb -o board.dtb - && sudo cp board.dtb /boot/`；适用/版本：dtc 1.7.x / cpp；说明：需内核头/绑定；备份原 dtb；不同板卡路径不同；重启验证。
2. **全志 FEL 工具** — 执行 `sunxi-fel info && sunxi-fel -v spl spl.bin && sunxi-fel uboot u-boot-sunxi-with-spl.bin`（sunxi-tools 1.4）；操作要点：FEL 模式按键/上电时序；USB OTG 连接与权限；D1 工具链不同；执行前确认端口/目标/权限与环境变量。
3. **模块编译加载**：`make -C /lib/modules/$(uname -r)/build M=$PWD modules && sudo insmod mydrv.ko && dmesg | tail`；版本边界：Linux 内核头文件；备注：内核头文件需匹配运行内核；MODULE_LICENSE；insmod/rmmod；dmesg 查 probe；失败时先看首个 error/日志，不要反复盲目重试。
4. **USB/串口权限**：命令 `sudo usermod -aG dialout,i2c,spi,gpio $USER && newgrp dialout`；适用/版本：Linux；说明：重新登录生效；udev 规则；不要长期 root 运行应用。
5. **交叉编译** — 执行 `aarch64-linux-gnu-gcc --version && aarch64-linux-gnu-gcc -O2 app.c -o app`（gcc-aarch64-linux-gnu 13.x）；操作要点：目标架构（arm64/armhf/riscv64）；libc 版本匹配；静态/拷贝库；执行前确认端口/目标/权限与环境变量。
6. **查看系统/CPU 温度**：`uname -a && cat /proc/cpuinfo | head -30 && cat /sys/class/thermal/thermal_zone0/temp`；版本边界：Linux；备注：温度单位为毫摄氏度（如 45000=45°C）；树莓派可用 `vcgencmd measure_temp`；失败时先看首个 error/日志，不要反复盲目重试。
7. **I2C 总线检测**：命令 `i2cdetect -l && i2cdetect -y 1`；适用/版本：i2c-tools 4.3；说明：列出 adapter；总线号可能随内核/overlay 变化；不存在的设备显示 --。
8. **按树莓派启用 I2C/SPI** — 执行 `sudo raspi-config nonint do_i2c 0 && sudo raspi-config nonint do_spi 0 && sudo reboot`（raspi-config（Raspberry Pi OS））；操作要点：也可手改 /boot/firmware/config.txt：dtparam=i2c_arm=on/spi=on；重启生效；执行前确认端口/目标/权限与环境变量。
9. **树莓派供电/降频状态**：`vcgencmd get_throttled && vcgencmd measure_volts`；版本边界：Raspberry Pi OS；备注：get_throttled 非 0 表示欠压/过热/降频；换足额电源/线缆/散热；失败时先看首个 error/日志，不要反复盲目重试。
10. **libgpiod v2 请求线**：命令 `gpioget -c gpiochip0 17 && gpioset -c gpiochip0 17=1`；适用/版本：libgpiod v2.x；说明：v1 语法不同（gpioset gpiochip0 17=1）；用 --help 确认；权限 gpiogroup。
11. **读取 GPIO** — 执行 `gpioget gpiochip0 17`（libgpiod v2.x（较新语法））；操作要点：旧版 libgpiod v1 语法为 `gpioget gpiochip0 17` 类似，v2 需 `gpioget -c gpiochip0 17`；先 `gpioget --version`；执行前确认端口/目标/权限与环境变量。
12. **Linux 内核日志**：`dmesg -w`；版本边界：util-linux；备注：驱动 probe/引脚冲突/电源/USB 错误；Ctrl+C 退出；配合 `journalctl -k`；失败时先看首个 error/日志，不要反复盲目重试。

## 对照表

| 任务 | 命令 | 适用版本 | 备注/边界 |
| --- | --- | --- | --- |
| 设备树编译部署 | cpp -nostdinc -I include -undef -x assembler-with-cpp board.dts \| dtc -I dts -O dtb -o board.dtb - && sudo cp board.dtb /boot/ | dtc 1.7.x / cpp | 需内核头/绑定；备份原 dtb；不同板卡路径不同；重启验证 |
| 全志 FEL 工具 | sunxi-fel info && sunxi-fel -v spl spl.bin && sunxi-fel uboot u-boot-sunxi-with-spl.bin | sunxi-tools 1.4 | FEL 模式按键/上电时序；USB OTG 连接与权限；D1 工具链不同 |
| 模块编译加载 | make -C /lib/modules/\$(uname -r)/build M=\$PWD modules && sudo insmod mydrv.ko && dmesg \| tail | Linux 内核头文件 | 内核头文件需匹配运行内核；MODULE_LICENSE；insmod/rmmod；dmesg 查 probe |
| USB/串口权限 | sudo usermod -aG dialout,i2c,spi,gpio \$USER && newgrp dialout | Linux | 重新登录生效；udev 规则；不要长期 root 运行应用 |
| 交叉编译 | aarch64-linux-gnu-gcc --version && aarch64-linux-gnu-gcc -O2 app.c -o app | gcc-aarch64-linux-gnu 13.x | 目标架构（arm64/armhf/riscv64）；libc 版本匹配；静态/拷贝库 |
| 查看系统/CPU 温度 | uname -a && cat /proc/cpuinfo \| head -30 && cat /sys/class/thermal/thermal_zone0/temp | Linux | 温度单位为毫摄氏度（如 45000=45°C）；树莓派可用 'vcgencmd measure_temp' |

## 命令 / 代码片段

```bash
# Linux pinmux/设备树/工具 常用命令片段（按本表顺序执行）
# 设备树编译部署 | dtc 1.7.x / cpp
cpp -nostdinc -I include -undef -x assembler-with-cpp board.dts | dtc -I dts -O dtb -o board.dtb - && sudo cp board.dtb /boot/
# 全志 FEL 工具 | sunxi-tools 1.4
sunxi-fel info && sunxi-fel -v spl spl.bin && sunxi-fel uboot u-boot-sunxi-with-spl.bin
# 模块编译加载 | Linux 内核头文件
make -C /lib/modules/$(uname -r)/build M=$PWD modules && sudo insmod mydrv.ko && dmesg | tail
# USB/串口权限 | Linux
sudo usermod -aG dialout,i2c,spi,gpio $USER && newgrp dialout
# 交叉编译 | gcc-aarch64-linux-gnu 13.x
aarch64-linux-gnu-gcc --version && aarch64-linux-gnu-gcc -O2 app.c -o app
```

## 使用与核验建议

本页聚焦 Linux pinmux/设备树/工具的「设备树编译部署」：设计/调试阶段先核对数据手册对应章节与板卡原理图，保留 BeagleBone Black 的调试与恢复入口；量产前对电气边界、错误码与命令版本做二次复核。

## 易错点与边界条件

- 易错点：需内核头/绑定；备份原 dtb；不同板卡路径不同；重启验证。
- 边界条件：FEL 模式按键/上电时序；USB OTG 连接与权限；D1 工具链不同。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 Linux pinmux/设备树/工具对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 RK3568/RK3566/RK3588 迁到全志 H3/H6/A64/D1 时：先核对目标平台 Pin Definitions/设备树中与「设备树编译部署」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「设备树编译部署」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：工具链命令 / r01-linux-tools-toolchain-001](./r01-linux-tools-toolchain-001.md)

---

**上一篇**：[Linux pinmux/设备树/工具工具链命令速查表：按树莓派启用 I2C/SPI（Oran](./r01-linux-tools-toolchain-003.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[Linux pinmux/设备树/工具工具链命令速查表：Jetson 引脚配置（Jetson](./r01-linux-tools-toolchain-005.md)
