---
title: "RK3568/RK3566/RK3588 外设/寄存器速查表：交叉编译/部署（Rock 5B (RK3588)）"
description: "RK3568/RK3566/RK3588 外设/寄存器速查表：交叉编译/部署；适用 Rock 5B (RK3588) 与 Debian 11/12 / Armbian / Rockchip Linux 5.10/6.1；libgpiod v2.x；rkdeveloptool。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/外设/寄存器"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "外设/寄存器"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "RK3568/RK3566/RK3588 / Rock 5B (RK3588) / Debian 11/12 / Armbian / Rockchip Linux 5.10/6.1；libgpiod v2.x；rkdeveloptool"
sources:
  - "Rockchip RK3568 Technical Reference Manual Part1/Part2（GPIO / IOMUX / PMU / 外设）"
  - "Rockchip RK3588 Technical Reference Manual（2026-12 核验版）"
  - "Rockchip Linux SDK Documentation: pinctrl, dts, rkdeveloptool"
  - "RK3568/RK3566/RK3588 Reference Manual / TRM 外设寄存器章节（2026-12 核验）"
---

# RK3568/RK3566/RK3588 外设/寄存器速查表：交叉编译/部署（Rock 5B (RK3588)）

> **适用型号/版本**：RK3568/RK3566/RK3588（代表型号：Rock 5B (RK3588)）｜ **SDK/工具链**：Debian 11/12 / Armbian / Rockchip Linux 5.10/6.1；libgpiod v2.x；rkdeveloptool ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：Rock 5B (RK3588)（RK3568/RK3566/RK3588）
- 芯片/内核：RK3568 4×Cortex-A55 2.0GHz；RK3588 4×A76 + 4×A55
- 存储/SDK 版本：2–16 GB LPDDR4/4X；eMMC / SPI NOR / microSD 启动；Debian 11/12 / Armbian / Rockchip Linux 5.10/6.1；libgpiod v2.x；rkdeveloptool
- 文档版本：Rockchip RK3568 Technical Reference Manual Part1/Part2（GPIO / IOMUX / PMU / 外设）
- 表型/平台组：外设/寄存器（linux-sbc）
- 核验日期：2026-12-16

## 12 个核心要点

1. **交叉编译/部署**：关键寄存器/接口工具链前缀 aarch64-linux-gnu- / arm-linux-gnueabihf- / riscv64-linux-gnu-；CMake toolchain；qemu-user；配置与用法：确认目标架构（arm64/armhf/riscv64）与 libc 版本；静态编译或拷贝所需库；易错/边界：Exec format error 多为架构不匹配；GLIBC 版本不匹配需在目标或容器中编译。
2. **内核模块** 寄存器组：/lib/modules/\$(uname -r)/build；insmod/modprobe/lsmod/depmod/modinfo；dmesg；使用要点：out-of-tree 模块编译；设备树匹配 compatible；platform/i2c/spi 驱动框架；限制条件：内核头文件缺失/版本不匹配；模块签名/安全启动限制；probe 顺序；初始化前先确认外设时钟/引脚复用与复位值。
3. **系统服务 / 日志** — 配置入口 systemd unit；journalctl；cron；/etc/rc.local（旧）；开机自启应用服务；Restart=on-failure；日志持久化；边界条件：服务环境变量/工作目录；权限；死循环脚本占满 CPU；看门狗/自动重启；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
4. **权限 / 用户 / 安全**：关键寄存器/接口 gpio/i2c/spi/dialout/video 组；udev 规则；SSH 密钥；sudo；配置与用法：最小权限运行应用；关闭默认密码；防火墙（ufw/nftables）；易错/边界：改组成员需重新登录；root 运行服务风险；默认密码暴露公网。
5. **PWM** 寄存器组：/sys/class/pwm/pwmchipN/pwmX/{period,duty_cycle,enable}；新内核 pwm cdev；使用要点：PWM 由 SoC 控制器与 pinctrl 提供；period 单位 ns；duty_cycle ≤ period；限制条件：节点无法 export：pinctrl 未配置/被占用；不同板卡 PWM 引脚与通道映射不同；初始化前先确认外设时钟/引脚复用与复位值。
6. **pinctrl / pinmux** — 配置入口设备树 pinctrl 节点；RK/util `pinctrl`；Allwinner `sunxi-pinctrl`；RPi config.txt overlay；设备树中 pinctrl 状态需 okay；复用功能（GPIO/I2C/SPI/UART/PWM）互斥；改 dts 后重建 dtb/overlay；边界条件：同一引脚多个功能同时启用会冲突；dts 修改未生效先查实际加载 dtb 与 /proc/device-tree；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
7. **设备树 DT / Overlay**：关键寄存器/接口 dts/dtsi/dtb；dtc / fdtdump / fdtoverlay；/proc/device-tree；config.txt（Pi）/extlinux.conf（RK）；配置与用法：描述引脚复用、外设节点、GPIO 极性、status = "okay"；overlay 动态修改；易错/边界：dtb/内核版本匹配；overlay 名称/路径/兼容字符串；修改后重启验证。
8. **CAN / SocketCAN** 寄存器组：can0；`ip link set can0 up type can bitrate 500000`；cansend/candump；python-can；使用要点：需要 CAN 控制器驱动/SPI CAN HAT 与设备树 overlay；总线 120Ω 终端；限制条件：bus-off 需检查终端/波特率/接线；`ip link` 报错看 dmesg 驱动 probe；初始化前先确认外设时钟/引脚复用与复位值。
9. **硬件监控 / 调试** — 配置入口 dmesg -w、journalctl -k；lsusb/lspci/lsmod；gpioinfo/i2cdetect/spidev_test；先查驱动 probe、电源、时钟、引脚复用，再改应用代码；边界条件：内核版本/设备树/overlay 任一不匹配都可能表现成“硬件坏了”；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
10. **网络与远程访问**：关键寄存器/接口 `ssh`/`scp`/`rsync`；systemd-networkd/NetworkManager/ifupdown；`ip a`；配置与用法：首次启动可能需串口/HDMI 配置 Wi-Fi；SSH 密钥登录更安全；注意防火墙；易错/边界：找不到主机：IP 变化/mDNS/路由器 DHCP 租约；串口 console 可查启动日志与 IP。
11. **USB / 外设热插拔** 寄存器组：USB 主机控制器；udev；lsusb/dmesg；/dev/ttyUSBx、/dev/videoX；使用要点：USB 转串口/摄像头/存储热插拔；udev 规则持久化设备名；限制条件：供电不足导致枚举失败；USB 设备权限；驱动缺失（CH340/CP210x 等）；初始化前先确认外设时钟/引脚复用与复位值。
12. **GPIO 字符设备** — 配置入口 /dev/gpiochipN；libgpiod v2 API（gpiod_chip_open / line request）；/sys/class/gpio（旧）；request 输出/输入/中断线；bias 上拉/下拉/禁用；消费电子标签；边界条件：不同内核/libgpiod 版本 API 不同；引脚可能被驱动占用；权限/udev 组；调试时先用最小寄存器读回/状态寄存器确认外设就绪。

