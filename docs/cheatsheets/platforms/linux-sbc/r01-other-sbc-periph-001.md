---
title: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 外设/寄存器速查表：PWM（BeagleBone Black）"
description: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 外设/寄存器速查表：PWM；适用 BeagleBone Black 与 Debian / Ubuntu / Armbian / JetPack 6.x；libgpiod v2.x；config-pin / Jetson.GPIO。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/外设/寄存器"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "外设/寄存器"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson / BeagleBone Black / Debian / Ubuntu / Armbian / JetPack 6.x；libgpiod v2.x；config-pin / Jetson.GPIO"
sources:
  - "BeagleBone Black System Reference Manual Rev C（P8/P9 header & pinmux）"
  - "NVIDIA Jetson Linux Developer Guide & Jetson Orin Nano Carrier Board Spec（2026-12 核验）"
  - "LicheeRV Dock / NanoPi / Orange Pi Hardware Documentation（2026-12 核验）"
  - "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson Reference Manual / TRM 外设寄存器章节（2026-12 核验）"
---

# BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 外设/寄存器速查表：PWM（BeagleBone Black）

> **适用型号/版本**：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson（代表型号：BeagleBone Black）｜ **SDK/工具链**：Debian / Ubuntu / Armbian / JetPack 6.x；libgpiod v2.x；config-pin / Jetson.GPIO ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：BeagleBone Black（BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson）
- 芯片/内核：Cortex-A7/A53/A55/A76/A78 + RISC-V（按板卡）
- 存储/SDK 版本：512 MB–16 GB LPDDR/DDR；microSD / eMMC / NVMe 启动；Debian / Ubuntu / Armbian / JetPack 6.x；libgpiod v2.x；config-pin / Jetson.GPIO
- 文档版本：BeagleBone Black System Reference Manual Rev C（P8/P9 header & pinmux）
- 表型/平台组：外设/寄存器（linux-sbc）
- 核验日期：2026-12-16

## 12 个核心要点

1. **PWM**：关键寄存器/接口 /sys/class/pwm/pwmchipN/pwmX/{period,duty_cycle,enable}；新内核 pwm cdev；配置与用法：PWM 由 SoC 控制器与 pinctrl 提供；period 单位 ns；duty_cycle ≤ period；易错/边界：节点无法 export：pinctrl 未配置/被占用；不同板卡 PWM 引脚与通道映射不同。
2. **权限 / 用户 / 安全** 寄存器组：gpio/i2c/spi/dialout/video 组；udev 规则；SSH 密钥；sudo；使用要点：最小权限运行应用；关闭默认密码；防火墙（ufw/nftables）；限制条件：改组成员需重新登录；root 运行服务风险；默认密码暴露公网；初始化前先确认外设时钟/引脚复用与复位值。
3. **权限与 udev** — 配置入口 gpio/i2c/spi/dialout 组；/etc/udev/rules.d/*.rules；将用户加入对应组并重新登录；为自定义 USB 设备写 udev 规则；边界条件：只改组未重新登录不生效；root 运行 GUI 应用可能带来环境差异；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
4. **电源与热管理**：关键寄存器/接口 /sys/class/thermal/thermal_zone*/temp；vcgencmd（Pi）；`dmesg | grep -i voltage`；配置与用法：供电不足导致降频/重启/USB 掉线；检查电源适配器电流与线缆压降；易错/边界：vcgencmd 仅树莓派有效；其他板卡读 thermal sysfs/厂商工具；过热先改善散热。
5. **网络与远程访问** 寄存器组：`ssh`/`scp`/`rsync`；systemd-networkd/NetworkManager/ifupdown；`ip a`；使用要点：首次启动可能需串口/HDMI 配置 Wi-Fi；SSH 密钥登录更安全；注意防火墙；限制条件：找不到主机：IP 变化/mDNS/路由器 DHCP 租约；串口 console 可查启动日志与 IP；初始化前先确认外设时钟/引脚复用与复位值。
6. **CAN / SocketCAN** — 配置入口 can0；ip link set can0 up type can bitrate；cansend/candump；python-can；SocketCAN 帧结构；CAN 控制器驱动/SPI CAN HAT 设备树节点；120Ω 终端；边界条件：bus-off/被动错误；终端/波特率；驱动 probe 失败看 dmesg；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
7. **UART**：关键寄存器/接口 /dev/ttySx、/dev/ttyAMAx、/dev/ttyUSBx；termios；minicom/picocom/stty；配置与用法：设备树 uart 节点；波特率/校验/流控；控制台占用串口需释放；易错/边界：console 占用；权限 dialout；3.3V TTL vs RS232；TX/RX/GND 接法。
8. **存储与启动** 寄存器组：microSD/eMMC/NVMe/SPI NOR；bootloader（U-Boot/UEFI/EEPROM/bootrom）；刷机工具；使用要点：镜像烧录（dd/rpi-imager/rkdeveloptool/sunxi-fel/balenaEtcher）；备份原系统；限制条件：写错设备名会覆盖系统盘；供电不足掉盘；启动介质顺序/引导配置；初始化前先确认外设时钟/引脚复用与复位值。
9. **ADC / IIO** — 配置入口 /sys/bus/iio/devices/iio:deviceN/in_voltageX_raw/scale；libiio；外接 ADS1115；读取 raw 与 scale 换算；BBB 内部 ADC 上限 1.8V；外接 ADC 通过 I2C/SPI；边界条件：输入必须限幅；ADC 参考电压/分压比影响结果；不要直接把 5V 接入 3.3V ADC；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
10. **内核模块与驱动**：关键寄存器/接口 `insmod`/`modprobe`/`lsmod`/`modinfo`；/lib/modules/\$(uname -r)/build；配置与用法：编写 out-of-tree 模块需目标内核头文件与正确 ARCH/CROSS_COMPILE；易错/边界：内核版本升级后外部模块需重新编译(A Vermagic)；dmesg 查 probe 错误。
11. **交叉编译 / 部署** 寄存器组：aarch64-linux-gnu-* / arm-linux-gnueabihf-* / riscv64-linux-gnu-*；CMake toolchain；scp/rsync；使用要点：目标架构与 libc 匹配；内核模块需目标内核头文件；容器/qemu-user 构建；限制条件：Exec format error 架构不对；GLIBC 版本不兼容；内核模块 vermagic 不匹配；初始化前先确认外设时钟/引脚复用与复位值。
12. **内核模块** — 配置入口 /lib/modules/\$(uname -r)/build；insmod/modprobe/lsmod/depmod/modinfo；dmesg；out-of-tree 模块编译；设备树匹配 compatible；platform/i2c/spi 驱动框架；边界条件：内核头文件缺失/版本不匹配；模块签名/安全启动限制；probe 顺序；调试时先用最小寄存器读回/状态寄存器确认外设就绪。

