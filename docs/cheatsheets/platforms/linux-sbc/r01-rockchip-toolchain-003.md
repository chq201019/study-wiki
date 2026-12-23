---
title: "RK3568/RK3566/RK3588 工具链命令速查表：读取 GPIO（Rock 5B (RK3588)）"
description: "RK3568/RK3566/RK3588 工具链命令速查表：读取 GPIO；适用 Rock 5B (RK3588) 与 Debian 11/12 / Armbian / Rockchip Linux 5.10/6.1；libgpiod v2.x；rkdeveloptool。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/工具链命令"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "工具链命令"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "RK3568/RK3566/RK3588 / Rock 5B (RK3588) / Debian 11/12 / Armbian / Rockchip Linux 5.10/6.1；libgpiod v2.x；rkdeveloptool"
sources:
  - "Rockchip RK3568 Technical Reference Manual Part1/Part2（GPIO / IOMUX / PMU / 外设）"
  - "Rockchip RK3588 Technical Reference Manual（2026-12 核验版）"
  - "Rockchip Linux SDK Documentation: pinctrl, dts, rkdeveloptool"
  - "RK3568/RK3566/RK3588 官方 SDK/工具链文档与 CLI --help（2026-12 核验）"
---

# RK3568/RK3566/RK3588 工具链命令速查表：读取 GPIO（Rock 5B (RK3588)）

> **适用型号/版本**：RK3568/RK3566/RK3588（代表型号：Rock 5B (RK3588)）｜ **SDK/工具链**：Debian 11/12 / Armbian / Rockchip Linux 5.10/6.1；libgpiod v2.x；rkdeveloptool ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：Rock 5B (RK3588)（RK3568/RK3566/RK3588）
- 芯片/内核：RK3568 4×Cortex-A55 2.0GHz；RK3588 4×A76 + 4×A55
- 存储/SDK 版本：2–16 GB LPDDR4/4X；eMMC / SPI NOR / microSD 启动；Debian 11/12 / Armbian / Rockchip Linux 5.10/6.1；libgpiod v2.x；rkdeveloptool
- 文档版本：Rockchip RK3568 Technical Reference Manual Part1/Part2（GPIO / IOMUX / PMU / 外设）
- 表型/平台组：工具链命令（linux-sbc）
- 核验日期：2026-12-16

## 12 个核心要点

1. **读取 GPIO**：命令 `gpioget gpiochip0 17`；适用/版本：libgpiod v2.x（较新语法）；说明：旧版 libgpiod v1 语法为 `gpioget gpiochip0 17` 类似，v2 需 `gpioget -c gpiochip0 17`；先 `gpioget --version`。
2. **Linux 内核日志** — 执行 `dmesg -w`（util-linux）；操作要点：驱动 probe/引脚冲突/电源/USB 错误；Ctrl+C 退出；配合 `journalctl -k`；执行前确认端口/目标/权限与环境变量。
3. **全志 FEL 工具**：`sunxi-fel info && sunxi-fel -v spl spl.bin && sunxi-fel uboot u-boot-sunxi-with-spl.bin`；版本边界：sunxi-tools 1.4；备注：FEL 模式按键/上电时序；USB OTG 连接与权限；D1 工具链不同；失败时先看首个 error/日志，不要反复盲目重试。
4. **GPIO 总览**：命令 `gpiodetect && gpioinfo`；适用/版本：libgpiod v2.x；说明：查看 gpiochip 名称/每行 offset/名称/占用/方向；Pi 5 与 Pi 4 chip 名不同。
5. **I2C 读写** — 执行 `i2cget -y 1 0x3c 0x00 && i2cset -y 1 0x3c 0x00 0xAE`（i2c-tools 4.3）；操作要点：寄存器地址/值；写后验证；eeprom 等页写；Remote I/O error 排查；执行前确认端口/目标/权限与环境变量。
6. **串口配置/监控**：`stty -F /dev/ttyS0 115200 cs8 -cstopb -parenb raw -echo && cat /dev/ttyS0`；版本边界：termios / coreutils；备注：释放 console；TX/RX 交叉/GND；权限 dialout；3.3V TTL；失败时先看首个 error/日志，不要反复盲目重试。
7. **RK 烧录（rkdeveloptool）**：命令 `rkdeveloptool ld && rkdeveloptool list && rkdeveloptool wl 0x0 image.img && rkdeveloptool rd`；适用/版本：rkdeveloptool 1.3；说明：Maskrom 模式进入方式按板卡；USB 权限/驱动；Loader/镜像与 DDR 匹配。
8. **I2C 扫描** — 执行 `i2cdetect -y 1`（i2c-tools 4.3）；操作要点：需安装 i2c-tools；确认 overlay/设备树已启用 I2C；地址 0x3C 等；权限 i2c 组；执行前确认端口/目标/权限与环境变量。
9. **模块编译加载**：`make -C /lib/modules/$(uname -r)/build M=$PWD modules && sudo insmod mydrv.ko && dmesg | tail`；版本边界：Linux 内核头文件；备注：内核头文件需匹配运行内核；MODULE_LICENSE；insmod/rmmod；dmesg 查 probe；失败时先看首个 error/日志，不要反复盲目重试。
10. **CAN 总线上线**：命令 `sudo ip link set can0 up type can bitrate 500000 && candump can0`；适用/版本：can-utils 2023.03；说明：需 CAN 控制器驱动/overlay（如 MCP2515）；120Ω 终端；bus-off 排查。
11. **I2C 传输（i2ctransfer）** — 执行 `i2ctransfer -y 1 w1@0x3c 0x00 r2`（i2c-tools 4.3）；操作要点：组合写读；避免 i2cget 的 SMBus 限制；总线/地址/上拉；执行前确认端口/目标/权限与环境变量。
12. **查看运行时设备树**：`ls /proc/device-tree/ && cat /proc/device-tree/model`；版本边界：Linux；备注：确认板卡 model/dtb 是否匹配；查看 gpio/pinctrl 节点 status；失败时先看首个 error/日志，不要反复盲目重试。

