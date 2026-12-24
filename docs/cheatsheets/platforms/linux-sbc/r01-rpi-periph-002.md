---
title: "树莓派 3/4/5/Zero 外设/寄存器速查表：存储与启动（Raspberry Pi 4B (4/8GB)）"
description: "树莓派 3/4/5/Zero 外设/寄存器速查表：存储与启动；适用 Raspberry Pi 4B (4/8GB) 与 Raspberry Pi OS Bookworm/Trixie 64-bit / kernel 6.6/6.12；libgpiod v2.x / gpiozero。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/外设/寄存器"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "外设/寄存器"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "树莓派 3/4/5/Zero / Raspberry Pi 4B (4/8GB) / Raspberry Pi OS Bookworm/Trixie 64-bit / kernel 6.6/6.12；libgpiod v2.x / gpiozero"
sources:
  - "Raspberry Pi Documentation: GPIO, Device Trees, config.txt（raspberrypi.com/documentation, 2026-12 核验）"
  - "BCM2711 ARM Peripherals Datasheet / BCM2712 & RP1 Documentation"
  - "Raspberry Pi OS Bookworm/Trixie Release Notes & Linux kernel 6.6/6.12 pinctrl docs"
  - "树莓派 3/4/5/Zero Reference Manual / TRM 外设寄存器章节（2026-12 核验）"
---

# 树莓派 3/4/5/Zero 外设/寄存器速查表：存储与启动（Raspberry Pi 4B (4/8GB)）

> **适用型号/版本**：树莓派 3/4/5/Zero（代表型号：Raspberry Pi 4B (4/8GB)）｜ **SDK/工具链**：Raspberry Pi OS Bookworm/Trixie 64-bit / kernel 6.6/6.12；libgpiod v2.x / gpiozero ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：Raspberry Pi 4B (4/8GB)（树莓派 3/4/5/Zero）
- 芯片/内核：BCM2837 (A53) / BCM2711 (A72) / BCM2712 (A76) + RP1（Pi 5）
- 存储/SDK 版本：512 MB–8 GB LPDDR；启动介质 microSD / USB / NVMe（Pi 5）；Raspberry Pi OS Bookworm/Trixie 64-bit / kernel 6.6/6.12；libgpiod v2.x / gpiozero
- 文档版本：Raspberry Pi Documentation: GPIO, Device Trees, config.txt（raspberrypi.com/documentation, 2026-12 核验）
- 表型/平台组：外设/寄存器（linux-sbc）
- 核验日期：2026-12-16

## 12 个核心要点

