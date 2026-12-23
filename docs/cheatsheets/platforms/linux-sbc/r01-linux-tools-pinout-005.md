---
title: "Linux pinmux/设备树/工具引脚映射速查表：Flash/PSRAM/存储占用（Linux pinmux/设备树/工具）（Jetson Orin Nano）"
description: "Linux pinmux/设备树/工具引脚映射速查表：Flash/PSRAM/存储占用（Linux pinmux/设备树/工具）；适用 Jetson Orin Nano 与 libgpiod v2.x / gpiozero / i2c-tools / spidev / can-utils / dtc 1.7.x。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/引脚映射"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "引脚映射"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "Linux pinmux/设备树/工具 / Jetson Orin Nano / libgpiod v2.x / gpiozero / i2c-tools / spidev / can-utils / dtc 1.7.x"
sources:
  - "Linux kernel Documentation: gpio, pinctrl, devicetree, i2c, spi, serial（2026-12 核验）"
  - "Raspberry Pi / Rockchip / Allwinner / BeagleBone / Jetson 官方文档（2026-12 核验）"
  - "libgpiod v2.x Documentation & man pages (gpioinfo/gpioget/gpioset)"
  - "Linux pinmux/设备树/工具 Datasheet Pin Definitions / TRM GPIO 章节（2026-12 核验）"
---

# Linux pinmux/设备树/工具引脚映射速查表：Flash/PSRAM/存储占用（Linux pinmux/设备树/工具）（Jetson Orin Nano）

> **适用型号/版本**：Linux pinmux/设备树/工具（代表型号：Jetson Orin Nano）｜ **SDK/工具链**：libgpiod v2.x / gpiozero / i2c-tools / spidev / can-utils / dtc 1.7.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：Jetson Orin Nano（Linux pinmux/设备树/工具）
- 芯片/内核：ARM64/ARM32/RISC-V Linux 单板机（统一 libgpiod/设备树生态）
- 存储/SDK 版本：1–16 GB RAM；rootfs 在 microSD/eMMC/NVMe；libgpiod v2.x / gpiozero / i2c-tools / spidev / can-utils / dtc 1.7.x
- 文档版本：Linux kernel Documentation: gpio, pinctrl, devicetree, i2c, spi, serial（2026-12 核验）
- 表型/平台组：引脚映射（linux-sbc）
- 核验日期：2026-12-16

## 12 个核心要点

1. **Flash/PSRAM/存储占用（Linux pinmux/设备树/工具）**：复用/功能为 1–16 GB RAM；rootfs 在 microSD/eMMC/NVMe；电气与使用约束：模组内部 Flash/PSRAM 占用引脚禁止外接；核对分区表/链接脚本/擦写保护与启动偏移；Flash 写期间注意取指停顿/断电保护。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
2. **GPIO 0 / 1**（ID_SD / ID_SC（HAT EEPROM I2C））：默认保留给 HAT 识别；不要随便占用；若确认无 HAT 需在 config.txt 禁用自动探测；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
3. **下载与调试接口（Linux pinmux/设备树/工具）** 支持 config.txt / extlinux.conf / SSH / UART console；边界条件：记录 Linux pinmux/设备树/工具下载/调试引脚、电平与工具链（libgpiod v2.x / gpiozero / i2c-tools / spidev / can-utils / dtc 1.7.x）；保留测试点/排针与恢复路径；避免外围电路把 BOOT/复位脚拉错；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
4. **sysfs GPIO（旧）**：复用/功能为 /sys/class/gpio/export、direction、value；电气与使用约束：已弃用，新内核可能需 `gpio-sysfs` 兼容；不要在新项目中使用，迁移到 libgpiod。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
5. **设备树查看**（`/proc/device-tree/`、`dtc -I fs -O dts /proc/device-tree`、`fdtdump`）：查看 pinctrl/gpio 节点与状态 status = "okay"；dts 源在厂商 SDK 内核树；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
6. **串口/SSH 文件传输** 支持 `scp`、`rsync -avz`、`ssh`；边界条件：默认关闭密码登录前先配置 SSH key；主机名/IP 用 `ip a` 或路由器查看；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
7. **电气与驱动能力（Linux pinmux/设备树/工具）**：复用/功能为 GPIO 电平/驱动电流/上下拉/开漏/耐压；电气与使用约束：GPIO 不可直接驱动电机/继电器/大电流 LED；用 MOSFET/三极管/驱动芯片，感性负载并续流二极管；5V 与 3.3V 模块间做电平转换并共地。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
8. **ADC/模拟输入（Linux pinmux/设备树/工具）**（按数据手册）：核对输入量程、参考电压、采样时间与校准；高阻信号源加运放缓冲/RC 滤波；模拟电源去耦；输入不得超 VDD/VREF；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
9. **GPIO 编号公式** 支持 RK3568: bank*32 + (A=0,B=8,C=16,D=24)+idx；sunxi: bank*32+idx；BBB: bank*32+idx；边界条件：设备树里使用 phandle + pin 编号，用户态用 libgpiod line offset，不混用；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
10. **引脚分配与 strapping 检查（Linux pinmux/设备树/工具）**：复用/功能为上电默认电平/BOOT/strapping/Flash 占用/调试脚总则；电气与使用约束：适用 Raspberry Pi 4B/5；统一注意：GPIO 3.3V 逻辑，外设 5V 信号需电平转换或确认 5V 容忍；按 Linux kernel Documentation: gpio, pinctrl, devicetree, i2c, spi, serial（2026-12 核验） 与板卡原理图逐脚核对，先锁定电源/地/复位/BOOT/调试，再分配通用 IO。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
11. **GPIO 26 / 21 / 20 / 16 / 12 / 13 / 6 / 5**（BeagleBone/RK/Allwinner 各有自己的编号体系）：跨板不能照搬 GPIO 编号；先 `gpiodetect`/`gpioinfo` 查 chip 与 line 名称；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
12. **GPIO 12 / 13 / 18 / 19** 支持 PWM0/PWM1 或 PCM/SPI1 复用；边界条件：树莓派 PWM 需 `dtoverlay=pwm` / `pwm-2chan`；Pi 5 由 RP1 管理，核对内核文档；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。

