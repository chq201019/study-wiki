---
title: "Linux pinmux/设备树/工具外设/寄存器速查表：SPI（Orange Pi (Allwinner H3/H6)）"
description: "Linux pinmux/设备树/工具外设/寄存器速查表：SPI；适用 Orange Pi (Allwinner H3/H6) 与 libgpiod v2.x / gpiozero / i2c-tools / spidev / can-utils / dtc 1.7.x。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/外设/寄存器"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "外设/寄存器"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "Linux pinmux/设备树/工具 / Orange Pi (Allwinner H3/H6) / libgpiod v2.x / gpiozero / i2c-tools / spidev / can-utils / dtc 1.7.x"
sources:
  - "Linux kernel Documentation: gpio, pinctrl, devicetree, i2c, spi, serial（2026-12 核验）"
  - "Raspberry Pi / Rockchip / Allwinner / BeagleBone / Jetson 官方文档（2026-12 核验）"
  - "libgpiod v2.x Documentation & man pages (gpioinfo/gpioget/gpioset)"
  - "Linux pinmux/设备树/工具 Reference Manual / TRM 外设寄存器章节（2026-12 核验）"
---

# Linux pinmux/设备树/工具外设/寄存器速查表：SPI（Orange Pi (Allwinner H3/H6)）

> **适用型号/版本**：Linux pinmux/设备树/工具（代表型号：Orange Pi (Allwinner H3/H6)）｜ **SDK/工具链**：libgpiod v2.x / gpiozero / i2c-tools / spidev / can-utils / dtc 1.7.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：Orange Pi (Allwinner H3/H6)（Linux pinmux/设备树/工具）
- 芯片/内核：ARM64/ARM32/RISC-V Linux 单板机（统一 libgpiod/设备树生态）
- 存储/SDK 版本：1–16 GB RAM；rootfs 在 microSD/eMMC/NVMe；libgpiod v2.x / gpiozero / i2c-tools / spidev / can-utils / dtc 1.7.x
- 文档版本：Linux kernel Documentation: gpio, pinctrl, devicetree, i2c, spi, serial（2026-12 核验）
- 表型/平台组：外设/寄存器（linux-sbc）
- 核验日期：2026-12-16

## 12 个核心要点

1. **SPI**：关键寄存器/接口 /dev/spidevB.C；spidev ioctl SPI_IOC_MESSAGE；spidev_test；配置与用法：设备树启用 spidev 节点与 CS 数量；模式 0–3、max_speed_hz、bits_per_word 配置；易错/边界：设备节点不存在多为 overlay/dts 未启用；多从机需多个 CS；长排线降频。
2. **USB / 外设热插拔** 寄存器组：USB 主机控制器；udev；lsusb/dmesg；/dev/ttyUSBx、/dev/videoX；使用要点：USB 转串口/摄像头/存储热插拔；udev 规则持久化设备名；限制条件：供电不足导致枚举失败；USB 设备权限；驱动缺失（CH340/CP210x 等）；初始化前先确认外设时钟/引脚复用与复位值。
3. **GPIO 字符设备** — 配置入口 /dev/gpiochipN；libgpiod v2 API（gpiod_chip_open / line request）；/sys/class/gpio（旧）；request 输出/输入/中断线；bias 上拉/下拉/禁用；消费电子标签；边界条件：不同内核/libgpiod 版本 API 不同；引脚可能被驱动占用；权限/udev 组；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
4. **SPI 控制器**：关键寄存器/接口 /dev/spidevB.C；spidev ioctl（SPI_IOC_WR_MODE/SPI_IOC_MESSAGE）；spidev_test；配置与用法：设备树 spidev 节点；max_speed_hz、mode、bits_per_word；CS 数量；易错/边界：节点不存在：spidev 未启用/CS 未配置；多从机 CS 冲突；回环测试验证。
5. **ADC / IIO** 寄存器组：/sys/bus/iio/devices/iio:deviceN/in_voltageX_raw/scale；libiio；外接 ADS1115；使用要点：读取 raw 与 scale 换算；BBB 内部 ADC 上限 1.8V；外接 ADC 通过 I2C/SPI；限制条件：输入必须限幅；ADC 参考电压/分压比影响结果；不要直接把 5V 接入 3.3V ADC；初始化前先确认外设时钟/引脚复用与复位值。
6. **交叉编译 / 部署** — 配置入口 aarch64-linux-gnu-* / arm-linux-gnueabihf-* / riscv64-linux-gnu-*；CMake toolchain；scp/rsync；目标架构与 libc 匹配；内核模块需目标内核头文件；容器/qemu-user 构建；边界条件：Exec format error 架构不对；GLIBC 版本不兼容；内核模块 vermagic 不匹配；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
7. **pinctrl / pinmux**：关键寄存器/接口设备树 pinctrl 节点（rockchip,pins / sunxi-pins / brcm,pins）；config.txt/dtoverlay；config-pin（BBB）；配置与用法：复用功能选择与上下拉/驱动强度；不同 SoC 的 pinmux 控制器与引脚命名不同；易错/边界：同一引脚冲突导致驱动 probe 失败；修改设备树需重新编译 dtb/overlay 并重启。
8. **内核模块与驱动** 寄存器组：`insmod`/`modprobe`/`lsmod`/`modinfo`；/lib/modules/\$(uname -r)/build；使用要点：编写 out-of-tree 模块需目标内核头文件与正确 ARCH/CROSS_COMPILE；限制条件：内核版本升级后外部模块需重新编译(A Vermagic)；dmesg 查 probe 错误；初始化前先确认外设时钟/引脚复用与复位值。
9. **I2C** — 配置入口 /dev/i2c-N；i2c-dev ioctl I2C_SLAVE/I2C_RDWR；smbus2；i2c-tools；需要内核 I2C 控制器驱动与设备树启用；外接 4.7kΩ 上拉；`i2cdetect -y N` 扫描；边界条件：Remote I/O error 常见于地址错/接线/上拉/时钟拉伸；i2c-tools 需安装且用户有 i2c 组权限；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
10. **设备树**：关键寄存器/接口 dts/dtsi/dtb；`dtc -I dtb -O dts`；overlay；/proc/device-tree；配置与用法：设备树描述引脚复用、外设使能与 GPIO 极性/编号；修改后需部署到 boot 分区；易错/边界：dtb 与内核版本不匹配会导致启动失败；overlay 路径/文件名/兼容字符串错误会静默不生效。
11. **PWM** 寄存器组：/sys/class/pwm/pwmchipN/；新内核 PWM cdev（/dev/pwmchipN）；设备树 pwm 节点；使用要点：export 通道，period/duty_cycle/enable；polarity；驱动强度/引脚复用；限制条件：pwmchip 编号/通道映射按内核与板卡；period/duty 单位 ns；overlay 未生效；初始化前先确认外设时钟/引脚复用与复位值。
12. **启动与固件** — 配置入口 Bootloader（U-Boot/EEPROM/bootrom）；Pi config.txt / RK u-boot / sunxi boot0+u-boot / Jetson UEFI；不同板卡引导链不同；刷机/救砖工具（rpi-eeprom-update、rkdeveloptool、sunxi-fel、jetson flash）；边界条件：刷写错误镜像可能无法启动；先备份原镜像/EEPROM；Maskrom/FEL 模式需要正确按键与 USB 驱动；调试时先用最小寄存器读回/状态寄存器确认外设就绪。

