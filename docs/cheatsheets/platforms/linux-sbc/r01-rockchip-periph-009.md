---
title: "RK3568/RK3566/RK3588 外设/寄存器速查表：ADC / IIO（Radxa Rock 3A (RK3568)）"
description: "RK3568/RK3566/RK3588 外设/寄存器速查表：ADC / IIO；适用 Radxa Rock 3A (RK3568) 与 Debian 11/12 / Armbian / Rockchip Linux 5.10/6.1；libgpiod v2.x；rkdeveloptool。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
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

# RK3568/RK3566/RK3588 外设/寄存器速查表：ADC / IIO（Radxa Rock 3A (RK3568)）

> **适用型号/版本**：RK3568/RK3566/RK3588（代表型号：Radxa Rock 3A (RK3568)）｜ **SDK/工具链**：Debian 11/12 / Armbian / Rockchip Linux 5.10/6.1；libgpiod v2.x；rkdeveloptool ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：Radxa Rock 3A (RK3568)（RK3568/RK3566/RK3588）
- 芯片/内核：RK3568 4×Cortex-A55 2.0GHz；RK3588 4×A76 + 4×A55
- 存储/SDK 版本：2–16 GB LPDDR4/4X；eMMC / SPI NOR / microSD 启动；Debian 11/12 / Armbian / Rockchip Linux 5.10/6.1；libgpiod v2.x；rkdeveloptool
- 文档版本：Rockchip RK3568 Technical Reference Manual Part1/Part2（GPIO / IOMUX / PMU / 外设）
- 表型/平台组：外设/寄存器（linux-sbc）
- 核验日期：2026-12-16

## 12 个核心要点

1. **ADC / IIO**：关键寄存器/接口 /sys/bus/iio/devices/iio:deviceN/in_voltageX_raw/scale；libiio；外接 ADS1115；配置与用法：读取 raw 与 scale 换算；BBB 内部 ADC 上限 1.8V；外接 ADC 通过 I2C/SPI；易错/边界：输入必须限幅；ADC 参考电压/分压比影响结果；不要直接把 5V 接入 3.3V ADC。
2. **内核模块与驱动** 寄存器组：`insmod`/`modprobe`/`lsmod`/`modinfo`；/lib/modules/\$(uname -r)/build；使用要点：编写 out-of-tree 模块需目标内核头文件与正确 ARCH/CROSS_COMPILE；限制条件：内核版本升级后外部模块需重新编译(A Vermagic)；dmesg 查 probe 错误；初始化前先确认外设时钟/引脚复用与复位值。
3. **UART** — 配置入口 /dev/ttySx、/dev/ttyAMAx、/dev/ttyUSBx；termios；minicom/picocom/stty；设备树 uart 节点；波特率/校验/流控；控制台占用串口需释放；边界条件：console 占用；权限 dialout；3.3V TTL vs RS232；TX/RX/GND 接法；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
4. **GPIO 字符设备**：关键寄存器/接口 /dev/gpiochipN；libgpiod v2 API（gpiod_chip_open / line request）；/sys/class/gpio（旧）；配置与用法：request 输出/输入/中断线；bias 上拉/下拉/禁用；消费电子标签；易错/边界：不同内核/libgpiod 版本 API 不同；引脚可能被驱动占用；权限/udev 组。
5. **存储与启动** 寄存器组：microSD/eMMC/NVMe/SPI NOR；bootloader（U-Boot/UEFI/EEPROM/bootrom）；刷机工具；使用要点：镜像烧录（dd/rpi-imager/rkdeveloptool/sunxi-fel/balenaEtcher）；备份原系统；限制条件：写错设备名会覆盖系统盘；供电不足掉盘；启动介质顺序/引导配置；初始化前先确认外设时钟/引脚复用与复位值。
6. **音频 / 显示 / 摄像头** — 配置入口 ALSA/PulseAudio/PipeWire；DRM/KMS、libcamera、V4L2；HDMI/DSI 显示；CSI 摄像头；I2S 音频 codec 设备树；边界条件：设备树/overlay 配置；权限 video/render 组；摄像头驱动与 libcamera 栈差异；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
7. **权限 / 用户 / 安全**：关键寄存器/接口 gpio/i2c/spi/dialout/video 组；udev 规则；SSH 密钥；sudo；配置与用法：最小权限运行应用；关闭默认密码；防火墙（ufw/nftables）；易错/边界：改组成员需重新登录；root 运行服务风险；默认密码暴露公网。
8. **I2C** 寄存器组：/dev/i2c-N；i2c-dev ioctl I2C_SLAVE/I2C_RDWR；smbus2；i2c-tools；使用要点：需要内核 I2C 控制器驱动与设备树启用；外接 4.7kΩ 上拉；`i2cdetect -y N` 扫描；限制条件：Remote I/O error 常见于地址错/接线/上拉/时钟拉伸；i2c-tools 需安装且用户有 i2c 组权限；初始化前先确认外设时钟/引脚复用与复位值。
9. **设备树 DT / Overlay** — 配置入口 dts/dtsi/dtb；dtc / fdtdump / fdtoverlay；/proc/device-tree；config.txt（Pi）/extlinux.conf（RK）；描述引脚复用、外设节点、GPIO 极性、status = "okay"；overlay 动态修改；边界条件：dtb/内核版本匹配；overlay 名称/路径/兼容字符串；修改后重启验证；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
10. **I2C 控制器**：关键寄存器/接口 /dev/i2c-N；i2c-dev ioctl I2C_SLAVE/I2C_RDWR；i2cdetect/i2cget/i2cset/i2ctransfer；smbus2；配置与用法：内核 I2C adapter；设备树节点/overlay 使能；7/10-bit 地址；时钟频率；易错/边界：Remote I/O error 多为 wiring/地址/上拉；SMBus 块传输限制；i2c 权限组。
11. **内核模块** 寄存器组：/lib/modules/\$(uname -r)/build；insmod/modprobe/lsmod/depmod/modinfo；dmesg；使用要点：out-of-tree 模块编译；设备树匹配 compatible；platform/i2c/spi 驱动框架；限制条件：内核头文件缺失/版本不匹配；模块签名/安全启动限制；probe 顺序；初始化前先确认外设时钟/引脚复用与复位值。
12. **设备树** — 配置入口 dts/dtsi/dtb；`dtc -I dtb -O dts`；overlay；/proc/device-tree；设备树描述引脚复用、外设使能与 GPIO 极性/编号；修改后需部署到 boot 分区；边界条件：dtb 与内核版本不匹配会导致启动失败；overlay 路径/文件名/兼容字符串错误会静默不生效；调试时先用最小寄存器读回/状态寄存器确认外设就绪。

