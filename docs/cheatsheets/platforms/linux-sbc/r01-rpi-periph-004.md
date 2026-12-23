---
title: "树莓派 3/4/5/Zero 外设/寄存器速查表：ADC / IIO（Raspberry Pi Zero 2 W）"
description: "树莓派 3/4/5/Zero 外设/寄存器速查表：ADC / IIO；适用 Raspberry Pi Zero 2 W 与 Raspberry Pi OS Bookworm/Trixie 64-bit / kernel 6.6/6.12；libgpiod v2.x / gpiozero。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/外设/寄存器"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "外设/寄存器"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "树莓派 3/4/5/Zero / Raspberry Pi Zero 2 W / Raspberry Pi OS Bookworm/Trixie 64-bit / kernel 6.6/6.12；libgpiod v2.x / gpiozero"
sources:
  - "Raspberry Pi Documentation: GPIO, Device Trees, config.txt（raspberrypi.com/documentation, 2026-12 核验）"
  - "BCM2711 ARM Peripherals Datasheet / BCM2712 & RP1 Documentation"
  - "Raspberry Pi OS Bookworm/Trixie Release Notes & Linux kernel 6.6/6.12 pinctrl docs"
  - "树莓派 3/4/5/Zero Reference Manual / TRM 外设寄存器章节（2026-12 核验）"
---

# 树莓派 3/4/5/Zero 外设/寄存器速查表：ADC / IIO（Raspberry Pi Zero 2 W）

> **适用型号/版本**：树莓派 3/4/5/Zero（代表型号：Raspberry Pi Zero 2 W）｜ **SDK/工具链**：Raspberry Pi OS Bookworm/Trixie 64-bit / kernel 6.6/6.12；libgpiod v2.x / gpiozero ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：Raspberry Pi Zero 2 W（树莓派 3/4/5/Zero）
- 芯片/内核：BCM2837 (A53) / BCM2711 (A72) / BCM2712 (A76) + RP1（Pi 5）
- 存储/SDK 版本：512 MB–8 GB LPDDR；启动介质 microSD / USB / NVMe（Pi 5）；Raspberry Pi OS Bookworm/Trixie 64-bit / kernel 6.6/6.12；libgpiod v2.x / gpiozero
- 文档版本：Raspberry Pi Documentation: GPIO, Device Trees, config.txt（raspberrypi.com/documentation, 2026-12 核验）
- 表型/平台组：外设/寄存器（linux-sbc）
- 核验日期：2026-12-16

## 12 个核心要点

