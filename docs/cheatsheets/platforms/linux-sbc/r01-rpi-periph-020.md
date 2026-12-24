---
title: "树莓派 3/4/5/Zero 外设/寄存器速查表：SPI 控制器（Raspberry Pi Zero W）"
description: "树莓派 3/4/5/Zero 外设/寄存器速查表：SPI 控制器；适用 Raspberry Pi Zero W 与 Raspberry Pi OS Bookworm/Trixie 64-bit / kernel 6.6/6.12；libgpiod v2.x / gpiozero。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/外设/寄存器"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "外设/寄存器"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "树莓派 3/4/5/Zero / Raspberry Pi Zero W / Raspberry Pi OS Bookworm/Trixie 64-bit / kernel 6.6/6.12；libgpiod v2.x / gpiozero"
sources:
  - "Raspberry Pi Documentation: GPIO, Device Trees, config.txt（raspberrypi.com/documentation, 2026-12 核验）"
  - "BCM2711 ARM Peripherals Datasheet / BCM2712 & RP1 Documentation"
  - "Raspberry Pi OS Bookworm/Trixie Release Notes & Linux kernel 6.6/6.12 pinctrl docs"
  - "树莓派 3/4/5/Zero Reference Manual / TRM 外设寄存器章节（2026-12 核验）"
---

# 树莓派 3/4/5/Zero 外设/寄存器速查表：SPI 控制器（Raspberry Pi Zero W）

> **适用型号/版本**：树莓派 3/4/5/Zero（代表型号：Raspberry Pi Zero W）｜ **SDK/工具链**：Raspberry Pi OS Bookworm/Trixie 64-bit / kernel 6.6/6.12；libgpiod v2.x / gpiozero ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：Raspberry Pi Zero W（树莓派 3/4/5/Zero）
- 芯片/内核：BCM2837 (A53) / BCM2711 (A72) / BCM2712 (A76) + RP1（Pi 5）
- 存储/SDK 版本：512 MB–8 GB LPDDR；启动介质 microSD / USB / NVMe（Pi 5）；Raspberry Pi OS Bookworm/Trixie 64-bit / kernel 6.6/6.12；libgpiod v2.x / gpiozero
- 文档版本：Raspberry Pi Documentation: GPIO, Device Trees, config.txt（raspberrypi.com/documentation, 2026-12 核验）
- 表型/平台组：外设/寄存器（linux-sbc）
- 核验日期：2026-12-16

## 12 个核心要点

