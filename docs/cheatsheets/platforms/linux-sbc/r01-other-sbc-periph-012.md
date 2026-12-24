---
title: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 外设/寄存器速查表：pinctrl / pinmux（Orange Pi 5）"
description: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 外设/寄存器速查表：pinctrl / pinmux；适用 Orange Pi 5 与 Debian / Ubuntu / Armbian / JetPack 6.x；libgpiod v2.x；config-pin / Jetson.GPIO。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/外设/寄存器"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "外设/寄存器"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson / Orange Pi 5 / Debian / Ubuntu / Armbian / JetPack 6.x；libgpiod v2.x；config-pin / Jetson.GPIO"
sources:
  - "BeagleBone Black System Reference Manual Rev C（P8/P9 header & pinmux）"
  - "NVIDIA Jetson Linux Developer Guide & Jetson Orin Nano Carrier Board Spec（2026-12 核验）"
  - "LicheeRV Dock / NanoPi / Orange Pi Hardware Documentation（2026-12 核验）"
  - "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson Reference Manual / TRM 外设寄存器章节（2026-12 核验）"
---

# BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 外设/寄存器速查表：pinctrl / pinmux（Orange Pi 5）

> **适用型号/版本**：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson（代表型号：Orange Pi 5）｜ **SDK/工具链**：Debian / Ubuntu / Armbian / JetPack 6.x；libgpiod v2.x；config-pin / Jetson.GPIO ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：Orange Pi 5（BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson）
- 芯片/内核：Cortex-A7/A53/A55/A76/A78 + RISC-V（按板卡）
- 存储/SDK 版本：512 MB–16 GB LPDDR/DDR；microSD / eMMC / NVMe 启动；Debian / Ubuntu / Armbian / JetPack 6.x；libgpiod v2.x；config-pin / Jetson.GPIO
- 文档版本：BeagleBone Black System Reference Manual Rev C（P8/P9 header & pinmux）
- 表型/平台组：外设/寄存器（linux-sbc）
- 核验日期：2026-12-16

## 12 个核心要点

