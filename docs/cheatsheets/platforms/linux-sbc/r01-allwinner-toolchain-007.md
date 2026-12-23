---
title: "全志 H3/H6/A64/D1 工具链命令速查表：全志 FEL 工具（Orange Pi 3 LTS (H6)）"
description: "全志 H3/H6/A64/D1 工具链命令速查表：全志 FEL 工具；适用 Orange Pi 3 LTS (H6) 与 Armbian / Debian / Tina Linux (D1) / OpenWrt；libgpiod v2.x；sunxi-fel。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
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

# 全志 H3/H6/A64/D1 工具链命令速查表：全志 FEL 工具（Orange Pi 3 LTS (H6)）

> **适用型号/版本**：全志 H3/H6/A64/D1（代表型号：Orange Pi 3 LTS (H6)）｜ **SDK/工具链**：Armbian / Debian / Tina Linux (D1) / OpenWrt；libgpiod v2.x；sunxi-fel ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：Orange Pi 3 LTS (H6)（全志 H3/H6/A64/D1）
- 芯片/内核：Cortex-A7 (H3/A64) / A53 (H6) / RISC-V XuanTie C906 (D1)
- 存储/SDK 版本：512 MB–4 GB DDR3/LPDDR3；microSD / eMMC / SPI NOR 启动；Armbian / Debian / Tina Linux (D1) / OpenWrt；libgpiod v2.x；sunxi-fel
- 文档版本：Allwinner H3/H6/A64 User Manual & Datasheet（GPIO / pinctrl / CCU）
- 表型/平台组：工具链命令（linux-sbc）
- 核验日期：2026-12-16

## 12 个核心要点

1. **全志 FEL 工具**：命令 `sunxi-fel info && sunxi-fel -v spl spl.bin && sunxi-fel uboot u-boot-sunxi-with-spl.bin`；适用/版本：sunxi-tools 1.4；说明：FEL 模式按键/上电时序；USB OTG 连接与权限；D1 工具链不同。
2. **GPIO 总览** — 执行 `gpiodetect && gpioinfo`（libgpiod v2.x）；操作要点：查看 gpiochip 名称/每行 offset/名称/占用/方向；Pi 5 与 Pi 4 chip 名不同；执行前确认端口/目标/权限与环境变量。
3. **设置 GPIO 输出**：`gpioset gpiochip0 17=1`；版本边界：libgpiod v2.x；备注：v2 语法可能为 `gpioset -c gpiochip0 17=1`；输出高阻/上下拉用 `-b pull-up` 等选项按版本；失败时先看首个 error/日志，不要反复盲目重试。
4. **串口配置/监控**：命令 `stty -F /dev/ttyS0 115200 cs8 -cstopb -parenb raw -echo && cat /dev/ttyS0`；适用/版本：termios / coreutils；说明：释放 console；TX/RX 交叉/GND；权限 dialout；3.3V TTL。
5. **查找 GPIO 名** — 执行 `gpiofind GPIO17`（libgpiod v2.x）；操作要点：按 line name 查找 chip/offset；设备树未命名则查 `gpioinfo`；执行前确认端口/目标/权限与环境变量。
6. **I2C 读写**：`i2cget -y 1 0x3c 0x00 && i2cset -y 1 0x3c 0x00 0xAE`；版本边界：i2c-tools 4.3；备注：寄存器地址/值；写后验证；eeprom 等页写；Remote I/O error 排查；失败时先看首个 error/日志，不要反复盲目重试。
7. **SPI 配置查看**：命令 `ls /dev/spidev* && dmesg | grep -i spi`；适用/版本：Linux；说明：设备树 spidev 节点/CS；驱动 probe 日志；权限 spi 组。
8. **SPI 回环测试** — 执行 `spidev_test -D /dev/spidev0.0 -v -s 1000000`（spidev-test / linux-tools）；操作要点：MOSI 短接 MISO 测试收发；-s 速率；设备节点不存在查 overlay；执行前确认端口/目标/权限与环境变量。
9. **查看运行时设备树**：`ls /proc/device-tree/ && cat /proc/device-tree/model`；版本边界：Linux；备注：确认板卡 model/dtb 是否匹配；查看 gpio/pinctrl 节点 status；失败时先看首个 error/日志，不要反复盲目重试。
10. **I2C 传输（i2ctransfer）**：命令 `i2ctransfer -y 1 w1@0x3c 0x00 r2`；适用/版本：i2c-tools 4.3；说明：组合写读；避免 i2cget 的 SMBus 限制；总线/地址/上拉。
11. **USB/串口权限** — 执行 `sudo usermod -aG dialout,i2c,spi,gpio $USER && newgrp dialout`（Linux）；操作要点：重新登录生效；udev 规则；不要长期 root 运行应用；执行前确认端口/目标/权限与环境变量。
12. **查看系统/CPU 温度**：`uname -a && cat /proc/cpuinfo | head -30 && cat /sys/class/thermal/thermal_zone0/temp`；版本边界：Linux；备注：温度单位为毫摄氏度（如 45000=45°C）；树莓派可用 `vcgencmd measure_temp`；失败时先看首个 error/日志，不要反复盲目重试。

