---
title: "Linux pinmux/设备树/工具引脚映射速查表：ADC / IIO（Raspberry Pi 4B/5）"
description: "Linux pinmux/设备树/工具引脚映射速查表：ADC / IIO；适用 Raspberry Pi 4B/5 与 libgpiod v2.x / gpiozero / i2c-tools / spidev / can-utils / dtc 1.7.x。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/引脚映射"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "引脚映射"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "Linux pinmux/设备树/工具 / Raspberry Pi 4B/5 / libgpiod v2.x / gpiozero / i2c-tools / spidev / can-utils / dtc 1.7.x"
sources:
  - "Linux kernel Documentation: gpio, pinctrl, devicetree, i2c, spi, serial（2026-12 核验）"
  - "Raspberry Pi / Rockchip / Allwinner / BeagleBone / Jetson 官方文档（2026-12 核验）"
  - "libgpiod v2.x Documentation & man pages (gpioinfo/gpioget/gpioset)"
  - "Linux pinmux/设备树/工具 Datasheet Pin Definitions / TRM GPIO 章节（2026-12 核验）"
---

# Linux pinmux/设备树/工具引脚映射速查表：ADC / IIO（Raspberry Pi 4B/5）

> **适用型号/版本**：Linux pinmux/设备树/工具（代表型号：Raspberry Pi 4B/5）｜ **SDK/工具链**：libgpiod v2.x / gpiozero / i2c-tools / spidev / can-utils / dtc 1.7.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：Raspberry Pi 4B/5（Linux pinmux/设备树/工具）
- 芯片/内核：ARM64/ARM32/RISC-V Linux 单板机（统一 libgpiod/设备树生态）
- 存储/SDK 版本：1–16 GB RAM；rootfs 在 microSD/eMMC/NVMe；libgpiod v2.x / gpiozero / i2c-tools / spidev / can-utils / dtc 1.7.x
- 文档版本：Linux kernel Documentation: gpio, pinctrl, devicetree, i2c, spi, serial（2026-12 核验）
- 表型/平台组：引脚映射（linux-sbc）
- 核验日期：2026-12-16

## 12 个核心要点

1. **ADC / IIO**：复用/功能为 /sys/bus/iio/devices/iio:deviceN/in_voltageX_raw；电气与使用约束：读取 raw 后按 scale 换算电压；BBB ADC 最大 1.8V；外接 ADS1115 通过 I2C。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
2. **GPIO 4 / 17 / 27**（通用 GPIO（树莓派 40-pin 排针））：libgpiod v2：`gpioget gpiochip0 4`、`gpioset gpiochip0 4=1`（具体 chip 名用 `gpiodetect` 查）；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
3. **sysfs GPIO（旧）** 支持 /sys/class/gpio/export、direction、value；边界条件：已弃用，新内核可能需 `gpio-sysfs` 兼容；不要在新项目中使用，迁移到 libgpiod；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
4. **GPIO 14 / 15**：复用/功能为 UART0 TXD/RXD（树莓派）；电气与使用约束：默认 console 可能占用；配置 `enable_uart=1` 并移除 `console=serial0,115200`；`/dev/serial0` 软链接。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
5. **系统服务**（`systemd` unit（`/etc/systemd/system/`））：`systemctl daemon-reload && systemctl enable --now`；不要用 `rc.local` 管理新服务；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
6. **ADC/模拟输入（Linux pinmux/设备树/工具）** 支持按数据手册；边界条件：核对输入量程、参考电压、采样时间与校准；高阻信号源加运放缓冲/RC 滤波；模拟电源去耦；输入不得超 VDD/VREF；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
7. **电气与驱动能力（Linux pinmux/设备树/工具）**：复用/功能为 GPIO 电平/驱动电流/上下拉/开漏/耐压；电气与使用约束：GPIO 不可直接驱动电机/继电器/大电流 LED；用 MOSFET/三极管/驱动芯片，感性负载并续流二极管；5V 与 3.3V 模块间做电平转换并共地。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
8. **设备树查看**（`/proc/device-tree/`、`dtc -I fs -O dts /proc/device-tree`、`fdtdump`）：查看 pinctrl/gpio 节点与状态 status = "okay"；dts 源在厂商 SDK 内核树；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
9. **低功耗/唤醒（Linux pinmux/设备树/工具）** 支持统一注意：GPIO 3.3V 逻辑，外设 5V 信号需电平转换或确认 5V 容忍；边界条件：核对睡眠模式关闭的时钟域/内存保持/唤醒源与唤醒时间；进入前处理未用外设与引脚上下拉；断开调试器/LED 实测休眠电流；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
10. **GPIO 26 / 21 / 20 / 16 / 12 / 13 / 6 / 5**：复用/功能为 BeagleBone/RK/Allwinner 各有自己的编号体系；电气与使用约束：跨板不能照搬 GPIO 编号；先 `gpiodetect`/`gpioinfo` 查 chip 与 line 名称。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
11. **GPIO 权限**（`/dev/gpiochip*`、`/dev/i2c-*`、`/dev/spidev*`）：将用户加入 gpio/i2c/spi/dialout 组并重新登录；或写 udev 规则；不要长期用 root 跑应用；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
12. **串口/总线默认引脚（Linux pinmux/设备树/工具）** 支持 UART TX=UART TX、RX=UART RX；I2C SDA=I2C1（/dev/i2c-1）、SCL=I2C1（/dev/i2c-1）；SPI MOSI=SPI0 MOSI、SCK=SPI0 SCLK；边界条件：默认引脚仅作起点；实际复用/重映射需按数据手册/设备树核对；3.3V TTL 电平、I2C 4.7kΩ 上拉、SPI 片选上拉与共地；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。

