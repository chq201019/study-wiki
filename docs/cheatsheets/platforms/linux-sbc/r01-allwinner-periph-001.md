---
title: "全志 H3/H6/A64/D1 外设/寄存器速查表：SPI 控制器（Orange Pi PC (H3)）"
description: "全志 H3/H6/A64/D1 外设/寄存器速查表：SPI 控制器；适用 Orange Pi PC (H3) 与 Armbian / Debian / Tina Linux (D1) / OpenWrt；libgpiod v2.x；sunxi-fel。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/外设/寄存器"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "外设/寄存器"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "全志 H3/H6/A64/D1 / Orange Pi PC (H3) / Armbian / Debian / Tina Linux (D1) / OpenWrt；libgpiod v2.x；sunxi-fel"
sources:
  - "Allwinner H3/H6/A64 User Manual & Datasheet（GPIO / pinctrl / CCU）"
  - "Allwinner D1 User Manual（RISC-V，GPIO / pinctrl / 外设）"
  - "Linux kernel sunxi-pinctrl & Allwinner devicetree bindings"
  - "全志 H3/H6/A64/D1 Reference Manual / TRM 外设寄存器章节（2026-12 核验）"
---

# 全志 H3/H6/A64/D1 外设/寄存器速查表：SPI 控制器（Orange Pi PC (H3)）

> **适用型号/版本**：全志 H3/H6/A64/D1（代表型号：Orange Pi PC (H3)）｜ **SDK/工具链**：Armbian / Debian / Tina Linux (D1) / OpenWrt；libgpiod v2.x；sunxi-fel ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：Orange Pi PC (H3)（全志 H3/H6/A64/D1）
- 芯片/内核：Cortex-A7 (H3/A64) / A53 (H6) / RISC-V XuanTie C906 (D1)
- 存储/SDK 版本：512 MB–4 GB DDR3/LPDDR3；microSD / eMMC / SPI NOR 启动；Armbian / Debian / Tina Linux (D1) / OpenWrt；libgpiod v2.x；sunxi-fel
- 文档版本：Allwinner H3/H6/A64 User Manual & Datasheet（GPIO / pinctrl / CCU）
- 表型/平台组：外设/寄存器（linux-sbc）
- 核验日期：2026-12-16

## 12 个核心要点