## 对照表

| 外设/寄存器组 | 关键寄存器/地址/位域 | 配置/用法要点 | 易错与边界 |
| --- | --- | --- | --- |
| PWM | /sys/class/pwm/pwmchipN/pwmX/{period,duty_cycle,enable}；新内核 pwm cdev | PWM 由 SoC 控制器与 pinctrl 提供；period 单位 ns；duty_cycle ≤ period | 节点无法 export：pinctrl 未配置/被占用；不同板卡 PWM 引脚与通道映射不同 |
| 权限 / 用户 / 安全 | gpio/i2c/spi/dialout/video 组；udev 规则；SSH 密钥；sudo | 最小权限运行应用；关闭默认密码；防火墙（ufw/nftables） | 改组成员需重新登录；root 运行服务风险；默认密码暴露公网 |
| 权限与 udev | gpio/i2c/spi/dialout 组；/etc/udev/rules.d/*.rules | 将用户加入对应组并重新登录；为自定义 USB 设备写 udev 规则 | 只改组未重新登录不生效；root 运行 GUI 应用可能带来环境差异 |
| 电源与热管理 | /sys/class/thermal/thermal_zone*/temp；vcgencmd（Pi）；'dmesg \| grep -i voltage' | 供电不足导致降频/重启/USB 掉线；检查电源适配器电流与线缆压降 | vcgencmd 仅树莓派有效；其他板卡读 thermal sysfs/厂商工具；过热先改善散热 |
| 网络与远程访问 | 'ssh'/'scp'/'rsync'；systemd-networkd/NetworkManager/ifupdown；'ip a' | 首次启动可能需串口/HDMI 配置 Wi-Fi；SSH 密钥登录更安全；注意防火墙 | 找不到主机：IP 变化/mDNS/路由器 DHCP 租约；串口 console 可查启动日志与 IP |
| CAN / SocketCAN | can0；ip link set can0 up type can bitrate；cansend/candump；python-can | SocketCAN 帧结构；CAN 控制器驱动/SPI CAN HAT 设备树节点；120Ω 终端 | bus-off/被动错误；终端/波特率；驱动 probe 失败看 dmesg |

## 命令 / 代码片段

```bash
# BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 引脚与总线排查片段
gpiodetect
gpioinfo | head -40
i2cdetect -y 1 2>/dev/null || true
ls /dev/spidev* /dev/i2c-* 2>/dev/null || true
cat /proc/device-tree/model 2>/dev/null || true
# 备注：PWM；修改 /boot/firmware/config.txt 或设备树 overlay 后需重启
```

## 使用与核验建议

用于 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 项目评审时，可按「PWM」逐条对照本表：每条给出设计依据/测试记录/责任人，并确认 BeagleBone Black 的引脚占用、电平与 SDK 版本一致后再冻结方案。

## 易错点与边界条件

- 易错点：节点无法 export：pinctrl 未配置/被占用；不同板卡 PWM 引脚与通道映射不同。
- 边界条件：改组成员需重新登录；root 运行服务风险；默认密码暴露公网。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从全志 H3/H6/A64/D1 迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 时：先核对目标平台 Pin Definitions/设备树中与「PWM」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「PWM」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：外设/寄存器 / r01-other-sbc-periph-003](./r01-other-sbc-periph-003.md)

---

**上一篇**：[BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 错误码速查](./r01-other-sbc-error-012.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 外设/寄存](./r01-other-sbc-periph-002.md)