1. **存储与启动**：关键寄存器/接口 microSD/eMMC/NVMe/SPI NOR；bootloader（U-Boot/UEFI/EEPROM/bootrom）；刷机工具；配置与用法：镜像烧录（dd/rpi-imager/rkdeveloptool/sunxi-fel/balenaEtcher）；备份原系统；易错/边界：写错设备名会覆盖系统盘；供电不足掉盘；启动介质顺序/引导配置。
2. **SPI 控制器** 寄存器组：/dev/spidevB.C；spidev ioctl（SPI_IOC_WR_MODE/SPI_IOC_MESSAGE）；spidev_test；使用要点：设备树 spidev 节点；max_speed_hz、mode、bits_per_word；CS 数量；限制条件：节点不存在：spidev 未启用/CS 未配置；多从机 CS 冲突；回环测试验证；初始化前先确认外设时钟/引脚复用与复位值。
3. **I2C 控制器** — 配置入口 /dev/i2c-N；i2c-dev ioctl I2C_SLAVE/I2C_RDWR；i2cdetect/i2cget/i2cset/i2ctransfer；smbus2；内核 I2C adapter；设备树节点/overlay 使能；7/10-bit 地址；时钟频率；边界条件：Remote I/O error 多为 wiring/地址/上拉；SMBus 块传输限制；i2c 权限组；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
4. **DMA**：关键寄存器/接口 DMA_CHx_READ_ADDR / WRITE_ADDR / TRANS_COUNT / CTRL_TRIG / INTR；配置与用法：12 通道，支持 DREQ 触发（ADC/SPI/PIO 等）；链式传输/循环模式；易错/边界：DMA 通道有限，冲突时需重排；高速传输注意总线仲裁。
5. **ADC / IIO** 寄存器组：IIO 子系统 /sys/bus/iio/devices/iio:deviceN/；libiio；外接 ADS1115/SPI ADC；使用要点：读取 raw/scale/offset；触发缓冲；BBB 内部 ADC（1.8V 上限）；限制条件：输入限幅；参考电压/分压；驱动未 probe 时 /sys/bus/iio 不存在；初始化前先确认外设时钟/引脚复用与复位值。
6. **XIP / QSPI Flash** — 配置入口 XIP_CTRL / XIP_SSI / XIP_BASE（0x10000000）；代码默认从外部 QSPI Flash XIP 执行；Bootrom 启动链；UF2 写入 Flash；边界条件：擦除/写 Flash 时 XIP 访问会停顿，需在 RAM 运行或关中断；UF2 family ID 正确；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
7. **时钟与复位**：关键寄存器/接口 CLOCKS_CLK_REF_CTRL / CLK_SYS_CTRL / CLK_PERI_CTRL / RESETS_RESET / XOSC / PLL_SYS / PLL_USB / WATCHDOG；配置与用法：外部晶振 12MHz 经 PLL 生成 133MHz（RP2040）/150MHz（RP2350）；clock tree 计算查 datasheet；易错/边界：改 PLL 需按 datasheet 顺序配置与等待 lock；XOSC 启动失败会卡在时钟初始化。
8. **网络** 寄存器组：以太网/Wi-Fi；systemd-networkd / NetworkManager / ifupdown；ssh/scp/rsync；使用要点：IP 获取/DHCP/静态 IP；SSH 密钥登录；mDNS（.local）；限制条件：无网络时用串口 console 查 IP；rfkill 软阻塞 Wi-Fi；防火墙/路由器隔离；初始化前先确认外设时钟/引脚复用与复位值。
9. **PWM** — 配置入口 /sys/class/pwm/pwmchipN/；新内核 PWM cdev（/dev/pwmchipN）；设备树 pwm 节点；export 通道，period/duty_cycle/enable；polarity；驱动强度/引脚复用；边界条件：pwmchip 编号/通道映射按内核与板卡；period/duty 单位 ns；overlay 未生效；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
10. **内核模块**：关键寄存器/接口 /lib/modules/\$(uname -r)/build；insmod/modprobe/lsmod/depmod/modinfo；dmesg；配置与用法：out-of-tree 模块编译；设备树匹配 compatible；platform/i2c/spi 驱动框架；易错/边界：内核头文件缺失/版本不匹配；模块签名/安全启动限制；probe 顺序。
11. **SIO / 双核** 寄存器组：SIO_GPIO_OUT/OE/IN / SIO_CPUID / SIO_FIFO_ST / SIO_FIFO_WR/RD / 自旋锁；使用要点：SIO 直接快速访问 GPIO；双核用 FIFO/自旋锁同步；MicroPython `_thread` 或 pico-sdk multicore；限制条件：双核共享外设寄存器需加锁；FIFO 满/空会阻塞，避免死锁；初始化前先确认外设时钟/引脚复用与复位值。
12. **温度/供电/时钟** — 配置入口 /sys/class/thermal/thermal_zoneN/temp；vcgencmd（Pi）；cpufreq；RTC /dev/rtcN；查看温度/降频/供电状态；RTC 电池与 hwclock；CPU governor；边界条件：非树莓派无 vcgencmd；供电不足/过热导致 throttle；RTC 无电池时时间丢失；调试时先用最小寄存器读回/状态寄存器确认外设就绪。

## 对照表