1. **pinctrl / pinmux**：关键寄存器/接口设备树 pinctrl 节点；RK/util `pinctrl`；Allwinner `sunxi-pinctrl`；RPi config.txt overlay；配置与用法：设备树中 pinctrl 状态需 okay；复用功能（GPIO/I2C/SPI/UART/PWM）互斥；改 dts 后重建 dtb/overlay；易错/边界：同一引脚多个功能同时启用会冲突；dts 修改未生效先查实际加载 dtb 与 /proc/device-tree。
2. **设备树 DT / Overlay** 寄存器组：dts/dtsi/dtb；dtc / fdtdump / fdtoverlay；/proc/device-tree；config.txt（Pi）/extlinux.conf（RK）；使用要点：描述引脚复用、外设节点、GPIO 极性、status = "okay"；overlay 动态修改；限制条件：dtb/内核版本匹配；overlay 名称/路径/兼容字符串；修改后重启验证；初始化前先确认外设时钟/引脚复用与复位值。
3. **权限与 udev** — 配置入口 gpio/i2c/spi/dialout 组；/etc/udev/rules.d/*.rules；将用户加入对应组并重新登录；为自定义 USB 设备写 udev 规则；边界条件：只改组未重新登录不生效；root 运行 GUI 应用可能带来环境差异；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
4. **SPI**：关键寄存器/接口 /dev/spidevB.C；spidev ioctl SPI_IOC_MESSAGE；spidev_test；配置与用法：设备树启用 spidev 节点与 CS 数量；模式 0–3、max_speed_hz、bits_per_word 配置；易错/边界：设备节点不存在多为 overlay/dts 未启用；多从机需多个 CS；长排线降频。
5. **ADC / IIO** 寄存器组：/sys/bus/iio/devices/iio:deviceN/in_voltageX_raw/scale；libiio；外接 ADS1115；使用要点：读取 raw 与 scale 换算；BBB 内部 ADC 上限 1.8V；外接 ADC 通过 I2C/SPI；限制条件：输入必须限幅；ADC 参考电压/分压比影响结果；不要直接把 5V 接入 3.3V ADC；初始化前先确认外设时钟/引脚复用与复位值。
6. **硬件监控 / 调试** — 配置入口 dmesg -w、journalctl -k；lsusb/lspci/lsmod；gpioinfo/i2cdetect/spidev_test；先查驱动 probe、电源、时钟、引脚复用，再改应用代码；边界条件：内核版本/设备树/overlay 任一不匹配都可能表现成“硬件坏了”；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
7. **内核模块与驱动**：关键寄存器/接口 `insmod`/`modprobe`/`lsmod`/`modinfo`；/lib/modules/\$(uname -r)/build；配置与用法：编写 out-of-tree 模块需目标内核头文件与正确 ARCH/CROSS_COMPILE；易错/边界：内核版本升级后外部模块需重新编译(A Vermagic)；dmesg 查 probe 错误。
8. **I2C 控制器** 寄存器组：/dev/i2c-N；i2c-dev ioctl I2C_SLAVE/I2C_RDWR；i2cdetect/i2cget/i2cset/i2ctransfer；smbus2；使用要点：内核 I2C adapter；设备树节点/overlay 使能；7/10-bit 地址；时钟频率；限制条件：Remote I/O error 多为 wiring/地址/上拉；SMBus 块传输限制；i2c 权限组；初始化前先确认外设时钟/引脚复用与复位值。
9. **网络与远程访问** — 配置入口 `ssh`/`scp`/`rsync`；systemd-networkd/NetworkManager/ifupdown；`ip a`；首次启动可能需串口/HDMI 配置 Wi-Fi；SSH 密钥登录更安全；注意防火墙；边界条件：找不到主机：IP 变化/mDNS/路由器 DHCP 租约；串口 console 可查启动日志与 IP；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
10. **音频 / 显示 / 摄像头**：关键寄存器/接口 ALSA/PulseAudio/PipeWire；DRM/KMS、libcamera、V4L2；配置与用法：HDMI/DSI 显示；CSI 摄像头；I2S 音频 codec 设备树；易错/边界：设备树/overlay 配置；权限 video/render 组；摄像头驱动与 libcamera 栈差异。
11. **GPIO 字符设备（libgpiod）** 寄存器组：/dev/gpiochipN；libgpiod v2 line request（offset/direction/bias/edge）；使用要点：`gpiodetect`/`gpioinfo` 查 chip/line；v2 API 使用 line settings 请求输出/输入/中断；限制条件：不同发行版 libgpiod v1/v2 语法/API 不同；引脚可能被内核驱动占用（Device or resource busy）；初始化前先确认外设时钟/引脚复用与复位值。
12. **UART** — 配置入口 /dev/ttySx、/dev/ttyAMAx、/dev/ttyUSBx；termios；minicom/picocom/stty；设备树 uart 节点；波特率/校验/流控；控制台占用串口需释放；边界条件：console 占用；权限 dialout；3.3V TTL vs RS232；TX/RX/GND 接法；调试时先用最小寄存器读回/状态寄存器确认外设就绪。

## 对照表

| 外设/寄存器组 | 关键寄存器/地址/位域 | 配置/用法要点 | 易错与边界 |
| --- | --- | --- | --- |
| pinctrl / pinmux | 设备树 pinctrl 节点；RK/util 'pinctrl'；Allwinner 'sunxi-pinctrl'；RPi config.txt overlay | 设备树中 pinctrl 状态需 okay；复用功能（GPIO/I2C/SPI/UART/PWM）互斥；改 dts 后重建 dtb/overlay | 同一引脚多个功能同时启用会冲突；dts 修改未生效先查实际加载 dtb 与 /proc/device-tree |
| 设备树 DT / Overlay | dts/dtsi/dtb；dtc / fdtdump / fdtoverlay；/proc/device-tree；config.txt（Pi）/extlinux.conf（RK） | 描述引脚复用、外设节点、GPIO 极性、status = "okay"；overlay 动态修改 | dtb/内核版本匹配；overlay 名称/路径/兼容字符串；修改后重启验证 |
| 权限与 udev | gpio/i2c/spi/dialout 组；/etc/udev/rules.d/*.rules | 将用户加入对应组并重新登录；为自定义 USB 设备写 udev 规则 | 只改组未重新登录不生效；root 运行 GUI 应用可能带来环境差异 |
| SPI | /dev/spidevB.C；spidev ioctl SPI_IOC_MESSAGE；spidev_test | 设备树启用 spidev 节点与 CS 数量；模式 0–3、max_speed_hz、bits_per_word 配置 | 设备节点不存在多为 overlay/dts 未启用；多从机需多个 CS；长排线降频 |
| ADC / IIO | /sys/bus/iio/devices/iio:deviceN/in_voltageX_raw/scale；libiio；外接 ADS1115 | 读取 raw 与 scale 换算；BBB 内部 ADC 上限 1.8V；外接 ADC 通过 I2C/SPI | 输入必须限幅；ADC 参考电压/分压比影响结果；不要直接把 5V 接入 3.3V ADC |
| 硬件监控 / 调试 | dmesg -w、journalctl -k；lsusb/lspci/lsmod；gpioinfo/i2cdetect/spidev_test | 先查驱动 probe、电源、时钟、引脚复用，再改应用代码 | 内核版本/设备树/overlay 任一不匹配都可能表现成“硬件坏了” |

## 命令 / 代码片段

```bash
# BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 引脚与总线排查片段
gpiodetect
gpioinfo | head -40
i2cdetect -y 1 2>/dev/null || true
ls /dev/spidev* /dev/i2c-* 2>/dev/null || true
cat /proc/device-tree/model 2>/dev/null || true
# 备注：pinctrl / pinmux；修改 /boot/firmware/config.txt 或设备树 overlay 后需重启
```

## 使用与核验建议

把本表与相邻的引脚映射/外设/错误码表配合使用：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 的「pinctrl / pinmux」往往牵涉时钟、复用与电平三处约束，Orange Pi 5 上板前请逐项核对并保存测量截图/日志摘要。

## 易错点与边界条件

- 易错点：同一引脚多个功能同时启用会冲突；dts 修改未生效先查实际加载 dtb 与 /proc/device-tree。
- 边界条件：dtb/内核版本匹配；overlay 名称/路径/兼容字符串；修改后重启验证。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 RK3568/RK3566/RK3588 迁到全志 H3/H6/A64/D1 时：先核对目标平台 Pin Definitions/设备树中与「pinctrl / pinmux」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「pinctrl / pinmux」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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

**上一篇**：[BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 外设/寄存](./r01-other-sbc-periph-011.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 外设/寄存](./r01-other-sbc-periph-013.md)