## 对照表

| 外设/寄存器组 | 关键寄存器/地址/位域 | 配置/用法要点 | 易错与边界 |
| --- | --- | --- | --- |
| SPI | /dev/spidevB.C；spidev ioctl SPI_IOC_MESSAGE；spidev_test | 设备树启用 spidev 节点与 CS 数量；模式 0–3、max_speed_hz、bits_per_word 配置 | 设备节点不存在多为 overlay/dts 未启用；多从机需多个 CS；长排线降频 |
| USB / 外设热插拔 | USB 主机控制器；udev；lsusb/dmesg；/dev/ttyUSBx、/dev/videoX | USB 转串口/摄像头/存储热插拔；udev 规则持久化设备名 | 供电不足导致枚举失败；USB 设备权限；驱动缺失（CH340/CP210x 等） |
| GPIO 字符设备 | /dev/gpiochipN；libgpiod v2 API（gpiod_chip_open / line request）；/sys/class/gpio（旧） | request 输出/输入/中断线；bias 上拉/下拉/禁用；消费电子标签 | 不同内核/libgpiod 版本 API 不同；引脚可能被驱动占用；权限/udev 组 |
| SPI 控制器 | /dev/spidevB.C；spidev ioctl（SPI_IOC_WR_MODE/SPI_IOC_MESSAGE）；spidev_test | 设备树 spidev 节点；max_speed_hz、mode、bits_per_word；CS 数量 | 节点不存在：spidev 未启用/CS 未配置；多从机 CS 冲突；回环测试验证 |
| ADC / IIO | /sys/bus/iio/devices/iio:deviceN/in_voltageX_raw/scale；libiio；外接 ADS1115 | 读取 raw 与 scale 换算；BBB 内部 ADC 上限 1.8V；外接 ADC 通过 I2C/SPI | 输入必须限幅；ADC 参考电压/分压比影响结果；不要直接把 5V 接入 3.3V ADC |
| 交叉编译 / 部署 | aarch64-linux-gnu-* / arm-linux-gnueabihf-* / riscv64-linux-gnu-*；CMake toolchain；scp/rsync | 目标架构与 libc 匹配；内核模块需目标内核头文件；容器/qemu-user 构建 | Exec format error 架构不对；GLIBC 版本不兼容；内核模块 vermagic 不匹配 |

## 命令 / 代码片段

```bash
# Linux pinmux/设备树/工具 引脚与总线排查片段
gpiodetect
gpioinfo | head -40
i2cdetect -y 1 2>/dev/null || true
ls /dev/spidev* /dev/i2c-* 2>/dev/null || true
cat /proc/device-tree/model 2>/dev/null || true
# 备注：SPI；修改 /boot/firmware/config.txt 或设备树 overlay 后需重启
```

## 使用与核验建议

在 Orange Pi (Allwinner H3/H6) 上落实「SPI」时，建议先跑最小例程验证时钟与串口，再接入本表列出的外设/命令；遇到异常按「供电→时钟→复位/BOOT→引脚复用→电平→协议」顺序排除。

## 易错点与边界条件

- 易错点：设备节点不存在多为 overlay/dts 未启用；多从机需多个 CS；长排线降频。
- 边界条件：供电不足导致枚举失败；USB 设备权限；驱动缺失（CH340/CP210x 等）。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 Linux pinmux/设备树/工具对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从全志 H3/H6/A64/D1 迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 时：先核对目标平台 Pin Definitions/设备树中与「SPI」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「SPI」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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

**上一篇**：[Linux pinmux/设备树/工具外设/寄存器速查表：GPIO 字符设备（Radxa Ro](./r01-linux-tools-periph-007.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[Linux pinmux/设备树/工具引脚映射速查表：GPIO 2 (I2C1 SDA)（Ra](./r01-linux-tools-pinout-001.md)
