---
title: "Linux pinmux/设备树/工具引脚映射速查表：交叉编译（Jetson Orin Nano）"
description: "Linux pinmux/设备树/工具引脚映射速查表：交叉编译；适用 Jetson Orin Nano 与 libgpiod v2.x / gpiozero / i2c-tools / spidev / can-utils / dtc 1.7.x。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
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

# Linux pinmux/设备树/工具引脚映射速查表：交叉编译（Jetson Orin Nano）

> **适用型号/版本**：Linux pinmux/设备树/工具（代表型号：Jetson Orin Nano）｜ **SDK/工具链**：libgpiod v2.x / gpiozero / i2c-tools / spidev / can-utils / dtc 1.7.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：Jetson Orin Nano（Linux pinmux/设备树/工具）
- 芯片/内核：ARM64/ARM32/RISC-V Linux 单板机（统一 libgpiod/设备树生态）
- 存储/SDK 版本：1–16 GB RAM；rootfs 在 microSD/eMMC/NVMe；libgpiod v2.x / gpiozero / i2c-tools / spidev / can-utils / dtc 1.7.x
- 文档版本：Linux kernel Documentation: gpio, pinctrl, devicetree, i2c, spi, serial（2026-12 核验）
- 表型/平台组：引脚映射（linux-sbc）
- 核验日期：2026-12-16

## 12 个核心要点

1. **交叉编译**：复用/功能为 `aarch64-linux-gnu-gcc` / `arm-linux-gnueabihf-gcc`；电气与使用约束：目标为 64-bit ARM 用 aarch64，32-bit 用 armhf；内核模块需用目标内核头文件 `/lib/modules/$(uname -r)/build`。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
2. **GPIO 权限**（`/dev/gpiochip*`、`/dev/i2c-*`、`/dev/spidev*`）：将用户加入 gpio/i2c/spi/dialout 组并重新登录；或写 udev 规则；不要长期用 root 跑应用；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
3. **GPIO 编号公式** 支持 RK3568: bank*32 + (A=0,B=8,C=16,D=24)+idx；sunxi: bank*32+idx；BBB: bank*32+idx；边界条件：设备树里使用 phandle + pin 编号，用户态用 libgpiod line offset，不混用；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
4. **GPIO 12 / 13 / 18 / 19**：复用/功能为 PWM0/PWM1 或 PCM/SPI1 复用；电气与使用约束：树莓派 PWM 需 `dtoverlay=pwm` / `pwm-2chan`；Pi 5 由 RP1 管理，核对内核文档。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
5. **GPIO 2 (I2C1 SDA)**（RPi / 类树莓派排针常用 I2C1 SDA）：3.3V 逻辑；上拉 4.7kΩ；`gpioinfo` 查看 line 占用；libgpiod v2 用 `gpioset` 注意参数格式；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
6. **ADC/模拟输入（Linux pinmux/设备树/工具）** 支持按数据手册；边界条件：核对输入量程、参考电压、采样时间与校准；高阻信号源加运放缓冲/RC 滤波；模拟电源去耦；输入不得超 VDD/VREF；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
7. **下载与调试接口（Linux pinmux/设备树/工具）**：复用/功能为 config.txt / extlinux.conf / SSH / UART console；电气与使用约束：记录 Linux pinmux/设备树/工具下载/调试引脚、电平与工具链（libgpiod v2.x / gpiozero / i2c-tools / spidev / can-utils / dtc 1.7.x）；保留测试点/排针与恢复路径；避免外围电路把 BOOT/复位脚拉错。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
8. **GPIO 4 / 17 / 27**（通用 GPIO（树莓派 40-pin 排针））：libgpiod v2：`gpioget gpiochip0 4`、`gpioset gpiochip0 4=1`（具体 chip 名用 `gpiodetect` 查）；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
9. **系统信息** 支持 `uname -a`、`cat /proc/cpuinfo`、`vcgencmd`（仅树莓派）；边界条件：非树莓派没有 vcgencmd；温度可读 `/sys/class/thermal/thermal_zone0/temp`（除以 1000）；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
10. **SPI 设备**：复用/功能为 /dev/spidev0.0、`spidev_test -D /dev/spidev0.0 -s 1000000`；电气与使用约束：确认 `dtparam=spi=on`/overlay、引脚复用与 CS 数量；回环测试 MOSI-MISO。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
11. **串口/总线默认引脚（Linux pinmux/设备树/工具）**（UART TX=UART TX、RX=UART RX；I2C SDA=I2C1（/dev/i2c-1）、SCL=I2C1（/dev/i2c-1）；SPI MOSI=SPI0 MOSI、SCK=SPI0 SCLK）：默认引脚仅作起点；实际复用/重映射需按数据手册/设备树核对；3.3V TTL 电平、I2C 4.7kΩ 上拉、SPI 片选上拉与共地；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
12. **串口/SSH 文件传输** 支持 `scp`、`rsync -avz`、`ssh`；边界条件：默认关闭密码登录前先配置 SSH key；主机名/IP 用 `ip a` 或路由器查看；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。

