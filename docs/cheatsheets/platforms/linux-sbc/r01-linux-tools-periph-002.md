---
title: "Linux pinmux/设备树/工具外设/寄存器速查表：ADC / IIO（Radxa Rock 3A (RK3568)）"
description: "Linux pinmux/设备树/工具外设/寄存器速查表：ADC / IIO；适用 Radxa Rock 3A (RK3568) 与 libgpiod v2.x / gpiozero / i2c-tools / spidev / can-utils / dtc 1.7.x。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/外设/寄存器"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "外设/寄存器"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "Linux pinmux/设备树/工具 / Radxa Rock 3A (RK3568) / libgpiod v2.x / gpiozero / i2c-tools / spidev / can-utils / dtc 1.7.x"
sources:
  - "Linux kernel Documentation: gpio, pinctrl, devicetree, i2c, spi, serial（2026-12 核验）"
  - "Raspberry Pi / Rockchip / Allwinner / BeagleBone / Jetson 官方文档（2026-12 核验）"
  - "libgpiod v2.x Documentation & man pages (gpioinfo/gpioget/gpioset)"
  - "Linux pinmux/设备树/工具 Reference Manual / TRM 外设寄存器章节（2026-12 核验）"
---

# Linux pinmux/设备树/工具外设/寄存器速查表：ADC / IIO（Radxa Rock 3A (RK3568)）

> **适用型号/版本**：Linux pinmux/设备树/工具（代表型号：Radxa Rock 3A (RK3568)）｜ **SDK/工具链**：libgpiod v2.x / gpiozero / i2c-tools / spidev / can-utils / dtc 1.7.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：Radxa Rock 3A (RK3568)（Linux pinmux/设备树/工具）
- 芯片/内核：ARM64/ARM32/RISC-V Linux 单板机（统一 libgpiod/设备树生态）
- 存储/SDK 版本：1–16 GB RAM；rootfs 在 microSD/eMMC/NVMe；libgpiod v2.x / gpiozero / i2c-tools / spidev / can-utils / dtc 1.7.x
- 文档版本：Linux kernel Documentation: gpio, pinctrl, devicetree, i2c, spi, serial（2026-12 核验）
- 表型/平台组：外设/寄存器（linux-sbc）
- 核验日期：2026-12-16

## 12 个核心要点

