---
title: "Linux pinmux/设备树/工具外设/寄存器速查表：CAN / SocketCAN（BeagleBone Black）"
description: "Linux pinmux/设备树/工具外设/寄存器速查表：CAN / SocketCAN；适用 BeagleBone Black 与 libgpiod v2.x / gpiozero / i2c-tools / spidev / can-utils / dtc 1.7.x。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/外设/寄存器"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "外设/寄存器"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "Linux pinmux/设备树/工具 / BeagleBone Black / libgpiod v2.x / gpiozero / i2c-tools / spidev / can-utils / dtc 1.7.x"
sources:
  - "Linux kernel Documentation: gpio, pinctrl, devicetree, i2c, spi, serial（2026-12 核验）"
  - "Raspberry Pi / Rockchip / Allwinner / BeagleBone / Jetson 官方文档（2026-12 核验）"
  - "libgpiod v2.x Documentation & man pages (gpioinfo/gpioget/gpioset)"
  - "Linux pinmux/设备树/工具 Reference Manual / TRM 外设寄存器章节（2026-12 核验）"
---

# Linux pinmux/设备树/工具外设/寄存器速查表：CAN / SocketCAN（BeagleBone Black）

> **适用型号/版本**：Linux pinmux/设备树/工具（代表型号：BeagleBone Black）｜ **SDK/工具链**：libgpiod v2.x / gpiozero / i2c-tools / spidev / can-utils / dtc 1.7.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：BeagleBone Black（Linux pinmux/设备树/工具）
- 芯片/内核：ARM64/ARM32/RISC-V Linux 单板机（统一 libgpiod/设备树生态）
- 存储/SDK 版本：1–16 GB RAM；rootfs 在 microSD/eMMC/NVMe；libgpiod v2.x / gpiozero / i2c-tools / spidev / can-utils / dtc 1.7.x
- 文档版本：Linux kernel Documentation: gpio, pinctrl, devicetree, i2c, spi, serial（2026-12 核验）
- 表型/平台组：外设/寄存器（linux-sbc）
- 核验日期：2026-12-16

## 12 个核心要点

1. **CAN / SocketCAN**：关键寄存器/接口 can0；`ip link set can0 up type can bitrate 500000`；cansend/candump；python-can；配置与用法：需要 CAN 控制器驱动/SPI CAN HAT 与设备树 overlay；总线 120Ω 终端；易错/边界：bus-off 需检查终端/波特率/接线；`ip link` 报错看 dmesg 驱动 probe。
2. **PWM** 寄存器组：/sys/class/pwm/pwmchipN/pwmX/{period,duty_cycle,enable}；新内核 pwm cdev；使用要点：PWM 由 SoC 控制器与 pinctrl 提供；period 单位 ns；duty_cycle ≤ period；限制条件：节点无法 export：pinctrl 未配置/被占用；不同板卡 PWM 引脚与通道映射不同；初始化前先确认外设时钟/引脚复用与复位值。
3. **交叉编译/部署** — 配置入口工具链前缀 aarch64-linux-gnu- / arm-linux-gnueabihf- / riscv64-linux-gnu-；CMake toolchain；qemu-user；确认目标架构（arm64/armhf/riscv64）与 libc 版本；静态编译或拷贝所需库；边界条件：Exec format error 多为架构不匹配；GLIBC 版本不匹配需在目标或容器中编译；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
4. **内核模块**：关键寄存器/接口 /lib/modules/\$(uname -r)/build；insmod/modprobe/lsmod/depmod/modinfo；dmesg；配置与用法：out-of-tree 模块编译；设备树匹配 compatible；platform/i2c/spi 驱动框架；易错/边界：内核头文件缺失/版本不匹配；模块签名/安全启动限制；probe 顺序。
5. **电源与热管理** 寄存器组：/sys/class/thermal/thermal_zone*/temp；vcgencmd（Pi）；`dmesg | grep -i voltage`；使用要点：供电不足导致降频/重启/USB 掉线；检查电源适配器电流与线缆压降；限制条件：vcgencmd 仅树莓派有效；其他板卡读 thermal sysfs/厂商工具；过热先改善散热；初始化前先确认外设时钟/引脚复用与复位值。
6. **CAN / SocketCAN** — 配置入口 can0；ip link set can0 up type can bitrate；cansend/candump；python-can；SocketCAN 帧结构；CAN 控制器驱动/SPI CAN HAT 设备树节点；120Ω 终端；边界条件：bus-off/被动错误；终端/波特率；驱动 probe 失败看 dmesg；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
7. **权限 / 用户 / 安全**：关键寄存器/接口 gpio/i2c/spi/dialout/video 组；udev 规则；SSH 密钥；sudo；配置与用法：最小权限运行应用；关闭默认密码；防火墙（ufw/nftables）；易错/边界：改组成员需重新登录；root 运行服务风险；默认密码暴露公网。
8. **网络** 寄存器组：以太网/Wi-Fi；systemd-networkd / NetworkManager / ifupdown；ssh/scp/rsync；使用要点：IP 获取/DHCP/静态 IP；SSH 密钥登录；mDNS（.local）；限制条件：无网络时用串口 console 查 IP；rfkill 软阻塞 Wi-Fi；防火墙/路由器隔离；初始化前先确认外设时钟/引脚复用与复位值。
9. **启动与固件** — 配置入口 Bootloader（U-Boot/EEPROM/bootrom）；Pi config.txt / RK u-boot / sunxi boot0+u-boot / Jetson UEFI；不同板卡引导链不同；刷机/救砖工具（rpi-eeprom-update、rkdeveloptool、sunxi-fel、jetson flash）；边界条件：刷写错误镜像可能无法启动；先备份原镜像/EEPROM；Maskrom/FEL 模式需要正确按键与 USB 驱动；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
10. **GPIO 字符设备（libgpiod）**：关键寄存器/接口 /dev/gpiochipN；libgpiod v2 line request（offset/direction/bias/edge）；配置与用法：`gpiodetect`/`gpioinfo` 查 chip/line；v2 API 使用 line settings 请求输出/输入/中断；易错/边界：不同发行版 libgpiod v1/v2 语法/API 不同；引脚可能被内核驱动占用（Device or resource busy）。
11. **PWM** 寄存器组：/sys/class/pwm/pwmchipN/；新内核 PWM cdev（/dev/pwmchipN）；设备树 pwm 节点；使用要点：export 通道，period/duty_cycle/enable；polarity；驱动强度/引脚复用；限制条件：pwmchip 编号/通道映射按内核与板卡；period/duty 单位 ns；overlay 未生效；初始化前先确认外设时钟/引脚复用与复位值。
12. **交叉编译 / 部署** — 配置入口 aarch64-linux-gnu-* / arm-linux-gnueabihf-* / riscv64-linux-gnu-*；CMake toolchain；scp/rsync；目标架构与 libc 匹配；内核模块需目标内核头文件；容器/qemu-user 构建；边界条件：Exec format error 架构不对；GLIBC 版本不兼容；内核模块 vermagic 不匹配；调试时先用最小寄存器读回/状态寄存器确认外设就绪。

