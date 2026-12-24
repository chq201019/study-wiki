---
title: "全志 H3/H6/A64/D1 外设/寄存器速查表：权限 / 用户 / 安全（Orange Pi 3 LTS (H6)）"
description: "全志 H3/H6/A64/D1 外设/寄存器速查表：权限 / 用户 / 安全；适用 Orange Pi 3 LTS (H6) 与 Armbian / Debian / Tina Linux (D1) / OpenWrt；libgpiod v2.x；sunxi-fel。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/外设/寄存器"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "外设/寄存器"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "全志 H3/H6/A64/D1 / Orange Pi 3 LTS (H6) / Armbian / Debian / Tina Linux (D1) / OpenWrt；libgpiod v2.x；sunxi-fel"
sources:
  - "Allwinner H3/H6/A64 User Manual & Datasheet（GPIO / pinctrl / CCU）"
  - "Allwinner D1 User Manual（RISC-V，GPIO / pinctrl / 外设）"
  - "Linux kernel sunxi-pinctrl & Allwinner devicetree bindings"
  - "全志 H3/H6/A64/D1 Reference Manual / TRM 外设寄存器章节（2026-12 核验）"
---

# 全志 H3/H6/A64/D1 外设/寄存器速查表：权限 / 用户 / 安全（Orange Pi 3 LTS (H6)）

> **适用型号/版本**：全志 H3/H6/A64/D1（代表型号：Orange Pi 3 LTS (H6)）｜ **SDK/工具链**：Armbian / Debian / Tina Linux (D1) / OpenWrt；libgpiod v2.x；sunxi-fel ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：Orange Pi 3 LTS (H6)（全志 H3/H6/A64/D1）
- 芯片/内核：Cortex-A7 (H3/A64) / A53 (H6) / RISC-V XuanTie C906 (D1)
- 存储/SDK 版本：512 MB–4 GB DDR3/LPDDR3；microSD / eMMC / SPI NOR 启动；Armbian / Debian / Tina Linux (D1) / OpenWrt；libgpiod v2.x；sunxi-fel
- 文档版本：Allwinner H3/H6/A64 User Manual & Datasheet（GPIO / pinctrl / CCU）
- 表型/平台组：外设/寄存器（linux-sbc）
- 核验日期：2026-12-16

## 12 个核心要点

1. **权限 / 用户 / 安全**：关键寄存器/接口 gpio/i2c/spi/dialout/video 组；udev 规则；SSH 密钥；sudo；配置与用法：最小权限运行应用；关闭默认密码；防火墙（ufw/nftables）；易错/边界：改组成员需重新登录；root 运行服务风险；默认密码暴露公网。
2. **GPIO 字符设备** 寄存器组：/dev/gpiochipN；libgpiod v2 API（gpiod_chip_open / line request）；/sys/class/gpio（旧）；使用要点：request 输出/输入/中断线；bias 上拉/下拉/禁用；消费电子标签；限制条件：不同内核/libgpiod 版本 API 不同；引脚可能被驱动占用；权限/udev 组；初始化前先确认外设时钟/引脚复用与复位值。
3. **交叉编译/部署** — 配置入口工具链前缀 aarch64-linux-gnu- / arm-linux-gnueabihf- / riscv64-linux-gnu-；CMake toolchain；qemu-user；确认目标架构（arm64/armhf/riscv64）与 libc 版本；静态编译或拷贝所需库；边界条件：Exec format error 多为架构不匹配；GLIBC 版本不匹配需在目标或容器中编译；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
4. **交叉编译 / 部署**：关键寄存器/接口 aarch64-linux-gnu-* / arm-linux-gnueabihf-* / riscv64-linux-gnu-*；CMake toolchain；scp/rsync；配置与用法：目标架构与 libc 匹配；内核模块需目标内核头文件；容器/qemu-user 构建；易错/边界：Exec format error 架构不对；GLIBC 版本不兼容；内核模块 vermagic 不匹配。
5. **PWM** 寄存器组：/sys/class/pwm/pwmchipN/；新内核 PWM cdev（/dev/pwmchipN）；设备树 pwm 节点；使用要点：export 通道，period/duty_cycle/enable；polarity；驱动强度/引脚复用；限制条件：pwmchip 编号/通道映射按内核与板卡；period/duty 单位 ns；overlay 未生效；初始化前先确认外设时钟/引脚复用与复位值。
6. **温度/供电/时钟** — 配置入口 /sys/class/thermal/thermal_zoneN/temp；vcgencmd（Pi）；cpufreq；RTC /dev/rtcN；查看温度/降频/供电状态；RTC 电池与 hwclock；CPU governor；边界条件：非树莓派无 vcgencmd；供电不足/过热导致 throttle；RTC 无电池时时间丢失；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
7. **系统服务 / 日志**：关键寄存器/接口 systemd unit；journalctl；cron；/etc/rc.local（旧）；配置与用法：开机自启应用服务；Restart=on-failure；日志持久化；易错/边界：服务环境变量/工作目录；权限；死循环脚本占满 CPU；看门狗/自动重启。
8. **内核模块** 寄存器组：/lib/modules/\$(uname -r)/build；insmod/modprobe/lsmod/depmod/modinfo；dmesg；使用要点：out-of-tree 模块编译；设备树匹配 compatible；platform/i2c/spi 驱动框架；限制条件：内核头文件缺失/版本不匹配；模块签名/安全启动限制；probe 顺序；初始化前先确认外设时钟/引脚复用与复位值。
9. **I2C 控制器** — 配置入口 /dev/i2c-N；i2c-dev ioctl I2C_SLAVE/I2C_RDWR；i2cdetect/i2cget/i2cset/i2ctransfer；smbus2；内核 I2C adapter；设备树节点/overlay 使能；7/10-bit 地址；时钟频率；边界条件：Remote I/O error 多为 wiring/地址/上拉；SMBus 块传输限制；i2c 权限组；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
10. **SPI 控制器**：关键寄存器/接口 /dev/spidevB.C；spidev ioctl（SPI_IOC_WR_MODE/SPI_IOC_MESSAGE）；spidev_test；配置与用法：设备树 spidev 节点；max_speed_hz、mode、bits_per_word；CS 数量；易错/边界：节点不存在：spidev 未启用/CS 未配置；多从机 CS 冲突；回环测试验证。
11. **音频 / 显示 / 摄像头** 寄存器组：ALSA/PulseAudio/PipeWire；DRM/KMS、libcamera、V4L2；使用要点：HDMI/DSI 显示；CSI 摄像头；I2S 音频 codec 设备树；限制条件：设备树/overlay 配置；权限 video/render 组；摄像头驱动与 libcamera 栈差异；初始化前先确认外设时钟/引脚复用与复位值。
12. **UART / console** — 配置入口 /dev/ttySx、/dev/ttyAMAx、/dev/ttyUSBx；termios；stty/minicom/picocom；配置波特率/数据位/校验/流控；确认不被 console 占用；用户加入 dialout 组；边界条件：收不到数据：TX/RX 反接、GND 未共地、console 占用、baud 不匹配、3.3V/5V 电平；调试时先用最小寄存器读回/状态寄存器确认外设就绪。

