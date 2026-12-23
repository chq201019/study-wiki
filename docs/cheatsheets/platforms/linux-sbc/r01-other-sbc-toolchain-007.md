---
title: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 工具链命令速查表：Jetson 引脚配置（Orange Pi 5）"
description: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 工具链命令速查表：Jetson 引脚配置；适用 Orange Pi 5 与 Debian / Ubuntu / Armbian / JetPack 6.x；libgpiod v2.x；config-pin / Jetson.GPIO。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/工具链命令"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "工具链命令"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson / Orange Pi 5 / Debian / Ubuntu / Armbian / JetPack 6.x；libgpiod v2.x；config-pin / Jetson.GPIO"
sources:
  - "BeagleBone Black System Reference Manual Rev C（P8/P9 header & pinmux）"
  - "NVIDIA Jetson Linux Developer Guide & Jetson Orin Nano Carrier Board Spec（2026-12 核验）"
  - "LicheeRV Dock / NanoPi / Orange Pi Hardware Documentation（2026-12 核验）"
  - "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 官方 SDK/工具链文档与 CLI --help（2026-12 核验）"
---

# BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 工具链命令速查表：Jetson 引脚配置（Orange Pi 5）

> **适用型号/版本**：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson（代表型号：Orange Pi 5）｜ **SDK/工具链**：Debian / Ubuntu / Armbian / JetPack 6.x；libgpiod v2.x；config-pin / Jetson.GPIO ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：Orange Pi 5（BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson）
- 芯片/内核：Cortex-A7/A53/A55/A76/A78 + RISC-V（按板卡）
- 存储/SDK 版本：512 MB–16 GB LPDDR/DDR；microSD / eMMC / NVMe 启动；Debian / Ubuntu / Armbian / JetPack 6.x；libgpiod v2.x；config-pin / Jetson.GPIO
- 文档版本：BeagleBone Black System Reference Manual Rev C（P8/P9 header & pinmux）
- 表型/平台组：工具链命令（linux-sbc）
- 核验日期：2026-12-16

## 12 个核心要点

1. **Jetson 引脚配置**：命令 `sudo /opt/nvidia/jetson-io/jetson-io.py`；适用/版本：JetPack 6.x；说明：载板 pinmux/overlay；Jetson.GPIO；重启生效；核对载板型号。
2. **SSH/SCP 传输** — 执行 `ssh pi@192.168.1.50 && scp app user@host:/home/user/`（OpenSSH 9.x）；操作要点：首次连接确认指纹；密钥登录；主机 IP 用 `ip a`/路由器查；默认密码修改；执行前确认端口/目标/权限与环境变量。
3. **全志 FEL 工具**：`sunxi-fel info && sunxi-fel -v spl spl.bin && sunxi-fel uboot u-boot-sunxi-with-spl.bin`；版本边界：sunxi-tools 1.4；备注：FEL 模式按键/上电时序；USB OTG 连接与权限；D1 工具链不同；失败时先看首个 error/日志，不要反复盲目重试。
4. **I2C 读写**：命令 `i2cget -y 1 0x3c 0x00 && i2cset -y 1 0x3c 0x00 0xAE`；适用/版本：i2c-tools 4.3；说明：寄存器地址/值；写后验证；eeprom 等页写；Remote I/O error 排查。
5. **GPIO 总览** — 执行 `gpiodetect && gpioinfo`（libgpiod v2.x）；操作要点：查看 gpiochip 名称/每行 offset/名称/占用/方向；Pi 5 与 Pi 4 chip 名不同；执行前确认端口/目标/权限与环境变量。
6. **SPI 配置查看**：`ls /dev/spidev* && dmesg | grep -i spi`；版本边界：Linux；备注：设备树 spidev 节点/CS；驱动 probe 日志；权限 spi 组；失败时先看首个 error/日志，不要反复盲目重试。
7. **系统服务**：命令 `sudo systemctl daemon-reload && sudo systemctl enable --now myservice`；适用/版本：systemd 255；说明：unit 文件路径/环境/用户/重启策略；`journalctl -u myservice -f` 查日志。
8. **树莓派供电/降频状态** — 执行 `vcgencmd get_throttled && vcgencmd measure_volts`（Raspberry Pi OS）；操作要点：get_throttled 非 0 表示欠压/过热/降频；换足额电源/线缆/散热；执行前确认端口/目标/权限与环境变量。
9. **设备树反编译**：`dtc -I dtb -O dts /boot/firmware/overlays/my.dtbo -o my.dts`；版本边界：dtc 1.7.x；备注：检查 overlay/引脚复用/GPIO 极性；修改后重新编译部署并重启；失败时先看首个 error/日志，不要反复盲目重试。
10. **查看运行时设备树**：命令 `ls /proc/device-tree/ && cat /proc/device-tree/model`；适用/版本：Linux；说明：确认板卡 model/dtb 是否匹配；查看 gpio/pinctrl 节点 status。
11. **设置 GPIO 输出** — 执行 `gpioset gpiochip0 17=1`（libgpiod v2.x）；操作要点：v2 语法可能为 `gpioset -c gpiochip0 17=1`；输出高阻/上下拉用 `-b pull-up` 等选项按版本；执行前确认端口/目标/权限与环境变量。
12. **读取 GPIO**：`gpioget gpiochip0 17`；版本边界：libgpiod v2.x（较新语法）；备注：旧版 libgpiod v1 语法为 `gpioget gpiochip0 17` 类似，v2 需 `gpioget -c gpiochip0 17`；先 `gpioget --version`；失败时先看首个 error/日志，不要反复盲目重试。

