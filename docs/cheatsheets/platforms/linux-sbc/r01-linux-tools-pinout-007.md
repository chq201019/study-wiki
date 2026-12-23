---
title: "Linux pinmux/设备树/工具引脚映射速查表：设备树查看（Radxa Rock 3A (RK3568)）"
description: "Linux pinmux/设备树/工具引脚映射速查表：设备树查看；适用 Radxa Rock 3A (RK3568) 与 libgpiod v2.x / gpiozero / i2c-tools / spidev / can-utils / dtc 1.7.x。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/引脚映射"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "引脚映射"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "Linux pinmux/设备树/工具 / Radxa Rock 3A (RK3568) / libgpiod v2.x / gpiozero / i2c-tools / spidev / can-utils / dtc 1.7.x"
sources:
  - "Linux kernel Documentation: gpio, pinctrl, devicetree, i2c, spi, serial（2026-12 核验）"
  - "Raspberry Pi / Rockchip / Allwinner / BeagleBone / Jetson 官方文档（2026-12 核验）"
  - "libgpiod v2.x Documentation & man pages (gpioinfo/gpioget/gpioset)"
  - "Linux pinmux/设备树/工具 Datasheet Pin Definitions / TRM GPIO 章节（2026-12 核验）"
---

# Linux pinmux/设备树/工具引脚映射速查表：设备树查看（Radxa Rock 3A (RK3568)）

> **适用型号/版本**：Linux pinmux/设备树/工具（代表型号：Radxa Rock 3A (RK3568)）｜ **SDK/工具链**：libgpiod v2.x / gpiozero / i2c-tools / spidev / can-utils / dtc 1.7.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：Radxa Rock 3A (RK3568)（Linux pinmux/设备树/工具）
- 芯片/内核：ARM64/ARM32/RISC-V Linux 单板机（统一 libgpiod/设备树生态）
- 存储/SDK 版本：1–16 GB RAM；rootfs 在 microSD/eMMC/NVMe；libgpiod v2.x / gpiozero / i2c-tools / spidev / can-utils / dtc 1.7.x
- 文档版本：Linux kernel Documentation: gpio, pinctrl, devicetree, i2c, spi, serial（2026-12 核验）
- 表型/平台组：引脚映射（linux-sbc）
- 核验日期：2026-12-16

## 12 个核心要点

1. **设备树查看**：复用/功能为 `/proc/device-tree/`、`dtc -I fs -O dts /proc/device-tree`、`fdtdump`；电气与使用约束：查看 pinctrl/gpio 节点与状态 status = "okay"；dts 源在厂商 SDK 内核树。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
2. **系统服务**（`systemd` unit（`/etc/systemd/system/`））：`systemctl daemon-reload && systemctl enable --now`；不要用 `rc.local` 管理新服务；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
3. **电气与驱动能力（Linux pinmux/设备树/工具）** 支持 GPIO 电平/驱动电流/上下拉/开漏/耐压；边界条件：GPIO 不可直接驱动电机/继电器/大电流 LED；用 MOSFET/三极管/驱动芯片，感性负载并续流二极管；5V 与 3.3V 模块间做电平转换并共地；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
4. **libgpiod v1 vs v2**：复用/功能为 v1: `gpioset gpiochip0 17=1`；v2: `gpioset -c gpiochip0 17=1`（按发行版版本）；电气与使用约束：Debian 12/Ubuntu 24 可能默认 v1，较新版本 v2 语法变化；脚本先 `gpioset --version`。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
5. **下载与调试接口（Linux pinmux/设备树/工具）**（config.txt / extlinux.conf / SSH / UART console）：记录 Linux pinmux/设备树/工具下载/调试引脚、电平与工具链（libgpiod v2.x / gpiozero / i2c-tools / spidev / can-utils / dtc 1.7.x）；保留测试点/排针与恢复路径；避免外围电路把 BOOT/复位脚拉错；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
6. **设备树 overlay** 支持 `/boot/firmware/config.txt` 中 `dtoverlay=...`（Pi）；`dtc`/`fdtoverlay`；边界条件：修改后重启；用 `dmesg | grep -i overlay` 查错误；先备份 config.txt；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
7. **GPIO 3 (I2C1 SCL)**：复用/功能为 RPi I2C1 SCL；电气与使用约束：与 SDA 成对；长线降低 I2C 速率到 100kHz；用 `i2cdetect -y 1` 检查。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
8. **ADC / IIO**（/sys/bus/iio/devices/iio:deviceN/in_voltageX_raw）：读取 raw 后按 scale 换算电压；BBB ADC 最大 1.8V；外接 ADS1115 通过 I2C；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
9. **交叉编译** 支持 `aarch64-linux-gnu-gcc` / `arm-linux-gnueabihf-gcc`；边界条件：目标为 64-bit ARM 用 aarch64，32-bit 用 armhf；内核模块需用目标内核头文件 `/lib/modules/$(uname -r)/build`；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
10. **GPIO 10 / 9 / 11 / 8 / 7**：复用/功能为 SPI0 MOSI/MISO/SCLK/CE0/CE1；电气与使用约束：启用 `dtparam=spi=on` 或 overlay；`/dev/spidev0.0`；4 线模式注意 CS 数量。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
11. **PWM/定时器资源（Linux pinmux/设备树/工具）**（ARM64/ARM32/RISC-V Linux 单板机（统一 libgpiod/设备树生态） 的定时器/PWM 通道）：按数据手册核对定时器通道与引脚复用；计算频率/分辨率/占空比；注意库/RTOS/系统节拍占用定时器；先 GPIO 翻转验证时基；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
12. **ADC/模拟输入（Linux pinmux/设备树/工具）** 支持按数据手册；边界条件：核对输入量程、参考电压、采样时间与校准；高阻信号源加运放缓冲/RC 滤波；模拟电源去耦；输入不得超 VDD/VREF；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。

