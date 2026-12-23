---
title: "全志 H3/H6/A64/D1 工具链命令速查表：I2C 传输（i2ctransfer）（Pine64 A64-LTS）"
description: "全志 H3/H6/A64/D1 工具链命令速查表：I2C 传输（i2ctransfer）；适用 Pine64 A64-LTS 与 Armbian / Debian / Tina Linux (D1) / OpenWrt；libgpiod v2.x；sunxi-fel。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/工具链命令"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "工具链命令"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "全志 H3/H6/A64/D1 / Pine64 A64-LTS / Armbian / Debian / Tina Linux (D1) / OpenWrt；libgpiod v2.x；sunxi-fel"
sources:
  - "Allwinner H3/H6/A64 User Manual & Datasheet（GPIO / pinctrl / CCU）"
  - "Allwinner D1 User Manual（RISC-V，GPIO / pinctrl / 外设）"
  - "Linux kernel sunxi-pinctrl & Allwinner devicetree bindings"
  - "全志 H3/H6/A64/D1 官方 SDK/工具链文档与 CLI --help（2026-12 核验）"
---

# 全志 H3/H6/A64/D1 工具链命令速查表：I2C 传输（i2ctransfer）（Pine64 A64-LTS）

> **适用型号/版本**：全志 H3/H6/A64/D1（代表型号：Pine64 A64-LTS）｜ **SDK/工具链**：Armbian / Debian / Tina Linux (D1) / OpenWrt；libgpiod v2.x；sunxi-fel ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：Pine64 A64-LTS（全志 H3/H6/A64/D1）
- 芯片/内核：Cortex-A7 (H3/A64) / A53 (H6) / RISC-V XuanTie C906 (D1)
- 存储/SDK 版本：512 MB–4 GB DDR3/LPDDR3；microSD / eMMC / SPI NOR 启动；Armbian / Debian / Tina Linux (D1) / OpenWrt；libgpiod v2.x；sunxi-fel
- 文档版本：Allwinner H3/H6/A64 User Manual & Datasheet（GPIO / pinctrl / CCU）
- 表型/平台组：工具链命令（linux-sbc）
- 核验日期：2026-12-16

## 12 个核心要点

1. **I2C 传输（i2ctransfer）**：命令 `i2ctransfer -y 1 w1@0x3c 0x00 r2`；适用/版本：i2c-tools 4.3；说明：组合写读；避免 i2cget 的 SMBus 限制；总线/地址/上拉。
2. **SSH/SCP 传输** — 执行 `ssh pi@192.168.1.50 && scp app user@host:/home/user/`（OpenSSH 9.x）；操作要点：首次连接确认指纹；密钥登录；主机 IP 用 `ip a`/路由器查；默认密码修改；执行前确认端口/目标/权限与环境变量。
3. **设备树反编译**：`dtc -I dtb -O dts /boot/firmware/overlays/my.dtbo -o my.dts`；版本边界：dtc 1.7.x；备注：检查 overlay/引脚复用/GPIO 极性；修改后重新编译部署并重启；失败时先看首个 error/日志，不要反复盲目重试。
4. **查看运行时设备树**：命令 `ls /proc/device-tree/ && cat /proc/device-tree/model`；适用/版本：Linux；说明：确认板卡 model/dtb 是否匹配；查看 gpio/pinctrl 节点 status。
5. **CAN 总线上线** — 执行 `sudo ip link set can0 up type can bitrate 500000 && candump can0`（can-utils 2023.03）；操作要点：需 CAN 控制器驱动/overlay（如 MCP2515）；120Ω 终端；bus-off 排查；执行前确认端口/目标/权限与环境变量。
6. **树莓派启动/固件更新**：`sudo rpi-eeprom-update && sudo apt update && sudo apt full-upgrade`；版本边界：Raspberry Pi OS；备注：Pi 4/5 EEPROM 与 bootloader；Pi 5 引导链不同；更新前备份/确保供电；失败时先看首个 error/日志，不要反复盲目重试。
7. **Linux 内核日志**：命令 `dmesg -w`；适用/版本：util-linux；说明：驱动 probe/引脚冲突/电源/USB 错误；Ctrl+C 退出；配合 `journalctl -k`。
8. **树莓派配置/overlay** — 执行 `cat /boot/firmware/config.txt && dtoverlay -h pwm`（Raspberry Pi OS Bookworm+）；操作要点：旧系统路径 /boot/config.txt；overlay 名称/参数；备份配置；执行前确认端口/目标/权限与环境变量。
9. **SPI 回环测试**：`spidev_test -D /dev/spidev0.0 -v -s 1000000`；版本边界：spidev-test / linux-tools；备注：MOSI 短接 MISO 测试收发；-s 速率；设备节点不存在查 overlay；失败时先看首个 error/日志，不要反复盲目重试。
10. **系统服务**：命令 `sudo systemctl daemon-reload && sudo systemctl enable --now myservice`；适用/版本：systemd 255；说明：unit 文件路径/环境/用户/重启策略；`journalctl -u myservice -f` 查日志。
11. **串口配置/监控** — 执行 `stty -F /dev/ttyS0 115200 cs8 -cstopb -parenb raw -echo && cat /dev/ttyS0`（termios / coreutils）；操作要点：释放 console；TX/RX 交叉/GND；权限 dialout；3.3V TTL；执行前确认端口/目标/权限与环境变量。
12. **按树莓派启用 I2C/SPI**：`sudo raspi-config nonint do_i2c 0 && sudo raspi-config nonint do_spi 0 && sudo reboot`；版本边界：raspi-config（Raspberry Pi OS）；备注：也可手改 /boot/firmware/config.txt：dtparam=i2c_arm=on/spi=on；重启生效；失败时先看首个 error/日志，不要反复盲目重试。

