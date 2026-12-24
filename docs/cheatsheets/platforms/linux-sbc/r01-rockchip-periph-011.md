---
title: "RK3568/RK3566/RK3588 外设/寄存器速查表：PWM（Rock 5B (RK3588)）"
description: "RK3568/RK3566/RK3588 外设/寄存器速查表：PWM；适用 Rock 5B (RK3588) 与 Debian 11/12 / Armbian / Rockchip Linux 5.10/6.1；libgpiod v2.x；rkdeveloptool。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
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

# RK3568/RK3566/RK3588 外设/寄存器速查表：PWM（Rock 5B (RK3588)）

> **适用型号/版本**：RK3568/RK3566/RK3588（代表型号：Rock 5B (RK3588)）｜ **SDK/工具链**：Debian 11/12 / Armbian / Rockchip Linux 5.10/6.1；libgpiod v2.x；rkdeveloptool ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：Rock 5B (RK3588)（RK3568/RK3566/RK3588）
- 芯片/内核：RK3568 4×Cortex-A55 2.0GHz；RK3588 4×A76 + 4×A55
- 存储/SDK 版本：2–16 GB LPDDR4/4X；eMMC / SPI NOR / microSD 启动；Debian 11/12 / Armbian / Rockchip Linux 5.10/6.1；libgpiod v2.x；rkdeveloptool
- 文档版本：Rockchip RK3568 Technical Reference Manual Part1/Part2（GPIO / IOMUX / PMU / 外设）
- 表型/平台组：外设/寄存器（linux-sbc）
- 核验日期：2026-12-16

## 12 个核心要点

1. **PWM**：关键寄存器/接口 /sys/class/pwm/pwmchipN/；新内核 PWM cdev（/dev/pwmchipN）；设备树 pwm 节点；配置与用法：export 通道，period/duty_cycle/enable；polarity；驱动强度/引脚复用；易错/边界：pwmchip 编号/通道映射按内核与板卡；period/duty 单位 ns；overlay 未生效。
2. **I2C 控制器** 寄存器组：/dev/i2c-N；i2c-dev ioctl I2C_SLAVE/I2C_RDWR；i2cdetect/i2cget/i2cset/i2ctransfer；smbus2；使用要点：内核 I2C adapter；设备树节点/overlay 使能；7/10-bit 地址；时钟频率；限制条件：Remote I/O error 多为 wiring/地址/上拉；SMBus 块传输限制；i2c 权限组；初始化前先确认外设时钟/引脚复用与复位值。
3. **启动与固件** — 配置入口 Bootloader（U-Boot/EEPROM/bootrom）；Pi config.txt / RK u-boot / sunxi boot0+u-boot / Jetson UEFI；不同板卡引导链不同；刷机/救砖工具（rpi-eeprom-update、rkdeveloptool、sunxi-fel、jetson flash）；边界条件：刷写错误镜像可能无法启动；先备份原镜像/EEPROM；Maskrom/FEL 模式需要正确按键与 USB 驱动；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
4. **内核模块**：关键寄存器/接口 /lib/modules/\$(uname -r)/build；insmod/modprobe/lsmod/depmod/modinfo；dmesg；配置与用法：out-of-tree 模块编译；设备树匹配 compatible；platform/i2c/spi 驱动框架；易错/边界：内核头文件缺失/版本不匹配；模块签名/安全启动限制；probe 顺序。
5. **ADC / IIO** 寄存器组：/sys/bus/iio/devices/iio:deviceN/in_voltageX_raw/scale；libiio；外接 ADS1115；使用要点：读取 raw 与 scale 换算；BBB 内部 ADC 上限 1.8V；外接 ADC 通过 I2C/SPI；限制条件：输入必须限幅；ADC 参考电压/分压比影响结果；不要直接把 5V 接入 3.3V ADC；初始化前先确认外设时钟/引脚复用与复位值。
6. **网络** — 配置入口以太网/Wi-Fi；systemd-networkd / NetworkManager / ifupdown；ssh/scp/rsync；IP 获取/DHCP/静态 IP；SSH 密钥登录；mDNS（.local）；边界条件：无网络时用串口 console 查 IP；rfkill 软阻塞 Wi-Fi；防火墙/路由器隔离；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
7. **温度/供电/时钟**：关键寄存器/接口 /sys/class/thermal/thermal_zoneN/temp；vcgencmd（Pi）；cpufreq；RTC /dev/rtcN；配置与用法：查看温度/降频/供电状态；RTC 电池与 hwclock；CPU governor；易错/边界：非树莓派无 vcgencmd；供电不足/过热导致 throttle；RTC 无电池时时间丢失。
8. **UART** 寄存器组：/dev/ttySx、/dev/ttyAMAx、/dev/ttyUSBx；termios；minicom/picocom/stty；使用要点：设备树 uart 节点；波特率/校验/流控；控制台占用串口需释放；限制条件：console 占用；权限 dialout；3.3V TTL vs RS232；TX/RX/GND 接法；初始化前先确认外设时钟/引脚复用与复位值。
9. **pinctrl / pinmux** — 配置入口设备树 pinctrl 节点；RK/util `pinctrl`；Allwinner `sunxi-pinctrl`；RPi config.txt overlay；设备树中 pinctrl 状态需 okay；复用功能（GPIO/I2C/SPI/UART/PWM）互斥；改 dts 后重建 dtb/overlay；边界条件：同一引脚多个功能同时启用会冲突；dts 修改未生效先查实际加载 dtb 与 /proc/device-tree；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
10. **网络与远程访问**：关键寄存器/接口 `ssh`/`scp`/`rsync`；systemd-networkd/NetworkManager/ifupdown；`ip a`；配置与用法：首次启动可能需串口/HDMI 配置 Wi-Fi；SSH 密钥登录更安全；注意防火墙；易错/边界：找不到主机：IP 变化/mDNS/路由器 DHCP 租约；串口 console 可查启动日志与 IP。
11. **内核模块与驱动** 寄存器组：`insmod`/`modprobe`/`lsmod`/`modinfo`；/lib/modules/\$(uname -r)/build；使用要点：编写 out-of-tree 模块需目标内核头文件与正确 ARCH/CROSS_COMPILE；限制条件：内核版本升级后外部模块需重新编译(A Vermagic)；dmesg 查 probe 错误；初始化前先确认外设时钟/引脚复用与复位值。
12. **CAN / SocketCAN** — 配置入口 can0；ip link set can0 up type can bitrate；cansend/candump；python-can；SocketCAN 帧结构；CAN 控制器驱动/SPI CAN HAT 设备树节点；120Ω 终端；边界条件：bus-off/被动错误；终端/波特率；驱动 probe 失败看 dmesg；调试时先用最小寄存器读回/状态寄存器确认外设就绪。

