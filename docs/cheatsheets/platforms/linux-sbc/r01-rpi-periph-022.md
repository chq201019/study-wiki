---
title: "树莓派 3/4/5/Zero 外设/寄存器速查表：I2C 控制器（Raspberry Pi 4B (4/8GB)）"
description: "树莓派 3/4/5/Zero 外设/寄存器速查表：I2C 控制器；适用 Raspberry Pi 4B (4/8GB) 与 Raspberry Pi OS Bookworm/Trixie 64-bit / kernel 6.6/6.12；libgpiod v2.x / gpiozero。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/外设/寄存器"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "外设/寄存器"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "树莓派 3/4/5/Zero / Raspberry Pi 4B (4/8GB) / Raspberry Pi OS Bookworm/Trixie 64-bit / kernel 6.6/6.12；libgpiod v2.x / gpiozero"
sources:
  - "Raspberry Pi Documentation: GPIO, Device Trees, config.txt（raspberrypi.com/documentation, 2026-12 核验）"
  - "BCM2711 ARM Peripherals Datasheet / BCM2712 & RP1 Documentation"
  - "Raspberry Pi OS Bookworm/Trixie Release Notes & Linux kernel 6.6/6.12 pinctrl docs"
  - "树莓派 3/4/5/Zero Reference Manual / TRM 外设寄存器章节（2026-12 核验）"
---

# 树莓派 3/4/5/Zero 外设/寄存器速查表：I2C 控制器（Raspberry Pi 4B (4/8GB)）

> **适用型号/版本**：树莓派 3/4/5/Zero（代表型号：Raspberry Pi 4B (4/8GB)）｜ **SDK/工具链**：Raspberry Pi OS Bookworm/Trixie 64-bit / kernel 6.6/6.12；libgpiod v2.x / gpiozero ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：Raspberry Pi 4B (4/8GB)（树莓派 3/4/5/Zero）
- 芯片/内核：BCM2837 (A53) / BCM2711 (A72) / BCM2712 (A76) + RP1（Pi 5）
- 存储/SDK 版本：512 MB–8 GB LPDDR；启动介质 microSD / USB / NVMe（Pi 5）；Raspberry Pi OS Bookworm/Trixie 64-bit / kernel 6.6/6.12；libgpiod v2.x / gpiozero
- 文档版本：Raspberry Pi Documentation: GPIO, Device Trees, config.txt（raspberrypi.com/documentation, 2026-12 核验）
- 表型/平台组：外设/寄存器（linux-sbc）
- 核验日期：2026-12-16

## 12 个核心要点

