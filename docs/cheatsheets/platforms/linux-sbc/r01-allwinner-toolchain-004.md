---
title: "全志 H3/H6/A64/D1 工具链命令速查表：查找 GPIO 名（MangoPi MQ-R (D1)）"
description: "全志 H3/H6/A64/D1 工具链命令速查表：查找 GPIO 名；适用 MangoPi MQ-R (D1) 与 Armbian / Debian / Tina Linux (D1) / OpenWrt；libgpiod v2.x；sunxi-fel。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/工具链命令"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "工具链命令"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "全志 H3/H6/A64/D1 / MangoPi MQ-R (D1) / Armbian / Debian / Tina Linux (D1) / OpenWrt；libgpiod v2.x；sunxi-fel"
sources:
  - "Allwinner H3/H6/A64 User Manual & Datasheet（GPIO / pinctrl / CCU）"
  - "Allwinner D1 User Manual（RISC-V，GPIO / pinctrl / 外设）"
  - "Linux kernel sunxi-pinctrl & Allwinner devicetree bindings"
  - "全志 H3/H6/A64/D1 官方 SDK/工具链文档与 CLI --help（2026-12 核验）"
---

# 全志 H3/H6/A64/D1 工具链命令速查表：查找 GPIO 名（MangoPi MQ-R (D1)）

> **适用型号/版本**：全志 H3/H6/A64/D1（代表型号：MangoPi MQ-R (D1)）｜ **SDK/工具链**：Armbian / Debian / Tina Linux (D1) / OpenWrt；libgpiod v2.x；sunxi-fel ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：MangoPi MQ-R (D1)（全志 H3/H6/A64/D1）
- 芯片/内核：Cortex-A7 (H3/A64) / A53 (H6) / RISC-V XuanTie C906 (D1)
- 存储/SDK 版本：512 MB–4 GB DDR3/LPDDR3；microSD / eMMC / SPI NOR 启动；Armbian / Debian / Tina Linux (D1) / OpenWrt；libgpiod v2.x；sunxi-fel
- 文档版本：Allwinner H3/H6/A64 User Manual & Datasheet（GPIO / pinctrl / CCU）
- 表型/平台组：工具链命令（linux-sbc）
- 核验日期：2026-12-16

## 12 个核心要点

1. **查找 GPIO 名**：命令 `gpiofind GPIO17`；适用/版本：libgpiod v2.x；说明：按 line name 查找 chip/offset；设备树未命名则查 `gpioinfo`。
2. **树莓派配置/overlay** — 执行 `cat /boot/firmware/config.txt && dtoverlay -h pwm`（Raspberry Pi OS Bookworm+）；操作要点：旧系统路径 /boot/config.txt；overlay 名称/参数；备份配置；执行前确认端口/目标/权限与环境变量。
3. **串口交互**：`minicom -D /dev/ttyUSB0 -b 115200`；版本边界：minicom 2.9 / picocom 3.1；备注：USB-TTL 设备节点；退出 Ctrl+A Ctrl+Q（minicom）/Ctrl+A Ctrl+X（picocom）；失败时先看首个 error/日志，不要反复盲目重试。
4. **PWM 配置**：命令 `echo 0 > /sys/class/pwm/pwmchip0/export && echo 1000000 > /sys/class/pwm/pwmchip0/pwm0/period && echo 500000 > .../duty_cycle && echo 1 > .../enable`；适用/版本：Linux sysfs PWM；说明：period 单位 ns；duty≤period；overlay/pinctrl 需先配置；Pi 5 差异。
5. **I2C 读写** — 执行 `i2cget -y 1 0x3c 0x00 && i2cset -y 1 0x3c 0x00 0xAE`（i2c-tools 4.3）；操作要点：寄存器地址/值；写后验证；eeprom 等页写；Remote I/O error 排查；执行前确认端口/目标/权限与环境变量。
6. **串口配置/监控**：`stty -F /dev/ttyS0 115200 cs8 -cstopb -parenb raw -echo && cat /dev/ttyS0`；版本边界：termios / coreutils；备注：释放 console；TX/RX 交叉/GND；权限 dialout；3.3V TTL；失败时先看首个 error/日志，不要反复盲目重试。
7. **读取 GPIO**：命令 `gpioget gpiochip0 17`；适用/版本：libgpiod v2.x（较新语法）；说明：旧版 libgpiod v1 语法为 `gpioget gpiochip0 17` 类似，v2 需 `gpioget -c gpiochip0 17`；先 `gpioget --version`。
8. **按树莓派启用 I2C/SPI** — 执行 `sudo raspi-config nonint do_i2c 0 && sudo raspi-config nonint do_spi 0 && sudo reboot`（raspi-config（Raspberry Pi OS））；操作要点：也可手改 /boot/firmware/config.txt：dtparam=i2c_arm=on/spi=on；重启生效；执行前确认端口/目标/权限与环境变量。
9. **CAN 总线上线**：`sudo ip link set can0 up type can bitrate 500000 && candump can0`；版本边界：can-utils 2023.03；备注：需 CAN 控制器驱动/overlay（如 MCP2515）；120Ω 终端；bus-off 排查；失败时先看首个 error/日志，不要反复盲目重试。
10. **系统服务**：命令 `sudo systemctl daemon-reload && sudo systemctl enable --now myservice`；适用/版本：systemd 255；说明：unit 文件路径/环境/用户/重启策略；`journalctl -u myservice -f` 查日志。
11. **I2C 扫描** — 执行 `i2cdetect -y 1`（i2c-tools 4.3）；操作要点：需安装 i2c-tools；确认 overlay/设备树已启用 I2C；地址 0x3C 等；权限 i2c 组；执行前确认端口/目标/权限与环境变量。
12. **树莓派供电/降频状态**：`vcgencmd get_throttled && vcgencmd measure_volts`；版本边界：Raspberry Pi OS；备注：get_throttled 非 0 表示欠压/过热/降频；换足额电源/线缆/散热；失败时先看首个 error/日志，不要反复盲目重试。

