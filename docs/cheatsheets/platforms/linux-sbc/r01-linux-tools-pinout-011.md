---
title: "Linux pinmux/设备树/工具引脚映射速查表：设备树查看（Raspberry Pi 4B/5）"
description: "Linux pinmux/设备树/工具引脚映射速查表：设备树查看；适用 Raspberry Pi 4B/5 与 libgpiod v2.x / gpiozero / i2c-tools / spidev / can-utils / dtc 1.7.x。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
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

# Linux pinmux/设备树/工具引脚映射速查表：设备树查看（Raspberry Pi 4B/5）

> **适用型号/版本**：Linux pinmux/设备树/工具（代表型号：Raspberry Pi 4B/5）｜ **SDK/工具链**：libgpiod v2.x / gpiozero / i2c-tools / spidev / can-utils / dtc 1.7.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：Raspberry Pi 4B/5（Linux pinmux/设备树/工具）
- 芯片/内核：ARM64/ARM32/RISC-V Linux 单板机（统一 libgpiod/设备树生态）
- 存储/SDK 版本：1–16 GB RAM；rootfs 在 microSD/eMMC/NVMe；libgpiod v2.x / gpiozero / i2c-tools / spidev / can-utils / dtc 1.7.x
- 文档版本：Linux kernel Documentation: gpio, pinctrl, devicetree, i2c, spi, serial（2026-12 核验）
- 表型/平台组：引脚映射（linux-sbc）
- 核验日期：2026-12-16

## 12 个核心要点

1. **设备树查看**：复用/功能为 `/proc/device-tree/`、`dtc -I fs -O dts /proc/device-tree`、`fdtdump`；电气与使用约束：查看 pinctrl/gpio 节点与状态 status = "okay"；dts 源在厂商 SDK 内核树。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
2. **电源与去耦（Linux pinmux/设备树/工具）**（VDD/GND/VDDA/IO 电压域与去耦）：统一注意：GPIO 3.3V 逻辑，外设 5V 信号需电平转换或确认 5V 容忍；每路电源就近 100nF + 1uF/10uF；模拟/射频电源滤波；大电流外设独立供电并与主控共地；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
3. **sysfs GPIO（旧）** 支持 /sys/class/gpio/export、direction、value；边界条件：已弃用，新内核可能需 `gpio-sysfs` 兼容；不要在新项目中使用，迁移到 libgpiod；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
4. **ADC / IIO**：复用/功能为 /sys/bus/iio/devices/iio:deviceN/in_voltageX_raw；电气与使用约束：读取 raw 后按 scale 换算电压；BBB ADC 最大 1.8V；外接 ADS1115 通过 I2C。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
5. **PWM 设备**（/sys/class/pwm/pwmchipN/ 或 pwm cdev（新内核））：export 通道 → 设置 period/duty_cycle → enable；注意 period 单位 ns 与极性；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
6. **交叉编译** 支持 `aarch64-linux-gnu-gcc` / `arm-linux-gnueabihf-gcc`；边界条件：目标为 64-bit ARM 用 aarch64，32-bit 用 armhf；内核模块需用目标内核头文件 `/lib/modules/$(uname -r)/build`；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
7. **SPI 设备**：复用/功能为 /dev/spidev0.0、`spidev_test -D /dev/spidev0.0 -s 1000000`；电气与使用约束：确认 `dtparam=spi=on`/overlay、引脚复用与 CS 数量；回环测试 MOSI-MISO。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
8. **GPIO 14 / 15**（UART0 TXD/RXD（树莓派））：默认 console 可能占用；配置 `enable_uart=1` 并移除 `console=serial0,115200`；`/dev/serial0` 软链接；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
9. **设备树 overlay** 支持 `/boot/firmware/config.txt` 中 `dtoverlay=...`（Pi）；`dtc`/`fdtoverlay`；边界条件：修改后重启；用 `dmesg | grep -i overlay` 查错误；先备份 config.txt；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
10. **ADC/模拟输入（Linux pinmux/设备树/工具）**：复用/功能为按数据手册；电气与使用约束：核对输入量程、参考电压、采样时间与校准；高阻信号源加运放缓冲/RC 滤波；模拟电源去耦；输入不得超 VDD/VREF。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
11. **GPIO 12 / 13 / 18 / 19**（PWM0/PWM1 或 PCM/SPI1 复用）：树莓派 PWM 需 `dtoverlay=pwm` / `pwm-2chan`；Pi 5 由 RP1 管理，核对内核文档；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
12. **Flash/PSRAM/存储占用（Linux pinmux/设备树/工具）** 支持 1–16 GB RAM；rootfs 在 microSD/eMMC/NVMe；边界条件：模组内部 Flash/PSRAM 占用引脚禁止外接；核对分区表/链接脚本/擦写保护与启动偏移；Flash 写期间注意取指停顿/断电保护；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。

