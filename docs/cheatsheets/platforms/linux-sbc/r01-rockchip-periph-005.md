---
title: "RK3568/RK3566/RK3588 外设/寄存器速查表：UART（Radxa Rock 3A (RK3568)）"
description: "RK3568/RK3566/RK3588 外设/寄存器速查表：UART；适用 Radxa Rock 3A (RK3568) 与 Debian 11/12 / Armbian / Rockchip Linux 5.10/6.1；libgpiod v2.x；rkdeveloptool。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/外设/寄存器"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "外设/寄存器"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "RK3568/RK3566/RK3588 / Radxa Rock 3A (RK3568) / Debian 11/12 / Armbian / Rockchip Linux 5.10/6.1；libgpiod v2.x；rkdeveloptool"
sources:
  - "Rockchip RK3568 Technical Reference Manual Part1/Part2（GPIO / IOMUX / PMU / 外设）"
  - "Rockchip RK3588 Technical Reference Manual（2026-12 核验版）"
  - "Rockchip Linux SDK Documentation: pinctrl, dts, rkdeveloptool"
  - "RK3568/RK3566/RK3588 Reference Manual / TRM 外设寄存器章节（2026-12 核验）"
---

# RK3568/RK3566/RK3588 外设/寄存器速查表：UART（Radxa Rock 3A (RK3568)）

> **适用型号/版本**：RK3568/RK3566/RK3588（代表型号：Radxa Rock 3A (RK3568)）｜ **SDK/工具链**：Debian 11/12 / Armbian / Rockchip Linux 5.10/6.1；libgpiod v2.x；rkdeveloptool ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：Radxa Rock 3A (RK3568)（RK3568/RK3566/RK3588）
- 芯片/内核：RK3568 4×Cortex-A55 2.0GHz；RK3588 4×A76 + 4×A55
- 存储/SDK 版本：2–16 GB LPDDR4/4X；eMMC / SPI NOR / microSD 启动；Debian 11/12 / Armbian / Rockchip Linux 5.10/6.1；libgpiod v2.x；rkdeveloptool
- 文档版本：Rockchip RK3568 Technical Reference Manual Part1/Part2（GPIO / IOMUX / PMU / 外设）
- 表型/平台组：外设/寄存器（linux-sbc）
- 核验日期：2026-12-16

## 12 个核心要点