## 对照表

| 任务 | 命令 | 适用版本 | 备注/边界 |
| --- | --- | --- | --- |
| 全志 FEL 工具 | sunxi-fel info && sunxi-fel -v spl spl.bin && sunxi-fel uboot u-boot-sunxi-with-spl.bin | sunxi-tools 1.4 | FEL 模式按键/上电时序；USB OTG 连接与权限；D1 工具链不同 |
| GPIO 总览 | gpiodetect && gpioinfo | libgpiod v2.x | 查看 gpiochip 名称/每行 offset/名称/占用/方向；Pi 5 与 Pi 4 chip 名不同 |
| 设置 GPIO 输出 | gpioset gpiochip0 17=1 | libgpiod v2.x | v2 语法可能为 'gpioset -c gpiochip0 17=1'；输出高阻/上下拉用 '-b pull-up' 等选项按版本 |
| 串口配置/监控 | stty -F /dev/ttyS0 115200 cs8 -cstopb -parenb raw -echo && cat /dev/ttyS0 | termios / coreutils | 释放 console；TX/RX 交叉/GND；权限 dialout；3.3V TTL |
| 查找 GPIO 名 | gpiofind GPIO17 | libgpiod v2.x | 按 line name 查找 chip/offset；设备树未命名则查 'gpioinfo' |
| I2C 读写 | i2cget -y 1 0x3c 0x00 && i2cset -y 1 0x3c 0x00 0xAE | i2c-tools 4.3 | 寄存器地址/值；写后验证；eeprom 等页写；Remote I/O error 排查 |

## 命令 / 代码片段

```bash
# 全志 H3/H6/A64/D1 常用命令片段（按本表顺序执行）
# 全志 FEL 工具 | sunxi-tools 1.4
sunxi-fel info && sunxi-fel -v spl spl.bin && sunxi-fel uboot u-boot-sunxi-with-spl.bin
# GPIO 总览 | libgpiod v2.x
gpiodetect && gpioinfo
# 设置 GPIO 输出 | libgpiod v2.x
gpioset gpiochip0 17=1
# 串口配置/监控 | termios / coreutils
stty -F /dev/ttyS0 115200 cs8 -cstopb -parenb raw -echo && cat /dev/ttyS0
# 查找 GPIO 名 | libgpiod v2.x
gpiofind GPIO17
```

## 使用与核验建议

用于全志 H3/H6/A64/D1 项目评审时，可按「全志 FEL 工具」逐条对照本表：每条给出设计依据/测试记录/责任人，并确认 Orange Pi 3 LTS (H6) 的引脚占用、电平与 SDK 版本一致后再冻结方案。

## 易错点与边界条件

- 易错点：FEL 模式按键/上电时序；USB OTG 连接与权限；D1 工具链不同。
- 边界条件：查看 gpiochip 名称/每行 offset/名称/占用/方向；Pi 5 与 Pi 4 chip 名不同。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以全志 H3/H6/A64/D1 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从全志 H3/H6/A64/D1 迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 时：先核对目标平台 Pin Definitions/设备树中与「全志 FEL 工具」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「全志 FEL 工具」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：工具链命令 / r01-allwinner-toolchain-002](./r01-allwinner-toolchain-002.md)

---

**上一篇**：[全志 H3/H6/A64/D1 工具链命令速查表：PWM 配置（Orange Pi PC (H3](./r01-allwinner-toolchain-006.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[全志 H3/H6/A64/D1 工具链命令速查表：USB/串口权限（Pine64 A64-LTS](./r01-allwinner-toolchain-008.md)