## 对照表

| 引脚/焊盘 | 复用与功能 | 电气/约束 | 使用建议 |
| --- | --- | --- | --- |
| 设备树查看 | '/proc/device-tree/'、'dtc -I fs -O dts /proc/device-tree'、'fdtdump' | 查看 pinctrl/gpio 节点与状态 status = "okay"；dts 源在厂商 SDK 内核树 | 按 Linux pinmux/设备树/工具数据手册确认默认功能/上下拉后使用 |
| 电源与去耦（Linux pinmux/设备树/工具） | VDD/GND/VDDA/IO 电压域与去耦 | 统一注意：GPIO 3.3V 逻辑，外设 5V 信号需电平转换或确认 5V 容忍；每路电源就近 100nF + 1uF/10uF；模拟/射频电源滤波；大电流外设独立供电并与主控共地 | 按 Linux pinmux/设备树/工具数据手册确认默认功能/上下拉后使用 |
| sysfs GPIO（旧） | /sys/class/gpio/export、direction、value | 已弃用，新内核可能需 'gpio-sysfs' 兼容；不要在新项目中使用，迁移到 libgpiod | 按 Linux pinmux/设备树/工具数据手册确认默认功能/上下拉后使用 |
| ADC / IIO | /sys/bus/iio/devices/iio:deviceN/in_voltageX_raw | 读取 raw 后按 scale 换算电压；BBB ADC 最大 1.8V；外接 ADS1115 通过 I2C | 按 Linux pinmux/设备树/工具数据手册确认默认功能/上下拉后使用 |
| PWM 设备 | /sys/class/pwm/pwmchipN/ 或 pwm cdev（新内核） | export 通道 → 设置 period/duty_cycle → enable；注意 period 单位 ns 与极性 | 按 Linux pinmux/设备树/工具数据手册确认默认功能/上下拉后使用 |
| 交叉编译 | 'aarch64-linux-gnu-gcc' / 'arm-linux-gnueabihf-gcc' | 目标为 64-bit ARM 用 aarch64，32-bit 用 armhf；内核模块需用目标内核头文件 '/lib/modules/\$(uname -r)/build' | 按 Linux pinmux/设备树/工具数据手册确认默认功能/上下拉后使用 |

## 命令 / 代码片段

```bash
# Linux pinmux/设备树/工具 引脚与总线排查片段
gpiodetect
gpioinfo | head -40
i2cdetect -y 1 2>/dev/null || true
ls /dev/spidev* /dev/i2c-* 2>/dev/null || true
cat /proc/device-tree/model 2>/dev/null || true
# 备注：设备树查看；修改 /boot/firmware/config.txt 或设备树 overlay 后需重启
```

## 使用与核验建议

本表用于 Linux pinmux/设备树/工具的「设备树查看」核对：先确认供电/共地与 Raspberry Pi 4B/5 的默认引脚状态，再按 12 个要点逐项打勾；每改一项只引入一个变量并记录测量结果。

## 易错点与边界条件

- 易错点：查看 pinctrl/gpio 节点与状态 status = "okay"；dts 源在厂商 SDK 内核树。
- 边界条件：统一注意：GPIO 3.3V 逻辑，外设 5V 信号需电平转换或确认 5V 容忍；每路电源就近 100nF + 1uF/10uF；模拟/射频电源滤波；大电流外设独立供电并与主控共地。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 Linux pinmux/设备树/工具对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 迁到 Linux pinmux/设备树/工具时：先核对目标平台 Pin Definitions/设备树中与「设备树查看」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「设备树查看」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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

**上一篇**：[Linux pinmux/设备树/工具引脚映射速查表：交叉编译（Jetson Orin Nan](./r01-linux-tools-pinout-010.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[Linux pinmux/设备树/工具移植/验证速查表：从 BeagleBone/Orange](./r01-linux-tools-porting-001.md)