1. **SPI 控制器**：关键寄存器/接口 /dev/spidevB.C；spidev ioctl（SPI_IOC_WR_MODE/SPI_IOC_MESSAGE）；spidev_test；配置与用法：设备树 spidev 节点；max_speed_hz、mode、bits_per_word；CS 数量；易错/边界：节点不存在：spidev 未启用/CS 未配置；多从机 CS 冲突；回环测试验证。
2. **CAN / SocketCAN** 寄存器组：can0；`ip link set can0 up type can bitrate 500000`；cansend/candump；python-can；使用要点：需要 CAN 控制器驱动/SPI CAN HAT 与设备树 overlay；总线 120Ω 终端；限制条件：bus-off 需检查终端/波特率/接线；`ip link` 报错看 dmesg 驱动 probe；初始化前先确认外设时钟/引脚复用与复位值。
3. **USB / 外设热插拔** — 配置入口 USB 主机控制器；udev；lsusb/dmesg；/dev/ttyUSBx、/dev/videoX；USB 转串口/摄像头/存储热插拔；udev 规则持久化设备名；边界条件：供电不足导致枚举失败；USB 设备权限；驱动缺失（CH340/CP210x 等）；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
4. **温度/供电/时钟**：关键寄存器/接口 /sys/class/thermal/thermal_zoneN/temp；vcgencmd（Pi）；cpufreq；RTC /dev/rtcN；配置与用法：查看温度/降频/供电状态；RTC 电池与 hwclock；CPU governor；易错/边界：非树莓派无 vcgencmd；供电不足/过热导致 throttle；RTC 无电池时时间丢失。
5. **ADC / IIO** 寄存器组：IIO 子系统 /sys/bus/iio/devices/iio:deviceN/；libiio；外接 ADS1115/SPI ADC；使用要点：读取 raw/scale/offset；触发缓冲；BBB 内部 ADC（1.8V 上限）；限制条件：输入限幅；参考电压/分压；驱动未 probe 时 /sys/bus/iio 不存在；初始化前先确认外设时钟/引脚复用与复位值。
6. **交叉编译/部署** — 配置入口工具链前缀 aarch64-linux-gnu- / arm-linux-gnueabihf- / riscv64-linux-gnu-；CMake toolchain；qemu-user；确认目标架构（arm64/armhf/riscv64）与 libc 版本；静态编译或拷贝所需库；边界条件：Exec format error 多为架构不匹配；GLIBC 版本不匹配需在目标或容器中编译；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
7. **权限与 udev**：关键寄存器/接口 gpio/i2c/spi/dialout 组；/etc/udev/rules.d/*.rules；配置与用法：将用户加入对应组并重新登录；为自定义 USB 设备写 udev 规则；易错/边界：只改组未重新登录不生效；root 运行 GUI 应用可能带来环境差异。
8. **UART / console** 寄存器组：/dev/ttySx、/dev/ttyAMAx、/dev/ttyUSBx；termios；stty/minicom/picocom；使用要点：配置波特率/数据位/校验/流控；确认不被 console 占用；用户加入 dialout 组；限制条件：收不到数据：TX/RX 反接、GND 未共地、console 占用、baud 不匹配、3.3V/5V 电平；初始化前先确认外设时钟/引脚复用与复位值。
9. **内核模块** — 配置入口 /lib/modules/\$(uname -r)/build；insmod/modprobe/lsmod/depmod/modinfo；dmesg；out-of-tree 模块编译；设备树匹配 compatible；platform/i2c/spi 驱动框架；边界条件：内核头文件缺失/版本不匹配；模块签名/安全启动限制；probe 顺序；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
10. **设备树 DT / Overlay**：关键寄存器/接口 dts/dtsi/dtb；dtc / fdtdump / fdtoverlay；/proc/device-tree；config.txt（Pi）/extlinux.conf（RK）；配置与用法：描述引脚复用、外设节点、GPIO 极性、status = "okay"；overlay 动态修改；易错/边界：dtb/内核版本匹配；overlay 名称/路径/兼容字符串；修改后重启验证。
11. **GPIO 字符设备** 寄存器组：/dev/gpiochipN；libgpiod v2 API（gpiod_chip_open / line request）；/sys/class/gpio（旧）；使用要点：request 输出/输入/中断线；bias 上拉/下拉/禁用；消费电子标签；限制条件：不同内核/libgpiod 版本 API 不同；引脚可能被驱动占用；权限/udev 组；初始化前先确认外设时钟/引脚复用与复位值。
12. **I2C 控制器** — 配置入口 /dev/i2c-N；i2c-dev ioctl I2C_SLAVE/I2C_RDWR；i2cdetect/i2cget/i2cset/i2ctransfer；smbus2；内核 I2C adapter；设备树节点/overlay 使能；7/10-bit 地址；时钟频率；边界条件：Remote I/O error 多为 wiring/地址/上拉；SMBus 块传输限制；i2c 权限组；调试时先用最小寄存器读回/状态寄存器确认外设就绪。

## 对照表

| 外设/寄存器组 | 关键寄存器/地址/位域 | 配置/用法要点 | 易错与边界 |
| --- | --- | --- | --- |
| SPI 控制器 | /dev/spidevB.C；spidev ioctl（SPI_IOC_WR_MODE/SPI_IOC_MESSAGE）；spidev_test | 设备树 spidev 节点；max_speed_hz、mode、bits_per_word；CS 数量 | 节点不存在：spidev 未启用/CS 未配置；多从机 CS 冲突；回环测试验证 |
| CAN / SocketCAN | can0；'ip link set can0 up type can bitrate 500000'；cansend/candump；python-can | 需要 CAN 控制器驱动/SPI CAN HAT 与设备树 overlay；总线 120Ω 终端 | bus-off 需检查终端/波特率/接线；'ip link' 报错看 dmesg 驱动 probe |
| USB / 外设热插拔 | USB 主机控制器；udev；lsusb/dmesg；/dev/ttyUSBx、/dev/videoX | USB 转串口/摄像头/存储热插拔；udev 规则持久化设备名 | 供电不足导致枚举失败；USB 设备权限；驱动缺失（CH340/CP210x 等） |
| 温度/供电/时钟 | /sys/class/thermal/thermal_zoneN/temp；vcgencmd（Pi）；cpufreq；RTC /dev/rtcN | 查看温度/降频/供电状态；RTC 电池与 hwclock；CPU governor | 非树莓派无 vcgencmd；供电不足/过热导致 throttle；RTC 无电池时时间丢失 |
| ADC / IIO | IIO 子系统 /sys/bus/iio/devices/iio:deviceN/；libiio；外接 ADS1115/SPI ADC | 读取 raw/scale/offset；触发缓冲；BBB 内部 ADC（1.8V 上限） | 输入限幅；参考电压/分压；驱动未 probe 时 /sys/bus/iio 不存在 |
| 交叉编译/部署 | 工具链前缀 aarch64-linux-gnu- / arm-linux-gnueabihf- / riscv64-linux-gnu-；CMake toolchain；qemu-user | 确认目标架构（arm64/armhf/riscv64）与 libc 版本；静态编译或拷贝所需库 | Exec format error 多为架构不匹配；GLIBC 版本不匹配需在目标或容器中编译 |

## 命令 / 代码片段

```bash
# 全志 H3/H6/A64/D1 引脚与总线排查片段
gpiodetect
gpioinfo | head -40
i2cdetect -y 1 2>/dev/null || true
ls /dev/spidev* /dev/i2c-* 2>/dev/null || true
cat /proc/device-tree/model 2>/dev/null || true
# 备注：SPI 控制器；修改 /boot/firmware/config.txt 或设备树 overlay 后需重启
```

## 使用与核验建议

把本表当作全志 H3/H6/A64/D1 的「SPI 控制器」检查单：硬件上先查 Orange Pi PC (H3) 的引脚复用/电平与去耦，软件上再核对时钟、初始化顺序与错误处理，最后用逻辑分析仪或示波器复测。

## 易错点与边界条件

- 易错点：节点不存在：spidev 未启用/CS 未配置；多从机 CS 冲突；回环测试验证。
- 边界条件：bus-off 需检查终端/波特率/接线；`ip link` 报错看 dmesg 驱动 probe。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以全志 H3/H6/A64/D1 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从全志 H3/H6/A64/D1 迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 时：先核对目标平台 Pin Definitions/设备树中与「SPI 控制器」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「SPI 控制器」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：外设/寄存器 / r01-allwinner-periph-013](./r01-allwinner-periph-013.md)

---

**上一篇**：[全志 H3/H6/A64/D1 错误码速查表：i2cdetect 显示大量 UU / 扫描变慢或](./r01-allwinner-error-011.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[全志 H3/H6/A64/D1 外设/寄存器速查表：权限 / 用户 / 安全（Orange Pi](./r01-allwinner-periph-002.md)