## 对照表

| 外设/寄存器组 | 关键寄存器/地址/位域 | 配置/用法要点 | 易错与边界 |
| --- | --- | --- | --- |
| ADC / IIO | /sys/bus/iio/devices/iio:deviceN/in_voltageX_raw/scale；libiio；外接 ADS1115 | 读取 raw 与 scale 换算；BBB 内部 ADC 上限 1.8V；外接 ADC 通过 I2C/SPI | 输入必须限幅；ADC 参考电压/分压比影响结果；不要直接把 5V 接入 3.3V ADC |
| 内核模块与驱动 | 'insmod'/'modprobe'/'lsmod'/'modinfo'；/lib/modules/\$(uname -r)/build | 编写 out-of-tree 模块需目标内核头文件与正确 ARCH/CROSS_COMPILE | 内核版本升级后外部模块需重新编译(A Vermagic)；dmesg 查 probe 错误 |
| UART | /dev/ttySx、/dev/ttyAMAx、/dev/ttyUSBx；termios；minicom/picocom/stty | 设备树 uart 节点；波特率/校验/流控；控制台占用串口需释放 | console 占用；权限 dialout；3.3V TTL vs RS232；TX/RX/GND 接法 |
| GPIO 字符设备 | /dev/gpiochipN；libgpiod v2 API（gpiod_chip_open / line request）；/sys/class/gpio（旧） | request 输出/输入/中断线；bias 上拉/下拉/禁用；消费电子标签 | 不同内核/libgpiod 版本 API 不同；引脚可能被驱动占用；权限/udev 组 |
| 存储与启动 | microSD/eMMC/NVMe/SPI NOR；bootloader（U-Boot/UEFI/EEPROM/bootrom）；刷机工具 | 镜像烧录（dd/rpi-imager/rkdeveloptool/sunxi-fel/balenaEtcher）；备份原系统 | 写错设备名会覆盖系统盘；供电不足掉盘；启动介质顺序/引导配置 |
| 音频 / 显示 / 摄像头 | ALSA/PulseAudio/PipeWire；DRM/KMS、libcamera、V4L2 | HDMI/DSI 显示；CSI 摄像头；I2S 音频 codec 设备树 | 设备树/overlay 配置；权限 video/render 组；摄像头驱动与 libcamera 栈差异 |

## 命令 / 代码片段

```bash
# RK3568/RK3566/RK3588 引脚与总线排查片段
gpiodetect
gpioinfo | head -40
i2cdetect -y 1 2>/dev/null || true
ls /dev/spidev* /dev/i2c-* 2>/dev/null || true
cat /proc/device-tree/model 2>/dev/null || true
# 备注：ADC / IIO；修改 /boot/firmware/config.txt 或设备树 overlay 后需重启
```

## 使用与核验建议

本表用于 RK3568/RK3566/RK3588 的「ADC / IIO」核对：先确认供电/共地与 Radxa Rock 3A (RK3568) 的默认引脚状态，再按 12 个要点逐项打勾；每改一项只引入一个变量并记录测量结果。

## 易错点与边界条件

- 易错点：输入必须限幅；ADC 参考电压/分压比影响结果；不要直接把 5V 接入 3.3V ADC。
- 边界条件：内核版本升级后外部模块需重新编译(A Vermagic)；dmesg 查 probe 错误。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 RK3568/RK3566/RK3588 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 RK3568/RK3566/RK3588 迁到 Linux pinmux/设备树/工具时：先核对目标平台 Pin Definitions/设备树中与「ADC / IIO」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「ADC / IIO」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：外设/寄存器 / r01-rockchip-periph-014](./r01-rockchip-periph-014.md)

---

**上一篇**：[RK3568/RK3566/RK3588 外设/寄存器速查表：I2C（Firefly ITX-3](./r01-rockchip-periph-008.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[RK3568/RK3566/RK3588 外设/寄存器速查表：网络与远程访问（Orange Pi](./r01-rockchip-periph-010.md)
