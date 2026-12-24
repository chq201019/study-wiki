---
title: "Linux pinmux/设备树/工具引脚映射速查表：GPIO 12 / 13 / 18 / 19（BeagleBone Black）"
description: "Linux pinmux/设备树/工具引脚映射速查表：GPIO 12 / 13 / 18 / 19；适用 BeagleBone Black 与 libgpiod v2.x / gpiozero / i2c-tools / spidev / can-utils / dtc 1.7.x。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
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

# Linux pinmux/设备树/工具引脚映射速查表：GPIO 12 / 13 / 18 / 19（BeagleBone Black）

> **适用型号/版本**：Linux pinmux/设备树/工具（代表型号：BeagleBone Black）｜ **SDK/工具链**：libgpiod v2.x / gpiozero / i2c-tools / spidev / can-utils / dtc 1.7.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：BeagleBone Black（Linux pinmux/设备树/工具）
- 芯片/内核：ARM64/ARM32/RISC-V Linux 单板机（统一 libgpiod/设备树生态）
- 存储/SDK 版本：1–16 GB RAM；rootfs 在 microSD/eMMC/NVMe；libgpiod v2.x / gpiozero / i2c-tools / spidev / can-utils / dtc 1.7.x
- 文档版本：Linux kernel Documentation: gpio, pinctrl, devicetree, i2c, spi, serial（2026-12 核验）
- 表型/平台组：引脚映射（linux-sbc）
- 核验日期：2026-12-16

## 12 个核心要点

1. **GPIO 12 / 13 / 18 / 19**：复用/功能为 PWM0/PWM1 或 PCM/SPI1 复用；电气与使用约束：树莓派 PWM 需 `dtoverlay=pwm` / `pwm-2chan`；Pi 5 由 RP1 管理，核对内核文档。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
2. **GPIO 26 / 21 / 20 / 16 / 12 / 13 / 6 / 5**（BeagleBone/RK/Allwinner 各有自己的编号体系）：跨板不能照搬 GPIO 编号；先 `gpiodetect`/`gpioinfo` 查 chip 与 line 名称；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
3. **交叉编译** 支持 `aarch64-linux-gnu-gcc` / `arm-linux-gnueabihf-gcc`；边界条件：目标为 64-bit ARM 用 aarch64，32-bit 用 armhf；内核模块需用目标内核头文件 `/lib/modules/$(uname -r)/build`；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
4. **下载与调试接口（Linux pinmux/设备树/工具）**：复用/功能为 config.txt / extlinux.conf / SSH / UART console；电气与使用约束：记录 Linux pinmux/设备树/工具下载/调试引脚、电平与工具链（libgpiod v2.x / gpiozero / i2c-tools / spidev / can-utils / dtc 1.7.x）；保留测试点/排针与恢复路径；避免外围电路把 BOOT/复位脚拉错。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
5. **UART 设备**（/dev/ttyS0、/dev/ttyAMA0、/dev/ttyUSB0）：用 `stty -F /dev/ttyS0 115200 cs8 -cstopb -parenb raw -echo` 配置；`minicom/picocom`；检查 console 占用与 dialout 权限；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
6. **串口/SSH 文件传输** 支持 `scp`、`rsync -avz`、`ssh`；边界条件：默认关闭密码登录前先配置 SSH key；主机名/IP 用 `ip a` 或路由器查看；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
7. **ADC/模拟输入（Linux pinmux/设备树/工具）**：复用/功能为按数据手册；电气与使用约束：核对输入量程、参考电压、采样时间与校准；高阻信号源加运放缓冲/RC 滤波；模拟电源去耦；输入不得超 VDD/VREF。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
8. **GPIO 14 / 15**（UART0 TXD/RXD（树莓派））：默认 console 可能占用；配置 `enable_uart=1` 并移除 `console=serial0,115200`；`/dev/serial0` 软链接；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
9. **GPIO 0 / 1** 支持 ID_SD / ID_SC（HAT EEPROM I2C）；边界条件：默认保留给 HAT 识别；不要随便占用；若确认无 HAT 需在 config.txt 禁用自动探测；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
10. **内核日志**：复用/功能为 `dmesg -w`、`journalctl -k -f`；电气与使用约束：驱动 probe 失败/引脚冲突/pinctrl 错误第一时间看 dmesg；`lsmod` 查模块。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
11. **sysfs GPIO（旧）**（/sys/class/gpio/export、direction、value）：已弃用，新内核可能需 `gpio-sysfs` 兼容；不要在新项目中使用，迁移到 libgpiod；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
12. **ADC / IIO** 支持 /sys/bus/iio/devices/iio:deviceN/in_voltageX_raw；边界条件：读取 raw 后按 scale 换算电压；BBB ADC 最大 1.8V；外接 ADS1115 通过 I2C；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。

