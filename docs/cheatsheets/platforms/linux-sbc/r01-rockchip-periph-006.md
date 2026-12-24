---
title: "RK3568/RK3566/RK3588 外设/寄存器速查表：I2C 控制器（Orange Pi 3B (RK3566)）"
description: "RK3568/RK3566/RK3588 外设/寄存器速查表：I2C 控制器；适用 Orange Pi 3B (RK3566) 与 Debian 11/12 / Armbian / Rockchip Linux 5.10/6.1；libgpiod v2.x；rkdeveloptool。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/外设/寄存器"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "外设/寄存器"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "RK3568/RK3566/RK3588 / Orange Pi 3B (RK3566) / Debian 11/12 / Armbian / Rockchip Linux 5.10/6.1；libgpiod v2.x；rkdeveloptool"
sources:
  - "Rockchip RK3568 Technical Reference Manual Part1/Part2（GPIO / IOMUX / PMU / 外设）"
  - "Rockchip RK3588 Technical Reference Manual（2026-12 核验版）"
  - "Rockchip Linux SDK Documentation: pinctrl, dts, rkdeveloptool"
  - "RK3568/RK3566/RK3588 Reference Manual / TRM 外设寄存器章节（2026-12 核验）"
---

# RK3568/RK3566/RK3588 外设/寄存器速查表：I2C 控制器（Orange Pi 3B (RK3566)）

> **适用型号/版本**：RK3568/RK3566/RK3588（代表型号：Orange Pi 3B (RK3566)）｜ **SDK/工具链**：Debian 11/12 / Armbian / Rockchip Linux 5.10/6.1；libgpiod v2.x；rkdeveloptool ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：Orange Pi 3B (RK3566)（RK3568/RK3566/RK3588）
- 芯片/内核：RK3568 4×Cortex-A55 2.0GHz；RK3588 4×A76 + 4×A55
- 存储/SDK 版本：2–16 GB LPDDR4/4X；eMMC / SPI NOR / microSD 启动；Debian 11/12 / Armbian / Rockchip Linux 5.10/6.1；libgpiod v2.x；rkdeveloptool
- 文档版本：Rockchip RK3568 Technical Reference Manual Part1/Part2（GPIO / IOMUX / PMU / 外设）
- 表型/平台组：外设/寄存器（linux-sbc）
- 核验日期：2026-12-16

## 12 个核心要点

1. **I2C 控制器**：关键寄存器/接口 /dev/i2c-N；i2c-dev ioctl I2C_SLAVE/I2C_RDWR；i2cdetect/i2cget/i2cset/i2ctransfer；smbus2；配置与用法：内核 I2C adapter；设备树节点/overlay 使能；7/10-bit 地址；时钟频率；易错/边界：Remote I/O error 多为 wiring/地址/上拉；SMBus 块传输限制；i2c 权限组。
2. **CAN / SocketCAN** 寄存器组：can0；ip link set can0 up type can bitrate；cansend/candump；python-can；使用要点：SocketCAN 帧结构；CAN 控制器驱动/SPI CAN HAT 设备树节点；120Ω 终端；限制条件：bus-off/被动错误；终端/波特率；驱动 probe 失败看 dmesg；初始化前先确认外设时钟/引脚复用与复位值。
3. **pinctrl / pinmux** — 配置入口设备树 pinctrl 节点（rockchip,pins / sunxi-pins / brcm,pins）；config.txt/dtoverlay；config-pin（BBB）；复用功能选择与上下拉/驱动强度；不同 SoC 的 pinmux 控制器与引脚命名不同；边界条件：同一引脚冲突导致驱动 probe 失败；修改设备树需重新编译 dtb/overlay 并重启；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
4. **UART / console**：关键寄存器/接口 /dev/ttySx、/dev/ttyAMAx、/dev/ttyUSBx；termios；stty/minicom/picocom；配置与用法：配置波特率/数据位/校验/流控；确认不被 console 占用；用户加入 dialout 组；易错/边界：收不到数据：TX/RX 反接、GND 未共地、console 占用、baud 不匹配、3.3V/5V 电平。
5. **内核模块与驱动** 寄存器组：`insmod`/`modprobe`/`lsmod`/`modinfo`；/lib/modules/\$(uname -r)/build；使用要点：编写 out-of-tree 模块需目标内核头文件与正确 ARCH/CROSS_COMPILE；限制条件：内核版本升级后外部模块需重新编译(A Vermagic)；dmesg 查 probe 错误；初始化前先确认外设时钟/引脚复用与复位值。
6. **音频 / 显示 / 摄像头** — 配置入口 ALSA/PulseAudio/PipeWire；DRM/KMS、libcamera、V4L2；HDMI/DSI 显示；CSI 摄像头；I2S 音频 codec 设备树；边界条件：设备树/overlay 配置；权限 video/render 组；摄像头驱动与 libcamera 栈差异；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
7. **权限 / 用户 / 安全**：关键寄存器/接口 gpio/i2c/spi/dialout/video 组；udev 规则；SSH 密钥；sudo；配置与用法：最小权限运行应用；关闭默认密码；防火墙（ufw/nftables）；易错/边界：改组成员需重新登录；root 运行服务风险；默认密码暴露公网。
8. **ADC / IIO** 寄存器组：IIO 子系统 /sys/bus/iio/devices/iio:deviceN/；libiio；外接 ADS1115/SPI ADC；使用要点：读取 raw/scale/offset；触发缓冲；BBB 内部 ADC（1.8V 上限）；限制条件：输入限幅；参考电压/分压；驱动未 probe 时 /sys/bus/iio 不存在；初始化前先确认外设时钟/引脚复用与复位值。
9. **PWM** — 配置入口 /sys/class/pwm/pwmchipN/pwmX/{period,duty_cycle,enable}；新内核 pwm cdev；PWM 由 SoC 控制器与 pinctrl 提供；period 单位 ns；duty_cycle ≤ period；边界条件：节点无法 export：pinctrl 未配置/被占用；不同板卡 PWM 引脚与通道映射不同；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
10. **启动与固件**：关键寄存器/接口 Bootloader（U-Boot/EEPROM/bootrom）；Pi config.txt / RK u-boot / sunxi boot0+u-boot / Jetson UEFI；配置与用法：不同板卡引导链不同；刷机/救砖工具（rpi-eeprom-update、rkdeveloptool、sunxi-fel、jetson flash）；易错/边界：刷写错误镜像可能无法启动；先备份原镜像/EEPROM；Maskrom/FEL 模式需要正确按键与 USB 驱动。
11. **UART** 寄存器组：/dev/ttySx、/dev/ttyAMAx、/dev/ttyUSBx；termios；minicom/picocom/stty；使用要点：设备树 uart 节点；波特率/校验/流控；控制台占用串口需释放；限制条件：console 占用；权限 dialout；3.3V TTL vs RS232；TX/RX/GND 接法；初始化前先确认外设时钟/引脚复用与复位值。
12. **pinctrl / pinmux** — 配置入口设备树 pinctrl 节点；RK/util `pinctrl`；Allwinner `sunxi-pinctrl`；RPi config.txt overlay；设备树中 pinctrl 状态需 okay；复用功能（GPIO/I2C/SPI/UART/PWM）互斥；改 dts 后重建 dtb/overlay；边界条件：同一引脚多个功能同时启用会冲突；dts 修改未生效先查实际加载 dtb 与 /proc/device-tree；调试时先用最小寄存器读回/状态寄存器确认外设就绪。