1. **ADC / IIO**：关键寄存器/接口 IIO 子系统 /sys/bus/iio/devices/iio:deviceN/；libiio；外接 ADS1115/SPI ADC；配置与用法：读取 raw/scale/offset；触发缓冲；BBB 内部 ADC（1.8V 上限）；易错/边界：输入限幅；参考电压/分压；驱动未 probe 时 /sys/bus/iio 不存在。
2. **UART** 寄存器组：/dev/ttySx、/dev/ttyAMAx、/dev/ttyUSBx；termios；minicom/picocom/stty；使用要点：设备树 uart 节点；波特率/校验/流控；控制台占用串口需释放；限制条件：console 占用；权限 dialout；3.3V TTL vs RS232；TX/RX/GND 接法；初始化前先确认外设时钟/引脚复用与复位值。
3. **ADC / IIO** — 配置入口 /sys/bus/iio/devices/iio:deviceN/in_voltageX_raw/scale；libiio；外接 ADS1115；读取 raw 与 scale 换算；BBB 内部 ADC 上限 1.8V；外接 ADC 通过 I2C/SPI；边界条件：输入必须限幅；ADC 参考电压/分压比影响结果；不要直接把 5V 接入 3.3V ADC；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
4. **USB / 外设热插拔**：关键寄存器/接口 USB 主机控制器；udev；lsusb/dmesg；/dev/ttyUSBx、/dev/videoX；配置与用法：USB 转串口/摄像头/存储热插拔；udev 规则持久化设备名；易错/边界：供电不足导致枚举失败；USB 设备权限；驱动缺失（CH340/CP210x 等）。
5. **CAN / SocketCAN** 寄存器组：can0；ip link set can0 up type can bitrate；cansend/candump；python-can；使用要点：SocketCAN 帧结构；CAN 控制器驱动/SPI CAN HAT 设备树节点；120Ω 终端；限制条件：bus-off/被动错误；终端/波特率；驱动 probe 失败看 dmesg；初始化前先确认外设时钟/引脚复用与复位值。
6. **交叉编译 / 部署** — 配置入口 aarch64-linux-gnu-* / arm-linux-gnueabihf-* / riscv64-linux-gnu-*；CMake toolchain；scp/rsync；目标架构与 libc 匹配；内核模块需目标内核头文件；容器/qemu-user 构建；边界条件：Exec format error 架构不对；GLIBC 版本不兼容；内核模块 vermagic 不匹配；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
7. **CAN / SocketCAN**：关键寄存器/接口 can0；`ip link set can0 up type can bitrate 500000`；cansend/candump；python-can；配置与用法：需要 CAN 控制器驱动/SPI CAN HAT 与设备树 overlay；总线 120Ω 终端；易错/边界：bus-off 需检查终端/波特率/接线；`ip link` 报错看 dmesg 驱动 probe。
8. **内核模块** 寄存器组：/lib/modules/\$(uname -r)/build；insmod/modprobe/lsmod/depmod/modinfo；dmesg；使用要点：out-of-tree 模块编译；设备树匹配 compatible；platform/i2c/spi 驱动框架；限制条件：内核头文件缺失/版本不匹配；模块签名/安全启动限制；probe 顺序；初始化前先确认外设时钟/引脚复用与复位值。
9. **权限与 udev** — 配置入口 gpio/i2c/spi/dialout 组；/etc/udev/rules.d/*.rules；将用户加入对应组并重新登录；为自定义 USB 设备写 udev 规则；边界条件：只改组未重新登录不生效；root 运行 GUI 应用可能带来环境差异；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
10. **权限 / 用户 / 安全**：关键寄存器/接口 gpio/i2c/spi/dialout/video 组；udev 规则；SSH 密钥；sudo；配置与用法：最小权限运行应用；关闭默认密码；防火墙（ufw/nftables）；易错/边界：改组成员需重新登录；root 运行服务风险；默认密码暴露公网。
11. **I2C 控制器** 寄存器组：/dev/i2c-N；i2c-dev ioctl I2C_SLAVE/I2C_RDWR；i2cdetect/i2cget/i2cset/i2ctransfer；smbus2；使用要点：内核 I2C adapter；设备树节点/overlay 使能；7/10-bit 地址；时钟频率；限制条件：Remote I/O error 多为 wiring/地址/上拉；SMBus 块传输限制；i2c 权限组；初始化前先确认外设时钟/引脚复用与复位值。
12. **交叉编译/部署** — 配置入口工具链前缀 aarch64-linux-gnu- / arm-linux-gnueabihf- / riscv64-linux-gnu-；CMake toolchain；qemu-user；确认目标架构（arm64/armhf/riscv64）与 libc 版本；静态编译或拷贝所需库；边界条件：Exec format error 多为架构不匹配；GLIBC 版本不匹配需在目标或容器中编译；调试时先用最小寄存器读回/状态寄存器确认外设就绪。

## 对照表

| 外设/寄存器组 | 关键寄存器/地址/位域 | 配置/用法要点 | 易错与边界 |
| --- | --- | --- | --- |
| ADC / IIO | IIO 子系统 /sys/bus/iio/devices/iio:deviceN/；libiio；外接 ADS1115/SPI ADC | 读取 raw/scale/offset；触发缓冲；BBB 内部 ADC（1.8V 上限） | 输入限幅；参考电压/分压；驱动未 probe 时 /sys/bus/iio 不存在 |
| UART | /dev/ttySx、/dev/ttyAMAx、/dev/ttyUSBx；termios；minicom/picocom/stty | 设备树 uart 节点；波特率/校验/流控；控制台占用串口需释放 | console 占用；权限 dialout；3.3V TTL vs RS232；TX/RX/GND 接法 |
| ADC / IIO | /sys/bus/iio/devices/iio:deviceN/in_voltageX_raw/scale；libiio；外接 ADS1115 | 读取 raw 与 scale 换算；BBB 内部 ADC 上限 1.8V；外接 ADC 通过 I2C/SPI | 输入必须限幅；ADC 参考电压/分压比影响结果；不要直接把 5V 接入 3.3V ADC |
| USB / 外设热插拔 | USB 主机控制器；udev；lsusb/dmesg；/dev/ttyUSBx、/dev/videoX | USB 转串口/摄像头/存储热插拔；udev 规则持久化设备名 | 供电不足导致枚举失败；USB 设备权限；驱动缺失（CH340/CP210x 等） |
| CAN / SocketCAN | can0；ip link set can0 up type can bitrate；cansend/candump；python-can | SocketCAN 帧结构；CAN 控制器驱动/SPI CAN HAT 设备树节点；120Ω 终端 | bus-off/被动错误；终端/波特率；驱动 probe 失败看 dmesg |
| 交叉编译 / 部署 | aarch64-linux-gnu-* / arm-linux-gnueabihf-* / riscv64-linux-gnu-*；CMake toolchain；scp/rsync | 目标架构与 libc 匹配；内核模块需目标内核头文件；容器/qemu-user 构建 | Exec format error 架构不对；GLIBC 版本不兼容；内核模块 vermagic 不匹配 |

## 命令 / 代码片段

```bash
# Linux pinmux/设备树/工具 引脚与总线排查片段
gpiodetect
gpioinfo | head -40
i2cdetect -y 1 2>/dev/null || true
ls /dev/spidev* /dev/i2c-* 2>/dev/null || true
cat /proc/device-tree/model 2>/dev/null || true
# 备注：ADC / IIO；修改 /boot/firmware/config.txt 或设备树 overlay 后需重启
```

## 使用与核验建议

用于 Linux pinmux/设备树/工具项目评审时，可按「ADC / IIO」逐条对照本表：每条给出设计依据/测试记录/责任人，并确认 Radxa Rock 3A (RK3568) 的引脚占用、电平与 SDK 版本一致后再冻结方案。

## 易错点与边界条件

- 易错点：输入限幅；参考电压/分压；驱动未 probe 时 /sys/bus/iio 不存在。
- 边界条件：console 占用；权限 dialout；3.3V TTL vs RS232；TX/RX/GND 接法。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 Linux pinmux/设备树/工具对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从全志 H3/H6/A64/D1 迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 时：先核对目标平台 Pin Definitions/设备树中与「ADC / IIO」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「ADC / IIO」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：外设/寄存器 / r01-linux-tools-periph-001](./r01-linux-tools-periph-001.md)

---

**上一篇**：[Linux pinmux/设备树/工具外设/寄存器速查表：温度/供电/时钟（Raspberry](./r01-linux-tools-periph-001.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[Linux pinmux/设备树/工具外设/寄存器速查表：PWM（Orange Pi (All](./r01-linux-tools-periph-003.md)
