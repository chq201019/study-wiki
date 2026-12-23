---
title: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 外设/寄存器速查表：SPI（LicheeRV Dock (D1)）"
description: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 外设/寄存器速查表：SPI；适用 LicheeRV Dock (D1) 与 Debian / Ubuntu / Armbian / JetPack 6.x；libgpiod v2.x；config-pin / Jetson.GPIO。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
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

# BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 外设/寄存器速查表：SPI（LicheeRV Dock (D1)）

> **适用型号/版本**：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson（代表型号：LicheeRV Dock (D1)）｜ **SDK/工具链**：Debian / Ubuntu / Armbian / JetPack 6.x；libgpiod v2.x；config-pin / Jetson.GPIO ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：LicheeRV Dock (D1)（BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson）
- 芯片/内核：Cortex-A7/A53/A55/A76/A78 + RISC-V（按板卡）
- 存储/SDK 版本：512 MB–16 GB LPDDR/DDR；microSD / eMMC / NVMe 启动；Debian / Ubuntu / Armbian / JetPack 6.x；libgpiod v2.x；config-pin / Jetson.GPIO
- 文档版本：BeagleBone Black System Reference Manual Rev C（P8/P9 header & pinmux）
- 表型/平台组：外设/寄存器（linux-sbc）
- 核验日期：2026-12-16

## 12 个核心要点

1. **SPI**：关键寄存器/接口 /dev/spidevB.C；spidev ioctl SPI_IOC_MESSAGE；spidev_test；配置与用法：设备树启用 spidev 节点与 CS 数量；模式 0–3、max_speed_hz、bits_per_word 配置；易错/边界：设备节点不存在多为 overlay/dts 未启用；多从机需多个 CS；长排线降频。
2. **USB / 外设热插拔** 寄存器组：USB 主机控制器；udev；lsusb/dmesg；/dev/ttyUSBx、/dev/videoX；使用要点：USB 转串口/摄像头/存储热插拔；udev 规则持久化设备名；限制条件：供电不足导致枚举失败；USB 设备权限；驱动缺失（CH340/CP210x 等）；初始化前先确认外设时钟/引脚复用与复位值。
3. **音频 / 显示 / 摄像头** — 配置入口 ALSA/PulseAudio/PipeWire；DRM/KMS、libcamera、V4L2；HDMI/DSI 显示；CSI 摄像头；I2S 音频 codec 设备树；边界条件：设备树/overlay 配置；权限 video/render 组；摄像头驱动与 libcamera 栈差异；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
4. **设备树**：关键寄存器/接口 dts/dtsi/dtb；`dtc -I dtb -O dts`；overlay；/proc/device-tree；配置与用法：设备树描述引脚复用、外设使能与 GPIO 极性/编号；修改后需部署到 boot 分区；易错/边界：dtb 与内核版本不匹配会导致启动失败；overlay 路径/文件名/兼容字符串错误会静默不生效。
5. **SPI 控制器** 寄存器组：/dev/spidevB.C；spidev ioctl（SPI_IOC_WR_MODE/SPI_IOC_MESSAGE）；spidev_test；使用要点：设备树 spidev 节点；max_speed_hz、mode、bits_per_word；CS 数量；限制条件：节点不存在：spidev 未启用/CS 未配置；多从机 CS 冲突；回环测试验证；初始化前先确认外设时钟/引脚复用与复位值。
6. **存储与启动** — 配置入口 microSD/eMMC/NVMe/SPI NOR；bootloader（U-Boot/UEFI/EEPROM/bootrom）；刷机工具；镜像烧录（dd/rpi-imager/rkdeveloptool/sunxi-fel/balenaEtcher）；备份原系统；边界条件：写错设备名会覆盖系统盘；供电不足掉盘；启动介质顺序/引导配置；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
7. **硬件监控 / 调试**：关键寄存器/接口 dmesg -w、journalctl -k；lsusb/lspci/lsmod；gpioinfo/i2cdetect/spidev_test；配置与用法：先查驱动 probe、电源、时钟、引脚复用，再改应用代码；易错/边界：内核版本/设备树/overlay 任一不匹配都可能表现成“硬件坏了”。
8. **系统服务 / 日志** 寄存器组：systemd unit；journalctl；cron；/etc/rc.local（旧）；使用要点：开机自启应用服务；Restart=on-failure；日志持久化；限制条件：服务环境变量/工作目录；权限；死循环脚本占满 CPU；看门狗/自动重启；初始化前先确认外设时钟/引脚复用与复位值。
9. **I2C** — 配置入口 /dev/i2c-N；i2c-dev ioctl I2C_SLAVE/I2C_RDWR；smbus2；i2c-tools；需要内核 I2C 控制器驱动与设备树启用；外接 4.7kΩ 上拉；`i2cdetect -y N` 扫描；边界条件：Remote I/O error 常见于地址错/接线/上拉/时钟拉伸；i2c-tools 需安装且用户有 i2c 组权限；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
10. **CAN / SocketCAN**：关键寄存器/接口 can0；`ip link set can0 up type can bitrate 500000`；cansend/candump；python-can；配置与用法：需要 CAN 控制器驱动/SPI CAN HAT 与设备树 overlay；总线 120Ω 终端；易错/边界：bus-off 需检查终端/波特率/接线；`ip link` 报错看 dmesg 驱动 probe。
11. **GPIO 字符设备** 寄存器组：/dev/gpiochipN；libgpiod v2 API（gpiod_chip_open / line request）；/sys/class/gpio（旧）；使用要点：request 输出/输入/中断线；bias 上拉/下拉/禁用；消费电子标签；限制条件：不同内核/libgpiod 版本 API 不同；引脚可能被驱动占用；权限/udev 组；初始化前先确认外设时钟/引脚复用与复位值。
12. **ADC / IIO** — 配置入口 IIO 子系统 /sys/bus/iio/devices/iio:deviceN/；libiio；外接 ADS1115/SPI ADC；读取 raw/scale/offset；触发缓冲；BBB 内部 ADC（1.8V 上限）；边界条件：输入限幅；参考电压/分压；驱动未 probe 时 /sys/bus/iio 不存在；调试时先用最小寄存器读回/状态寄存器确认外设就绪。