## 对照表

| 引脚/焊盘 | 复用与功能 | 电气/约束 | 使用建议 |
| --- | --- | --- | --- |
| 交叉编译 | 'aarch64-linux-gnu-gcc' / 'arm-linux-gnueabihf-gcc' | 目标为 64-bit ARM 用 aarch64，32-bit 用 armhf；内核模块需用目标内核头文件 '/lib/modules/\$(uname -r)/build' | 按 Linux pinmux/设备树/工具数据手册确认默认功能/上下拉后使用 |
| GPIO 权限 | '/dev/gpiochip*'、'/dev/i2c-*'、'/dev/spidev*' | 将用户加入 gpio/i2c/spi/dialout 组并重新登录；或写 udev 规则；不要长期用 root 跑应用 | 按 Linux pinmux/设备树/工具数据手册确认默认功能/上下拉后使用 |
| GPIO 编号公式 | RK3568: bank*32 + (A=0,B=8,C=16,D=24)+idx；sunxi: bank*32+idx；BBB: bank*32+idx | 设备树里使用 phandle + pin 编号，用户态用 libgpiod line offset，不混用 | 按 Linux pinmux/设备树/工具数据手册确认默认功能/上下拉后使用 |
| GPIO 12 / 13 / 18 / 19 | PWM0/PWM1 或 PCM/SPI1 复用 | 树莓派 PWM 需 'dtoverlay=pwm' / 'pwm-2chan'；Pi 5 由 RP1 管理，核对内核文档 | 按 Linux pinmux/设备树/工具数据手册确认默认功能/上下拉后使用 |
| GPIO 2 (I2C1 SDA) | RPi / 类树莓派排针常用 I2C1 SDA | 3.3V 逻辑；上拉 4.7kΩ；'gpioinfo' 查看 line 占用；libgpiod v2 用 'gpioset' 注意参数格式 | 按 Linux pinmux/设备树/工具数据手册确认默认功能/上下拉后使用 |
| ADC/模拟输入（Linux pinmux/设备树/工具） | 按数据手册 | 核对输入量程、参考电压、采样时间与校准；高阻信号源加运放缓冲/RC 滤波；模拟电源去耦；输入不得超 VDD/VREF | 按 Linux pinmux/设备树/工具数据手册确认默认功能/上下拉后使用 |

## 命令 / 代码片段

```bash
# Linux pinmux/设备树/工具 引脚与总线排查片段
gpiodetect
gpioinfo | head -40
i2cdetect -y 1 2>/dev/null || true
ls /dev/spidev* /dev/i2c-* 2>/dev/null || true
cat /proc/device-tree/model 2>/dev/null || true
# 备注：交叉编译；修改 /boot/firmware/config.txt 或设备树 overlay 后需重启
```

## 使用与核验建议

把本表与相邻的引脚映射/外设/错误码表配合使用：Linux pinmux/设备树/工具的「交叉编译」往往牵涉时钟、复用与电平三处约束，Jetson Orin Nano 上板前请逐项核对并保存测量截图/日志摘要。

## 易错点与边界条件

- 易错点：目标为 64-bit ARM 用 aarch64，32-bit 用 armhf；内核模块需用目标内核头文件 `/lib/modules/$(uname -r)/build`。
- 边界条件：将用户加入 gpio/i2c/spi/dialout 组并重新登录；或写 udev 规则；不要长期用 root 跑应用。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 Linux pinmux/设备树/工具对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 迁到 Linux pinmux/设备树/工具时：先核对目标平台 Pin Definitions/设备树中与「交叉编译」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「交叉编译」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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

**上一篇**：[Linux pinmux/设备树/工具引脚映射速查表：GPIO 12 / 13 / 18 /](./r01-linux-tools-pinout-009.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[Linux pinmux/设备树/工具引脚映射速查表：设备树查看（Raspberry Pi 4](./r01-linux-tools-pinout-011.md)