1. **SPI 控制器**：关键寄存器/接口 /dev/spidevB.C；spidev ioctl（SPI_IOC_WR_MODE/SPI_IOC_MESSAGE）；spidev_test；配置与用法：设备树 spidev 节点；max_speed_hz、mode、bits_per_word；CS 数量；易错/边界：节点不存在：spidev 未启用/CS 未配置；多从机 CS 冲突；回环测试验证。
2. **USB / 外设热插拔** 寄存器组：USB 主机控制器；udev；lsusb/dmesg；/dev/ttyUSBx、/dev/videoX；使用要点：USB 转串口/摄像头/存储热插拔；udev 规则持久化设备名；限制条件：供电不足导致枚举失败；USB 设备权限；驱动缺失（CH340/CP210x 等）；初始化前先确认外设时钟/引脚复用与复位值。
3. **SIO / 双核** — 配置入口 SIO_GPIO_OUT/OE/IN / SIO_CPUID / SIO_FIFO_ST / SIO_FIFO_WR/RD / 自旋锁；SIO 直接快速访问 GPIO；双核用 FIFO/自旋锁同步；MicroPython `_thread` 或 pico-sdk multicore；边界条件：双核共享外设寄存器需加锁；FIFO 满/空会阻塞，避免死锁；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
4. **PIO 状态机**：关键寄存器/接口 PIO_CTRL / PIO_TXF0–3 / PIO_RXF0–3 / PIO_INSTR_MEM0–31 / SMx_CLKDIV / SMx_EXECCTRL / SMx_SHIFTCTRL / SMx_PINCTRL；配置与用法：每 PIO 4 个状态机、32 条指令共享；可自定义 WS2812/DVI/传感器时序；程序需 pioasm 编译；易错/边界：指令内存 32 条且状态机共享；超长程序需拆分/用 SPI 等硬件外设替代。
5. **音频 / 显示 / 摄像头** 寄存器组：ALSA/PulseAudio/PipeWire；DRM/KMS、libcamera、V4L2；使用要点：HDMI/DSI 显示；CSI 摄像头；I2S 音频 codec 设备树；限制条件：设备树/overlay 配置；权限 video/render 组；摄像头驱动与 libcamera 栈差异；初始化前先确认外设时钟/引脚复用与复位值。
6. **I2C 控制器** — 配置入口 /dev/i2c-N；i2c-dev ioctl I2C_SLAVE/I2C_RDWR；i2cdetect/i2cget/i2cset/i2ctransfer；smbus2；内核 I2C adapter；设备树节点/overlay 使能；7/10-bit 地址；时钟频率；边界条件：Remote I/O error 多为 wiring/地址/上拉；SMBus 块传输限制；i2c 权限组；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
7. **XIP / QSPI Flash**：关键寄存器/接口 XIP_CTRL / XIP_SSI / XIP_BASE（0x10000000）；配置与用法：代码默认从外部 QSPI Flash XIP 执行；Bootrom 启动链；UF2 写入 Flash；易错/边界：擦除/写 Flash 时 XIP 访问会停顿，需在 RAM 运行或关中断；UF2 family ID 正确。
8. **UART** 寄存器组：/dev/ttySx、/dev/ttyAMAx、/dev/ttyUSBx；termios；minicom/picocom/stty；使用要点：设备树 uart 节点；波特率/校验/流控；控制台占用串口需释放；限制条件：console 占用；权限 dialout；3.3V TTL vs RS232；TX/RX/GND 接法；初始化前先确认外设时钟/引脚复用与复位值。
9. **硬件监控 / 调试** — 配置入口 dmesg -w、journalctl -k；lsusb/lspci/lsmod；gpioinfo/i2cdetect/spidev_test；先查驱动 probe、电源、时钟、引脚复用，再改应用代码；边界条件：内核版本/设备树/overlay 任一不匹配都可能表现成“硬件坏了”；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
10. **内核模块**：关键寄存器/接口 /lib/modules/\$(uname -r)/build；insmod/modprobe/lsmod/depmod/modinfo；dmesg；配置与用法：out-of-tree 模块编译；设备树匹配 compatible；platform/i2c/spi 驱动框架；易错/边界：内核头文件缺失/版本不匹配；模块签名/安全启动限制；probe 顺序。
11. **DMA** 寄存器组：DMA_CHx_READ_ADDR / WRITE_ADDR / TRANS_COUNT / CTRL_TRIG / INTR；使用要点：12 通道，支持 DREQ 触发（ADC/SPI/PIO 等）；链式传输/循环模式；限制条件：DMA 通道有限，冲突时需重排；高速传输注意总线仲裁；初始化前先确认外设时钟/引脚复用与复位值。
12. **pinctrl / pinmux** — 配置入口设备树 pinctrl 节点（rockchip,pins / sunxi-pins / brcm,pins）；config.txt/dtoverlay；config-pin（BBB）；复用功能选择与上下拉/驱动强度；不同 SoC 的 pinmux 控制器与引脚命名不同；边界条件：同一引脚冲突导致驱动 probe 失败；修改设备树需重新编译 dtb/overlay 并重启；调试时先用最小寄存器读回/状态寄存器确认外设就绪。

## 对照表