## 对照表

| 引脚/焊盘 | 复用与功能 | 电气/约束 | 使用建议 |
| --- | --- | --- | --- |
| ADC / IIO | /sys/bus/iio/devices/iio:deviceN/in_voltageX_raw | 读取 raw 后按 scale 换算电压；BBB ADC 最大 1.8V；外接 ADS1115 通过 I2C | 按 Linux pinmux/设备树/工具数据手册确认默认功能/上下拉后使用 |
| GPIO 4 / 17 / 27 | 通用 GPIO（树莓派 40-pin 排针） | libgpiod v2：'gpioget gpiochip0 4'、'gpioset gpiochip0 4=1'（具体 chip 名用 'gpiodetect' 查） | 按 Linux pinmux/设备树/工具数据手册确认默认功能/上下拉后使用 |
| sysfs GPIO（旧） | /sys/class/gpio/export、direction、value | 已弃用，新内核可能需 'gpio-sysfs' 兼容；不要在新项目中使用，迁移到 libgpiod | 按 Linux pinmux/设备树/工具数据手册确认默认功能/上下拉后使用 |
| GPIO 14 / 15 | UART0 TXD/RXD（树莓派） | 默认 console 可能占用；配置 'enable_uart=1' 并移除 'console=serial0,115200'；'/dev/serial0' 软链接 | 按 Linux pinmux/设备树/工具数据手册确认默认功能/上下拉后使用 |
| 系统服务 | 'systemd' unit（'/etc/systemd/system/'） | 'systemctl daemon-reload && systemctl enable --now'；不要用 'rc.local' 管理新服务 | 按 Linux pinmux/设备树/工具数据手册确认默认功能/上下拉后使用 |
| ADC/模拟输入（Linux pinmux/设备树/工具） | 按数据手册 | 核对输入量程、参考电压、采样时间与校准；高阻信号源加运放缓冲/RC 滤波；模拟电源去耦；输入不得超 VDD/VREF | 按 Linux pinmux/设备树/工具数据手册确认默认功能/上下拉后使用 |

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

本页聚焦 Linux pinmux/设备树/工具的「ADC / IIO」：设计/调试阶段先核对数据手册对应章节与板卡原理图，保留 Raspberry Pi 4B/5 的调试与恢复入口；量产前对电气边界、错误码与命令版本做二次复核。

## 易错点与边界条件

- 易错点：读取 raw 后按 scale 换算电压；BBB ADC 最大 1.8V；外接 ADS1115 通过 I2C。
- 边界条件：libgpiod v2：`gpioget gpiochip0 4`、`gpioset gpiochip0 4=1`（具体 chip 名用 `gpiodetect` 查）。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 Linux pinmux/设备树/工具对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 迁到 Linux pinmux/设备树/工具时：先核对目标平台 Pin Definitions/设备树中与「ADC / IIO」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「ADC / IIO」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

## 来源与口径

- Linux kernel Documentation: gpio, pinctrl, devicetree, i2c, spi, serial（2026-12 核验）
- Raspberry Pi / Rockchip / Allwinner / BeagleBone / Jetson 官方文档（2026-12 核验）
- libgpiod v2.x Documentation & man pages (gpioinfo/gpioget/gpioset)
- Linux pinmux/设备树/工具 Datasheet Pin Definitions / TRM GPIO 章节（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：引脚映射 / r01-linux-tools-pinout-002](./r01-linux-tools-pinout-002.md)

---

**上一篇**：[Linux pinmux/设备树/工具引脚映射速查表：Flash/PSRAM/存储占用（Lin](./r01-linux-tools-pinout-005.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[Linux pinmux/设备树/工具引脚映射速查表：设备树查看（Radxa Rock 3A](./r01-linux-tools-pinout-007.md)
