---
title: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 外设/寄存器速查表：SPI 控制器（NanoPi R5S）"
description: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 外设/寄存器速查表：SPI 控制器；适用 NanoPi R5S 与 Debian / Ubuntu / Armbian / JetPack 6.x；libgpiod v2.x；config-pin / Jetson.GPIO。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/外设/寄存器"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "外设/寄存器"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson / NanoPi R5S / Debian / Ubuntu / Armbian / JetPack 6.x；libgpiod v2.x；config-pin / Jetson.GPIO"
sources:
  - "BeagleBone Black System Reference Manual Rev C（P8/P9 header & pinmux）"
  - "NVIDIA Jetson Linux Developer Guide & Jetson Orin Nano Carrier Board Spec（2026-12 核验）"
  - "LicheeRV Dock / NanoPi / Orange Pi Hardware Documentation（2026-12 核验）"
  - "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson Reference Manual / TRM 外设寄存器章节（2026-12 核验）"
---

# BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 外设/寄存器速查表：SPI 控制器（NanoPi R5S）

> **适用型号/版本**：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson（代表型号：NanoPi R5S）｜ **SDK/工具链**：Debian / Ubuntu / Armbian / JetPack 6.x；libgpiod v2.x；config-pin / Jetson.GPIO ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：NanoPi R5S（BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson）
- 芯片/内核：Cortex-A7/A53/A55/A76/A78 + RISC-V（按板卡）
- 存储/SDK 版本：512 MB–16 GB LPDDR/DDR；microSD / eMMC / NVMe 启动；Debian / Ubuntu / Armbian / JetPack 6.x；libgpiod v2.x；config-pin / Jetson.GPIO
- 文档版本：BeagleBone Black System Reference Manual Rev C（P8/P9 header & pinmux）
- 表型/平台组：外设/寄存器（linux-sbc）
- 核验日期：2026-12-16

## 12 个核心要点

1. **SPI 控制器**：关键寄存器/接口 /dev/spidevB.C；spidev ioctl（SPI_IOC_WR_MODE/SPI_IOC_MESSAGE）；spidev_test；配置与用法：设备树 spidev 节点；max_speed_hz、mode、bits_per_word；CS 数量；易错/边界：节点不存在：spidev 未启用/CS 未配置；多从机 CS 冲突；回环测试验证。
2. **交叉编译/部署** 寄存器组：工具链前缀 aarch64-linux-gnu- / arm-linux-gnueabihf- / riscv64-linux-gnu-；CMake toolchain；qemu-user；使用要点：确认目标架构（arm64/armhf/riscv64）与 libc 版本；静态编译或拷贝所需库；限制条件：Exec format error 多为架构不匹配；GLIBC 版本不匹配需在目标或容器中编译；初始化前先确认外设时钟/引脚复用与复位值。
3. **pinctrl / pinmux** — 配置入口设备树 pinctrl 节点（rockchip,pins / sunxi-pins / brcm,pins）；config.txt/dtoverlay；config-pin（BBB）；复用功能选择与上下拉/驱动强度；不同 SoC 的 pinmux 控制器与引脚命名不同；边界条件：同一引脚冲突导致驱动 probe 失败；修改设备树需重新编译 dtb/overlay 并重启；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
4. **启动与固件**：关键寄存器/接口 Bootloader（U-Boot/EEPROM/bootrom）；Pi config.txt / RK u-boot / sunxi boot0+u-boot / Jetson UEFI；配置与用法：不同板卡引导链不同；刷机/救砖工具（rpi-eeprom-update、rkdeveloptool、sunxi-fel、jetson flash）；易错/边界：刷写错误镜像可能无法启动；先备份原镜像/EEPROM；Maskrom/FEL 模式需要正确按键与 USB 驱动。
5. **电源与热管理** 寄存器组：/sys/class/thermal/thermal_zone*/temp；vcgencmd（Pi）；`dmesg | grep -i voltage`；使用要点：供电不足导致降频/重启/USB 掉线；检查电源适配器电流与线缆压降；限制条件：vcgencmd 仅树莓派有效；其他板卡读 thermal sysfs/厂商工具；过热先改善散热；初始化前先确认外设时钟/引脚复用与复位值。
6. **UART / console** — 配置入口 /dev/ttySx、/dev/ttyAMAx、/dev/ttyUSBx；termios；stty/minicom/picocom；配置波特率/数据位/校验/流控；确认不被 console 占用；用户加入 dialout 组；边界条件：收不到数据：TX/RX 反接、GND 未共地、console 占用、baud 不匹配、3.3V/5V 电平；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
7. **I2C 控制器**：关键寄存器/接口 /dev/i2c-N；i2c-dev ioctl I2C_SLAVE/I2C_RDWR；i2cdetect/i2cget/i2cset/i2ctransfer；smbus2；配置与用法：内核 I2C adapter；设备树节点/overlay 使能；7/10-bit 地址；时钟频率；易错/边界：Remote I/O error 多为 wiring/地址/上拉；SMBus 块传输限制；i2c 权限组。
8. **GPIO 字符设备（libgpiod）** 寄存器组：/dev/gpiochipN；libgpiod v2 line request（offset/direction/bias/edge）；使用要点：`gpiodetect`/`gpioinfo` 查 chip/line；v2 API 使用 line settings 请求输出/输入/中断；限制条件：不同发行版 libgpiod v1/v2 语法/API 不同；引脚可能被内核驱动占用（Device or resource busy）；初始化前先确认外设时钟/引脚复用与复位值。
9. **内核模块** — 配置入口 /lib/modules/\$(uname -r)/build；insmod/modprobe/lsmod/depmod/modinfo；dmesg；out-of-tree 模块编译；设备树匹配 compatible；platform/i2c/spi 驱动框架；边界条件：内核头文件缺失/版本不匹配；模块签名/安全启动限制；probe 顺序；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
10. **ADC / IIO**：关键寄存器/接口 IIO 子系统 /sys/bus/iio/devices/iio:deviceN/；libiio；外接 ADS1115/SPI ADC；配置与用法：读取 raw/scale/offset；触发缓冲；BBB 内部 ADC（1.8V 上限）；易错/边界：输入限幅；参考电压/分压；驱动未 probe 时 /sys/bus/iio 不存在。
11. **网络** 寄存器组：以太网/Wi-Fi；systemd-networkd / NetworkManager / ifupdown；ssh/scp/rsync；使用要点：IP 获取/DHCP/静态 IP；SSH 密钥登录；mDNS（.local）；限制条件：无网络时用串口 console 查 IP；rfkill 软阻塞 Wi-Fi；防火墙/路由器隔离；初始化前先确认外设时钟/引脚复用与复位值。
12. **设备树** — 配置入口 dts/dtsi/dtb；`dtc -I dtb -O dts`；overlay；/proc/device-tree；设备树描述引脚复用、外设使能与 GPIO 极性/编号；修改后需部署到 boot 分区；边界条件：dtb 与内核版本不匹配会导致启动失败；overlay 路径/文件名/兼容字符串错误会静默不生效；调试时先用最小寄存器读回/状态寄存器确认外设就绪。

