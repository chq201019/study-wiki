---
title: "RK3568/RK3566/RK3588 外设/寄存器速查表：GPIO 字符设备（libgpiod）（Rock 5B (RK3588)）"
description: "RK3568/RK3566/RK3588 外设/寄存器速查表：GPIO 字符设备（libgpiod）；适用 Rock 5B (RK3588) 与 Debian 11/12 / Armbian / Rockchip Linux 5.10/6.1；libgpiod v2.x；rkdeveloptool。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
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

# RK3568/RK3566/RK3588 外设/寄存器速查表：GPIO 字符设备（libgpiod）（Rock 5B (RK3588)）

> **适用型号/版本**：RK3568/RK3566/RK3588（代表型号：Rock 5B (RK3588)）｜ **SDK/工具链**：Debian 11/12 / Armbian / Rockchip Linux 5.10/6.1；libgpiod v2.x；rkdeveloptool ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：Rock 5B (RK3588)（RK3568/RK3566/RK3588）
- 芯片/内核：RK3568 4×Cortex-A55 2.0GHz；RK3588 4×A76 + 4×A55
- 存储/SDK 版本：2–16 GB LPDDR4/4X；eMMC / SPI NOR / microSD 启动；Debian 11/12 / Armbian / Rockchip Linux 5.10/6.1；libgpiod v2.x；rkdeveloptool
- 文档版本：Rockchip RK3568 Technical Reference Manual Part1/Part2（GPIO / IOMUX / PMU / 外设）
- 表型/平台组：外设/寄存器（linux-sbc）
- 核验日期：2026-12-16

## 12 个核心要点

1. **GPIO 字符设备（libgpiod）**：关键寄存器/接口 /dev/gpiochipN；libgpiod v2 line request（offset/direction/bias/edge）；配置与用法：`gpiodetect`/`gpioinfo` 查 chip/line；v2 API 使用 line settings 请求输出/输入/中断；易错/边界：不同发行版 libgpiod v1/v2 语法/API 不同；引脚可能被内核驱动占用（Device or resource busy）。
2. **网络** 寄存器组：以太网/Wi-Fi；systemd-networkd / NetworkManager / ifupdown；ssh/scp/rsync；使用要点：IP 获取/DHCP/静态 IP；SSH 密钥登录；mDNS（.local）；限制条件：无网络时用串口 console 查 IP；rfkill 软阻塞 Wi-Fi；防火墙/路由器隔离；初始化前先确认外设时钟/引脚复用与复位值。
3. **CAN / SocketCAN** — 配置入口 can0；ip link set can0 up type can bitrate；cansend/candump；python-can；SocketCAN 帧结构；CAN 控制器驱动/SPI CAN HAT 设备树节点；120Ω 终端；边界条件：bus-off/被动错误；终端/波特率；驱动 probe 失败看 dmesg；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
4. **GPIO 字符设备**：关键寄存器/接口 /dev/gpiochipN；libgpiod v2 API（gpiod_chip_open / line request）；/sys/class/gpio（旧）；配置与用法：request 输出/输入/中断线；bias 上拉/下拉/禁用；消费电子标签；易错/边界：不同内核/libgpiod 版本 API 不同；引脚可能被驱动占用；权限/udev 组。
5. **CAN / SocketCAN** 寄存器组：can0；`ip link set can0 up type can bitrate 500000`；cansend/candump；python-can；使用要点：需要 CAN 控制器驱动/SPI CAN HAT 与设备树 overlay；总线 120Ω 终端；限制条件：bus-off 需检查终端/波特率/接线；`ip link` 报错看 dmesg 驱动 probe；初始化前先确认外设时钟/引脚复用与复位值。
6. **USB / 外设热插拔** — 配置入口 USB 主机控制器；udev；lsusb/dmesg；/dev/ttyUSBx、/dev/videoX；USB 转串口/摄像头/存储热插拔；udev 规则持久化设备名；边界条件：供电不足导致枚举失败；USB 设备权限；驱动缺失（CH340/CP210x 等）；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
7. **ADC / IIO**：关键寄存器/接口 /sys/bus/iio/devices/iio:deviceN/in_voltageX_raw/scale；libiio；外接 ADS1115；配置与用法：读取 raw 与 scale 换算；BBB 内部 ADC 上限 1.8V；外接 ADC 通过 I2C/SPI；易错/边界：输入必须限幅；ADC 参考电压/分压比影响结果；不要直接把 5V 接入 3.3V ADC。
8. **UART / console** 寄存器组：/dev/ttySx、/dev/ttyAMAx、/dev/ttyUSBx；termios；stty/minicom/picocom；使用要点：配置波特率/数据位/校验/流控；确认不被 console 占用；用户加入 dialout 组；限制条件：收不到数据：TX/RX 反接、GND 未共地、console 占用、baud 不匹配、3.3V/5V 电平；初始化前先确认外设时钟/引脚复用与复位值。
9. **PWM** — 配置入口 /sys/class/pwm/pwmchipN/；新内核 PWM cdev（/dev/pwmchipN）；设备树 pwm 节点；export 通道，period/duty_cycle/enable；polarity；驱动强度/引脚复用；边界条件：pwmchip 编号/通道映射按内核与板卡；period/duty 单位 ns；overlay 未生效；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
10. **ADC / IIO**：关键寄存器/接口 IIO 子系统 /sys/bus/iio/devices/iio:deviceN/；libiio；外接 ADS1115/SPI ADC；配置与用法：读取 raw/scale/offset；触发缓冲；BBB 内部 ADC（1.8V 上限）；易错/边界：输入限幅；参考电压/分压；驱动未 probe 时 /sys/bus/iio 不存在。
11. **网络与远程访问** 寄存器组：`ssh`/`scp`/`rsync`；systemd-networkd/NetworkManager/ifupdown；`ip a`；使用要点：首次启动可能需串口/HDMI 配置 Wi-Fi；SSH 密钥登录更安全；注意防火墙；限制条件：找不到主机：IP 变化/mDNS/路由器 DHCP 租约；串口 console 可查启动日志与 IP；初始化前先确认外设时钟/引脚复用与复位值。
12. **启动与固件** — 配置入口 Bootloader（U-Boot/EEPROM/bootrom）；Pi config.txt / RK u-boot / sunxi boot0+u-boot / Jetson UEFI；不同板卡引导链不同；刷机/救砖工具（rpi-eeprom-update、rkdeveloptool、sunxi-fel、jetson flash）；边界条件：刷写错误镜像可能无法启动；先备份原镜像/EEPROM；Maskrom/FEL 模式需要正确按键与 USB 驱动；调试时先用最小寄存器读回/状态寄存器确认外设就绪。