## 对照表

| 外设/寄存器组 | 关键寄存器/地址/位域 | 配置/用法要点 | 易错与边界 |
| --- | --- | --- | --- |
| I2C 控制器 | /dev/i2c-N；i2c-dev ioctl I2C_SLAVE/I2C_RDWR；i2cdetect/i2cget/i2cset/i2ctransfer；smbus2 | 内核 I2C adapter；设备树节点/overlay 使能；7/10-bit 地址；时钟频率 | Remote I/O error 多为 wiring/地址/上拉；SMBus 块传输限制；i2c 权限组 |
| CAN / SocketCAN | can0；ip link set can0 up type can bitrate；cansend/candump；python-can | SocketCAN 帧结构；CAN 控制器驱动/SPI CAN HAT 设备树节点；120Ω 终端 | bus-off/被动错误；终端/波特率；驱动 probe 失败看 dmesg |
| pinctrl / pinmux | 设备树 pinctrl 节点（rockchip,pins / sunxi-pins / brcm,pins）；config.txt/dtoverlay；config-pin（BBB） | 复用功能选择与上下拉/驱动强度；不同 SoC 的 pinmux 控制器与引脚命名不同 | 同一引脚冲突导致驱动 probe 失败；修改设备树需重新编译 dtb/overlay 并重启 |
| UART / console | /dev/ttySx、/dev/ttyAMAx、/dev/ttyUSBx；termios；stty/minicom/picocom | 配置波特率/数据位/校验/流控；确认不被 console 占用；用户加入 dialout 组 | 收不到数据：TX/RX 反接、GND 未共地、console 占用、baud 不匹配、3.3V/5V 电平 |
| 内核模块与驱动 | 'insmod'/'modprobe'/'lsmod'/'modinfo'；/lib/modules/\$(uname -r)/build | 编写 out-of-tree 模块需目标内核头文件与正确 ARCH/CROSS_COMPILE | 内核版本升级后外部模块需重新编译(A Vermagic)；dmesg 查 probe 错误 |
| 音频 / 显示 / 摄像头 | ALSA/PulseAudio/PipeWire；DRM/KMS、libcamera、V4L2 | HDMI/DSI 显示；CSI 摄像头；I2S 音频 codec 设备树 | 设备树/overlay 配置；权限 video/render 组；摄像头驱动与 libcamera 栈差异 |

## 命令 / 代码片段

```bash
# RK3568/RK3566/RK3588 引脚与总线排查片段
gpiodetect
gpioinfo | head -40
i2cdetect -y 1 2>/dev/null || true
ls /dev/spidev* /dev/i2c-* 2>/dev/null || true
cat /proc/device-tree/model 2>/dev/null || true
# 备注：I2C 控制器；修改 /boot/firmware/config.txt 或设备树 overlay 后需重启
```

## 使用与核验建议

排查 RK3568/RK3566/RK3588 的「I2C 控制器」问题时，先对照本表确认 Orange Pi 3B (RK3566) 的默认态与硬件连接，再验证软件配置；不要一次修改多个寄存器/接线，修复后补一条回归测试防止复发。

## 易错点与边界条件

- 易错点：Remote I/O error 多为 wiring/地址/上拉；SMBus 块传输限制；i2c 权限组。
- 边界条件：bus-off/被动错误；终端/波特率；驱动 probe 失败看 dmesg。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 RK3568/RK3566/RK3588 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 RK3568/RK3566/RK3588 迁到全志 H3/H6/A64/D1 时：先核对目标平台 Pin Definitions/设备树中与「I2C 控制器」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「I2C 控制器」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：外设/寄存器 / r01-rockchip-periph-008](./r01-rockchip-periph-008.md)

---

**上一篇**：[RK3568/RK3566/RK3588 外设/寄存器速查表：UART（Radxa Rock 3](./r01-rockchip-periph-005.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[RK3568/RK3566/RK3588 外设/寄存器速查表：交叉编译/部署（Rock 5B (](./r01-rockchip-periph-007.md)