## 对照表

| 任务 | 命令 | 适用版本 | 备注/边界 |
| --- | --- | --- | --- |
| 读取 GPIO | gpioget gpiochip0 17 | libgpiod v2.x（较新语法） | 旧版 libgpiod v1 语法为 'gpioget gpiochip0 17' 类似，v2 需 'gpioget -c gpiochip0 17'；先 'gpioget --version' |
| Linux 内核日志 | dmesg -w | util-linux | 驱动 probe/引脚冲突/电源/USB 错误；Ctrl+C 退出；配合 'journalctl -k' |
| 全志 FEL 工具 | sunxi-fel info && sunxi-fel -v spl spl.bin && sunxi-fel uboot u-boot-sunxi-with-spl.bin | sunxi-tools 1.4 | FEL 模式按键/上电时序；USB OTG 连接与权限；D1 工具链不同 |
| GPIO 总览 | gpiodetect && gpioinfo | libgpiod v2.x | 查看 gpiochip 名称/每行 offset/名称/占用/方向；Pi 5 与 Pi 4 chip 名不同 |
| I2C 读写 | i2cget -y 1 0x3c 0x00 && i2cset -y 1 0x3c 0x00 0xAE | i2c-tools 4.3 | 寄存器地址/值；写后验证；eeprom 等页写；Remote I/O error 排查 |
| 串口配置/监控 | stty -F /dev/ttyS0 115200 cs8 -cstopb -parenb raw -echo && cat /dev/ttyS0 | termios / coreutils | 释放 console；TX/RX 交叉/GND；权限 dialout；3.3V TTL |

## 命令 / 代码片段

```bash
# RK3568/RK3566/RK3588 常用命令片段（按本表顺序执行）
# 读取 GPIO | libgpiod v2.x（较新语法）
gpioget gpiochip0 17
# Linux 内核日志 | util-linux
dmesg -w
# 全志 FEL 工具 | sunxi-tools 1.4
sunxi-fel info && sunxi-fel -v spl spl.bin && sunxi-fel uboot u-boot-sunxi-with-spl.bin
# GPIO 总览 | libgpiod v2.x
gpiodetect && gpioinfo
# I2C 读写 | i2c-tools 4.3
i2cget -y 1 0x3c 0x00 && i2cset -y 1 0x3c 0x00 0xAE
```

## 使用与核验建议

把本表与相邻的引脚映射/外设/错误码表配合使用：RK3568/RK3566/RK3588 的「读取 GPIO」往往牵涉时钟、复用与电平三处约束，Rock 5B (RK3588) 上板前请逐项核对并保存测量截图/日志摘要。

## 易错点与边界条件

- 易错点：旧版 libgpiod v1 语法为 `gpioget gpiochip0 17` 类似，v2 需 `gpioget -c gpiochip0 17`；先 `gpioget --version`。
- 边界条件：驱动 probe/引脚冲突/电源/USB 错误；Ctrl+C 退出；配合 `journalctl -k`。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 RK3568/RK3566/RK3588 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从树莓派 3/4/5/Zero 迁到 RK3568/RK3566/RK3588 时：先核对目标平台 Pin Definitions/设备树中与「读取 GPIO」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「读取 GPIO」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：工具链命令 / r01-rockchip-toolchain-004](./r01-rockchip-toolchain-004.md)

---

**上一篇**：[RK3568/RK3566/RK3588 工具链命令速查表：I2C 扫描（Orange Pi 3](./r01-rockchip-toolchain-002.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[RK3568/RK3566/RK3588 工具链命令速查表：全志 FEL 工具（Firefly](./r01-rockchip-toolchain-004.md)
