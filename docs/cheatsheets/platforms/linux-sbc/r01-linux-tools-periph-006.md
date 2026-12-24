---
title: "Linux pinmux/设备树/工具外设/寄存器速查表：内核模块（Raspberry Pi 4B/5）"
description: "Linux pinmux/设备树/工具外设/寄存器速查表：内核模块；适用 Raspberry Pi 4B/5 与 libgpiod v2.x / gpiozero / i2c-tools / spidev / can-utils / dtc 1.7.x。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/外设/寄存器"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "外设/寄存器"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "Linux pinmux/设备树/工具 / Raspberry Pi 4B/5 / libgpiod v2.x / gpiozero / i2c-tools / spidev / can-utils / dtc 1.7.x"
sources:
  - "Linux kernel Documentation: gpio, pinctrl, devicetree, i2c, spi, serial（2026-12 核验）"
  - "Raspberry Pi / Rockchip / Allwinner / BeagleBone / Jetson 官方文档（2026-12 核验）"
  - "libgpiod v2.x Documentation & man pages (gpioinfo/gpioget/gpioset)"
  - "Linux pinmux/设备树/工具 Reference Manual / TRM 外设寄存器章节（2026-12 核验）"
---

# Linux pinmux/设备树/工具外设/寄存器速查表：内核模块（Raspberry Pi 4B/5）

> **适用型号/版本**：Linux pinmux/设备树/工具（代表型号：Raspberry Pi 4B/5）｜ **SDK/工具链**：libgpiod v2.x / gpiozero / i2c-tools / spidev / can-utils / dtc 1.7.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：Raspberry Pi 4B/5（Linux pinmux/设备树/工具）
- 芯片/内核：ARM64/ARM32/RISC-V Linux 单板机（统一 libgpiod/设备树生态）
- 存储/SDK 版本：1–16 GB RAM；rootfs 在 microSD/eMMC/NVMe；libgpiod v2.x / gpiozero / i2c-tools / spidev / can-utils / dtc 1.7.x
- 文档版本：Linux kernel Documentation: gpio, pinctrl, devicetree, i2c, spi, serial（2026-12 核验）
- 表型/平台组：外设/寄存器（linux-sbc）
- 核验日期：2026-12-16

## 12 个核心要点