1. **ADC / IIO**：关键寄存器/接口 IIO 子系统 /sys/bus/iio/devices/iio:deviceN/；libiio；外接 ADS1115/SPI ADC；配置与用法：读取 raw/scale/offset；触发缓冲；BBB 内部 ADC（1.8V 上限）；易错/边界：输入限幅；参考电压/分压；驱动未 probe 时 /sys/bus/iio 不存在。
2. **USB 设备/主机** 寄存器组：USB_CTRL / USB_SIE_CTRL / USB_SIE_STATUS / USB_DPRAM / USB_EPx；使用要点：RP2040 内置 USB 1.1 Full-Speed；TinyUSB 栈；D+/D- 为专用引脚（非 GPIO）；限制条件：使用 USB 时 TinyUSB 配置与中断优先级；Pico W/2 W 的 USB 与无线共用供电注意；初始化前先确认外设时钟/引脚复用与复位值。
3. **GPIO 功能复用** — 配置入口 GPIOx_CTRL（F0–F8：SPI/UART/I2C/PWM/SIO/PIO0/PIO1 等）；每个 GPIO 有独立 CTRL 寄存器选择功能；未用功能设为 PIO 或 SIO；上电默认为输入；边界条件：RP2350 有 PIO2 与更多功能选择（按 datasheet）；硬编码 F 编号可能失效；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
4. **CAN / SocketCAN**：关键寄存器/接口 can0；ip link set can0 up type can bitrate；cansend/candump；python-can；配置与用法：SocketCAN 帧结构；CAN 控制器驱动/SPI CAN HAT 设备树节点；120Ω 终端；易错/边界：bus-off/被动错误；终端/波特率；驱动 probe 失败看 dmesg。
5. **存储与启动** 寄存器组：microSD/eMMC/NVMe/SPI NOR；bootloader（U-Boot/UEFI/EEPROM/bootrom）；刷机工具；使用要点：镜像烧录（dd/rpi-imager/rkdeveloptool/sunxi-fel/balenaEtcher）；备份原系统；限制条件：写错设备名会覆盖系统盘；供电不足掉盘；启动介质顺序/引导配置；初始化前先确认外设时钟/引脚复用与复位值。
6. **DMA** — 配置入口 DMA_CHx_READ_ADDR / WRITE_ADDR / TRANS_COUNT / CTRL_TRIG / INTR；12 通道，支持 DREQ 触发（ADC/SPI/PIO 等）；链式传输/循环模式；边界条件：DMA 通道有限，冲突时需重排；高速传输注意总线仲裁；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
7. **系统服务 / 日志**：关键寄存器/接口 systemd unit；journalctl；cron；/etc/rc.local（旧）；配置与用法：开机自启应用服务；Restart=on-failure；日志持久化；易错/边界：服务环境变量/工作目录；权限；死循环脚本占满 CPU；看门狗/自动重启。
8. **PWM** 寄存器组：/sys/class/pwm/pwmchipN/；新内核 PWM cdev（/dev/pwmchipN）；设备树 pwm 节点；使用要点：export 通道，period/duty_cycle/enable；polarity；驱动强度/引脚复用；限制条件：pwmchip 编号/通道映射按内核与板卡；period/duty 单位 ns；overlay 未生效；初始化前先确认外设时钟/引脚复用与复位值。
9. **交叉编译 / 部署** — 配置入口 aarch64-linux-gnu-* / arm-linux-gnueabihf-* / riscv64-linux-gnu-*；CMake toolchain；scp/rsync；目标架构与 libc 匹配；内核模块需目标内核头文件；容器/qemu-user 构建；边界条件：Exec format error 架构不对；GLIBC 版本不兼容；内核模块 vermagic 不匹配；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
10. **GPIO 字符设备**：关键寄存器/接口 /dev/gpiochipN；libgpiod v2 API（gpiod_chip_open / line request）；/sys/class/gpio（旧）；配置与用法：request 输出/输入/中断线；bias 上拉/下拉/禁用；消费电子标签；易错/边界：不同内核/libgpiod 版本 API 不同；引脚可能被驱动占用；权限/udev 组。
11. **温度/供电/时钟** 寄存器组：/sys/class/thermal/thermal_zoneN/temp；vcgencmd（Pi）；cpufreq；RTC /dev/rtcN；使用要点：查看温度/降频/供电状态；RTC 电池与 hwclock；CPU governor；限制条件：非树莓派无 vcgencmd；供电不足/过热导致 throttle；RTC 无电池时时间丢失；初始化前先确认外设时钟/引脚复用与复位值。
12. **SPI 控制器** — 配置入口 /dev/spidevB.C；spidev ioctl（SPI_IOC_WR_MODE/SPI_IOC_MESSAGE）；spidev_test；设备树 spidev 节点；max_speed_hz、mode、bits_per_word；CS 数量；边界条件：节点不存在：spidev 未启用/CS 未配置；多从机 CS 冲突；回环测试验证；调试时先用最小寄存器读回/状态寄存器确认外设就绪。

## 对照表