## 对照表

| 引脚/焊盘 | 复用与功能 | 电气/约束 | 使用建议 |
| --- | --- | --- | --- |
| 设备树查看 | '/proc/device-tree/'、'dtc -I fs -O dts /proc/device-tree'、'fdtdump' | 查看 pinctrl/gpio 节点与状态 status = "okay"；dts 源在厂商 SDK 内核树 | 按 Linux pinmux/设备树/工具数据手册确认默认功能/上下拉后使用 |
| 系统服务 | 'systemd' unit（'/etc/systemd/system/'） | 'systemctl daemon-reload && systemctl enable --now'；不要用 'rc.local' 管理新服务 | 按 Linux pinmux/设备树/工具数据手册确认默认功能/上下拉后使用 |
| 电气与驱动能力（Linux pinmux/设备树/工具） | GPIO 电平/驱动电流/上下拉/开漏/耐压 | GPIO 不可直接驱动电机/继电器/大电流 LED；用 MOSFET/三极管/驱动芯片，感性负载并续流二极管；5V 与 3.3V 模块间做电平转换并共地 | 按 Linux pinmux/设备树/工具数据手册确认默认功能/上下拉后使用 |
| libgpiod v1 vs v2 | v1: 'gpioset gpiochip0 17=1'；v2: 'gpioset -c gpiochip0 17=1'（按发行版版本） | Debian 12/Ubuntu 24 可能默认 v1，较新版本 v2 语法变化；脚本先 'gpioset --version' | 按 Linux pinmux/设备树/工具数据手册确认默认功能/上下拉后使用 |
| 下载与调试接口（Linux pinmux/设备树/工具） | config.txt / extlinux.conf / SSH / UART console | 记录 Linux pinmux/设备树/工具下载/调试引脚、电平与工具链（libgpiod v2.x / gpiozero / i2c-tools / spidev / can-utils / dtc 1.7.x）；保留测试点/排针与恢复路径；避免外围电路把 BOOT/复位脚拉错 | 按 Linux pinmux/设备树/工具数据手册确认默认功能/上下拉后使用 |
| 设备树 overlay | '/boot/firmware/config.txt' 中 'dtoverlay=...'（Pi）；'dtc'/'fdtoverlay' | 修改后重启；用 'dmesg \| grep -i overlay' 查错误；先备份 config.txt | 按 Linux pinmux/设备树/工具数据手册确认默认功能/上下拉后使用 |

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

用于 Linux pinmux/设备树/工具项目评审时，可按「设备树查看」逐条对照本表：每条给出设计依据/测试记录/责任人，并确认 Radxa Rock 3A (RK3568) 的引脚占用、电平与 SDK 版本一致后再冻结方案。

## 易错点与边界条件

- 易错点：查看 pinctrl/gpio 节点与状态 status = "okay"；dts 源在厂商 SDK 内核树。
- 边界条件：`systemctl daemon-reload && systemctl enable --now`；不要用 `rc.local` 管理新服务。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 Linux pinmux/设备树/工具对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 RK3568/RK3566/RK3588 迁到全志 H3/H6/A64/D1 时：先核对目标平台 Pin Definitions/设备树中与「设备树查看」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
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
- [相关速查表：引脚映射 / r01-linux-tools-pinout-004](./r01-linux-tools-pinout-004.md)

---

**上一篇**：[Linux pinmux/设备树/工具引脚映射速查表：ADC / IIO（Raspberry](./r01-linux-tools-pinout-006.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[Linux pinmux/设备树/工具引脚映射速查表：sysfs GPIO（旧）（Orange](./r01-linux-tools-pinout-008.md)