## 对照表

| 外设/寄存器组 | 关键寄存器/地址/位域 | 配置/用法要点 | 易错与边界 |
| --- | --- | --- | --- |
| SPI 控制器 | /dev/spidevB.C；spidev ioctl（SPI_IOC_WR_MODE/SPI_IOC_MESSAGE）；spidev_test | 设备树 spidev 节点；max_speed_hz、mode、bits_per_word；CS 数量 | 节点不存在：spidev 未启用/CS 未配置；多从机 CS 冲突；回环测试验证 |
| 交叉编译/部署 | 工具链前缀 aarch64-linux-gnu- / arm-linux-gnueabihf- / riscv64-linux-gnu-；CMake toolchain；qemu-user | 确认目标架构（arm64/armhf/riscv64）与 libc 版本；静态编译或拷贝所需库 | Exec format error 多为架构不匹配；GLIBC 版本不匹配需在目标或容器中编译 |
| pinctrl / pinmux | 设备树 pinctrl 节点（rockchip,pins / sunxi-pins / brcm,pins）；config.txt/dtoverlay；config-pin（BBB） | 复用功能选择与上下拉/驱动强度；不同 SoC 的 pinmux 控制器与引脚命名不同 | 同一引脚冲突导致驱动 probe 失败；修改设备树需重新编译 dtb/overlay 并重启 |
| 启动与固件 | Bootloader（U-Boot/EEPROM/bootrom）；Pi config.txt / RK u-boot / sunxi boot0+u-boot / Jetson UEFI | 不同板卡引导链不同；刷机/救砖工具（rpi-eeprom-update、rkdeveloptool、sunxi-fel、jetson flash） | 刷写错误镜像可能无法启动；先备份原镜像/EEPROM；Maskrom/FEL 模式需要正确按键与 USB 驱动 |
| 电源与热管理 | /sys/class/thermal/thermal_zone*/temp；vcgencmd（Pi）；'dmesg \| grep -i voltage' | 供电不足导致降频/重启/USB 掉线；检查电源适配器电流与线缆压降 | vcgencmd 仅树莓派有效；其他板卡读 thermal sysfs/厂商工具；过热先改善散热 |
| UART / console | /dev/ttySx、/dev/ttyAMAx、/dev/ttyUSBx；termios；stty/minicom/picocom | 配置波特率/数据位/校验/流控；确认不被 console 占用；用户加入 dialout 组 | 收不到数据：TX/RX 反接、GND 未共地、console 占用、baud 不匹配、3.3V/5V 电平 |

## 命令 / 代码片段

```bash
# BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 引脚与总线排查片段
gpiodetect
gpioinfo | head -40
i2cdetect -y 1 2>/dev/null || true
ls /dev/spidev* /dev/i2c-* 2>/dev/null || true
cat /proc/device-tree/model 2>/dev/null || true
# 备注：SPI 控制器；修改 /boot/firmware/config.txt 或设备树 overlay 后需重启
```

## 使用与核验建议

本页聚焦 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 的「SPI 控制器」：设计/调试阶段先核对数据手册对应章节与板卡原理图，保留 NanoPi R5S 的调试与恢复入口；量产前对电气边界、错误码与命令版本做二次复核。

## 易错点与边界条件

- 易错点：节点不存在：spidev 未启用/CS 未配置；多从机 CS 冲突；回环测试验证。
- 边界条件：Exec format error 多为架构不匹配；GLIBC 版本不匹配需在目标或容器中编译。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从全志 H3/H6/A64/D1 迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 时：先核对目标平台 Pin Definitions/设备树中与「SPI 控制器」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「SPI 控制器」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：外设/寄存器 / r01-other-sbc-periph-001](./r01-other-sbc-periph-001.md)

---

**上一篇**：[BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 外设/寄存](./r01-other-sbc-periph-007.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 外设/寄存](./r01-other-sbc-periph-009.md)
