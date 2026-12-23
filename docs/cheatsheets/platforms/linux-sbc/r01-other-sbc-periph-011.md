---
title: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 外设/寄存器速查表：网络（BeagleBone Black）"
description: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 外设/寄存器速查表：网络；适用 BeagleBone Black 与 Debian / Ubuntu / Armbian / JetPack 6.x；libgpiod v2.x；config-pin / Jetson.GPIO。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/外设/寄存器"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "外设/寄存器"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson / BeagleBone Black / Debian / Ubuntu / Armbian / JetPack 6.x；libgpiod v2.x；config-pin / Jetson.GPIO"
sources:
  - "BeagleBone Black System Reference Manual Rev C（P8/P9 header & pinmux）"
  - "NVIDIA Jetson Linux Developer Guide & Jetson Orin Nano Carrier Board Spec（2026-12 核验）"
  - "LicheeRV Dock / NanoPi / Orange Pi Hardware Documentation（2026-12 核验）"
  - "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson Reference Manual / TRM 外设寄存器章节（2026-12 核验）"
---

# BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 外设/寄存器速查表：网络（BeagleBone Black）

> **适用型号/版本**：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson（代表型号：BeagleBone Black）｜ **SDK/工具链**：Debian / Ubuntu / Armbian / JetPack 6.x；libgpiod v2.x；config-pin / Jetson.GPIO ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：BeagleBone Black（BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson）
- 芯片/内核：Cortex-A7/A53/A55/A76/A78 + RISC-V（按板卡）
- 存储/SDK 版本：512 MB–16 GB LPDDR/DDR；microSD / eMMC / NVMe 启动；Debian / Ubuntu / Armbian / JetPack 6.x；libgpiod v2.x；config-pin / Jetson.GPIO
- 文档版本：BeagleBone Black System Reference Manual Rev C（P8/P9 header & pinmux）
- 表型/平台组：外设/寄存器（linux-sbc）
- 核验日期：2026-12-16

## 12 个核心要点

1. **网络**：关键寄存器/接口以太网/Wi-Fi；systemd-networkd / NetworkManager / ifupdown；ssh/scp/rsync；配置与用法：IP 获取/DHCP/静态 IP；SSH 密钥登录；mDNS（.local）；易错/边界：无网络时用串口 console 查 IP；rfkill 软阻塞 Wi-Fi；防火墙/路由器隔离。
2. **温度/供电/时钟** 寄存器组：/sys/class/thermal/thermal_zoneN/temp；vcgencmd（Pi）；cpufreq；RTC /dev/rtcN；使用要点：查看温度/降频/供电状态；RTC 电池与 hwclock；CPU governor；限制条件：非树莓派无 vcgencmd；供电不足/过热导致 throttle；RTC 无电池时时间丢失；初始化前先确认外设时钟/引脚复用与复位值。
3. **SPI 控制器** — 配置入口 /dev/spidevB.C；spidev ioctl（SPI_IOC_WR_MODE/SPI_IOC_MESSAGE）；spidev_test；设备树 spidev 节点；max_speed_hz、mode、bits_per_word；CS 数量；边界条件：节点不存在：spidev 未启用/CS 未配置；多从机 CS 冲突；回环测试验证；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
4. **SPI**：关键寄存器/接口 /dev/spidevB.C；spidev ioctl SPI_IOC_MESSAGE；spidev_test；配置与用法：设备树启用 spidev 节点与 CS 数量；模式 0–3、max_speed_hz、bits_per_word 配置；易错/边界：设备节点不存在多为 overlay/dts 未启用；多从机需多个 CS；长排线降频。
5. **ADC / IIO** 寄存器组：IIO 子系统 /sys/bus/iio/devices/iio:deviceN/；libiio；外接 ADS1115/SPI ADC；使用要点：读取 raw/scale/offset；触发缓冲；BBB 内部 ADC（1.8V 上限）；限制条件：输入限幅；参考电压/分压；驱动未 probe 时 /sys/bus/iio 不存在；初始化前先确认外设时钟/引脚复用与复位值。
6. **存储与启动** — 配置入口 microSD/eMMC/NVMe/SPI NOR；bootloader（U-Boot/UEFI/EEPROM/bootrom）；刷机工具；镜像烧录（dd/rpi-imager/rkdeveloptool/sunxi-fel/balenaEtcher）；备份原系统；边界条件：写错设备名会覆盖系统盘；供电不足掉盘；启动介质顺序/引导配置；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
7. **I2C**：关键寄存器/接口 /dev/i2c-N；i2c-dev ioctl I2C_SLAVE/I2C_RDWR；smbus2；i2c-tools；配置与用法：需要内核 I2C 控制器驱动与设备树启用；外接 4.7kΩ 上拉；`i2cdetect -y N` 扫描；易错/边界：Remote I/O error 常见于地址错/接线/上拉/时钟拉伸；i2c-tools 需安装且用户有 i2c 组权限。
8. **GPIO 字符设备** 寄存器组：/dev/gpiochipN；libgpiod v2 API（gpiod_chip_open / line request）；/sys/class/gpio（旧）；使用要点：request 输出/输入/中断线；bias 上拉/下拉/禁用；消费电子标签；限制条件：不同内核/libgpiod 版本 API 不同；引脚可能被驱动占用；权限/udev 组；初始化前先确认外设时钟/引脚复用与复位值。
9. **设备树** — 配置入口 dts/dtsi/dtb；`dtc -I dtb -O dts`；overlay；/proc/device-tree；设备树描述引脚复用、外设使能与 GPIO 极性/编号；修改后需部署到 boot 分区；边界条件：dtb 与内核版本不匹配会导致启动失败；overlay 路径/文件名/兼容字符串错误会静默不生效；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
10. **交叉编译 / 部署**：关键寄存器/接口 aarch64-linux-gnu-* / arm-linux-gnueabihf-* / riscv64-linux-gnu-*；CMake toolchain；scp/rsync；配置与用法：目标架构与 libc 匹配；内核模块需目标内核头文件；容器/qemu-user 构建；易错/边界：Exec format error 架构不对；GLIBC 版本不兼容；内核模块 vermagic 不匹配。
11. **电源与热管理** 寄存器组：/sys/class/thermal/thermal_zone*/temp；vcgencmd（Pi）；`dmesg | grep -i voltage`；使用要点：供电不足导致降频/重启/USB 掉线；检查电源适配器电流与线缆压降；限制条件：vcgencmd 仅树莓派有效；其他板卡读 thermal sysfs/厂商工具；过热先改善散热；初始化前先确认外设时钟/引脚复用与复位值。
12. **CAN / SocketCAN** — 配置入口 can0；`ip link set can0 up type can bitrate 500000`；cansend/candump；python-can；需要 CAN 控制器驱动/SPI CAN HAT 与设备树 overlay；总线 120Ω 终端；边界条件：bus-off 需检查终端/波特率/接线；`ip link` 报错看 dmesg 驱动 probe；调试时先用最小寄存器读回/状态寄存器确认外设就绪。