1. **I2C 控制器**：关键寄存器/接口 /dev/i2c-N；i2c-dev ioctl I2C_SLAVE/I2C_RDWR；i2cdetect/i2cget/i2cset/i2ctransfer；smbus2；配置与用法：内核 I2C adapter；设备树节点/overlay 使能；7/10-bit 地址；时钟频率；易错/边界：Remote I/O error 多为 wiring/地址/上拉；SMBus 块传输限制；i2c 权限组。
2. **内核模块** 寄存器组：/lib/modules/\$(uname -r)/build；insmod/modprobe/lsmod/depmod/modinfo；dmesg；使用要点：out-of-tree 模块编译；设备树匹配 compatible；platform/i2c/spi 驱动框架；限制条件：内核头文件缺失/版本不匹配；模块签名/安全启动限制；probe 顺序；初始化前先确认外设时钟/引脚复用与复位值。
3. **存储与启动** — 配置入口 microSD/eMMC/NVMe/SPI NOR；bootloader（U-Boot/UEFI/EEPROM/bootrom）；刷机工具；镜像烧录（dd/rpi-imager/rkdeveloptool/sunxi-fel/balenaEtcher）；备份原系统；边界条件：写错设备名会覆盖系统盘；供电不足掉盘；启动介质顺序/引导配置；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
4. **XIP / QSPI Flash**：关键寄存器/接口 XIP_CTRL / XIP_SSI / XIP_BASE（0x10000000）；配置与用法：代码默认从外部 QSPI Flash XIP 执行；Bootrom 启动链；UF2 写入 Flash；易错/边界：擦除/写 Flash 时 XIP 访问会停顿，需在 RAM 运行或关中断；UF2 family ID 正确。
5. **PIO 状态机** 寄存器组：PIO_CTRL / PIO_TXF0–3 / PIO_RXF0–3 / PIO_INSTR_MEM0–31 / SMx_CLKDIV / SMx_EXECCTRL / SMx_SHIFTCTRL / SMx_PINCTRL；使用要点：每 PIO 4 个状态机、32 条指令共享；可自定义 WS2812/DVI/传感器时序；程序需 pioasm 编译；限制条件：指令内存 32 条且状态机共享；超长程序需拆分/用 SPI 等硬件外设替代；初始化前先确认外设时钟/引脚复用与复位值。
6. **CAN / SocketCAN** — 配置入口 can0；ip link set can0 up type can bitrate；cansend/candump；python-can；SocketCAN 帧结构；CAN 控制器驱动/SPI CAN HAT 设备树节点；120Ω 终端；边界条件：bus-off/被动错误；终端/波特率；驱动 probe 失败看 dmesg；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
7. **设备树 DT / Overlay**：关键寄存器/接口 dts/dtsi/dtb；dtc / fdtdump / fdtoverlay；/proc/device-tree；config.txt（Pi）/extlinux.conf（RK）；配置与用法：描述引脚复用、外设节点、GPIO 极性、status = "okay"；overlay 动态修改；易错/边界：dtb/内核版本匹配；overlay 名称/路径/兼容字符串；修改后重启验证。
8. **硬件监控 / 调试** 寄存器组：dmesg -w、journalctl -k；lsusb/lspci/lsmod；gpioinfo/i2cdetect/spidev_test；使用要点：先查驱动 probe、电源、时钟、引脚复用，再改应用代码；限制条件：内核版本/设备树/overlay 任一不匹配都可能表现成“硬件坏了”；初始化前先确认外设时钟/引脚复用与复位值。
9. **UART** — 配置入口 /dev/ttySx、/dev/ttyAMAx、/dev/ttyUSBx；termios；minicom/picocom/stty；设备树 uart 节点；波特率/校验/流控；控制台占用串口需释放；边界条件：console 占用；权限 dialout；3.3V TTL vs RS232；TX/RX/GND 接法；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
10. **系统服务 / 日志**：关键寄存器/接口 systemd unit；journalctl；cron；/etc/rc.local（旧）；配置与用法：开机自启应用服务；Restart=on-failure；日志持久化；易错/边界：服务环境变量/工作目录；权限；死循环脚本占满 CPU；看门狗/自动重启。
11. **pinctrl / pinmux** 寄存器组：设备树 pinctrl 节点（rockchip,pins / sunxi-pins / brcm,pins）；config.txt/dtoverlay；config-pin（BBB）；使用要点：复用功能选择与上下拉/驱动强度；不同 SoC 的 pinmux 控制器与引脚命名不同；限制条件：同一引脚冲突导致驱动 probe 失败；修改设备树需重新编译 dtb/overlay 并重启；初始化前先确认外设时钟/引脚复用与复位值。
12. **GPIO 字符设备** — 配置入口 /dev/gpiochipN；libgpiod v2 API（gpiod_chip_open / line request）；/sys/class/gpio（旧）；request 输出/输入/中断线；bias 上拉/下拉/禁用；消费电子标签；边界条件：不同内核/libgpiod 版本 API 不同；引脚可能被驱动占用；权限/udev 组；调试时先用最小寄存器读回/状态寄存器确认外设就绪。

## 对照表

