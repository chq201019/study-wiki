---
title: "RK3568/RK3566/RK3588 外设/寄存器速查表：内核模块（Radxa Rock 3A (RK3568)）"
description: "RK3568/RK3566/RK3588 外设/寄存器速查表：内核模块；适用 Radxa Rock 3A (RK3568) 与 Debian 11/12 / Armbian / Rockchip Linux 5.10/6.1；libgpiod v2.x；rkdeveloptool。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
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

# RK3568/RK3566/RK3588 外设/寄存器速查表：内核模块（Radxa Rock 3A (RK3568)）

> **适用型号/版本**：RK3568/RK3566/RK3588（代表型号：Radxa Rock 3A (RK3568)）｜ **SDK/工具链**：Debian 11/12 / Armbian / Rockchip Linux 5.10/6.1；libgpiod v2.x；rkdeveloptool ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：Radxa Rock 3A (RK3568)（RK3568/RK3566/RK3588）
- 芯片/内核：RK3568 4×Cortex-A55 2.0GHz；RK3588 4×A76 + 4×A55
- 存储/SDK 版本：2–16 GB LPDDR4/4X；eMMC / SPI NOR / microSD 启动；Debian 11/12 / Armbian / Rockchip Linux 5.10/6.1；libgpiod v2.x；rkdeveloptool
- 文档版本：Rockchip RK3568 Technical Reference Manual Part1/Part2（GPIO / IOMUX / PMU / 外设）
- 表型/平台组：外设/寄存器（linux-sbc）
- 核验日期：2026-12-16

## 12 个核心要点

1. **内核模块**：关键寄存器/接口 /lib/modules/\$(uname -r)/build；insmod/modprobe/lsmod/depmod/modinfo；dmesg；配置与用法：out-of-tree 模块编译；设备树匹配 compatible；platform/i2c/spi 驱动框架；易错/边界：内核头文件缺失/版本不匹配；模块签名/安全启动限制；probe 顺序。
2. **音频 / 显示 / 摄像头** 寄存器组：ALSA/PulseAudio/PipeWire；DRM/KMS、libcamera、V4L2；使用要点：HDMI/DSI 显示；CSI 摄像头；I2S 音频 codec 设备树；限制条件：设备树/overlay 配置；权限 video/render 组；摄像头驱动与 libcamera 栈差异；初始化前先确认外设时钟/引脚复用与复位值。
3. **温度/供电/时钟** — 配置入口 /sys/class/thermal/thermal_zoneN/temp；vcgencmd（Pi）；cpufreq；RTC /dev/rtcN；查看温度/降频/供电状态；RTC 电池与 hwclock；CPU governor；边界条件：非树莓派无 vcgencmd；供电不足/过热导致 throttle；RTC 无电池时时间丢失；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
4. **CAN / SocketCAN**：关键寄存器/接口 can0；`ip link set can0 up type can bitrate 500000`；cansend/candump；python-can；配置与用法：需要 CAN 控制器驱动/SPI CAN HAT 与设备树 overlay；总线 120Ω 终端；易错/边界：bus-off 需检查终端/波特率/接线；`ip link` 报错看 dmesg 驱动 probe。
5. **PWM** 寄存器组：/sys/class/pwm/pwmchipN/pwmX/{period,duty_cycle,enable}；新内核 pwm cdev；使用要点：PWM 由 SoC 控制器与 pinctrl 提供；period 单位 ns；duty_cycle ≤ period；限制条件：节点无法 export：pinctrl 未配置/被占用；不同板卡 PWM 引脚与通道映射不同；初始化前先确认外设时钟/引脚复用与复位值。
6. **ADC / IIO** — 配置入口 IIO 子系统 /sys/bus/iio/devices/iio:deviceN/；libiio；外接 ADS1115/SPI ADC；读取 raw/scale/offset；触发缓冲；BBB 内部 ADC（1.8V 上限）；边界条件：输入限幅；参考电压/分压；驱动未 probe 时 /sys/bus/iio 不存在；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
7. **I2C 控制器**：关键寄存器/接口 /dev/i2c-N；i2c-dev ioctl I2C_SLAVE/I2C_RDWR；i2cdetect/i2cget/i2cset/i2ctransfer；smbus2；配置与用法：内核 I2C adapter；设备树节点/overlay 使能；7/10-bit 地址；时钟频率；易错/边界：Remote I/O error 多为 wiring/地址/上拉；SMBus 块传输限制；i2c 权限组。
8. **SPI 控制器** 寄存器组：/dev/spidevB.C；spidev ioctl（SPI_IOC_WR_MODE/SPI_IOC_MESSAGE）；spidev_test；使用要点：设备树 spidev 节点；max_speed_hz、mode、bits_per_word；CS 数量；限制条件：节点不存在：spidev 未启用/CS 未配置；多从机 CS 冲突；回环测试验证；初始化前先确认外设时钟/引脚复用与复位值。
9. **USB / 外设热插拔** — 配置入口 USB 主机控制器；udev；lsusb/dmesg；/dev/ttyUSBx、/dev/videoX；USB 转串口/摄像头/存储热插拔；udev 规则持久化设备名；边界条件：供电不足导致枚举失败；USB 设备权限；驱动缺失（CH340/CP210x 等）；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
10. **UART**：关键寄存器/接口 /dev/ttySx、/dev/ttyAMAx、/dev/ttyUSBx；termios；minicom/picocom/stty；配置与用法：设备树 uart 节点；波特率/校验/流控；控制台占用串口需释放；易错/边界：console 占用；权限 dialout；3.3V TTL vs RS232；TX/RX/GND 接法。
11. **pinctrl / pinmux** 寄存器组：设备树 pinctrl 节点；RK/util `pinctrl`；Allwinner `sunxi-pinctrl`；RPi config.txt overlay；使用要点：设备树中 pinctrl 状态需 okay；复用功能（GPIO/I2C/SPI/UART/PWM）互斥；改 dts 后重建 dtb/overlay；限制条件：同一引脚多个功能同时启用会冲突；dts 修改未生效先查实际加载 dtb 与 /proc/device-tree；初始化前先确认外设时钟/引脚复用与复位值。
12. **权限 / 用户 / 安全** — 配置入口 gpio/i2c/spi/dialout/video 组；udev 规则；SSH 密钥；sudo；最小权限运行应用；关闭默认密码；防火墙（ufw/nftables）；边界条件：改组成员需重新登录；root 运行服务风险；默认密码暴露公网；调试时先用最小寄存器读回/状态寄存器确认外设就绪。