| 外设/寄存器组 | 关键寄存器/地址/位域 | 配置/用法要点 | 易错与边界 |
| --- | --- | --- | --- |
| 存储与启动 | microSD/eMMC/NVMe/SPI NOR；bootloader（U-Boot/UEFI/EEPROM/bootrom）；刷机工具 | 镜像烧录（dd/rpi-imager/rkdeveloptool/sunxi-fel/balenaEtcher）；备份原系统 | 写错设备名会覆盖系统盘；供电不足掉盘；启动介质顺序/引导配置 |
| SPI 控制器 | /dev/spidevB.C；spidev ioctl（SPI_IOC_WR_MODE/SPI_IOC_MESSAGE）；spidev_test | 设备树 spidev 节点；max_speed_hz、mode、bits_per_word；CS 数量 | 节点不存在：spidev 未启用/CS 未配置；多从机 CS 冲突；回环测试验证 |
| I2C 控制器 | /dev/i2c-N；i2c-dev ioctl I2C_SLAVE/I2C_RDWR；i2cdetect/i2cget/i2cset/i2ctransfer；smbus2 | 内核 I2C adapter；设备树节点/overlay 使能；7/10-bit 地址；时钟频率 | Remote I/O error 多为 wiring/地址/上拉；SMBus 块传输限制；i2c 权限组 |
| DMA | DMA_CHx_READ_ADDR / WRITE_ADDR / TRANS_COUNT / CTRL_TRIG / INTR | 12 通道，支持 DREQ 触发（ADC/SPI/PIO 等）；链式传输/循环模式 | DMA 通道有限，冲突时需重排；高速传输注意总线仲裁 |
| ADC / IIO | IIO 子系统 /sys/bus/iio/devices/iio:deviceN/；libiio；外接 ADS1115/SPI ADC | 读取 raw/scale/offset；触发缓冲；BBB 内部 ADC（1.8V 上限） | 输入限幅；参考电压/分压；驱动未 probe 时 /sys/bus/iio 不存在 |
| XIP / QSPI Flash | XIP_CTRL / XIP_SSI / XIP_BASE（0x10000000） | 代码默认从外部 QSPI Flash XIP 执行；Bootrom 启动链；UF2 写入 Flash | 擦除/写 Flash 时 XIP 访问会停顿，需在 RAM 运行或关中断；UF2 family ID 正确 |

## 命令 / 代码片段

```bash
# 树莓派 3/4/5/Zero 引脚与总线排查片段
gpiodetect
gpioinfo | head -40
i2cdetect -y 1 2>/dev/null || true
ls /dev/spidev* /dev/i2c-* 2>/dev/null || true
cat /proc/device-tree/model 2>/dev/null || true
# 备注：存储与启动；修改 /boot/firmware/config.txt 或设备树 overlay 后需重启
```

## 使用与核验建议

把本表当作树莓派 3/4/5/Zero 的「存储与启动」检查单：硬件上先查 Raspberry Pi 4B (4/8GB) 的引脚复用/电平与去耦，软件上再核对时钟、初始化顺序与错误处理，最后用逻辑分析仪或示波器复测。

## 易错点与边界条件

- 易错点：写错设备名会覆盖系统盘；供电不足掉盘；启动介质顺序/引导配置。
- 边界条件：节点不存在：spidev 未启用/CS 未配置；多从机 CS 冲突；回环测试验证。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以树莓派 3/4/5/Zero 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从全志 H3/H6/A64/D1 迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 时：先核对目标平台 Pin Definitions/设备树中与「存储与启动」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「存储与启动」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：外设/寄存器 / r01-rpi-periph-001](./r01-rpi-periph-001.md)

---

**上一篇**：[树莓派 3/4/5/Zero 外设/寄存器速查表：DMA（Raspberry Pi 3B+](./r01-rpi-periph-001.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[树莓派 3/4/5/Zero 外设/寄存器速查表：系统服务 / 日志（Raspberry Pi](./r01-rpi-periph-003.md)