## 对照表

| 外设/寄存器组 | 关键寄存器/地址/位域 | 配置/用法要点 | 易错与边界 |
| --- | --- | --- | --- |
| 权限 / 用户 / 安全 | gpio/i2c/spi/dialout/video 组；udev 规则；SSH 密钥；sudo | 最小权限运行应用；关闭默认密码；防火墙（ufw/nftables） | 改组成员需重新登录；root 运行服务风险；默认密码暴露公网 |
| GPIO 字符设备 | /dev/gpiochipN；libgpiod v2 API（gpiod_chip_open / line request）；/sys/class/gpio（旧） | request 输出/输入/中断线；bias 上拉/下拉/禁用；消费电子标签 | 不同内核/libgpiod 版本 API 不同；引脚可能被驱动占用；权限/udev 组 |
| 交叉编译/部署 | 工具链前缀 aarch64-linux-gnu- / arm-linux-gnueabihf- / riscv64-linux-gnu-；CMake toolchain；qemu-user | 确认目标架构（arm64/armhf/riscv64）与 libc 版本；静态编译或拷贝所需库 | Exec format error 多为架构不匹配；GLIBC 版本不匹配需在目标或容器中编译 |
| 交叉编译 / 部署 | aarch64-linux-gnu-* / arm-linux-gnueabihf-* / riscv64-linux-gnu-*；CMake toolchain；scp/rsync | 目标架构与 libc 匹配；内核模块需目标内核头文件；容器/qemu-user 构建 | Exec format error 架构不对；GLIBC 版本不兼容；内核模块 vermagic 不匹配 |
| PWM | /sys/class/pwm/pwmchipN/；新内核 PWM cdev（/dev/pwmchipN）；设备树 pwm 节点 | export 通道，period/duty_cycle/enable；polarity；驱动强度/引脚复用 | pwmchip 编号/通道映射按内核与板卡；period/duty 单位 ns；overlay 未生效 |
| 温度/供电/时钟 | /sys/class/thermal/thermal_zoneN/temp；vcgencmd（Pi）；cpufreq；RTC /dev/rtcN | 查看温度/降频/供电状态；RTC 电池与 hwclock；CPU governor | 非树莓派无 vcgencmd；供电不足/过热导致 throttle；RTC 无电池时时间丢失 |

## 命令 / 代码片段

```bash
# 全志 H3/H6/A64/D1 引脚与总线排查片段
gpiodetect
gpioinfo | head -40
i2cdetect -y 1 2>/dev/null || true
ls /dev/spidev* /dev/i2c-* 2>/dev/null || true
cat /proc/device-tree/model 2>/dev/null || true
# 备注：权限 / 用户 / 安全；修改 /boot/firmware/config.txt 或设备树 overlay 后需重启
```

## 使用与核验建议

在 Orange Pi 3 LTS (H6) 上落实「权限 / 用户 / 安全」时，建议先跑最小例程验证时钟与串口，再接入本表列出的外设/命令；遇到异常按「供电→时钟→复位/BOOT→引脚复用→电平→协议」顺序排除。

## 易错点与边界条件

- 易错点：改组成员需重新登录；root 运行服务风险；默认密码暴露公网。
- 边界条件：不同内核/libgpiod 版本 API 不同；引脚可能被驱动占用；权限/udev 组。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以全志 H3/H6/A64/D1 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从全志 H3/H6/A64/D1 迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 时：先核对目标平台 Pin Definitions/设备树中与「权限 / 用户 / 安全」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「权限 / 用户 / 安全」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

## 来源与口径

- Allwinner H3/H6/A64 User Manual & Datasheet（GPIO / pinctrl / CCU）
- Allwinner D1 User Manual（RISC-V，GPIO / pinctrl / 外设）
- Linux kernel sunxi-pinctrl & Allwinner devicetree bindings
- 全志 H3/H6/A64/D1 Reference Manual / TRM 外设寄存器章节（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：外设/寄存器 / r01-allwinner-periph-001](./r01-allwinner-periph-001.md)

---

**上一篇**：[全志 H3/H6/A64/D1 外设/寄存器速查表：SPI 控制器（Orange Pi PC (](./r01-allwinner-periph-001.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[全志 H3/H6/A64/D1 外设/寄存器速查表：设备树（Pine64 A64-LTS · R](./r01-allwinner-periph-003.md)
