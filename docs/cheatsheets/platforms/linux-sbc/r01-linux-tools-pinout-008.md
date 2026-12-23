---
title: "Linux pinmux/设备树/工具引脚映射速查表：sysfs GPIO（旧）（Orange Pi (Allwinner H3/H6)）"
description: "Linux pinmux/设备树/工具引脚映射速查表：sysfs GPIO（旧）；适用 Orange Pi (Allwinner H3/H6) 与 libgpiod v2.x / gpiozero / i2c-tools / spidev / can-utils / dtc 1.7.x。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/引脚映射"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "引脚映射"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "Linux pinmux/设备树/工具 / Orange Pi (Allwinner H3/H6) / libgpiod v2.x / gpiozero / i2c-tools / spidev / can-utils / dtc 1.7.x"
sources:
  - "Linux kernel Documentation: gpio, pinctrl, devicetree, i2c, spi, serial（2026-12 核验）"
  - "Raspberry Pi / Rockchip / Allwinner / BeagleBone / Jetson 官方文档（2026-12 核验）"
  - "libgpiod v2.x Documentation & man pages (gpioinfo/gpioget/gpioset)"
  - "Linux pinmux/设备树/工具 Datasheet Pin Definitions / TRM GPIO 章节（2026-12 核验）"
---

# Linux pinmux/设备树/工具引脚映射速查表：sysfs GPIO（旧）（Orange Pi (Allwinner H3/H6)）

> **适用型号/版本**：Linux pinmux/设备树/工具（代表型号：Orange Pi (Allwinner H3/H6)）｜ **SDK/工具链**：libgpiod v2.x / gpiozero / i2c-tools / spidev / can-utils / dtc 1.7.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：Orange Pi (Allwinner H3/H6)（Linux pinmux/设备树/工具）
- 芯片/内核：ARM64/ARM32/RISC-V Linux 单板机（统一 libgpiod/设备树生态）
- 存储/SDK 版本：1–16 GB RAM；rootfs 在 microSD/eMMC/NVMe；libgpiod v2.x / gpiozero / i2c-tools / spidev / can-utils / dtc 1.7.x
- 文档版本：Linux kernel Documentation: gpio, pinctrl, devicetree, i2c, spi, serial（2026-12 核验）
- 表型/平台组：引脚映射（linux-sbc）
- 核验日期：2026-12-16

## 12 个核心要点

1. **sysfs GPIO（旧）**：复用/功能为 /sys/class/gpio/export、direction、value；电气与使用约束：已弃用，新内核可能需 `gpio-sysfs` 兼容；不要在新项目中使用，迁移到 libgpiod。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
2. **GPIO 14 / 15**（UART0 TXD/RXD（树莓派））：默认 console 可能占用；配置 `enable_uart=1` 并移除 `console=serial0,115200`；`/dev/serial0` 软链接；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
3. **系统服务** 支持 `systemd` unit（`/etc/systemd/system/`）；边界条件：`systemctl daemon-reload && systemctl enable --now`；不要用 `rc.local` 管理新服务；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
4. **GPIO 12 / 13 / 18 / 19**：复用/功能为 PWM0/PWM1 或 PCM/SPI1 复用；电气与使用约束：树莓派 PWM 需 `dtoverlay=pwm` / `pwm-2chan`；Pi 5 由 RP1 管理，核对内核文档。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
5. **PWM 设备**（/sys/class/pwm/pwmchipN/ 或 pwm cdev（新内核））：export 通道 → 设置 period/duty_cycle → enable；注意 period 单位 ns 与极性；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
6. **设备树查看** 支持 `/proc/device-tree/`、`dtc -I fs -O dts /proc/device-tree`、`fdtdump`；边界条件：查看 pinctrl/gpio 节点与状态 status = "okay"；dts 源在厂商 SDK 内核树；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
7. **引脚分配与 strapping 检查（Linux pinmux/设备树/工具）**：复用/功能为上电默认电平/BOOT/strapping/Flash 占用/调试脚总则；电气与使用约束：适用 Raspberry Pi 4B/5；统一注意：GPIO 3.3V 逻辑，外设 5V 信号需电平转换或确认 5V 容忍；按 Linux kernel Documentation: gpio, pinctrl, devicetree, i2c, spi, serial（2026-12 核验） 与板卡原理图逐脚核对，先锁定电源/地/复位/BOOT/调试，再分配通用 IO。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
8. **GPIO 10 / 9 / 11 / 8 / 7**（SPI0 MOSI/MISO/SCLK/CE0/CE1）：启用 `dtparam=spi=on` 或 overlay；`/dev/spidev0.0`；4 线模式注意 CS 数量；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
9. **ADC/模拟输入（Linux pinmux/设备树/工具）** 支持按数据手册；边界条件：核对输入量程、参考电压、采样时间与校准；高阻信号源加运放缓冲/RC 滤波；模拟电源去耦；输入不得超 VDD/VREF；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
10. **设备树 overlay**：复用/功能为 `/boot/firmware/config.txt` 中 `dtoverlay=...`（Pi）；`dtc`/`fdtoverlay`；电气与使用约束：修改后重启；用 `dmesg | grep -i overlay` 查错误；先备份 config.txt。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
11. **GPIO 0 / 1**（ID_SD / ID_SC（HAT EEPROM I2C））：默认保留给 HAT 识别；不要随便占用；若确认无 HAT 需在 config.txt 禁用自动探测；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
12. **下载与调试接口（Linux pinmux/设备树/工具）** 支持 config.txt / extlinux.conf / SSH / UART console；边界条件：记录 Linux pinmux/设备树/工具下载/调试引脚、电平与工具链（libgpiod v2.x / gpiozero / i2c-tools / spidev / can-utils / dtc 1.7.x）；保留测试点/排针与恢复路径；避免外围电路把 BOOT/复位脚拉错；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。