| 外设/寄存器组 | 关键寄存器/地址/位域 | 配置/用法要点 | 易错与边界 |
| --- | --- | --- | --- |
| I2C 控制器 | /dev/i2c-N；i2c-dev ioctl I2C_SLAVE/I2C_RDWR；i2cdetect/i2cget/i2cset/i2ctransfer；smbus2 | 内核 I2C adapter；设备树节点/overlay 使能；7/10-bit 地址；时钟频率 | Remote I/O error 多为 wiring/地址/上拉；SMBus 块传输限制；i2c 权限组 |
| 内核模块 | /lib/modules/\$(uname -r)/build；insmod/modprobe/lsmod/depmod/modinfo；dmesg | out-of-tree 模块编译；设备树匹配 compatible；platform/i2c/spi 驱动框架 | 内核头文件缺失/版本不匹配；模块签名/安全启动限制；probe 顺序 |
| 存储与启动 | microSD/eMMC/NVMe/SPI NOR；bootloader（U-Boot/UEFI/EEPROM/bootrom）；刷机工具 | 镜像烧录（dd/rpi-imager/rkdeveloptool/sunxi-fel/balenaEtcher）；备份原系统 | 写错设备名会覆盖系统盘；供电不足掉盘；启动介质顺序/引导配置 |
| XIP / QSPI Flash | XIP_CTRL / XIP_SSI / XIP_BASE（0x10000000） | 代码默认从外部 QSPI Flash XIP 执行；Bootrom 启动链；UF2 写入 Flash | 擦除/写 Flash 时 XIP 访问会停顿，需在 RAM 运行或关中断；UF2 family ID 正确 |
| PIO 状态机 | PIO_CTRL / PIO_TXF0–3 / PIO_RXF0–3 / PIO_INSTR_MEM0–31 / SMx_CLKDIV / SMx_EXECCTRL / SMx_SHIFTCTRL / SMx_PINCTRL | 每 PIO 4 个状态机、32 条指令共享；可自定义 WS2812/DVI/传感器时序；程序需 pioasm 编译 | 指令内存 32 条且状态机共享；超长程序需拆分/用 SPI 等硬件外设替代 |
| CAN / SocketCAN | can0；ip link set can0 up type can bitrate；cansend/candump；python-can | SocketCAN 帧结构；CAN 控制器驱动/SPI CAN HAT 设备树节点；120Ω 终端 | bus-off/被动错误；终端/波特率；驱动 probe 失败看 dmesg |

## 命令 / 代码片段

```bash
# 树莓派 3/4/5/Zero 引脚与总线排查片段
gpiodetect
gpioinfo | head -40
i2cdetect -y 1 2>/dev/null || true
ls /dev/spidev* /dev/i2c-* 2>/dev/null || true
cat /proc/device-tree/model 2>/dev/null || true
# 备注：I2C 控制器；修改 /boot/firmware/config.txt 或设备树 overlay 后需重启
```

## 使用与核验建议

排查树莓派 3/4/5/Zero 的「I2C 控制器」问题时，先对照本表确认 Raspberry Pi 4B (4/8GB) 的默认态与硬件连接，再验证软件配置；不要一次修改多个寄存器/接线，修复后补一条回归测试防止复发。

## 易错点与边界条件

- 易错点：Remote I/O error 多为 wiring/地址/上拉；SMBus 块传输限制；i2c 权限组。
- 边界条件：内核头文件缺失/版本不匹配；模块签名/安全启动限制；probe 顺序。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以树莓派 3/4/5/Zero 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 迁到 Linux pinmux/设备树/工具时：先核对目标平台 Pin Definitions/设备树中与「I2C 控制器」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「I2C 控制器」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

## 来源与口径

- Raspberry Pi Documentation: GPIO, Device Trees, config.txt（raspberrypi.com/documentation, 2026-12 核验）
- BCM2711 ARM Peripherals Datasheet / BCM2712 & RP1 Documentation
- Raspberry Pi OS Bookworm/Trixie Release Notes & Linux kernel 6.6/6.12 pinctrl docs
- 树莓派 3/4/5/Zero Reference Manual / TRM 外设寄存器章节（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：外设/寄存器 / r01-rpi-periph-018](./r01-rpi-periph-018.md)

---

**上一篇**：[树莓派 3/4/5/Zero 外设/寄存器速查表：网络（Raspberry Pi 3B+ · R](./r01-rpi-periph-021.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[树莓派 3/4/5/Zero 外设/寄存器速查表：pinctrl / pinmux（Raspbe](./r01-rpi-periph-023.md)
