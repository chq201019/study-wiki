---
title: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 外设/寄存器速查表：硬件监控 / 调试（Jetson Orin Nano）"
description: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 外设/寄存器速查表：硬件监控 / 调试；适用 Jetson Orin Nano 与 Debian / Ubuntu / Armbian / JetPack 6.x；libgpiod v2.x；config-pin / Jetson.GPIO。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/外设/寄存器"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "外设/寄存器"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson / Jetson Orin Nano / Debian / Ubuntu / Armbian / JetPack 6.x；libgpiod v2.x；config-pin / Jetson.GPIO"
sources:
  - "BeagleBone Black System Reference Manual Rev C（P8/P9 header & pinmux）"
  - "NVIDIA Jetson Linux Developer Guide & Jetson Orin Nano Carrier Board Spec（2026-12 核验）"
  - "LicheeRV Dock / NanoPi / Orange Pi Hardware Documentation（2026-12 核验）"
  - "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson Reference Manual / TRM 外设寄存器章节（2026-12 核验）"
---

# BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 外设/寄存器速查表：硬件监控 / 调试（Jetson Orin Nano）

> **适用型号/版本**：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson（代表型号：Jetson Orin Nano）｜ **SDK/工具链**：Debian / Ubuntu / Armbian / JetPack 6.x；libgpiod v2.x；config-pin / Jetson.GPIO ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：Jetson Orin Nano（BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson）
- 芯片/内核：Cortex-A7/A53/A55/A76/A78 + RISC-V（按板卡）
- 存储/SDK 版本：512 MB–16 GB LPDDR/DDR；microSD / eMMC / NVMe 启动；Debian / Ubuntu / Armbian / JetPack 6.x；libgpiod v2.x；config-pin / Jetson.GPIO
- 文档版本：BeagleBone Black System Reference Manual Rev C（P8/P9 header & pinmux）
- 表型/平台组：外设/寄存器（linux-sbc）
- 核验日期：2026-12-16

## 12 个核心要点

1. **硬件监控 / 调试**：关键寄存器/接口 dmesg -w、journalctl -k；lsusb/lspci/lsmod；gpioinfo/i2cdetect/spidev_test；配置与用法：先查驱动 probe、电源、时钟、引脚复用，再改应用代码；易错/边界：内核版本/设备树/overlay 任一不匹配都可能表现成“硬件坏了”。
2. **CAN / SocketCAN** 寄存器组：can0；ip link set can0 up type can bitrate；cansend/candump；python-can；使用要点：SocketCAN 帧结构；CAN 控制器驱动/SPI CAN HAT 设备树节点；120Ω 终端；限制条件：bus-off/被动错误；终端/波特率；驱动 probe 失败看 dmesg；初始化前先确认外设时钟/引脚复用与复位值。
3. **启动与固件** — 配置入口 Bootloader（U-Boot/EEPROM/bootrom）；Pi config.txt / RK u-boot / sunxi boot0+u-boot / Jetson UEFI；不同板卡引导链不同；刷机/救砖工具（rpi-eeprom-update、rkdeveloptool、sunxi-fel、jetson flash）；边界条件：刷写错误镜像可能无法启动；先备份原镜像/EEPROM；Maskrom/FEL 模式需要正确按键与 USB 驱动；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
4. **交叉编译 / 部署**：关键寄存器/接口 aarch64-linux-gnu-* / arm-linux-gnueabihf-* / riscv64-linux-gnu-*；CMake toolchain；scp/rsync；配置与用法：目标架构与 libc 匹配；内核模块需目标内核头文件；容器/qemu-user 构建；易错/边界：Exec format error 架构不对；GLIBC 版本不兼容；内核模块 vermagic 不匹配。
5. **SPI 控制器** 寄存器组：/dev/spidevB.C；spidev ioctl（SPI_IOC_WR_MODE/SPI_IOC_MESSAGE）；spidev_test；使用要点：设备树 spidev 节点；max_speed_hz、mode、bits_per_word；CS 数量；限制条件：节点不存在：spidev 未启用/CS 未配置；多从机 CS 冲突；回环测试验证；初始化前先确认外设时钟/引脚复用与复位值。
6. **UART / console** — 配置入口 /dev/ttySx、/dev/ttyAMAx、/dev/ttyUSBx；termios；stty/minicom/picocom；配置波特率/数据位/校验/流控；确认不被 console 占用；用户加入 dialout 组；边界条件：收不到数据：TX/RX 反接、GND 未共地、console 占用、baud 不匹配、3.3V/5V 电平；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
7. **音频 / 显示 / 摄像头**：关键寄存器/接口 ALSA/PulseAudio/PipeWire；DRM/KMS、libcamera、V4L2；配置与用法：HDMI/DSI 显示；CSI 摄像头；I2S 音频 codec 设备树；易错/边界：设备树/overlay 配置；权限 video/render 组；摄像头驱动与 libcamera 栈差异。
8. **系统服务 / 日志** 寄存器组：systemd unit；journalctl；cron；/etc/rc.local（旧）；使用要点：开机自启应用服务；Restart=on-failure；日志持久化；限制条件：服务环境变量/工作目录；权限；死循环脚本占满 CPU；看门狗/自动重启；初始化前先确认外设时钟/引脚复用与复位值。
9. **I2C** — 配置入口 /dev/i2c-N；i2c-dev ioctl I2C_SLAVE/I2C_RDWR；smbus2；i2c-tools；需要内核 I2C 控制器驱动与设备树启用；外接 4.7kΩ 上拉；`i2cdetect -y N` 扫描；边界条件：Remote I/O error 常见于地址错/接线/上拉/时钟拉伸；i2c-tools 需安装且用户有 i2c 组权限；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
10. **网络**：关键寄存器/接口以太网/Wi-Fi；systemd-networkd / NetworkManager / ifupdown；ssh/scp/rsync；配置与用法：IP 获取/DHCP/静态 IP；SSH 密钥登录；mDNS（.local）；易错/边界：无网络时用串口 console 查 IP；rfkill 软阻塞 Wi-Fi；防火墙/路由器隔离。
11. **内核模块与驱动** 寄存器组：`insmod`/`modprobe`/`lsmod`/`modinfo`；/lib/modules/\$(uname -r)/build；使用要点：编写 out-of-tree 模块需目标内核头文件与正确 ARCH/CROSS_COMPILE；限制条件：内核版本升级后外部模块需重新编译(A Vermagic)；dmesg 查 probe 错误；初始化前先确认外设时钟/引脚复用与复位值。
12. **交叉编译/部署** — 配置入口工具链前缀 aarch64-linux-gnu- / arm-linux-gnueabihf- / riscv64-linux-gnu-；CMake toolchain；qemu-user；确认目标架构（arm64/armhf/riscv64）与 libc 版本；静态编译或拷贝所需库；边界条件：Exec format error 多为架构不匹配；GLIBC 版本不匹配需在目标或容器中编译；调试时先用最小寄存器读回/状态寄存器确认外设就绪。