## 对照表

| 外设/寄存器组 | 关键寄存器/地址/位域 | 配置/用法要点 | 易错与边界 |
| --- | --- | --- | --- |
| 内核模块 | /lib/modules/\$(uname -r)/build；insmod/modprobe/lsmod/depmod/modinfo；dmesg | out-of-tree 模块编译；设备树匹配 compatible；platform/i2c/spi 驱动框架 | 内核头文件缺失/版本不匹配；模块签名/安全启动限制；probe 顺序 |
| 音频 / 显示 / 摄像头 | ALSA/PulseAudio/PipeWire；DRM/KMS、libcamera、V4L2 | HDMI/DSI 显示；CSI 摄像头；I2S 音频 codec 设备树 | 设备树/overlay 配置；权限 video/render 组；摄像头驱动与 libcamera 栈差异 |
| 温度/供电/时钟 | /sys/class/thermal/thermal_zoneN/temp；vcgencmd（Pi）；cpufreq；RTC /dev/rtcN | 查看温度/降频/供电状态；RTC 电池与 hwclock；CPU governor | 非树莓派无 vcgencmd；供电不足/过热导致 throttle；RTC 无电池时时间丢失 |
| CAN / SocketCAN | can0；'ip link set can0 up type can bitrate 500000'；cansend/candump；python-can | 需要 CAN 控制器驱动/SPI CAN HAT 与设备树 overlay；总线 120Ω 终端 | bus-off 需检查终端/波特率/接线；'ip link' 报错看 dmesg 驱动 probe |
| PWM | /sys/class/pwm/pwmchipN/pwmX/{period,duty_cycle,enable}；新内核 pwm cdev | PWM 由 SoC 控制器与 pinctrl 提供；period 单位 ns；duty_cycle ≤ period | 节点无法 export：pinctrl 未配置/被占用；不同板卡 PWM 引脚与通道映射不同 |
| ADC / IIO | IIO 子系统 /sys/bus/iio/devices/iio:deviceN/；libiio；外接 ADS1115/SPI ADC | 读取 raw/scale/offset；触发缓冲；BBB 内部 ADC（1.8V 上限） | 输入限幅；参考电压/分压；驱动未 probe 时 /sys/bus/iio 不存在 |

## 命令 / 代码片段

```bash
# RK3568/RK3566/RK3588 引脚与总线排查片段
gpiodetect
gpioinfo | head -40
i2cdetect -y 1 2>/dev/null || true
ls /dev/spidev* /dev/i2c-* 2>/dev/null || true
cat /proc/device-tree/model 2>/dev/null || true
# 备注：内核模块；修改 /boot/firmware/config.txt 或设备树 overlay 后需重启
```

## 使用与核验建议

用于 RK3568/RK3566/RK3588 项目评审时，可按「内核模块」逐条对照本表：每条给出设计依据/测试记录/责任人，并确认 Radxa Rock 3A (RK3568) 的引脚占用、电平与 SDK 版本一致后再冻结方案。

## 易错点与边界条件

- 易错点：内核头文件缺失/版本不匹配；模块签名/安全启动限制；probe 顺序。
- 边界条件：设备树/overlay 配置；权限 video/render 组；摄像头驱动与 libcamera 栈差异。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 RK3568/RK3566/RK3588 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 RK3568/RK3566/RK3588 迁到全志 H3/H6/A64/D1 时：先核对目标平台 Pin Definitions/设备树中与「内核模块」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「内核模块」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：外设/寄存器 / r01-rockchip-periph-004](./r01-rockchip-periph-004.md)

---

**上一篇**：[RK3568/RK3566/RK3588 外设/寄存器速查表：CAN / SocketCAN（F](./r01-rockchip-periph-012.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[RK3568/RK3566/RK3588 外设/寄存器速查表：USB / 外设热插拔（Orang](./r01-rockchip-periph-014.md)