## 对照表

| 任务 | 命令 | 适用版本 | 备注/边界 |
| --- | --- | --- | --- |
| Jetson 引脚配置 | sudo /opt/nvidia/jetson-io/jetson-io.py | JetPack 6.x | 载板 pinmux/overlay；Jetson.GPIO；重启生效；核对载板型号 |
| SSH/SCP 传输 | ssh pi@192.168.1.50 && scp app user@host:/home/user/ | OpenSSH 9.x | 首次连接确认指纹；密钥登录；主机 IP 用 'ip a'/路由器查；默认密码修改 |
| 全志 FEL 工具 | sunxi-fel info && sunxi-fel -v spl spl.bin && sunxi-fel uboot u-boot-sunxi-with-spl.bin | sunxi-tools 1.4 | FEL 模式按键/上电时序；USB OTG 连接与权限；D1 工具链不同 |
| I2C 读写 | i2cget -y 1 0x3c 0x00 && i2cset -y 1 0x3c 0x00 0xAE | i2c-tools 4.3 | 寄存器地址/值；写后验证；eeprom 等页写；Remote I/O error 排查 |
| GPIO 总览 | gpiodetect && gpioinfo | libgpiod v2.x | 查看 gpiochip 名称/每行 offset/名称/占用/方向；Pi 5 与 Pi 4 chip 名不同 |
| SPI 配置查看 | ls /dev/spidev* && dmesg \| grep -i spi | Linux | 设备树 spidev 节点/CS；驱动 probe 日志；权限 spi 组 |

## 命令 / 代码片段

```bash
# BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 常用命令片段（按本表顺序执行）
# Jetson 引脚配置 | JetPack 6.x
sudo /opt/nvidia/jetson-io/jetson-io.py
# SSH/SCP 传输 | OpenSSH 9.x
ssh pi@192.168.1.50 && scp app user@host:/home/user/
# 全志 FEL 工具 | sunxi-tools 1.4
sunxi-fel info && sunxi-fel -v spl spl.bin && sunxi-fel uboot u-boot-sunxi-with-spl.bin
# I2C 读写 | i2c-tools 4.3
i2cget -y 1 0x3c 0x00 && i2cset -y 1 0x3c 0x00 0xAE
# GPIO 总览 | libgpiod v2.x
gpiodetect && gpioinfo
```

## 使用与核验建议

把本表与相邻的引脚映射/外设/错误码表配合使用：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 的「Jetson 引脚配置」往往牵涉时钟、复用与电平三处约束，Orange Pi 5 上板前请逐项核对并保存测量截图/日志摘要。

## 易错点与边界条件

- 易错点：载板 pinmux/overlay；Jetson.GPIO；重启生效；核对载板型号。
- 边界条件：首次连接确认指纹；密钥登录；主机 IP 用 `ip a`/路由器查；默认密码修改。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 迁到 Linux pinmux/设备树/工具时：先核对目标平台 Pin Definitions/设备树中与「Jetson 引脚配置」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「Jetson 引脚配置」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：工具链命令 / r01-other-sbc-toolchain-002](./r01-other-sbc-toolchain-002.md)

---

**上一篇**：[BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 工具链命令](./r01-other-sbc-toolchain-006.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 工具链命令](./r01-other-sbc-toolchain-008.md)