## 对照表

| 任务 | 命令 | 适用版本 | 备注/边界 |
| --- | --- | --- | --- |
| 查找 GPIO 名 | gpiofind GPIO17 | libgpiod v2.x | 按 line name 查找 chip/offset；设备树未命名则查 'gpioinfo' |
| 树莓派配置/overlay | cat /boot/firmware/config.txt && dtoverlay -h pwm | Raspberry Pi OS Bookworm+ | 旧系统路径 /boot/config.txt；overlay 名称/参数；备份配置 |
| 串口交互 | minicom -D /dev/ttyUSB0 -b 115200 | minicom 2.9 / picocom 3.1 | USB-TTL 设备节点；退出 Ctrl+A Ctrl+Q（minicom）/Ctrl+A Ctrl+X（picocom） |
| PWM 配置 | echo 0 > /sys/class/pwm/pwmchip0/export && echo 1000000 > /sys/class/pwm/pwmchip0/pwm0/period && echo 500000 > .../duty_cycle && echo 1 > .../enable | Linux sysfs PWM | period 单位 ns；duty≤period；overlay/pinctrl 需先配置；Pi 5 差异 |
| I2C 读写 | i2cget -y 1 0x3c 0x00 && i2cset -y 1 0x3c 0x00 0xAE | i2c-tools 4.3 | 寄存器地址/值；写后验证；eeprom 等页写；Remote I/O error 排查 |
| 串口配置/监控 | stty -F /dev/ttyS0 115200 cs8 -cstopb -parenb raw -echo && cat /dev/ttyS0 | termios / coreutils | 释放 console；TX/RX 交叉/GND；权限 dialout；3.3V TTL |

## 命令 / 代码片段

```bash
# 全志 H3/H6/A64/D1 常用命令片段（按本表顺序执行）
# 查找 GPIO 名 | libgpiod v2.x
gpiofind GPIO17
# 树莓派配置/overlay | Raspberry Pi OS Bookworm+
cat /boot/firmware/config.txt && dtoverlay -h pwm
# 串口交互 | minicom 2.9 / picocom 3.1
minicom -D /dev/ttyUSB0 -b 115200
# PWM 配置 | Linux sysfs PWM
echo 0 > /sys/class/pwm/pwmchip0/export && echo 1000000 > /sys/class/pwm/pwmchip0/pwm0/period && echo 500000 > .../duty_cycle && echo 1 > .../enable
# I2C 读写 | i2c-tools 4.3
i2cget -y 1 0x3c 0x00 && i2cset -y 1 0x3c 0x00 0xAE
```

## 使用与核验建议

把本表当作全志 H3/H6/A64/D1 的「查找 GPIO 名」检查单：硬件上先查 MangoPi MQ-R (D1) 的引脚复用/电平与去耦，软件上再核对时钟、初始化顺序与错误处理，最后用逻辑分析仪或示波器复测。

## 易错点与边界条件

- 易错点：按 line name 查找 chip/offset；设备树未命名则查 `gpioinfo`。
- 边界条件：旧系统路径 /boot/config.txt；overlay 名称/参数；备份配置。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以全志 H3/H6/A64/D1 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 RK3568/RK3566/RK3588 迁到全志 H3/H6/A64/D1 时：先核对目标平台 Pin Definitions/设备树中与「查找 GPIO 名」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「查找 GPIO 名」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：工具链命令 / r01-allwinner-toolchain-010](./r01-allwinner-toolchain-010.md)

---

**上一篇**：[全志 H3/H6/A64/D1 工具链命令速查表：树莓派配置/overlay（Pine64 A6](./r01-allwinner-toolchain-003.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[全志 H3/H6/A64/D1 工具链命令速查表：发送 CAN 帧（Allwinner D1](./r01-allwinner-toolchain-005.md)