1. **UART**：关键寄存器/接口 /dev/ttySx、/dev/ttyAMAx、/dev/ttyUSBx；termios；minicom/picocom/stty；配置与用法：设备树 uart 节点；波特率/校验/流控；控制台占用串口需释放；易错/边界：console 占用；权限 dialout；3.3V TTL vs RS232；TX/RX/GND 接法。
2. **I2C** 寄存器组：/dev/i2c-N；i2c-dev ioctl I2C_SLAVE/I2C_RDWR；smbus2；i2c-tools；使用要点：需要内核 I2C 控制器驱动与设备树启用；外接 4.7kΩ 上拉；`i2cdetect -y N` 扫描；限制条件：Remote I/O error 常见于地址错/接线/上拉/时钟拉伸；i2c-tools 需安装且用户有 i2c 组权限；初始化前先确认外设时钟/引脚复用与复位值。
3. **电源与热管理** — 配置入口 /sys/class/thermal/thermal_zone*/temp；vcgencmd（Pi）；`dmesg | grep -i voltage`；供电不足导致降频/重启/USB 掉线；检查电源适配器电流与线缆压降；边界条件：vcgencmd 仅树莓派有效；其他板卡读 thermal sysfs/厂商工具；过热先改善散热；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
4. **UART / console**：关键寄存器/接口 /dev/ttySx、/dev/ttyAMAx、/dev/ttyUSBx；termios；stty/minicom/picocom；配置与用法：配置波特率/数据位/校验/流控；确认不被 console 占用；用户加入 dialout 组；易错/边界：收不到数据：TX/RX 反接、GND 未共地、console 占用、baud 不匹配、3.3V/5V 电平。
5. **权限与 udev** 寄存器组：gpio/i2c/spi/dialout 组；/etc/udev/rules.d/*.rules；使用要点：将用户加入对应组并重新登录；为自定义 USB 设备写 udev 规则；限制条件：只改组未重新登录不生效；root 运行 GUI 应用可能带来环境差异；初始化前先确认外设时钟/引脚复用与复位值。
6. **设备树 DT / Overlay** — 配置入口 dts/dtsi/dtb；dtc / fdtdump / fdtoverlay；/proc/device-tree；config.txt（Pi）/extlinux.conf（RK）；描述引脚复用、外设节点、GPIO 极性、status = "okay"；overlay 动态修改；边界条件：dtb/内核版本匹配；overlay 名称/路径/兼容字符串；修改后重启验证；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
7. **系统服务 / 日志**：关键寄存器/接口 systemd unit；journalctl；cron；/etc/rc.local（旧）；配置与用法：开机自启应用服务；Restart=on-failure；日志持久化；易错/边界：服务环境变量/工作目录；权限；死循环脚本占满 CPU；看门狗/自动重启。
8. **温度/供电/时钟** 寄存器组：/sys/class/thermal/thermal_zoneN/temp；vcgencmd（Pi）；cpufreq；RTC /dev/rtcN；使用要点：查看温度/降频/供电状态；RTC 电池与 hwclock；CPU governor；限制条件：非树莓派无 vcgencmd；供电不足/过热导致 throttle；RTC 无电池时时间丢失；初始化前先确认外设时钟/引脚复用与复位值。
9. **内核模块与驱动** — 配置入口 `insmod`/`modprobe`/`lsmod`/`modinfo`；/lib/modules/\$(uname -r)/build；编写 out-of-tree 模块需目标内核头文件与正确 ARCH/CROSS_COMPILE；边界条件：内核版本升级后外部模块需重新编译(A Vermagic)；dmesg 查 probe 错误；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
10. **I2C 控制器**：关键寄存器/接口 /dev/i2c-N；i2c-dev ioctl I2C_SLAVE/I2C_RDWR；i2cdetect/i2cget/i2cset/i2ctransfer；smbus2；配置与用法：内核 I2C adapter；设备树节点/overlay 使能；7/10-bit 地址；时钟频率；易错/边界：Remote I/O error 多为 wiring/地址/上拉；SMBus 块传输限制；i2c 权限组。
11. **网络与远程访问** 寄存器组：`ssh`/`scp`/`rsync`；systemd-networkd/NetworkManager/ifupdown；`ip a`；使用要点：首次启动可能需串口/HDMI 配置 Wi-Fi；SSH 密钥登录更安全；注意防火墙；限制条件：找不到主机：IP 变化/mDNS/路由器 DHCP 租约；串口 console 可查启动日志与 IP；初始化前先确认外设时钟/引脚复用与复位值。
12. **USB / 外设热插拔** — 配置入口 USB 主机控制器；udev；lsusb/dmesg；/dev/ttyUSBx、/dev/videoX；USB 转串口/摄像头/存储热插拔；udev 规则持久化设备名；边界条件：供电不足导致枚举失败；USB 设备权限；驱动缺失（CH340/CP210x 等）；调试时先用最小寄存器读回/状态寄存器确认外设就绪。

## 对照表

| 外设/寄存器组 | 关键寄存器/地址/位域 | 配置/用法要点 | 易错与边界 |
| --- | --- | --- | --- |
| UART | /dev/ttySx、/dev/ttyAMAx、/dev/ttyUSBx；termios；minicom/picocom/stty | 设备树 uart 节点；波特率/校验/流控；控制台占用串口需释放 | console 占用；权限 dialout；3.3V TTL vs RS232；TX/RX/GND 接法 |
| I2C | /dev/i2c-N；i2c-dev ioctl I2C_SLAVE/I2C_RDWR；smbus2；i2c-tools | 需要内核 I2C 控制器驱动与设备树启用；外接 4.7kΩ 上拉；'i2cdetect -y N' 扫描 | Remote I/O error 常见于地址错/接线/上拉/时钟拉伸；i2c-tools 需安装且用户有 i2c 组权限 |
| 电源与热管理 | /sys/class/thermal/thermal_zone*/temp；vcgencmd（Pi）；'dmesg \| grep -i voltage' | 供电不足导致降频/重启/USB 掉线；检查电源适配器电流与线缆压降 | vcgencmd 仅树莓派有效；其他板卡读 thermal sysfs/厂商工具；过热先改善散热 |
| UART / console | /dev/ttySx、/dev/ttyAMAx、/dev/ttyUSBx；termios；stty/minicom/picocom | 配置波特率/数据位/校验/流控；确认不被 console 占用；用户加入 dialout 组 | 收不到数据：TX/RX 反接、GND 未共地、console 占用、baud 不匹配、3.3V/5V 电平 |
| 权限与 udev | gpio/i2c/spi/dialout 组；/etc/udev/rules.d/*.rules | 将用户加入对应组并重新登录；为自定义 USB 设备写 udev 规则 | 只改组未重新登录不生效；root 运行 GUI 应用可能带来环境差异 |
| 设备树 DT / Overlay | dts/dtsi/dtb；dtc / fdtdump / fdtoverlay；/proc/device-tree；config.txt（Pi）/extlinux.conf（RK） | 描述引脚复用、外设节点、GPIO 极性、status = "okay"；overlay 动态修改 | dtb/内核版本匹配；overlay 名称/路径/兼容字符串；修改后重启验证 |

## 命令 / 代码片段

```bash
# RK3568/RK3566/RK3588 引脚与总线排查片段
gpiodetect
gpioinfo | head -40
i2cdetect -y 1 2>/dev/null || true
ls /dev/spidev* /dev/i2c-* 2>/dev/null || true
cat /proc/device-tree/model 2>/dev/null || true
# 备注：UART；修改 /boot/firmware/config.txt 或设备树 overlay 后需重启
```

## 使用与核验建议

用于 RK3568/RK3566/RK3588 项目评审时，可按「UART」逐条对照本表：每条给出设计依据/测试记录/责任人，并确认 Radxa Rock 3A (RK3568) 的引脚占用、电平与 SDK 版本一致后再冻结方案。

## 易错点与边界条件

- 易错点：console 占用；权限 dialout；3.3V TTL vs RS232；TX/RX/GND 接法。
- 边界条件：Remote I/O error 常见于地址错/接线/上拉/时钟拉伸；i2c-tools 需安装且用户有 i2c 组权限。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 RK3568/RK3566/RK3588 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从树莓派 3/4/5/Zero 迁到 RK3568/RK3566/RK3588 时：先核对目标平台 Pin Definitions/设备树中与「UART」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「UART」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：外设/寄存器 / r01-rockchip-periph-006](./r01-rockchip-periph-006.md)

---

**上一篇**：[RK3568/RK3566/RK3588 外设/寄存器速查表：GPIO 字符设备（libgpio](./r01-rockchip-periph-004.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[RK3568/RK3566/RK3588 外设/寄存器速查表：I2C 控制器（Orange Pi](./r01-rockchip-periph-006.md)