| 外设/寄存器组 | 关键寄存器/地址/位域 | 配置/用法要点 | 易错与边界 |
| --- | --- | --- | --- |
| SPI 控制器 | /dev/spidevB.C；spidev ioctl（SPI_IOC_WR_MODE/SPI_IOC_MESSAGE）；spidev_test | 设备树 spidev 节点；max_speed_hz、mode、bits_per_word；CS 数量 | 节点不存在：spidev 未启用/CS 未配置；多从机 CS 冲突；回环测试验证 |
| USB / 外设热插拔 | USB 主机控制器；udev；lsusb/dmesg；/dev/ttyUSBx、/dev/videoX | USB 转串口/摄像头/存储热插拔；udev 规则持久化设备名 | 供电不足导致枚举失败；USB 设备权限；驱动缺失（CH340/CP210x 等） |
| SIO / 双核 | SIO_GPIO_OUT/OE/IN / SIO_CPUID / SIO_FIFO_ST / SIO_FIFO_WR/RD / 自旋锁 | SIO 直接快速访问 GPIO；双核用 FIFO/自旋锁同步；MicroPython '_thread' 或 pico-sdk multicore | 双核共享外设寄存器需加锁；FIFO 满/空会阻塞，避免死锁 |
| PIO 状态机 | PIO_CTRL / PIO_TXF0–3 / PIO_RXF0–3 / PIO_INSTR_MEM0–31 / SMx_CLKDIV / SMx_EXECCTRL / SMx_SHIFTCTRL / SMx_PINCTRL | 每 PIO 4 个状态机、32 条指令共享；可自定义 WS2812/DVI/传感器时序；程序需 pioasm 编译 | 指令内存 32 条且状态机共享；超长程序需拆分/用 SPI 等硬件外设替代 |
| 音频 / 显示 / 摄像头 | ALSA/PulseAudio/PipeWire；DRM/KMS、libcamera、V4L2 | HDMI/DSI 显示；CSI 摄像头；I2S 音频 codec 设备树 | 设备树/overlay 配置；权限 video/render 组；摄像头驱动与 libcamera 栈差异 |
| I2C 控制器 | /dev/i2c-N；i2c-dev ioctl I2C_SLAVE/I2C_RDWR；i2cdetect/i2cget/i2cset/i2ctransfer；smbus2 | 内核 I2C adapter；设备树节点/overlay 使能；7/10-bit 地址；时钟频率 | Remote I/O error 多为 wiring/地址/上拉；SMBus 块传输限制；i2c 权限组 |

## 命令 / 代码片段

```bash
# 树莓派 3/4/5/Zero 引脚与总线排查片段
gpiodetect
gpioinfo | head -40
i2cdetect -y 1 2>/dev/null || true
ls /dev/spidev* /dev/i2c-* 2>/dev/null || true
cat /proc/device-tree/model 2>/dev/null || true
# 备注：SPI 控制器；修改 /boot/firmware/config.txt 或设备树 overlay 后需重启
```

## 使用与核验建议

本页聚焦树莓派 3/4/5/Zero 的「SPI 控制器」：设计/调试阶段先核对数据手册对应章节与板卡原理图，保留 Raspberry Pi Zero W 的调试与恢复入口；量产前对电气边界、错误码与命令版本做二次复核。

## 易错点与边界条件

- 易错点：节点不存在：spidev 未启用/CS 未配置；多从机 CS 冲突；回环测试验证。
- 边界条件：供电不足导致枚举失败；USB 设备权限；驱动缺失（CH340/CP210x 等）。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以树莓派 3/4/5/Zero 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从全志 H3/H6/A64/D1 迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 时：先核对目标平台 Pin Definitions/设备树中与「SPI 控制器」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「SPI 控制器」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：外设/寄存器 / r01-rpi-periph-014](./r01-rpi-periph-014.md)

---

**上一篇**：[树莓派 3/4/5/Zero 外设/寄存器速查表：SPI 控制器（Raspberry Pi Ze](./r01-rpi-periph-019.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[树莓派 3/4/5/Zero 外设/寄存器速查表：网络（Raspberry Pi 3B+ · R](./r01-rpi-periph-021.md)