## 对照表

| 外设/寄存器组 | 关键寄存器/地址/位域 | 配置/用法要点 | 易错与边界 |
| --- | --- | --- | --- |
| PWM | /sys/class/pwm/pwmchipN/；新内核 PWM cdev（/dev/pwmchipN）；设备树 pwm 节点 | export 通道，period/duty_cycle/enable；polarity；驱动强度/引脚复用 | pwmchip 编号/通道映射按内核与板卡；period/duty 单位 ns；overlay 未生效 |
| I2C 控制器 | /dev/i2c-N；i2c-dev ioctl I2C_SLAVE/I2C_RDWR；i2cdetect/i2cget/i2cset/i2ctransfer；smbus2 | 内核 I2C adapter；设备树节点/overlay 使能；7/10-bit 地址；时钟频率 | Remote I/O error 多为 wiring/地址/上拉；SMBus 块传输限制；i2c 权限组 |
| 启动与固件 | Bootloader（U-Boot/EEPROM/bootrom）；Pi config.txt / RK u-boot / sunxi boot0+u-boot / Jetson UEFI | 不同板卡引导链不同；刷机/救砖工具（rpi-eeprom-update、rkdeveloptool、sunxi-fel、jetson flash） | 刷写错误镜像可能无法启动；先备份原镜像/EEPROM；Maskrom/FEL 模式需要正确按键与 USB 驱动 |
| 内核模块 | /lib/modules/\$(uname -r)/build；insmod/modprobe/lsmod/depmod/modinfo；dmesg | out-of-tree 模块编译；设备树匹配 compatible；platform/i2c/spi 驱动框架 | 内核头文件缺失/版本不匹配；模块签名/安全启动限制；probe 顺序 |
| ADC / IIO | /sys/bus/iio/devices/iio:deviceN/in_voltageX_raw/scale；libiio；外接 ADS1115 | 读取 raw 与 scale 换算；BBB 内部 ADC 上限 1.8V；外接 ADC 通过 I2C/SPI | 输入必须限幅；ADC 参考电压/分压比影响结果；不要直接把 5V 接入 3.3V ADC |
| 网络 | 以太网/Wi-Fi；systemd-networkd / NetworkManager / ifupdown；ssh/scp/rsync | IP 获取/DHCP/静态 IP；SSH 密钥登录；mDNS（.local） | 无网络时用串口 console 查 IP；rfkill 软阻塞 Wi-Fi；防火墙/路由器隔离 |

## 命令 / 代码片段

```bash
# RK3568/RK3566/RK3588 引脚与总线排查片段
gpiodetect
gpioinfo | head -40
i2cdetect -y 1 2>/dev/null || true
ls /dev/spidev* /dev/i2c-* 2>/dev/null || true
cat /proc/device-tree/model 2>/dev/null || true
# 备注：PWM；修改 /boot/firmware/config.txt 或设备树 overlay 后需重启
```

## 使用与核验建议

在 Rock 5B (RK3588) 上落实「PWM」时，建议先跑最小例程验证时钟与串口，再接入本表列出的外设/命令；遇到异常按「供电→时钟→复位/BOOT→引脚复用→电平→协议」顺序排除。

## 易错点与边界条件

- 易错点：pwmchip 编号/通道映射按内核与板卡；period/duty 单位 ns；overlay 未生效。
- 边界条件：Remote I/O error 多为 wiring/地址/上拉；SMBus 块传输限制；i2c 权限组。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 RK3568/RK3566/RK3588 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从树莓派 3/4/5/Zero 迁到 RK3568/RK3566/RK3588 时：先核对目标平台 Pin Definitions/设备树中与「PWM」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「PWM」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：外设/寄存器 / r01-rockchip-periph-018](./r01-rockchip-periph-018.md)

---

**上一篇**：[RK3568/RK3566/RK3588 外设/寄存器速查表：网络与远程访问（Orange Pi](./r01-rockchip-periph-010.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[RK3568/RK3566/RK3588 外设/寄存器速查表：CAN / SocketCAN（F](./r01-rockchip-periph-012.md)