## 对照表

| 引脚/焊盘 | 复用与功能 | 电气/约束 | 使用建议 |
| --- | --- | --- | --- |
| GPIO 12 / 13 / 18 / 19 | PWM0/PWM1 或 PCM/SPI1 复用 | 树莓派 PWM 需 'dtoverlay=pwm' / 'pwm-2chan'；Pi 5 由 RP1 管理，核对内核文档 | 按 Linux pinmux/设备树/工具数据手册确认默认功能/上下拉后使用 |
| GPIO 26 / 21 / 20 / 16 / 12 / 13 / 6 / 5 | BeagleBone/RK/Allwinner 各有自己的编号体系 | 跨板不能照搬 GPIO 编号；先 'gpiodetect'/'gpioinfo' 查 chip 与 line 名称 | 按 Linux pinmux/设备树/工具数据手册确认默认功能/上下拉后使用 |
| 交叉编译 | 'aarch64-linux-gnu-gcc' / 'arm-linux-gnueabihf-gcc' | 目标为 64-bit ARM 用 aarch64，32-bit 用 armhf；内核模块需用目标内核头文件 '/lib/modules/\$(uname -r)/build' | 按 Linux pinmux/设备树/工具数据手册确认默认功能/上下拉后使用 |
| 下载与调试接口（Linux pinmux/设备树/工具） | config.txt / extlinux.conf / SSH / UART console | 记录 Linux pinmux/设备树/工具下载/调试引脚、电平与工具链（libgpiod v2.x / gpiozero / i2c-tools / spidev / can-utils / dtc 1.7.x）；保留测试点/排针与恢复路径；避免外围电路把 BOOT/复位脚拉错 | 按 Linux pinmux/设备树/工具数据手册确认默认功能/上下拉后使用 |
| UART 设备 | /dev/ttyS0、/dev/ttyAMA0、/dev/ttyUSB0 | 用 'stty -F /dev/ttyS0 115200 cs8 -cstopb -parenb raw -echo' 配置；'minicom/picocom'；检查 console 占用与 dialout 权限 | 按 Linux pinmux/设备树/工具数据手册确认默认功能/上下拉后使用 |
| 串口/SSH 文件传输 | 'scp'、'rsync -avz'、'ssh' | 默认关闭密码登录前先配置 SSH key；主机名/IP 用 'ip a' 或路由器查看 | 按 Linux pinmux/设备树/工具数据手册确认默认功能/上下拉后使用 |

## 命令 / 代码片段

```bash
# Linux pinmux/设备树/工具 引脚与总线排查片段
gpiodetect
gpioinfo | head -40
i2cdetect -y 1 2>/dev/null || true
ls /dev/spidev* /dev/i2c-* 2>/dev/null || true
cat /proc/device-tree/model 2>/dev/null || true
# 备注：GPIO 12 / 13 / 18 / 19；修改 /boot/firmware/config.txt 或设备树 overlay 后需重启
```

## 使用与核验建议

阅读顺序建议：先看 12 个核心要点建立 Linux pinmux/设备树/工具「GPIO 12 / 13 / 18 / 19」边界，再查对照表定位引脚/寄存器/命令，最后按命令片段在 BeagleBone Black 上小步验证并记录版本与日期。

## 易错点与边界条件

- 易错点：树莓派 PWM 需 `dtoverlay=pwm` / `pwm-2chan`；Pi 5 由 RP1 管理，核对内核文档。
- 边界条件：跨板不能照搬 GPIO 编号；先 `gpiodetect`/`gpioinfo` 查 chip 与 line 名称。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 Linux pinmux/设备树/工具对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从全志 H3/H6/A64/D1 迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 时：先核对目标平台 Pin Definitions/设备树中与「GPIO 12 / 13 / 18 / 19」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「GPIO 12 / 13 / 18 / 19」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：引脚映射 / r01-linux-tools-pinout-008](./r01-linux-tools-pinout-008.md)

---

**上一篇**：[Linux pinmux/设备树/工具引脚映射速查表：sysfs GPIO（旧）（Orange](./r01-linux-tools-pinout-008.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[Linux pinmux/设备树/工具引脚映射速查表：交叉编译（Jetson Orin Nan](./r01-linux-tools-pinout-010.md)
