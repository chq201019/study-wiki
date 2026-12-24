---
title: "RK3568/RK3566/RK3588 工具链命令速查表：全志 FEL 工具（Firefly ITX-3568JQ）"
description: "RK3568/RK3566/RK3588 工具链命令速查表：全志 FEL 工具；适用 Firefly ITX-3568JQ 与 Debian 11/12 / Armbian / Rockchip Linux 5.10/6.1；libgpiod v2.x；rkdeveloptool。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/工具链命令"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "工具链命令"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "RK3568/RK3566/RK3588 / Firefly ITX-3568JQ / Debian 11/12 / Armbian / Rockchip Linux 5.10/6.1；libgpiod v2.x；rkdeveloptool"
sources:
  - "Rockchip RK3568 Technical Reference Manual Part1/Part2（GPIO / IOMUX / PMU / 外设）"
  - "Rockchip RK3588 Technical Reference Manual（2026-12 核验版）"
  - "Rockchip Linux SDK Documentation: pinctrl, dts, rkdeveloptool"
  - "RK3568/RK3566/RK3588 官方 SDK/工具链文档与 CLI --help（2026-12 核验）"
---

# RK3568/RK3566/RK3588 工具链命令速查表：全志 FEL 工具（Firefly ITX-3568JQ）

> **适用型号/版本**：RK3568/RK3566/RK3588（代表型号：Firefly ITX-3568JQ）｜ **SDK/工具链**：Debian 11/12 / Armbian / Rockchip Linux 5.10/6.1；libgpiod v2.x；rkdeveloptool ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：Firefly ITX-3568JQ（RK3568/RK3566/RK3588）
- 芯片/内核：RK3568 4×Cortex-A55 2.0GHz；RK3588 4×A76 + 4×A55
- 存储/SDK 版本：2–16 GB LPDDR4/4X；eMMC / SPI NOR / microSD 启动；Debian 11/12 / Armbian / Rockchip Linux 5.10/6.1；libgpiod v2.x；rkdeveloptool
- 文档版本：Rockchip RK3568 Technical Reference Manual Part1/Part2（GPIO / IOMUX / PMU / 外设）
- 表型/平台组：工具链命令（linux-sbc）
- 核验日期：2026-12-16

## 12 个核心要点

1. **全志 FEL 工具**：命令 `sunxi-fel info && sunxi-fel -v spl spl.bin && sunxi-fel uboot u-boot-sunxi-with-spl.bin`；适用/版本：sunxi-tools 1.4；说明：FEL 模式按键/上电时序；USB OTG 连接与权限；D1 工具链不同。
2. **按树莓派启用 I2C/SPI** — 执行 `sudo raspi-config nonint do_i2c 0 && sudo raspi-config nonint do_spi 0 && sudo reboot`（raspi-config（Raspberry Pi OS））；操作要点：也可手改 /boot/firmware/config.txt：dtparam=i2c_arm=on/spi=on；重启生效；执行前确认端口/目标/权限与环境变量。
3. **Linux 内核日志**：`dmesg -w`；版本边界：util-linux；备注：驱动 probe/引脚冲突/电源/USB 错误；Ctrl+C 退出；配合 `journalctl -k`；失败时先看首个 error/日志，不要反复盲目重试。
4. **查看运行时设备树**：命令 `ls /proc/device-tree/ && cat /proc/device-tree/model`；适用/版本：Linux；说明：确认板卡 model/dtb 是否匹配；查看 gpio/pinctrl 节点 status。
5. **CAN 总线上线** — 执行 `sudo ip link set can0 up type can bitrate 500000 && candump can0`（can-utils 2023.03）；操作要点：需 CAN 控制器驱动/overlay（如 MCP2515）；120Ω 终端；bus-off 排查；执行前确认端口/目标/权限与环境变量。
6. **USB/串口权限**：`sudo usermod -aG dialout,i2c,spi,gpio $USER && newgrp dialout`；版本边界：Linux；备注：重新登录生效；udev 规则；不要长期 root 运行应用；失败时先看首个 error/日志，不要反复盲目重试。
7. **发送 CAN 帧**：命令 `cansend can0 123#1122334455667788`；适用/版本：can-utils 2023.03；说明：标准帧/扩展帧格式；`candump -L can0` 记录；波特率/终端。
8. **系统服务** — 执行 `sudo systemctl daemon-reload && sudo systemctl enable --now myservice`（systemd 255）；操作要点：unit 文件路径/环境/用户/重启策略；`journalctl -u myservice -f` 查日志；执行前确认端口/目标/权限与环境变量。
9. **I2C 传输（i2ctransfer）**：`i2ctransfer -y 1 w1@0x3c 0x00 r2`；版本边界：i2c-tools 4.3；备注：组合写读；避免 i2cget 的 SMBus 限制；总线/地址/上拉；失败时先看首个 error/日志，不要反复盲目重试。
10. **I2C 读写**：命令 `i2cget -y 1 0x3c 0x00 && i2cset -y 1 0x3c 0x00 0xAE`；适用/版本：i2c-tools 4.3；说明：寄存器地址/值；写后验证；eeprom 等页写；Remote I/O error 排查。
11. **Jetson 引脚配置** — 执行 `sudo /opt/nvidia/jetson-io/jetson-io.py`（JetPack 6.x）；操作要点：载板 pinmux/overlay；Jetson.GPIO；重启生效；核对载板型号；执行前确认端口/目标/权限与环境变量。
12. **读取 GPIO**：`gpioget gpiochip0 17`；版本边界：libgpiod v2.x（较新语法）；备注：旧版 libgpiod v1 语法为 `gpioget gpiochip0 17` 类似，v2 需 `gpioget -c gpiochip0 17`；先 `gpioget --version`；失败时先看首个 error/日志，不要反复盲目重试。