## 对照表

| 外设/寄存器组 | 关键寄存器/地址/位域 | 配置/用法要点 | 易错与边界 |
| --- | --- | --- | --- |
| SPI | /dev/spidevB.C；spidev ioctl SPI_IOC_MESSAGE；spidev_test | 设备树启用 spidev 节点与 CS 数量；模式 0–3、max_speed_hz、bits_per_word 配置 | 设备节点不存在多为 overlay/dts 未启用；多从机需多个 CS；长排线降频 |
| USB / 外设热插拔 | USB 主机控制器；udev；lsusb/dmesg；/dev/ttyUSBx、/dev/videoX | USB 转串口/摄像头/存储热插拔；udev 规则持久化设备名 | 供电不足导致枚举失败；USB 设备权限；驱动缺失（CH340/CP210x 等） |
| 音频 / 显示 / 摄像头 | ALSA/PulseAudio/PipeWire；DRM/KMS、libcamera、V4L2 | HDMI/DSI 显示；CSI 摄像头；I2S 音频 codec 设备树 | 设备树/overlay 配置；权限 video/render 组；摄像头驱动与 libcamera 栈差异 |
| 设备树 | dts/dtsi/dtb；'dtc -I dtb -O dts'；overlay；/proc/device-tree | 设备树描述引脚复用、外设使能与 GPIO 极性/编号；修改后需部署到 boot 分区 | dtb 与内核版本不匹配会导致启动失败；overlay 路径/文件名/兼容字符串错误会静默不生效 |
| SPI 控制器 | /dev/spidevB.C；spidev ioctl（SPI_IOC_WR_MODE/SPI_IOC_MESSAGE）；spidev_test | 设备树 spidev 节点；max_speed_hz、mode、bits_per_word；CS 数量 | 节点不存在：spidev 未启用/CS 未配置；多从机 CS 冲突；回环测试验证 |
| 存储与启动 | microSD/eMMC/NVMe/SPI NOR；bootloader（U-Boot/UEFI/EEPROM/bootrom）；刷机工具 | 镜像烧录（dd/rpi-imager/rkdeveloptool/sunxi-fel/balenaEtcher）；备份原系统 | 写错设备名会覆盖系统盘；供电不足掉盘；启动介质顺序/引导配置 |

## 命令 / 代码片段

```bash
# BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 引脚与总线排查片段
gpiodetect
gpioinfo | head -40
i2cdetect -y 1 2>/dev/null || true
ls /dev/spidev* /dev/i2c-* 2>/dev/null || true
cat /proc/device-tree/model 2>/dev/null || true
# 备注：SPI；修改 /boot/firmware/config.txt 或设备树 overlay 后需重启
```

## 使用与核验建议

把本表与相邻的引脚映射/外设/错误码表配合使用：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 的「SPI」往往牵涉时钟、复用与电平三处约束，LicheeRV Dock (D1) 上板前请逐项核对并保存测量截图/日志摘要。

## 易错点与边界条件

- 易错点：设备节点不存在多为 overlay/dts 未启用；多从机需多个 CS；长排线降频。
- 边界条件：供电不足导致枚举失败；USB 设备权限；驱动缺失（CH340/CP210x 等）。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 迁到 Linux pinmux/设备树/工具时：先核对目标平台 Pin Definitions/设备树中与「SPI」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「SPI」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：外设/寄存器 / r01-other-sbc-periph-009](./r01-other-sbc-periph-009.md)

---

**上一篇**：[BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 外设/寄存](./r01-other-sbc-periph-003.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 外设/寄存](./r01-other-sbc-periph-005.md)