1. **内核模块**：关键寄存器/接口 /lib/modules/\$(uname -r)/build；insmod/modprobe/lsmod/depmod/modinfo；dmesg；配置与用法：out-of-tree 模块编译；设备树匹配 compatible；platform/i2c/spi 驱动框架；易错/边界：内核头文件缺失/版本不匹配；模块签名/安全启动限制；probe 顺序。
2. **SPI** 寄存器组：/dev/spidevB.C；spidev ioctl SPI_IOC_MESSAGE；spidev_test；使用要点：设备树启用 spidev 节点与 CS 数量；模式 0–3、max_speed_hz、bits_per_word 配置；限制条件：设备节点不存在多为 overlay/dts 未启用；多从机需多个 CS；长排线降频；初始化前先确认外设时钟/引脚复用与复位值。
3. **网络与远程访问** — 配置入口 `ssh`/`scp`/`rsync`；systemd-networkd/NetworkManager/ifupdown；`ip a`；首次启动可能需串口/HDMI 配置 Wi-Fi；SSH 密钥登录更安全；注意防火墙；边界条件：找不到主机：IP 变化/mDNS/路由器 DHCP 租约；串口 console 可查启动日志与 IP；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
4. **音频 / 显示 / 摄像头**：关键寄存器/接口 ALSA/PulseAudio/PipeWire；DRM/KMS、libcamera、V4L2；配置与用法：HDMI/DSI 显示；CSI 摄像头；I2S 音频 codec 设备树；易错/边界：设备树/overlay 配置；权限 video/render 组；摄像头驱动与 libcamera 栈差异。
5. **GPIO 字符设备** 寄存器组：/dev/gpiochipN；libgpiod v2 API（gpiod_chip_open / line request）；/sys/class/gpio（旧）；使用要点：request 输出/输入/中断线；bias 上拉/下拉/禁用；消费电子标签；限制条件：不同内核/libgpiod 版本 API 不同；引脚可能被驱动占用；权限/udev 组；初始化前先确认外设时钟/引脚复用与复位值。
6. **I2C** — 配置入口 /dev/i2c-N；i2c-dev ioctl I2C_SLAVE/I2C_RDWR；smbus2；i2c-tools；需要内核 I2C 控制器驱动与设备树启用；外接 4.7kΩ 上拉；`i2cdetect -y N` 扫描；边界条件：Remote I/O error 常见于地址错/接线/上拉/时钟拉伸；i2c-tools 需安装且用户有 i2c 组权限；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
7. **交叉编译 / 部署**：关键寄存器/接口 aarch64-linux-gnu-* / arm-linux-gnueabihf-* / riscv64-linux-gnu-*；CMake toolchain；scp/rsync；配置与用法：目标架构与 libc 匹配；内核模块需目标内核头文件；容器/qemu-user 构建；易错/边界：Exec format error 架构不对；GLIBC 版本不兼容；内核模块 vermagic 不匹配。
8. **UART / console** 寄存器组：/dev/ttySx、/dev/ttyAMAx、/dev/ttyUSBx；termios；stty/minicom/picocom；使用要点：配置波特率/数据位/校验/流控；确认不被 console 占用；用户加入 dialout 组；限制条件：收不到数据：TX/RX 反接、GND 未共地、console 占用、baud 不匹配、3.3V/5V 电平；初始化前先确认外设时钟/引脚复用与复位值。
9. **I2C 控制器** — 配置入口 /dev/i2c-N；i2c-dev ioctl I2C_SLAVE/I2C_RDWR；i2cdetect/i2cget/i2cset/i2ctransfer；smbus2；内核 I2C adapter；设备树节点/overlay 使能；7/10-bit 地址；时钟频率；边界条件：Remote I/O error 多为 wiring/地址/上拉；SMBus 块传输限制；i2c 权限组；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
10. **SPI 控制器**：关键寄存器/接口 /dev/spidevB.C；spidev ioctl（SPI_IOC_WR_MODE/SPI_IOC_MESSAGE）；spidev_test；配置与用法：设备树 spidev 节点；max_speed_hz、mode、bits_per_word；CS 数量；易错/边界：节点不存在：spidev 未启用/CS 未配置；多从机 CS 冲突；回环测试验证。
11. **交叉编译/部署** 寄存器组：工具链前缀 aarch64-linux-gnu- / arm-linux-gnueabihf- / riscv64-linux-gnu-；CMake toolchain；qemu-user；使用要点：确认目标架构（arm64/armhf/riscv64）与 libc 版本；静态编译或拷贝所需库；限制条件：Exec format error 多为架构不匹配；GLIBC 版本不匹配需在目标或容器中编译；初始化前先确认外设时钟/引脚复用与复位值。
12. **权限与 udev** — 配置入口 gpio/i2c/spi/dialout 组；/etc/udev/rules.d/*.rules；将用户加入对应组并重新登录；为自定义 USB 设备写 udev 规则；边界条件：只改组未重新登录不生效；root 运行 GUI 应用可能带来环境差异；调试时先用最小寄存器读回/状态寄存器确认外设就绪。

## 对照表

| 外设/寄存器组 | 关键寄存器/地址/位域 | 配置/用法要点 | 易错与边界 |
| --- | --- | --- | --- |
| 内核模块 | /lib/modules/\$(uname -r)/build；insmod/modprobe/lsmod/depmod/modinfo；dmesg | out-of-tree 模块编译；设备树匹配 compatible；platform/i2c/spi 驱动框架 | 内核头文件缺失/版本不匹配；模块签名/安全启动限制；probe 顺序 |
| SPI | /dev/spidevB.C；spidev ioctl SPI_IOC_MESSAGE；spidev_test | 设备树启用 spidev 节点与 CS 数量；模式 0–3、max_speed_hz、bits_per_word 配置 | 设备节点不存在多为 overlay/dts 未启用；多从机需多个 CS；长排线降频 |
| 网络与远程访问 | 'ssh'/'scp'/'rsync'；systemd-networkd/NetworkManager/ifupdown；'ip a' | 首次启动可能需串口/HDMI 配置 Wi-Fi；SSH 密钥登录更安全；注意防火墙 | 找不到主机：IP 变化/mDNS/路由器 DHCP 租约；串口 console 可查启动日志与 IP |
| 音频 / 显示 / 摄像头 | ALSA/PulseAudio/PipeWire；DRM/KMS、libcamera、V4L2 | HDMI/DSI 显示；CSI 摄像头；I2S 音频 codec 设备树 | 设备树/overlay 配置；权限 video/render 组；摄像头驱动与 libcamera 栈差异 |
| GPIO 字符设备 | /dev/gpiochipN；libgpiod v2 API（gpiod_chip_open / line request）；/sys/class/gpio（旧） | request 输出/输入/中断线；bias 上拉/下拉/禁用；消费电子标签 | 不同内核/libgpiod 版本 API 不同；引脚可能被驱动占用；权限/udev 组 |
| I2C | /dev/i2c-N；i2c-dev ioctl I2C_SLAVE/I2C_RDWR；smbus2；i2c-tools | 需要内核 I2C 控制器驱动与设备树启用；外接 4.7kΩ 上拉；'i2cdetect -y N' 扫描 | Remote I/O error 常见于地址错/接线/上拉/时钟拉伸；i2c-tools 需安装且用户有 i2c 组权限 |

## 命令 / 代码片段

```bash
# Linux pinmux/设备树/工具 引脚与总线排查片段
gpiodetect
gpioinfo | head -40
i2cdetect -y 1 2>/dev/null || true
ls /dev/spidev* /dev/i2c-* 2>/dev/null || true
cat /proc/device-tree/model 2>/dev/null || true
# 备注：内核模块；修改 /boot/firmware/config.txt 或设备树 overlay 后需重启
```

## 使用与核验建议

本表用于 Linux pinmux/设备树/工具的「内核模块」核对：先确认供电/共地与 Raspberry Pi 4B/5 的默认引脚状态，再按 12 个要点逐项打勾；每改一项只引入一个变量并记录测量结果。

## 易错点与边界条件

- 易错点：内核头文件缺失/版本不匹配；模块签名/安全启动限制；probe 顺序。
- 边界条件：设备节点不存在多为 overlay/dts 未启用；多从机需多个 CS；长排线降频。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 Linux pinmux/设备树/工具对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 RK3568/RK3566/RK3588 迁到全志 H3/H6/A64/D1 时：先核对目标平台 Pin Definitions/设备树中与「内核模块」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「内核模块」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

## 来源与口径

- Linux kernel Documentation: gpio, pinctrl, devicetree, i2c, spi, serial（2026-12 核验）
- Raspberry Pi / Rockchip / Allwinner / BeagleBone / Jetson 官方文档（2026-12 核验）
- libgpiod v2.x Documentation & man pages (gpioinfo/gpioget/gpioset)
- Linux pinmux/设备树/工具 Reference Manual / TRM 外设寄存器章节（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：外设/寄存器 / r01-linux-tools-periph-002](./r01-linux-tools-periph-002.md)

---

**上一篇**：[Linux pinmux/设备树/工具外设/寄存器速查表：UART（Jetson Orin N](./r01-linux-tools-periph-005.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[Linux pinmux/设备树/工具外设/寄存器速查表：GPIO 字符设备（Radxa Ro](./r01-linux-tools-periph-007.md)