## 对照表

| 引脚/焊盘 | 复用与功能 | 电气/约束 | 使用建议 |
| --- | --- | --- | --- |
| sysfs GPIO（旧） | /sys/class/gpio/export、direction、value | 已弃用，新内核可能需 'gpio-sysfs' 兼容；不要在新项目中使用，迁移到 libgpiod | 按 Linux pinmux/设备树/工具数据手册确认默认功能/上下拉后使用 |
| GPIO 14 / 15 | UART0 TXD/RXD（树莓派） | 默认 console 可能占用；配置 'enable_uart=1' 并移除 'console=serial0,115200'；'/dev/serial0' 软链接 | 按 Linux pinmux/设备树/工具数据手册确认默认功能/上下拉后使用 |
| 系统服务 | 'systemd' unit（'/etc/systemd/system/'） | 'systemctl daemon-reload && systemctl enable --now'；不要用 'rc.local' 管理新服务 | 按 Linux pinmux/设备树/工具数据手册确认默认功能/上下拉后使用 |
| GPIO 12 / 13 / 18 / 19 | PWM0/PWM1 或 PCM/SPI1 复用 | 树莓派 PWM 需 'dtoverlay=pwm' / 'pwm-2chan'；Pi 5 由 RP1 管理，核对内核文档 | 按 Linux pinmux/设备树/工具数据手册确认默认功能/上下拉后使用 |
| PWM 设备 | /sys/class/pwm/pwmchipN/ 或 pwm cdev（新内核） | export 通道 → 设置 period/duty_cycle → enable；注意 period 单位 ns 与极性 | 按 Linux pinmux/设备树/工具数据手册确认默认功能/上下拉后使用 |
| 设备树查看 | '/proc/device-tree/'、'dtc -I fs -O dts /proc/device-tree'、'fdtdump' | 查看 pinctrl/gpio 节点与状态 status = "okay"；dts 源在厂商 SDK 内核树 | 按 Linux pinmux/设备树/工具数据手册确认默认功能/上下拉后使用 |

## 命令 / 代码片段

```bash
# Linux pinmux/设备树/工具 引脚与总线排查片段
gpiodetect
gpioinfo | head -40
i2cdetect -y 1 2>/dev/null || true
ls /dev/spidev* /dev/i2c-* 2>/dev/null || true
cat /proc/device-tree/model 2>/dev/null || true
# 备注：sysfs GPIO（旧）；修改 /boot/firmware/config.txt 或设备树 overlay 后需重启
```

## 使用与核验建议

排查 Linux pinmux/设备树/工具的「sysfs GPIO（旧）」问题时，先对照本表确认 Orange Pi (Allwinner H3/H6) 的默认态与硬件连接，再验证软件配置；不要一次修改多个寄存器/接线，修复后补一条回归测试防止复发。

## 易错点与边界条件

- 易错点：已弃用，新内核可能需 `gpio-sysfs` 兼容；不要在新项目中使用，迁移到 libgpiod。
- 边界条件：默认 console 可能占用；配置 `enable_uart=1` 并移除 `console=serial0,115200`；`/dev/serial0` 软链接。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 Linux pinmux/设备树/工具对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 RK3568/RK3566/RK3588 迁到 Linux pinmux/设备树/工具时：先核对目标平台 Pin Definitions/设备树中与「sysfs GPIO（旧）」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「sysfs GPIO（旧）」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：引脚映射 / r01-linux-tools-pinout-006](./r01-linux-tools-pinout-006.md)

---

**上一篇**：[Linux pinmux/设备树/工具引脚映射速查表：设备树查看（Radxa Rock 3A](./r01-linux-tools-pinout-007.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[Linux pinmux/设备树/工具引脚映射速查表：GPIO 12 / 13 / 18 /](./r01-linux-tools-pinout-009.md)