## 对照表

| 任务 | 命令 | 适用版本 | 备注/边界 |
| --- | --- | --- | --- |
| I2C 传输（i2ctransfer） | i2ctransfer -y 1 w1@0x3c 0x00 r2 | i2c-tools 4.3 | 组合写读；避免 i2cget 的 SMBus 限制；总线/地址/上拉 |
| SSH/SCP 传输 | ssh pi@192.168.1.50 && scp app user@host:/home/user/ | OpenSSH 9.x | 首次连接确认指纹；密钥登录；主机 IP 用 'ip a'/路由器查；默认密码修改 |
| 设备树反编译 | dtc -I dtb -O dts /boot/firmware/overlays/my.dtbo -o my.dts | dtc 1.7.x | 检查 overlay/引脚复用/GPIO 极性；修改后重新编译部署并重启 |
| 查看运行时设备树 | ls /proc/device-tree/ && cat /proc/device-tree/model | Linux | 确认板卡 model/dtb 是否匹配；查看 gpio/pinctrl 节点 status |
| CAN 总线上线 | sudo ip link set can0 up type can bitrate 500000 && candump can0 | can-utils 2023.03 | 需 CAN 控制器驱动/overlay（如 MCP2515）；120Ω 终端；bus-off 排查 |
| 树莓派启动/固件更新 | sudo rpi-eeprom-update && sudo apt update && sudo apt full-upgrade | Raspberry Pi OS | Pi 4/5 EEPROM 与 bootloader；Pi 5 引导链不同；更新前备份/确保供电 |

## 命令 / 代码片段

```bash
# 全志 H3/H6/A64/D1 常用命令片段（按本表顺序执行）
# I2C 传输（i2ctransfer） | i2c-tools 4.3
i2ctransfer -y 1 w1@0x3c 0x00 r2
# SSH/SCP 传输 | OpenSSH 9.x
ssh pi@192.168.1.50 && scp app user@host:/home/user/
# 设备树反编译 | dtc 1.7.x
dtc -I dtb -O dts /boot/firmware/overlays/my.dtbo -o my.dts
# 查看运行时设备树 | Linux
ls /proc/device-tree/ && cat /proc/device-tree/model
# CAN 总线上线 | can-utils 2023.03
sudo ip link set can0 up type can bitrate 500000 && candump can0
```

## 使用与核验建议

在 Pine64 A64-LTS 上落实「I2C 传输（i2ctransfer）」时，建议先跑最小例程验证时钟与串口，再接入本表列出的外设/命令；遇到异常按「供电→时钟→复位/BOOT→引脚复用→电平→协议」顺序排除。

## 易错点与边界条件

- 易错点：组合写读；避免 i2cget 的 SMBus 限制；总线/地址/上拉。
- 边界条件：首次连接确认指纹；密钥登录；主机 IP 用 `ip a`/路由器查；默认密码修改。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以全志 H3/H6/A64/D1 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 RK3568/RK3566/RK3588 迁到全志 H3/H6/A64/D1 时：先核对目标平台 Pin Definitions/设备树中与「I2C 传输（i2ctransfer）」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「I2C 传输（i2ctransfer）」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：工具链命令 / r01-allwinner-toolchain-001](./r01-allwinner-toolchain-001.md)

---

**上一篇**：[全志 H3/H6/A64/D1 工具链命令速查表：SPI 配置查看（Orange Pi 3 LT](./r01-allwinner-toolchain-012.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[全志 H3/H6/A64/D1 工具链命令速查表：镜像写卡（MangoPi MQ-R (D1)](./r01-allwinner-toolchain-014.md)