## 对照表

| 外设/寄存器组 | 关键寄存器/地址/位域 | 配置/用法要点 | 易错与边界 |
| --- | --- | --- | --- |
| 硬件监控 / 调试 | dmesg -w、journalctl -k；lsusb/lspci/lsmod；gpioinfo/i2cdetect/spidev_test | 先查驱动 probe、电源、时钟、引脚复用，再改应用代码 | 内核版本/设备树/overlay 任一不匹配都可能表现成“硬件坏了” |
| CAN / SocketCAN | can0；ip link set can0 up type can bitrate；cansend/candump；python-can | SocketCAN 帧结构；CAN 控制器驱动/SPI CAN HAT 设备树节点；120Ω 终端 | bus-off/被动错误；终端/波特率；驱动 probe 失败看 dmesg |
| 启动与固件 | Bootloader（U-Boot/EEPROM/bootrom）；Pi config.txt / RK u-boot / sunxi boot0+u-boot / Jetson UEFI | 不同板卡引导链不同；刷机/救砖工具（rpi-eeprom-update、rkdeveloptool、sunxi-fel、jetson flash） | 刷写错误镜像可能无法启动；先备份原镜像/EEPROM；Maskrom/FEL 模式需要正确按键与 USB 驱动 |
| 交叉编译 / 部署 | aarch64-linux-gnu-* / arm-linux-gnueabihf-* / riscv64-linux-gnu-*；CMake toolchain；scp/rsync | 目标架构与 libc 匹配；内核模块需目标内核头文件；容器/qemu-user 构建 | Exec format error 架构不对；GLIBC 版本不兼容；内核模块 vermagic 不匹配 |
| SPI 控制器 | /dev/spidevB.C；spidev ioctl（SPI_IOC_WR_MODE/SPI_IOC_MESSAGE）；spidev_test | 设备树 spidev 节点；max_speed_hz、mode、bits_per_word；CS 数量 | 节点不存在：spidev 未启用/CS 未配置；多从机 CS 冲突；回环测试验证 |
| UART / console | /dev/ttySx、/dev/ttyAMAx、/dev/ttyUSBx；termios；stty/minicom/picocom | 配置波特率/数据位/校验/流控；确认不被 console 占用；用户加入 dialout 组 | 收不到数据：TX/RX 反接、GND 未共地、console 占用、baud 不匹配、3.3V/5V 电平 |

## 命令 / 代码片段

```bash
# BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 引脚与总线排查片段
gpiodetect
gpioinfo | head -40
i2cdetect -y 1 2>/dev/null || true
ls /dev/spidev* /dev/i2c-* 2>/dev/null || true
cat /proc/device-tree/model 2>/dev/null || true
# 备注：硬件监控 / 调试；修改 /boot/firmware/config.txt 或设备树 overlay 后需重启
```

## 使用与核验建议

在 Jetson Orin Nano 上落实「硬件监控 / 调试」时，建议先跑最小例程验证时钟与串口，再接入本表列出的外设/命令；遇到异常按「供电→时钟→复位/BOOT→引脚复用→电平→协议」顺序排除。

## 易错点与边界条件

- 易错点：内核版本/设备树/overlay 任一不匹配都可能表现成“硬件坏了”。
- 边界条件：bus-off/被动错误；终端/波特率；驱动 probe 失败看 dmesg。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 迁到 Linux pinmux/设备树/工具时：先核对目标平台 Pin Definitions/设备树中与「硬件监控 / 调试」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「硬件监控 / 调试」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：外设/寄存器 / r01-other-sbc-periph-016](./r01-other-sbc-periph-016.md)

---

**上一篇**：[BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 外设/寄存](./r01-other-sbc-periph-014.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 外设/寄存](./r01-other-sbc-periph-016.md)
