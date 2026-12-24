---
title: "树莓派 3/4/5/Zero 外设/寄存器速查表：SPI 控制器（Raspberry Pi Zero 2 W）"
description: "树莓派 3/4/5/Zero 外设/寄存器速查表：SPI 控制器；适用 Raspberry Pi Zero 2 W 与 Raspberry Pi OS Bookworm/Trixie 64-bit / kernel 6.6/6.12；libgpiod v2.x / gpiozero。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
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

# 树莓派 3/4/5/Zero 外设/寄存器速查表：SPI 控制器（Raspberry Pi Zero 2 W）

> **适用型号/版本**：树莓派 3/4/5/Zero（代表型号：Raspberry Pi Zero 2 W）｜ **SDK/工具链**：Raspberry Pi OS Bookworm/Trixie 64-bit / kernel 6.6/6.12；libgpiod v2.x / gpiozero ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：Raspberry Pi Zero 2 W（树莓派 3/4/5/Zero）
- 芯片/内核：BCM2837 (A53) / BCM2711 (A72) / BCM2712 (A76) + RP1（Pi 5）
- 存储/SDK 版本：512 MB–8 GB LPDDR；启动介质 microSD / USB / NVMe（Pi 5）；Raspberry Pi OS Bookworm/Trixie 64-bit / kernel 6.6/6.12；libgpiod v2.x / gpiozero
- 文档版本：Raspberry Pi Documentation: GPIO, Device Trees, config.txt（raspberrypi.com/documentation, 2026-12 核验）
- 表型/平台组：外设/寄存器（linux-sbc）
- 核验日期：2026-12-16

## 12 个核心要点

1. **SPI 控制器**：关键寄存器/接口 /dev/spidevB.C；spidev ioctl（SPI_IOC_WR_MODE/SPI_IOC_MESSAGE）；spidev_test；配置与用法：设备树 spidev 节点；max_speed_hz、mode、bits_per_word；CS 数量；易错/边界：节点不存在：spidev 未启用/CS 未配置；多从机 CS 冲突；回环测试验证。
2. **音频 / 显示 / 摄像头** 寄存器组：ALSA/PulseAudio/PipeWire；DRM/KMS、libcamera、V4L2；使用要点：HDMI/DSI 显示；CSI 摄像头；I2S 音频 codec 设备树；限制条件：设备树/overlay 配置；权限 video/render 组；摄像头驱动与 libcamera 栈差异；初始化前先确认外设时钟/引脚复用与复位值。
3. **DMA** — 配置入口 DMA_CHx_READ_ADDR / WRITE_ADDR / TRANS_COUNT / CTRL_TRIG / INTR；12 通道，支持 DREQ 触发（ADC/SPI/PIO 等）；链式传输/循环模式；边界条件：DMA 通道有限，冲突时需重排；高速传输注意总线仲裁；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
4. **存储与启动**：关键寄存器/接口 microSD/eMMC/NVMe/SPI NOR；bootloader（U-Boot/UEFI/EEPROM/bootrom）；刷机工具；配置与用法：镜像烧录（dd/rpi-imager/rkdeveloptool/sunxi-fel/balenaEtcher）；备份原系统；易错/边界：写错设备名会覆盖系统盘；供电不足掉盘；启动介质顺序/引导配置。
5. **ADC / 温度传感器** 寄存器组：ADC_CS / ADC_RESULT / ADC_FIFO / ADC_DIV / ADC_INTR；使用要点：12-bit SAR，GP26–28（ADC0–2）与内部温度/VSYS 通道；输入 0–3.3V；限制条件：ADC 引脚非 5V 容忍；采样需配置 DIV 与 FIFO；RP2350 ADC 通道/配置不同；初始化前先确认外设时钟/引脚复用与复位值。
6. **GPIO 字符设备** — 配置入口 /dev/gpiochipN；libgpiod v2 API（gpiod_chip_open / line request）；/sys/class/gpio（旧）；request 输出/输入/中断线；bias 上拉/下拉/禁用；消费电子标签；边界条件：不同内核/libgpiod 版本 API 不同；引脚可能被驱动占用；权限/udev 组；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
7. **XIP / QSPI Flash**：关键寄存器/接口 XIP_CTRL / XIP_SSI / XIP_BASE（0x10000000）；配置与用法：代码默认从外部 QSPI Flash XIP 执行；Bootrom 启动链；UF2 写入 Flash；易错/边界：擦除/写 Flash 时 XIP 访问会停顿，需在 RAM 运行或关中断；UF2 family ID 正确。
8. **ADC / IIO** 寄存器组：IIO 子系统 /sys/bus/iio/devices/iio:deviceN/；libiio；外接 ADS1115/SPI ADC；使用要点：读取 raw/scale/offset；触发缓冲；BBB 内部 ADC（1.8V 上限）；限制条件：输入限幅；参考电压/分压；驱动未 probe 时 /sys/bus/iio 不存在；初始化前先确认外设时钟/引脚复用与复位值。
9. **权限 / 用户 / 安全** — 配置入口 gpio/i2c/spi/dialout/video 组；udev 规则；SSH 密钥；sudo；最小权限运行应用；关闭默认密码；防火墙（ufw/nftables）；边界条件：改组成员需重新登录；root 运行服务风险；默认密码暴露公网；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
10. **pinctrl / pinmux**：关键寄存器/接口设备树 pinctrl 节点（rockchip,pins / sunxi-pins / brcm,pins）；config.txt/dtoverlay；config-pin（BBB）；配置与用法：复用功能选择与上下拉/驱动强度；不同 SoC 的 pinmux 控制器与引脚命名不同；易错/边界：同一引脚冲突导致驱动 probe 失败；修改设备树需重新编译 dtb/overlay 并重启。
11. **内核模块** 寄存器组：/lib/modules/\$(uname -r)/build；insmod/modprobe/lsmod/depmod/modinfo；dmesg；使用要点：out-of-tree 模块编译；设备树匹配 compatible；platform/i2c/spi 驱动框架；限制条件：内核头文件缺失/版本不匹配；模块签名/安全启动限制；probe 顺序；初始化前先确认外设时钟/引脚复用与复位值。
12. **USB 设备/主机** — 配置入口 USB_CTRL / USB_SIE_CTRL / USB_SIE_STATUS / USB_DPRAM / USB_EPx；RP2040 内置 USB 1.1 Full-Speed；TinyUSB 栈；D+/D- 为专用引脚（非 GPIO）；边界条件：使用 USB 时 TinyUSB 配置与中断优先级；Pico W/2 W 的 USB 与无线共用供电注意；调试时先用最小寄存器读回/状态寄存器确认外设就绪。

