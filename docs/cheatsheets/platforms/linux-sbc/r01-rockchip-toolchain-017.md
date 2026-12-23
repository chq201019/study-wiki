---
title: "RK3568/RK3566/RK3588 工具链命令速查表：SSH/SCP 传输（Radxa Rock 3A (RK3568)）"
description: "RK3568/RK3566/RK3588 工具链命令速查表：SSH/SCP 传输；适用 Radxa Rock 3A (RK3568) 与 Debian 11/12 / Armbian / Rockchip Linux 5.10/6.1；libgpiod v2.x；rkdeveloptool。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/工具链命令"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "工具链命令"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "RK3568/RK3566/RK3588 / Radxa Rock 3A (RK3568) / Debian 11/12 / Armbian / Rockchip Linux 5.10/6.1；libgpiod v2.x；rkdeveloptool"
sources:
  - "Rockchip RK3568 Technical Reference Manual Part1/Part2（GPIO / IOMUX / PMU / 外设）"
  - "Rockchip RK3588 Technical Reference Manual（2026-12 核验版）"
  - "Rockchip Linux SDK Documentation: pinctrl, dts, rkdeveloptool"
  - "RK3568/RK3566/RK3588 官方 SDK/工具链文档与 CLI --help（2026-12 核验）"
---

# RK3568/RK3566/RK3588 工具链命令速查表：SSH/SCP 传输（Radxa Rock 3A (RK3568)）

> **适用型号/版本**：RK3568/RK3566/RK3588（代表型号：Radxa Rock 3A (RK3568)）｜ **SDK/工具链**：Debian 11/12 / Armbian / Rockchip Linux 5.10/6.1；libgpiod v2.x；rkdeveloptool ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：Radxa Rock 3A (RK3568)（RK3568/RK3566/RK3588）
- 芯片/内核：RK3568 4×Cortex-A55 2.0GHz；RK3588 4×A76 + 4×A55
- 存储/SDK 版本：2–16 GB LPDDR4/4X；eMMC / SPI NOR / microSD 启动；Debian 11/12 / Armbian / Rockchip Linux 5.10/6.1；libgpiod v2.x；rkdeveloptool
- 文档版本：Rockchip RK3568 Technical Reference Manual Part1/Part2（GPIO / IOMUX / PMU / 外设）
- 表型/平台组：工具链命令（linux-sbc）
- 核验日期：2026-12-16

## 12 个核心要点

1. **SSH/SCP 传输**：命令 `ssh pi@192.168.1.50 && scp app user@host:/home/user/`；适用/版本：OpenSSH 9.x；说明：首次连接确认指纹；密钥登录；主机 IP 用 `ip a`/路由器查；默认密码修改。
2. **树莓派启动/固件更新** — 执行 `sudo rpi-eeprom-update && sudo apt update && sudo apt full-upgrade`（Raspberry Pi OS）；操作要点：Pi 4/5 EEPROM 与 bootloader；Pi 5 引导链不同；更新前备份/确保供电；执行前确认端口/目标/权限与环境变量。
3. **查看系统/CPU 温度**：`uname -a && cat /proc/cpuinfo | head -30 && cat /sys/class/thermal/thermal_zone0/temp`；版本边界：Linux；备注：温度单位为毫摄氏度（如 45000=45°C）；树莓派可用 `vcgencmd measure_temp`；失败时先看首个 error/日志，不要反复盲目重试。
4. **串口交互**：命令 `minicom -D /dev/ttyUSB0 -b 115200`；适用/版本：minicom 2.9 / picocom 3.1；说明：USB-TTL 设备节点；退出 Ctrl+A Ctrl+Q（minicom）/Ctrl+A Ctrl+X（picocom）。
5. **Linux 内核日志** — 执行 `dmesg -w`（util-linux）；操作要点：驱动 probe/引脚冲突/电源/USB 错误；Ctrl+C 退出；配合 `journalctl -k`；执行前确认端口/目标/权限与环境变量。
6. **I2C 读写**：`i2cget -y 1 0x3c 0x00 && i2cset -y 1 0x3c 0x00 0xAE`；版本边界：i2c-tools 4.3；备注：寄存器地址/值；写后验证；eeprom 等页写；Remote I/O error 排查；失败时先看首个 error/日志，不要反复盲目重试。
7. **I2C 扫描**：命令 `i2cdetect -y 1`；适用/版本：i2c-tools 4.3；说明：需安装 i2c-tools；确认 overlay/设备树已启用 I2C；地址 0x3C 等；权限 i2c 组。
8. **设置 GPIO 输出** — 执行 `gpioset gpiochip0 17=1`（libgpiod v2.x）；操作要点：v2 语法可能为 `gpioset -c gpiochip0 17=1`；输出高阻/上下拉用 `-b pull-up` 等选项按版本；执行前确认端口/目标/权限与环境变量。
9. **PWM 配置**：`echo 0 > /sys/class/pwm/pwmchip0/export && echo 1000000 > /sys/class/pwm/pwmchip0/pwm0/period && echo 500000 > .../duty_cycle && echo 1 > .../enable`；版本边界：Linux sysfs PWM；备注：period 单位 ns；duty≤period；overlay/pinctrl 需先配置；Pi 5 差异；失败时先看首个 error/日志，不要反复盲目重试。
10. **查看运行时设备树**：命令 `ls /proc/device-tree/ && cat /proc/device-tree/model`；适用/版本：Linux；说明：确认板卡 model/dtb 是否匹配；查看 gpio/pinctrl 节点 status。
11. **I2C 传输（i2ctransfer）** — 执行 `i2ctransfer -y 1 w1@0x3c 0x00 r2`（i2c-tools 4.3）；操作要点：组合写读；避免 i2cget 的 SMBus 限制；总线/地址/上拉；执行前确认端口/目标/权限与环境变量。
12. **查找 GPIO 名**：`gpiofind GPIO17`；版本边界：libgpiod v2.x；备注：按 line name 查找 chip/offset；设备树未命名则查 `gpioinfo`；失败时先看首个 error/日志，不要反复盲目重试。