## 对照表

| 外设/寄存器组 | 关键寄存器/地址/位域 | 配置/用法要点 | 易错与边界 |
| --- | --- | --- | --- |
| 交叉编译/部署 | 工具链前缀 aarch64-linux-gnu- / arm-linux-gnueabihf- / riscv64-linux-gnu-；CMake toolchain；qemu-user | 确认目标架构（arm64/armhf/riscv64）与 libc 版本；静态编译或拷贝所需库 | Exec format error 多为架构不匹配；GLIBC 版本不匹配需在目标或容器中编译 |
| 内核模块 | /lib/modules/\$(uname -r)/build；insmod/modprobe/lsmod/depmod/modinfo；dmesg | out-of-tree 模块编译；设备树匹配 compatible；platform/i2c/spi 驱动框架 | 内核头文件缺失/版本不匹配；模块签名/安全启动限制；probe 顺序 |
| 系统服务 / 日志 | systemd unit；journalctl；cron；/etc/rc.local（旧） | 开机自启应用服务；Restart=on-failure；日志持久化 | 服务环境变量/工作目录；权限；死循环脚本占满 CPU；看门狗/自动重启 |
| 权限 / 用户 / 安全 | gpio/i2c/spi/dialout/video 组；udev 规则；SSH 密钥；sudo | 最小权限运行应用；关闭默认密码；防火墙（ufw/nftables） | 改组成员需重新登录；root 运行服务风险；默认密码暴露公网 |
| PWM | /sys/class/pwm/pwmchipN/pwmX/{period,duty_cycle,enable}；新内核 pwm cdev | PWM 由 SoC 控制器与 pinctrl 提供；period 单位 ns；duty_cycle ≤ period | 节点无法 export：pinctrl 未配置/被占用；不同板卡 PWM 引脚与通道映射不同 |
| pinctrl / pinmux | 设备树 pinctrl 节点；RK/util 'pinctrl'；Allwinner 'sunxi-pinctrl'；RPi config.txt overlay | 设备树中 pinctrl 状态需 okay；复用功能（GPIO/I2C/SPI/UART/PWM）互斥；改 dts 后重建 dtb/overlay | 同一引脚多个功能同时启用会冲突；dts 修改未生效先查实际加载 dtb 与 /proc/device-tree |

## 命令 / 代码片段

```bash
# RK3568/RK3566/RK3588 引脚与总线排查片段
gpiodetect
gpioinfo | head -40
i2cdetect -y 1 2>/dev/null || true
ls /dev/spidev* /dev/i2c-* 2>/dev/null || true
cat /proc/device-tree/model 2>/dev/null || true
# 备注：交叉编译/部署；修改 /boot/firmware/config.txt 或设备树 overlay 后需重启
```

## 使用与核验建议

阅读顺序建议：先看 12 个核心要点建立 RK3568/RK3566/RK3588「交叉编译/部署」边界，再查对照表定位引脚/寄存器/命令，最后按命令片段在 Rock 5B (RK3588) 上小步验证并记录版本与日期。

## 易错点与边界条件

- 易错点：Exec format error 多为架构不匹配；GLIBC 版本不匹配需在目标或容器中编译。
- 边界条件：内核头文件缺失/版本不匹配；模块签名/安全启动限制；probe 顺序。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 RK3568/RK3566/RK3588 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 RK3568/RK3566/RK3588 迁到全志 H3/H6/A64/D1 时：先核对目标平台 Pin Definitions/设备树中与「交叉编译/部署」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「交叉编译/部署」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

## 来源与口径

- Rockchip RK3568 Technical Reference Manual Part1/Part2（GPIO / IOMUX / PMU / 外设）
- Rockchip RK3588 Technical Reference Manual（2026-12 核验版）
- Rockchip Linux SDK Documentation: pinctrl, dts, rkdeveloptool
- RK3568/RK3566/RK3588 Reference Manual / TRM 外设寄存器章节（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：外设/寄存器 / r01-rockchip-periph-010](./r01-rockchip-periph-010.md)

---

**上一篇**：[RK3568/RK3566/RK3588 外设/寄存器速查表：I2C 控制器（Orange Pi](./r01-rockchip-periph-006.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[RK3568/RK3566/RK3588 外设/寄存器速查表：I2C（Firefly ITX-3](./r01-rockchip-periph-008.md)