| 外设/寄存器组 | 关键寄存器/地址/位域 | 配置/用法要点 | 易错与边界 |
| --- | --- | --- | --- |
| ADC / IIO | IIO 子系统 /sys/bus/iio/devices/iio:deviceN/；libiio；外接 ADS1115/SPI ADC | 读取 raw/scale/offset；触发缓冲；BBB 内部 ADC（1.8V 上限） | 输入限幅；参考电压/分压；驱动未 probe 时 /sys/bus/iio 不存在 |
| USB 设备/主机 | USB_CTRL / USB_SIE_CTRL / USB_SIE_STATUS / USB_DPRAM / USB_EPx | RP2040 内置 USB 1.1 Full-Speed；TinyUSB 栈；D+/D- 为专用引脚（非 GPIO） | 使用 USB 时 TinyUSB 配置与中断优先级；Pico W/2 W 的 USB 与无线共用供电注意 |
| GPIO 功能复用 | GPIOx_CTRL（F0–F8：SPI/UART/I2C/PWM/SIO/PIO0/PIO1 等） | 每个 GPIO 有独立 CTRL 寄存器选择功能；未用功能设为 PIO 或 SIO；上电默认为输入 | RP2350 有 PIO2 与更多功能选择（按 datasheet）；硬编码 F 编号可能失效 |
| CAN / SocketCAN | can0；ip link set can0 up type can bitrate；cansend/candump；python-can | SocketCAN 帧结构；CAN 控制器驱动/SPI CAN HAT 设备树节点；120Ω 终端 | bus-off/被动错误；终端/波特率；驱动 probe 失败看 dmesg |
| 存储与启动 | microSD/eMMC/NVMe/SPI NOR；bootloader（U-Boot/UEFI/EEPROM/bootrom）；刷机工具 | 镜像烧录（dd/rpi-imager/rkdeveloptool/sunxi-fel/balenaEtcher）；备份原系统 | 写错设备名会覆盖系统盘；供电不足掉盘；启动介质顺序/引导配置 |
| DMA | DMA_CHx_READ_ADDR / WRITE_ADDR / TRANS_COUNT / CTRL_TRIG / INTR | 12 通道，支持 DREQ 触发（ADC/SPI/PIO 等）；链式传输/循环模式 | DMA 通道有限，冲突时需重排；高速传输注意总线仲裁 |

## 命令 / 代码片段

```bash
# 树莓派 3/4/5/Zero 引脚与总线排查片段
gpiodetect
gpioinfo | head -40
i2cdetect -y 1 2>/dev/null || true
ls /dev/spidev* /dev/i2c-* 2>/dev/null || true
cat /proc/device-tree/model 2>/dev/null || true
# 备注：ADC / IIO；修改 /boot/firmware/config.txt 或设备树 overlay 后需重启
```

## 使用与核验建议

本页聚焦树莓派 3/4/5/Zero 的「ADC / IIO」：设计/调试阶段先核对数据手册对应章节与板卡原理图，保留 Raspberry Pi Zero 2 W 的调试与恢复入口；量产前对电气边界、错误码与命令版本做二次复核。

## 易错点与边界条件

- 易错点：输入限幅；参考电压/分压；驱动未 probe 时 /sys/bus/iio 不存在。
- 边界条件：使用 USB 时 TinyUSB 配置与中断优先级；Pico W/2 W 的 USB 与无线共用供电注意。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以树莓派 3/4/5/Zero 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 迁到 Linux pinmux/设备树/工具时：先核对目标平台 Pin Definitions/设备树中与「ADC / IIO」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「ADC / IIO」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

## 来源与口径

- Raspberry Pi Documentation: GPIO, Device Trees, config.txt（raspberrypi.com/documentation, 2026-12 核验）
- BCM2711 ARM Peripherals Datasheet / BCM2712 & RP1 Documentation
- Raspberry Pi OS Bookworm/Trixie Release Notes & Linux kernel 6.6/6.12 pinctrl docs
- 树莓派 3/4/5/Zero Reference Manual / TRM 外设寄存器章节（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：外设/寄存器 / r01-rpi-periph-006](./r01-rpi-periph-006.md)

---

**上一篇**：[树莓派 3/4/5/Zero 外设/寄存器速查表：系统服务 / 日志（Raspberry Pi](./r01-rpi-periph-003.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[树莓派 3/4/5/Zero 外设/寄存器速查表：硬件监控 / 调试（Raspberry Pi](./r01-rpi-periph-005.md)