## 对照表

| 外设/寄存器组 | 关键寄存器/地址/位域 | 配置/用法要点 | 易错与边界 |
| --- | --- | --- | --- |
| 网络 | 以太网/Wi-Fi；systemd-networkd / NetworkManager / ifupdown；ssh/scp/rsync | IP 获取/DHCP/静态 IP；SSH 密钥登录；mDNS（.local） | 无网络时用串口 console 查 IP；rfkill 软阻塞 Wi-Fi；防火墙/路由器隔离 |
| 温度/供电/时钟 | /sys/class/thermal/thermal_zoneN/temp；vcgencmd（Pi）；cpufreq；RTC /dev/rtcN | 查看温度/降频/供电状态；RTC 电池与 hwclock；CPU governor | 非树莓派无 vcgencmd；供电不足/过热导致 throttle；RTC 无电池时时间丢失 |
| SPI 控制器 | /dev/spidevB.C；spidev ioctl（SPI_IOC_WR_MODE/SPI_IOC_MESSAGE）；spidev_test | 设备树 spidev 节点；max_speed_hz、mode、bits_per_word；CS 数量 | 节点不存在：spidev 未启用/CS 未配置；多从机 CS 冲突；回环测试验证 |
| SPI | /dev/spidevB.C；spidev ioctl SPI_IOC_MESSAGE；spidev_test | 设备树启用 spidev 节点与 CS 数量；模式 0–3、max_speed_hz、bits_per_word 配置 | 设备节点不存在多为 overlay/dts 未启用；多从机需多个 CS；长排线降频 |
| ADC / IIO | IIO 子系统 /sys/bus/iio/devices/iio:deviceN/；libiio；外接 ADS1115/SPI ADC | 读取 raw/scale/offset；触发缓冲；BBB 内部 ADC（1.8V 上限） | 输入限幅；参考电压/分压；驱动未 probe 时 /sys/bus/iio 不存在 |
| 存储与启动 | microSD/eMMC/NVMe/SPI NOR；bootloader（U-Boot/UEFI/EEPROM/bootrom）；刷机工具 | 镜像烧录（dd/rpi-imager/rkdeveloptool/sunxi-fel/balenaEtcher）；备份原系统 | 写错设备名会覆盖系统盘；供电不足掉盘；启动介质顺序/引导配置 |

## 命令 / 代码片段

```bash
# BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 引脚与总线排查片段
gpiodetect
gpioinfo | head -40
i2cdetect -y 1 2>/dev/null || true
ls /dev/spidev* /dev/i2c-* 2>/dev/null || true
cat /proc/device-tree/model 2>/dev/null || true
# 备注：网络；修改 /boot/firmware/config.txt 或设备树 overlay 后需重启
```

## 使用与核验建议

阅读顺序建议：先看 12 个核心要点建立 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson「网络」边界，再查对照表定位引脚/寄存器/命令，最后按命令片段在 BeagleBone Black 上小步验证并记录版本与日期。

## 易错点与边界条件

- 易错点：无网络时用串口 console 查 IP；rfkill 软阻塞 Wi-Fi；防火墙/路由器隔离。
- 边界条件：非树莓派无 vcgencmd；供电不足/过热导致 throttle；RTC 无电池时时间丢失。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从树莓派 3/4/5/Zero 迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 时：先核对目标平台 Pin Definitions/设备树中与「网络」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「网络」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：外设/寄存器 / r01-other-sbc-periph-007](./r01-other-sbc-periph-007.md)

---

**上一篇**：[BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 外设/寄存](./r01-other-sbc-periph-010.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 外设/寄存](./r01-other-sbc-periph-012.md)
