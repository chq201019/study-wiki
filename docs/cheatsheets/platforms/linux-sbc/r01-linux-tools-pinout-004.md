---
title: "Linux pinmux/设备树/工具引脚映射速查表：下载与调试接口（Linux pinmux/设备树/工具）（BeagleBone Black）"
description: "Linux pinmux/设备树/工具引脚映射速查表：下载与调试接口（Linux pinmux/设备树/工具）；适用 BeagleBone Black 与 libgpiod v2.x / gpiozero / i2c-tools / spidev / can-utils / dtc 1.7.x。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/引脚映射"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "引脚映射"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "Linux pinmux/设备树/工具 / BeagleBone Black / libgpiod v2.x / gpiozero / i2c-tools / spidev / can-utils / dtc 1.7.x"
sources:
  - "Linux kernel Documentation: gpio, pinctrl, devicetree, i2c, spi, serial（2026-12 核验）"
  - "Raspberry Pi / Rockchip / Allwinner / BeagleBone / Jetson 官方文档（2026-12 核验）"
  - "libgpiod v2.x Documentation & man pages (gpioinfo/gpioget/gpioset)"
  - "Linux pinmux/设备树/工具 Datasheet Pin Definitions / TRM GPIO 章节（2026-12 核验）"
---

# Linux pinmux/设备树/工具引脚映射速查表：下载与调试接口（Linux pinmux/设备树/工具）（BeagleBone Black）

> **适用型号/版本**：Linux pinmux/设备树/工具（代表型号：BeagleBone Black）｜ **SDK/工具链**：libgpiod v2.x / gpiozero / i2c-tools / spidev / can-utils / dtc 1.7.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：BeagleBone Black（Linux pinmux/设备树/工具）
- 芯片/内核：ARM64/ARM32/RISC-V Linux 单板机（统一 libgpiod/设备树生态）
- 存储/SDK 版本：1–16 GB RAM；rootfs 在 microSD/eMMC/NVMe；libgpiod v2.x / gpiozero / i2c-tools / spidev / can-utils / dtc 1.7.x
- 文档版本：Linux kernel Documentation: gpio, pinctrl, devicetree, i2c, spi, serial（2026-12 核验）
- 表型/平台组：引脚映射（linux-sbc）
- 核验日期：2026-12-16

## 12 个核心要点

1. **下载与调试接口（Linux pinmux/设备树/工具）**：复用/功能为 config.txt / extlinux.conf / SSH / UART console；电气与使用约束：记录 Linux pinmux/设备树/工具下载/调试引脚、电平与工具链（libgpiod v2.x / gpiozero / i2c-tools / spidev / can-utils / dtc 1.7.x）；保留测试点/排针与恢复路径；避免外围电路把 BOOT/复位脚拉错。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
2. **GPIO 0 / 1**（ID_SD / ID_SC（HAT EEPROM I2C））：默认保留给 HAT 识别；不要随便占用；若确认无 HAT 需在 config.txt 禁用自动探测；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
3. **系统服务** 支持 `systemd` unit（`/etc/systemd/system/`）；边界条件：`systemctl daemon-reload && systemctl enable --now`；不要用 `rc.local` 管理新服务；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
4. **GPIO 14 / 15**：复用/功能为 UART0 TXD/RXD（树莓派）；电气与使用约束：默认 console 可能占用；配置 `enable_uart=1` 并移除 `console=serial0,115200`；`/dev/serial0` 软链接。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
5. **GPIO 12 / 13 / 18 / 19**（PWM0/PWM1 或 PCM/SPI1 复用）：树莓派 PWM 需 `dtoverlay=pwm` / `pwm-2chan`；Pi 5 由 RP1 管理，核对内核文档；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
6. **内核日志** 支持 `dmesg -w`、`journalctl -k -f`；边界条件：驱动 probe 失败/引脚冲突/pinctrl 错误第一时间看 dmesg；`lsmod` 查模块；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
7. **ADC/模拟输入（Linux pinmux/设备树/工具）**：复用/功能为按数据手册；电气与使用约束：核对输入量程、参考电压、采样时间与校准；高阻信号源加运放缓冲/RC 滤波；模拟电源去耦；输入不得超 VDD/VREF。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
8. **PWM/定时器资源（Linux pinmux/设备树/工具）**（ARM64/ARM32/RISC-V Linux 单板机（统一 libgpiod/设备树生态） 的定时器/PWM 通道）：按数据手册核对定时器通道与引脚复用；计算频率/分辨率/占空比；注意库/RTOS/系统节拍占用定时器；先 GPIO 翻转验证时基；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
9. **sysfs GPIO（旧）** 支持 /sys/class/gpio/export、direction、value；边界条件：已弃用，新内核可能需 `gpio-sysfs` 兼容；不要在新项目中使用，迁移到 libgpiod；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
10. **引脚分配与 strapping 检查（Linux pinmux/设备树/工具）**：复用/功能为上电默认电平/BOOT/strapping/Flash 占用/调试脚总则；电气与使用约束：适用 Raspberry Pi 4B/5；统一注意：GPIO 3.3V 逻辑，外设 5V 信号需电平转换或确认 5V 容忍；按 Linux kernel Documentation: gpio, pinctrl, devicetree, i2c, spi, serial（2026-12 核验） 与板卡原理图逐脚核对，先锁定电源/地/复位/BOOT/调试，再分配通用 IO。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
11. **GPIO 4 / 17 / 27**（通用 GPIO（树莓派 40-pin 排针））：libgpiod v2：`gpioget gpiochip0 4`、`gpioset gpiochip0 4=1`（具体 chip 名用 `gpiodetect` 查）；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
12. **GPIO 2 (I2C1 SDA)** 支持 RPi / 类树莓派排针常用 I2C1 SDA；边界条件：3.3V 逻辑；上拉 4.7kΩ；`gpioinfo` 查看 line 占用；libgpiod v2 用 `gpioset` 注意参数格式；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。