## 对照表

| 任务 | 命令 | 适用版本 | 备注/边界 |
| --- | --- | --- | --- |
| 全志 FEL 工具 | sunxi-fel info && sunxi-fel -v spl spl.bin && sunxi-fel uboot u-boot-sunxi-with-spl.bin | sunxi-tools 1.4 | FEL 模式按键/上电时序；USB OTG 连接与权限；D1 工具链不同 |
| 按树莓派启用 I2C/SPI | sudo raspi-config nonint do_i2c 0 && sudo raspi-config nonint do_spi 0 && sudo reboot | raspi-config（Raspberry Pi OS） | 也可手改 /boot/firmware/config.txt：dtparam=i2c_arm=on/spi=on；重启生效 |
| Linux 内核日志 | dmesg -w | util-linux | 驱动 probe/引脚冲突/电源/USB 错误；Ctrl+C 退出；配合 'journalctl -k' |
| 查看运行时设备树 | ls /proc/device-tree/ && cat /proc/device-tree/model | Linux | 确认板卡 model/dtb 是否匹配；查看 gpio/pinctrl 节点 status |
| CAN 总线上线 | sudo ip link set can0 up type can bitrate 500000 && candump can0 | can-utils 2023.03 | 需 CAN 控制器驱动/overlay（如 MCP2515）；120Ω 终端；bus-off 排查 |
| USB/串口权限 | sudo usermod -aG dialout,i2c,spi,gpio \$USER && newgrp dialout | Linux | 重新登录生效；udev 规则；不要长期 root 运行应用 |

## 命令 / 代码片段

```bash
# RK3568/RK3566/RK3588 常用命令片段（按本表顺序执行）
# 全志 FEL 工具 | sunxi-tools 1.4
sunxi-fel info && sunxi-fel -v spl spl.bin && sunxi-fel uboot u-boot-sunxi-with-spl.bin
# 按树莓派启用 I2C/SPI | raspi-config（Raspberry Pi OS）
sudo raspi-config nonint do_i2c 0 && sudo raspi-config nonint do_spi 0 && sudo reboot
# Linux 内核日志 | util-linux
dmesg -w
# 查看运行时设备树 | Linux
ls /proc/device-tree/ && cat /proc/device-tree/model
# CAN 总线上线 | can-utils 2023.03
sudo ip link set can0 up type can bitrate 500000 && candump can0
```

## 使用与核验建议

本表用于 RK3568/RK3566/RK3588 的「全志 FEL 工具」核对：先确认供电/共地与 Firefly ITX-3568JQ 的默认引脚状态，再按 12 个要点逐项打勾；每改一项只引入一个变量并记录测量结果。

## 易错点与边界条件

- 易错点：FEL 模式按键/上电时序；USB OTG 连接与权限；D1 工具链不同。
- 边界条件：也可手改 /boot/firmware/config.txt：dtparam=i2c_arm=on/spi=on；重启生效。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 RK3568/RK3566/RK3588 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 RK3568/RK3566/RK3588 迁到全志 H3/H6/A64/D1 时：先核对目标平台 Pin Definitions/设备树中与「全志 FEL 工具」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「全志 FEL 工具」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：工具链命令 / r01-rockchip-toolchain-006](./r01-rockchip-toolchain-006.md)

---

**上一篇**：[RK3568/RK3566/RK3588 工具链命令速查表：读取 GPIO（Rock 5B (R](./r01-rockchip-toolchain-003.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[RK3568/RK3566/RK3588 工具链命令速查表：树莓派供电/降频状态（Radxa R](./r01-rockchip-toolchain-005.md)