## 对照表

| 外设/寄存器组 | 关键寄存器/地址/位域 | 配置/用法要点 | 易错与边界 |
| --- | --- | --- | --- |
| CAN / SocketCAN | can0；'ip link set can0 up type can bitrate 500000'；cansend/candump；python-can | 需要 CAN 控制器驱动/SPI CAN HAT 与设备树 overlay；总线 120Ω 终端 | bus-off 需检查终端/波特率/接线；'ip link' 报错看 dmesg 驱动 probe |
| PWM | /sys/class/pwm/pwmchipN/pwmX/{period,duty_cycle,enable}；新内核 pwm cdev | PWM 由 SoC 控制器与 pinctrl 提供；period 单位 ns；duty_cycle ≤ period | 节点无法 export：pinctrl 未配置/被占用；不同板卡 PWM 引脚与通道映射不同 |
| 交叉编译/部署 | 工具链前缀 aarch64-linux-gnu- / arm-linux-gnueabihf- / riscv64-linux-gnu-；CMake toolchain；qemu-user | 确认目标架构（arm64/armhf/riscv64）与 libc 版本；静态编译或拷贝所需库 | Exec format error 多为架构不匹配；GLIBC 版本不匹配需在目标或容器中编译 |
| 内核模块 | /lib/modules/\$(uname -r)/build；insmod/modprobe/lsmod/depmod/modinfo；dmesg | out-of-tree 模块编译；设备树匹配 compatible；platform/i2c/spi 驱动框架 | 内核头文件缺失/版本不匹配；模块签名/安全启动限制；probe 顺序 |
| 电源与热管理 | /sys/class/thermal/thermal_zone*/temp；vcgencmd（Pi）；'dmesg \| grep -i voltage' | 供电不足导致降频/重启/USB 掉线；检查电源适配器电流与线缆压降 | vcgencmd 仅树莓派有效；其他板卡读 thermal sysfs/厂商工具；过热先改善散热 |
| CAN / SocketCAN | can0；ip link set can0 up type can bitrate；cansend/candump；python-can | SocketCAN 帧结构；CAN 控制器驱动/SPI CAN HAT 设备树节点；120Ω 终端 | bus-off/被动错误；终端/波特率；驱动 probe 失败看 dmesg |

## 命令 / 代码片段

```bash
# Linux pinmux/设备树/工具 引脚与总线排查片段
gpiodetect
gpioinfo | head -40
i2cdetect -y 1 2>/dev/null || true
ls /dev/spidev* /dev/i2c-* 2>/dev/null || true
cat /proc/device-tree/model 2>/dev/null || true
# 备注：CAN / SocketCAN；修改 /boot/firmware/config.txt 或设备树 overlay 后需重启
```

## 使用与核验建议

阅读顺序建议：先看 12 个核心要点建立 Linux pinmux/设备树/工具「CAN / SocketCAN」边界，再查对照表定位引脚/寄存器/命令，最后按命令片段在 BeagleBone Black 上小步验证并记录版本与日期。

## 易错点与边界条件

- 易错点：bus-off 需检查终端/波特率/接线；`ip link` 报错看 dmesg 驱动 probe。
- 边界条件：节点无法 export：pinctrl 未配置/被占用；不同板卡 PWM 引脚与通道映射不同。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 Linux pinmux/设备树/工具对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 迁到 Linux pinmux/设备树/工具时：先核对目标平台 Pin Definitions/设备树中与「CAN / SocketCAN」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「CAN / SocketCAN」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：外设/寄存器 / r01-linux-tools-periph-006](./r01-linux-tools-periph-006.md)

---

**上一篇**：[Linux pinmux/设备树/工具外设/寄存器速查表：PWM（Orange Pi (All](./r01-linux-tools-periph-003.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[Linux pinmux/设备树/工具外设/寄存器速查表：UART（Jetson Orin N](./r01-linux-tools-periph-005.md)