## 对照表

| 外设/寄存器组 | 关键寄存器/地址/位域 | 配置/用法要点 | 易错与边界 |
| --- | --- | --- | --- |
| SPI 控制器 | /dev/spidevB.C；spidev ioctl（SPI_IOC_WR_MODE/SPI_IOC_MESSAGE）；spidev_test | 设备树 spidev 节点；max_speed_hz、mode、bits_per_word；CS 数量 | 节点不存在：spidev 未启用/CS 未配置；多从机 CS 冲突；回环测试验证 |
| 音频 / 显示 / 摄像头 | ALSA/PulseAudio/PipeWire；DRM/KMS、libcamera、V4L2 | HDMI/DSI 显示；CSI 摄像头；I2S 音频 codec 设备树 | 设备树/overlay 配置；权限 video/render 组；摄像头驱动与 libcamera 栈差异 |
| DMA | DMA_CHx_READ_ADDR / WRITE_ADDR / TRANS_COUNT / CTRL_TRIG / INTR | 12 通道，支持 DREQ 触发（ADC/SPI/PIO 等）；链式传输/循环模式 | DMA 通道有限，冲突时需重排；高速传输注意总线仲裁 |
| 存储与启动 | microSD/eMMC/NVMe/SPI NOR；bootloader（U-Boot/UEFI/EEPROM/bootrom）；刷机工具 | 镜像烧录（dd/rpi-imager/rkdeveloptool/sunxi-fel/balenaEtcher）；备份原系统 | 写错设备名会覆盖系统盘；供电不足掉盘；启动介质顺序/引导配置 |
| ADC / 温度传感器 | ADC_CS / ADC_RESULT / ADC_FIFO / ADC_DIV / ADC_INTR | 12-bit SAR，GP26–28（ADC0–2）与内部温度/VSYS 通道；输入 0–3.3V | ADC 引脚非 5V 容忍；采样需配置 DIV 与 FIFO；RP2350 ADC 通道/配置不同 |
| GPIO 字符设备 | /dev/gpiochipN；libgpiod v2 API（gpiod_chip_open / line request）；/sys/class/gpio（旧） | request 输出/输入/中断线；bias 上拉/下拉/禁用；消费电子标签 | 不同内核/libgpiod 版本 API 不同；引脚可能被驱动占用；权限/udev 组 |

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

在 Raspberry Pi Zero 2 W 上落实「SPI 控制器」时，建议先跑最小例程验证时钟与串口，再接入本表列出的外设/命令；遇到异常按「供电→时钟→复位/BOOT→引脚复用→电平→协议」顺序排除。

## 易错点与边界条件

- 易错点：节点不存在：spidev 未启用/CS 未配置；多从机 CS 冲突；回环测试验证。
- 边界条件：设备树/overlay 配置；权限 video/render 组；摄像头驱动与 libcamera 栈差异。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以树莓派 3/4/5/Zero 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从树莓派 3/4/5/Zero 迁到 RK3568/RK3566/RK3588 时：先核对目标平台 Pin Definitions/设备树中与「SPI 控制器」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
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
- [相关速查表：外设/寄存器 / r01-rpi-periph-012](./r01-rpi-periph-012.md)

---

**上一篇**：[树莓派 3/4/5/Zero 外设/寄存器速查表：SIO / 双核（Raspberry Pi 5](./r01-rpi-periph-018.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[树莓派 3/4/5/Zero 外设/寄存器速查表：SPI 控制器（Raspberry Pi Ze](./r01-rpi-periph-020.md)
