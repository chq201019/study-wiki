---
title: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 外设/寄存器速查表：交叉编译/部署（LicheeRV Dock (D1)）"
description: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 外设/寄存器速查表：交叉编译/部署；适用 LicheeRV Dock (D1) 与 Debian / Ubuntu / Armbian / JetPack 6.x；libgpiod v2.x；config-pin / Jetson.GPIO。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/外设/寄存器"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "外设/寄存器"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson / LicheeRV Dock (D1) / Debian / Ubuntu / Armbian / JetPack 6.x；libgpiod v2.x；config-pin / Jetson.GPIO"
sources:
  - "BeagleBone Black System Reference Manual Rev C（P8/P9 header & pinmux）"
  - "NVIDIA Jetson Linux Developer Guide & Jetson Orin Nano Carrier Board Spec（2026-12 核验）"
  - "LicheeRV Dock / NanoPi / Orange Pi Hardware Documentation（2026-12 核验）"
  - "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson Reference Manual / TRM 外设寄存器章节（2026-12 核验）"
---

# BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 外设/寄存器速查表：交叉编译/部署（LicheeRV Dock (D1)）

> **适用型号/版本**：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson（代表型号：LicheeRV Dock (D1)）｜ **SDK/工具链**：Debian / Ubuntu / Armbian / JetPack 6.x；libgpiod v2.x；config-pin / Jetson.GPIO ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：LicheeRV Dock (D1)（BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson）
- 芯片/内核：Cortex-A7/A53/A55/A76/A78 + RISC-V（按板卡）
- 存储/SDK 版本：512 MB–16 GB LPDDR/DDR；microSD / eMMC / NVMe 启动；Debian / Ubuntu / Armbian / JetPack 6.x；libgpiod v2.x；config-pin / Jetson.GPIO
- 文档版本：BeagleBone Black System Reference Manual Rev C（P8/P9 header & pinmux）
- 表型/平台组：外设/寄存器（linux-sbc）
- 核验日期：2026-12-16

## 12 个核心要点