## 对照表

| 任务 | 命令 | 适用版本 | 备注/边界 |
| --- | --- | --- | --- |
| SSH/SCP 传输 | ssh pi@192.168.1.50 && scp app user@host:/home/user/ | OpenSSH 9.x | 首次连接确认指纹；密钥登录；主机 IP 用 'ip a'/路由器查；默认密码修改 |
| 树莓派启动/固件更新 | sudo rpi-eeprom-update && sudo apt update && sudo apt full-upgrade | Raspberry Pi OS | Pi 4/5 EEPROM 与 bootloader；Pi 5 引导链不同；更新前备份/确保供电 |
| 查看系统/CPU 温度 | uname -a && cat /proc/cpuinfo \| head -30 && cat /sys/class/thermal/thermal_zone0/temp | Linux | 温度单位为毫摄氏度（如 45000=45°C）；树莓派可用 'vcgencmd measure_temp' |
| 串口交互 | minicom -D /dev/ttyUSB0 -b 115200 | minicom 2.9 / picocom 3.1 | USB-TTL 设备节点；退出 Ctrl+A Ctrl+Q（minicom）/Ctrl+A Ctrl+X（picocom） |
| Linux 内核日志 | dmesg -w | util-linux | 驱动 probe/引脚冲突/电源/USB 错误；Ctrl+C 退出；配合 'journalctl -k' |
| I2C 读写 | i2cget -y 1 0x3c 0x00 && i2cset -y 1 0x3c 0x00 0xAE | i2c-tools 4.3 | 寄存器地址/值；写后验证；eeprom 等页写；Remote I/O error 排查 |

## 命令 / 代码片段

```bash
# RK3568/RK3566/RK3588 常用命令片段（按本表顺序执行）
# SSH/SCP 传输 | OpenSSH 9.x
ssh pi@192.168.1.50 && scp app user@host:/home/user/
# 树莓派启动/固件更新 | Raspberry Pi OS
sudo rpi-eeprom-update && sudo apt update && sudo apt full-upgrade
# 查看系统/CPU 温度 | Linux
uname -a && cat /proc/cpuinfo | head -30 && cat /sys/class/thermal/thermal_zone0/temp
# 串口交互 | minicom 2.9 / picocom 3.1
minicom -D /dev/ttyUSB0 -b 115200
# Linux 内核日志 | util-linux
dmesg -w
```

## 使用与核验建议

排查 RK3568/RK3566/RK3588 的「SSH/SCP 传输」问题时，先对照本表确认 Radxa Rock 3A (RK3568) 的默认态与硬件连接，再验证软件配置；不要一次修改多个寄存器/接线，修复后补一条回归测试防止复发。

## 易错点与边界条件

- 易错点：首次连接确认指纹；密钥登录；主机 IP 用 `ip a`/路由器查；默认密码修改。
- 边界条件：Pi 4/5 EEPROM 与 bootloader；Pi 5 引导链不同；更新前备份/确保供电。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 RK3568/RK3566/RK3588 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 RK3568/RK3566/RK3588 迁到全志 H3/H6/A64/D1 时：先核对目标平台 Pin Definitions/设备树中与「SSH/SCP 传输」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「SSH/SCP 传输」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：工具链命令 / r01-rockchip-toolchain-014](./r01-rockchip-toolchain-014.md)

---

**上一篇**：[RK3568/RK3566/RK3588 工具链命令速查表：GPIO 总览（Firefly IT](./r01-rockchip-toolchain-016.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[RK3568/RK3566/RK3588 工具链命令速查表：BeagleBone pinmux（](./r01-rockchip-toolchain-018.md)