## 对照表

| 外设/寄存器组 | 关键寄存器/地址/位域 | 配置/用法要点 | 易错与边界 |
| --- | --- | --- | --- |
| GPIO 字符设备（libgpiod） | /dev/gpiochipN；libgpiod v2 line request（offset/direction/bias/edge） | 'gpiodetect'/'gpioinfo' 查 chip/line；v2 API 使用 line settings 请求输出/输入/中断 | 不同发行版 libgpiod v1/v2 语法/API 不同；引脚可能被内核驱动占用（Device or resource busy） |
| 网络 | 以太网/Wi-Fi；systemd-networkd / NetworkManager / ifupdown；ssh/scp/rsync | IP 获取/DHCP/静态 IP；SSH 密钥登录；mDNS（.local） | 无网络时用串口 console 查 IP；rfkill 软阻塞 Wi-Fi；防火墙/路由器隔离 |
| CAN / SocketCAN | can0；ip link set can0 up type can bitrate；cansend/candump；python-can | SocketCAN 帧结构；CAN 控制器驱动/SPI CAN HAT 设备树节点；120Ω 终端 | bus-off/被动错误；终端/波特率；驱动 probe 失败看 dmesg |
| GPIO 字符设备 | /dev/gpiochipN；libgpiod v2 API（gpiod_chip_open / line request）；/sys/class/gpio（旧） | request 输出/输入/中断线；bias 上拉/下拉/禁用；消费电子标签 | 不同内核/libgpiod 版本 API 不同；引脚可能被驱动占用；权限/udev 组 |
| CAN / SocketCAN | can0；'ip link set can0 up type can bitrate 500000'；cansend/candump；python-can | 需要 CAN 控制器驱动/SPI CAN HAT 与设备树 overlay；总线 120Ω 终端 | bus-off 需检查终端/波特率/接线；'ip link' 报错看 dmesg 驱动 probe |
| USB / 外设热插拔 | USB 主机控制器；udev；lsusb/dmesg；/dev/ttyUSBx、/dev/videoX | USB 转串口/摄像头/存储热插拔；udev 规则持久化设备名 | 供电不足导致枚举失败；USB 设备权限；驱动缺失（CH340/CP210x 等） |

## 命令 / 代码片段

```bash
# RK3568/RK3566/RK3588 引脚与总线排查片段
gpiodetect
gpioinfo | head -40
i2cdetect -y 1 2>/dev/null || true
ls /dev/spidev* /dev/i2c-* 2>/dev/null || true
cat /proc/device-tree/model 2>/dev/null || true
# 备注：GPIO 字符设备（libgpiod）；修改 /boot/firmware/config.txt 或设备树 overlay 后需重启
```

## 使用与核验建议

阅读顺序建议：先看 12 个核心要点建立 RK3568/RK3566/RK3588「GPIO 字符设备（libgpiod）」边界，再查对照表定位引脚/寄存器/命令，最后按命令片段在 Rock 5B (RK3588) 上小步验证并记录版本与日期。

## 易错点与边界条件

- 易错点：不同发行版 libgpiod v1/v2 语法/API 不同；引脚可能被内核驱动占用（Device or resource busy）。
- 边界条件：无网络时用串口 console 查 IP；rfkill 软阻塞 Wi-Fi；防火墙/路由器隔离。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 RK3568/RK3566/RK3588 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 RK3568/RK3566/RK3588 迁到 Linux pinmux/设备树/工具时：先核对目标平台 Pin Definitions/设备树中与「GPIO 字符设备（libgpiod）」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「GPIO 字符设备（libgpiod）」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：外设/寄存器 / r01-rockchip-periph-008](./r01-rockchip-periph-008.md)

---

**上一篇**：[RK3568/RK3566/RK3588 外设/寄存器速查表：USB / 外设热插拔（Orang](./r01-rockchip-periph-014.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[RK3568/RK3566/RK3588 外设/寄存器速查表：网络（Firefly ITX-35](./r01-rockchip-periph-016.md)