## 对照表

| 引脚/焊盘 | 复用与功能 | 电气/约束 | 使用建议 |
| --- | --- | --- | --- |
| Flash/PSRAM/存储占用（Linux pinmux/设备树/工具） | 1–16 GB RAM；rootfs 在 microSD/eMMC/NVMe | 模组内部 Flash/PSRAM 占用引脚禁止外接；核对分区表/链接脚本/擦写保护与启动偏移；Flash 写期间注意取指停顿/断电保护 | 按 Linux pinmux/设备树/工具数据手册确认默认功能/上下拉后使用 |
| GPIO 0 / 1 | ID_SD / ID_SC（HAT EEPROM I2C） | 默认保留给 HAT 识别；不要随便占用；若确认无 HAT 需在 config.txt 禁用自动探测 | 按 Linux pinmux/设备树/工具数据手册确认默认功能/上下拉后使用 |
| 下载与调试接口（Linux pinmux/设备树/工具） | config.txt / extlinux.conf / SSH / UART console | 记录 Linux pinmux/设备树/工具下载/调试引脚、电平与工具链（libgpiod v2.x / gpiozero / i2c-tools / spidev / can-utils / dtc 1.7.x）；保留测试点/排针与恢复路径；避免外围电路把 BOOT/复位脚拉错 | 按 Linux pinmux/设备树/工具数据手册确认默认功能/上下拉后使用 |
| sysfs GPIO（旧） | /sys/class/gpio/export、direction、value | 已弃用，新内核可能需 'gpio-sysfs' 兼容；不要在新项目中使用，迁移到 libgpiod | 按 Linux pinmux/设备树/工具数据手册确认默认功能/上下拉后使用 |
| 设备树查看 | '/proc/device-tree/'、'dtc -I fs -O dts /proc/device-tree'、'fdtdump' | 查看 pinctrl/gpio 节点与状态 status = "okay"；dts 源在厂商 SDK 内核树 | 按 Linux pinmux/设备树/工具数据手册确认默认功能/上下拉后使用 |
| 串口/SSH 文件传输 | 'scp'、'rsync -avz'、'ssh' | 默认关闭密码登录前先配置 SSH key；主机名/IP 用 'ip a' 或路由器查看 | 按 Linux pinmux/设备树/工具数据手册确认默认功能/上下拉后使用 |

## 命令 / 代码片段

```bash
# Linux pinmux/设备树/工具 引脚与总线排查片段
gpiodetect
gpioinfo | head -40
i2cdetect -y 1 2>/dev/null || true
ls /dev/spidev* /dev/i2c-* 2>/dev/null || true
cat /proc/device-tree/model 2>/dev/null || true
# 备注：Flash/PSRAM/存储占用（Linux pinmux/设备树/工具）；修改 /boot/firmware/config.txt 或设备树 overlay 后需重启
```

## 使用与核验建议

在 Jetson Orin Nano 上落实「Flash/PSRAM/存储占用（Linux pinmux/设备树/工具）」时，建议先跑最小例程验证时钟与串口，再接入本表列出的外设/命令；遇到异常按「供电→时钟→复位/BOOT→引脚复用→电平→协议」顺序排除。

## 易错点与边界条件

- 易错点：模组内部 Flash/PSRAM 占用引脚禁止外接；核对分区表/链接脚本/擦写保护与启动偏移；Flash 写期间注意取指停顿/断电保护。
- 边界条件：默认保留给 HAT 识别；不要随便占用；若确认无 HAT 需在 config.txt 禁用自动探测。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 Linux pinmux/设备树/工具对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 迁到 Linux pinmux/设备树/工具时：先核对目标平台 Pin Definitions/设备树中与「Flash/PSRAM/存储占用（Linux pinmux/设备树/工具）」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「Flash/PSRAM/存储占用（Linux pinmux/设备树/工具）」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：引脚映射 / r01-linux-tools-pinout-011](./r01-linux-tools-pinout-011.md)

---

**上一篇**：[Linux pinmux/设备树/工具引脚映射速查表：下载与调试接口（Linux pinmux](./r01-linux-tools-pinout-004.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[Linux pinmux/设备树/工具引脚映射速查表：ADC / IIO（Raspberry](./r01-linux-tools-pinout-006.md)