1. **交叉编译/部署**：关键寄存器/接口工具链前缀 aarch64-linux-gnu- / arm-linux-gnueabihf- / riscv64-linux-gnu-；CMake toolchain；qemu-user；配置与用法：确认目标架构（arm64/armhf/riscv64）与 libc 版本；静态编译或拷贝所需库；易错/边界：Exec format error 多为架构不匹配；GLIBC 版本不匹配需在目标或容器中编译。
2. **pinctrl / pinmux** 寄存器组：设备树 pinctrl 节点（rockchip,pins / sunxi-pins / brcm,pins）；config.txt/dtoverlay；config-pin（BBB）；使用要点：复用功能选择与上下拉/驱动强度；不同 SoC 的 pinmux 控制器与引脚命名不同；限制条件：同一引脚冲突导致驱动 probe 失败；修改设备树需重新编译 dtb/overlay 并重启；初始化前先确认外设时钟/引脚复用与复位值。
3. **内核模块与驱动** — 配置入口 `insmod`/`modprobe`/`lsmod`/`modinfo`；/lib/modules/\$(uname -r)/build；编写 out-of-tree 模块需目标内核头文件与正确 ARCH/CROSS_COMPILE；边界条件：内核版本升级后外部模块需重新编译(A Vermagic)；dmesg 查 probe 错误；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
4. **权限与 udev**：关键寄存器/接口 gpio/i2c/spi/dialout 组；/etc/udev/rules.d/*.rules；配置与用法：将用户加入对应组并重新登录；为自定义 USB 设备写 udev 规则；易错/边界：只改组未重新登录不生效；root 运行 GUI 应用可能带来环境差异。
5. **权限 / 用户 / 安全** 寄存器组：gpio/i2c/spi/dialout/video 组；udev 规则；SSH 密钥；sudo；使用要点：最小权限运行应用；关闭默认密码；防火墙（ufw/nftables）；限制条件：改组成员需重新登录；root 运行服务风险；默认密码暴露公网；初始化前先确认外设时钟/引脚复用与复位值。
6. **温度/供电/时钟** — 配置入口 /sys/class/thermal/thermal_zoneN/temp；vcgencmd（Pi）；cpufreq；RTC /dev/rtcN；查看温度/降频/供电状态；RTC 电池与 hwclock；CPU governor；边界条件：非树莓派无 vcgencmd；供电不足/过热导致 throttle；RTC 无电池时时间丢失；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
7. **SPI**：关键寄存器/接口 /dev/spidevB.C；spidev ioctl SPI_IOC_MESSAGE；spidev_test；配置与用法：设备树启用 spidev 节点与 CS 数量；模式 0–3、max_speed_hz、bits_per_word 配置；易错/边界：设备节点不存在多为 overlay/dts 未启用；多从机需多个 CS；长排线降频。
8. **存储与启动** 寄存器组：microSD/eMMC/NVMe/SPI NOR；bootloader（U-Boot/UEFI/EEPROM/bootrom）；刷机工具；使用要点：镜像烧录（dd/rpi-imager/rkdeveloptool/sunxi-fel/balenaEtcher）；备份原系统；限制条件：写错设备名会覆盖系统盘；供电不足掉盘；启动介质顺序/引导配置；初始化前先确认外设时钟/引脚复用与复位值。
9. **ADC / IIO** — 配置入口 /sys/bus/iio/devices/iio:deviceN/in_voltageX_raw/scale；libiio；外接 ADS1115；读取 raw 与 scale 换算；BBB 内部 ADC 上限 1.8V；外接 ADC 通过 I2C/SPI；边界条件：输入必须限幅；ADC 参考电压/分压比影响结果；不要直接把 5V 接入 3.3V ADC；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
10. **硬件监控 / 调试**：关键寄存器/接口 dmesg -w、journalctl -k；lsusb/lspci/lsmod；gpioinfo/i2cdetect/spidev_test；配置与用法：先查驱动 probe、电源、时钟、引脚复用，再改应用代码；易错/边界：内核版本/设备树/overlay 任一不匹配都可能表现成“硬件坏了”。
11. **ADC / IIO** 寄存器组：IIO 子系统 /sys/bus/iio/devices/iio:deviceN/；libiio；外接 ADS1115/SPI ADC；使用要点：读取 raw/scale/offset；触发缓冲；BBB 内部 ADC（1.8V 上限）；限制条件：输入限幅；参考电压/分压；驱动未 probe 时 /sys/bus/iio 不存在；初始化前先确认外设时钟/引脚复用与复位值。
12. **CAN / SocketCAN** — 配置入口 can0；ip link set can0 up type can bitrate；cansend/candump；python-can；SocketCAN 帧结构；CAN 控制器驱动/SPI CAN HAT 设备树节点；120Ω 终端；边界条件：bus-off/被动错误；终端/波特率；驱动 probe 失败看 dmesg；调试时先用最小寄存器读回/状态寄存器确认外设就绪。

## 对照表

| 外设/寄存器组 | 关键寄存器/地址/位域 | 配置/用法要点 | 易错与边界 |
| --- | --- | --- | --- |
| 交叉编译/部署 | 工具链前缀 aarch64-linux-gnu- / arm-linux-gnueabihf- / riscv64-linux-gnu-；CMake toolchain；qemu-user | 确认目标架构（arm64/armhf/riscv64）与 libc 版本；静态编译或拷贝所需库 | Exec format error 多为架构不匹配；GLIBC 版本不匹配需在目标或容器中编译 |
| pinctrl / pinmux | 设备树 pinctrl 节点（rockchip,pins / sunxi-pins / brcm,pins）；config.txt/dtoverlay；config-pin（BBB） | 复用功能选择与上下拉/驱动强度；不同 SoC 的 pinmux 控制器与引脚命名不同 | 同一引脚冲突导致驱动 probe 失败；修改设备树需重新编译 dtb/overlay 并重启 |
| 内核模块与驱动 | 'insmod'/'modprobe'/'lsmod'/'modinfo'；/lib/modules/\$(uname -r)/build | 编写 out-of-tree 模块需目标内核头文件与正确 ARCH/CROSS_COMPILE | 内核版本升级后外部模块需重新编译(A Vermagic)；dmesg 查 probe 错误 |
| 权限与 udev | gpio/i2c/spi/dialout 组；/etc/udev/rules.d/*.rules | 将用户加入对应组并重新登录；为自定义 USB 设备写 udev 规则 | 只改组未重新登录不生效；root 运行 GUI 应用可能带来环境差异 |
| 权限 / 用户 / 安全 | gpio/i2c/spi/dialout/video 组；udev 规则；SSH 密钥；sudo | 最小权限运行应用；关闭默认密码；防火墙（ufw/nftables） | 改组成员需重新登录；root 运行服务风险；默认密码暴露公网 |
| 温度/供电/时钟 | /sys/class/thermal/thermal_zoneN/temp；vcgencmd（Pi）；cpufreq；RTC /dev/rtcN | 查看温度/降频/供电状态；RTC 电池与 hwclock；CPU governor | 非树莓派无 vcgencmd；供电不足/过热导致 throttle；RTC 无电池时时间丢失 |

## 命令 / 代码片段

```bash
# BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 引脚与总线排查片段
gpiodetect
gpioinfo | head -40
i2cdetect -y 1 2>/dev/null || true
ls /dev/spidev* /dev/i2c-* 2>/dev/null || true
cat /proc/device-tree/model 2>/dev/null || true
# 备注：交叉编译/部署；修改 /boot/firmware/config.txt 或设备树 overlay 后需重启
```

## 使用与核验建议

把本表当作 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 的「交叉编译/部署」检查单：硬件上先查 LicheeRV Dock (D1) 的引脚复用/电平与去耦，软件上再核对时钟、初始化顺序与错误处理，最后用逻辑分析仪或示波器复测。

## 易错点与边界条件

- 易错点：Exec format error 多为架构不匹配；GLIBC 版本不匹配需在目标或容器中编译。
- 边界条件：同一引脚冲突导致驱动 probe 失败；修改设备树需重新编译 dtb/overlay 并重启。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从全志 H3/H6/A64/D1 迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 时：先核对目标平台 Pin Definitions/设备树中与「交叉编译/部署」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「交叉编译/部署」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

## 来源与口径

- BeagleBone Black System Reference Manual Rev C（P8/P9 header & pinmux）
- NVIDIA Jetson Linux Developer Guide & Jetson Orin Nano Carrier Board Spec（2026-12 核验）
- LicheeRV Dock / NanoPi / Orange Pi Hardware Documentation（2026-12 核验）
- BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson Reference Manual / TRM 外设寄存器章节（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：外设/寄存器 / r01-other-sbc-periph-013](./r01-other-sbc-periph-013.md)

---

**上一篇**：[BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 外设/寄存](./r01-other-sbc-periph-013.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 外设/寄存](./r01-other-sbc-periph-015.md)