## 对照表

| 引脚/焊盘 | 复用与功能 | 电气/约束 | 使用建议 |
| --- | --- | --- | --- |
| 下载与调试接口（Linux pinmux/设备树/工具） | config.txt / extlinux.conf / SSH / UART console | 记录 Linux pinmux/设备树/工具下载/调试引脚、电平与工具链（libgpiod v2.x / gpiozero / i2c-tools / spidev / can-utils / dtc 1.7.x）；保留测试点/排针与恢复路径；避免外围电路把 BOOT/复位脚拉错 | 按 Linux pinmux/设备树/工具数据手册确认默认功能/上下拉后使用 |
| GPIO 0 / 1 | ID_SD / ID_SC（HAT EEPROM I2C） | 默认保留给 HAT 识别；不要随便占用；若确认无 HAT 需在 config.txt 禁用自动探测 | 按 Linux pinmux/设备树/工具数据手册确认默认功能/上下拉后使用 |
| 系统服务 | 'systemd' unit（'/etc/systemd/system/'） | 'systemctl daemon-reload && systemctl enable --now'；不要用 'rc.local' 管理新服务 | 按 Linux pinmux/设备树/工具数据手册确认默认功能/上下拉后使用 |
| GPIO 14 / 15 | UART0 TXD/RXD（树莓派） | 默认 console 可能占用；配置 'enable_uart=1' 并移除 'console=serial0,115200'；'/dev/serial0' 软链接 | 按 Linux pinmux/设备树/工具数据手册确认默认功能/上下拉后使用 |
| GPIO 12 / 13 / 18 / 19 | PWM0/PWM1 或 PCM/SPI1 复用 | 树莓派 PWM 需 'dtoverlay=pwm' / 'pwm-2chan'；Pi 5 由 RP1 管理，核对内核文档 | 按 Linux pinmux/设备树/工具数据手册确认默认功能/上下拉后使用 |
| 内核日志 | 'dmesg -w'、'journalctl -k -f' | 驱动 probe 失败/引脚冲突/pinctrl 错误第一时间看 dmesg；'lsmod' 查模块 | 按 Linux pinmux/设备树/工具数据手册确认默认功能/上下拉后使用 |

## 命令 / 代码片段

```bash
# Linux pinmux/设备树/工具 引脚与总线排查片段
gpiodetect
gpioinfo | head -40
i2cdetect -y 1 2>/dev/null || true
ls /dev/spidev* /dev/i2c-* 2>/dev/null || true
cat /proc/device-tree/model 2>/dev/null || true
# 备注：下载与调试接口（Linux pinmux/设备树/工具）；修改 /boot/firmware/config.txt 或设备树 overlay 后需重启
```

## 使用与核验建议

把本表当作 Linux pinmux/设备树/工具的「下载与调试接口（Linux pinmux/设备树/工具）」检查单：硬件上先查 BeagleBone Black 的引脚复用/电平与去耦，软件上再核对时钟、初始化顺序与错误处理，最后用逻辑分析仪或示波器复测。

## 易错点与边界条件

- 易错点：记录 Linux pinmux/设备树/工具下载/调试引脚、电平与工具链（libgpiod v2.x / gpiozero / i2c-tools / spidev / can-utils / dtc 1.7.x）；保留测试点/排针与恢复路径；避免外围电路把 BOOT/复位脚拉错。
- 边界条件：默认保留给 HAT 识别；不要随便占用；若确认无 HAT 需在 config.txt 禁用自动探测。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 Linux pinmux/设备树/工具对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 RK3568/RK3566/RK3588 迁到 Linux pinmux/设备树/工具时：先核对目标平台 Pin Definitions/设备树中与「下载与调试接口（Linux pinmux/设备树/工具）」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「下载与调试接口（Linux pinmux/设备树/工具）」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：引脚映射 / r01-linux-tools-pinout-009](./r01-linux-tools-pinout-009.md)

---

**上一篇**：[Linux pinmux/设备树/工具引脚映射速查表：SPI 设备（Orange Pi (Al](./r01-linux-tools-pinout-003.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[Linux pinmux/设备树/工具引脚映射速查表：Flash/PSRAM/存储占用（Lin](./r01-linux-tools-pinout-005.md)
