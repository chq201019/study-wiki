---
title: "Linux pinmux/设备树/工具引脚映射速查表：GPIO 2 (I2C1 SDA)（Raspberry Pi 4B/5）"
description: "Linux pinmux/设备树/工具引脚映射速查表：GPIO 2 (I2C1 SDA)；适用 Raspberry Pi 4B/5 与 libgpiod v2.x / gpiozero / i2c-tools / spidev / can-utils / dtc 1.7.x。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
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

# Linux pinmux/设备树/工具引脚映射速查表：GPIO 2 (I2C1 SDA)（Raspberry Pi 4B/5）

> **适用型号/版本**：Linux pinmux/设备树/工具（代表型号：Raspberry Pi 4B/5）｜ **SDK/工具链**：libgpiod v2.x / gpiozero / i2c-tools / spidev / can-utils / dtc 1.7.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：Raspberry Pi 4B/5（Linux pinmux/设备树/工具）
- 芯片/内核：ARM64/ARM32/RISC-V Linux 单板机（统一 libgpiod/设备树生态）
- 存储/SDK 版本：1–16 GB RAM；rootfs 在 microSD/eMMC/NVMe；libgpiod v2.x / gpiozero / i2c-tools / spidev / can-utils / dtc 1.7.x
- 文档版本：Linux kernel Documentation: gpio, pinctrl, devicetree, i2c, spi, serial（2026-12 核验）
- 表型/平台组：引脚映射（linux-sbc）
- 核验日期：2026-12-16

## 12 个核心要点

1. **GPIO 2 (I2C1 SDA)**：复用/功能为 RPi / 类树莓派排针常用 I2C1 SDA；电气与使用约束：3.3V 逻辑；上拉 4.7kΩ；`gpioinfo` 查看 line 占用；libgpiod v2 用 `gpioset` 注意参数格式。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
2. **GPIO 0 / 1**（ID_SD / ID_SC（HAT EEPROM I2C））：默认保留给 HAT 识别；不要随便占用；若确认无 HAT 需在 config.txt 禁用自动探测；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
3. **libgpiod v1 vs v2** 支持 v1: `gpioset gpiochip0 17=1`；v2: `gpioset -c gpiochip0 17=1`（按发行版版本）；边界条件：Debian 12/Ubuntu 24 可能默认 v1，较新版本 v2 语法变化；脚本先 `gpioset --version`；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
4. **CAN 设备**：复用/功能为 can0（SocketCAN）；`ip link set can0 up type can bitrate 500000`；电气与使用约束：需要 CAN 控制器驱动/overlay（如 MCP2515 SPI HAT）；总线两端 120Ω 终端电阻；`candump can0` 验证。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
5. **PWM/定时器资源（Linux pinmux/设备树/工具）**（ARM64/ARM32/RISC-V Linux 单板机（统一 libgpiod/设备树生态） 的定时器/PWM 通道）：按数据手册核对定时器通道与引脚复用；计算频率/分辨率/占空比；注意库/RTOS/系统节拍占用定时器；先 GPIO 翻转验证时基；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
6. **串口/总线默认引脚（Linux pinmux/设备树/工具）** 支持 UART TX=UART TX、RX=UART RX；I2C SDA=I2C1（/dev/i2c-1）、SCL=I2C1（/dev/i2c-1）；SPI MOSI=SPI0 MOSI、SCK=SPI0 SCLK；边界条件：默认引脚仅作起点；实际复用/重映射需按数据手册/设备树核对；3.3V TTL 电平、I2C 4.7kΩ 上拉、SPI 片选上拉与共地；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
7. **GPIO 权限**：复用/功能为 `/dev/gpiochip*`、`/dev/i2c-*`、`/dev/spidev*`；电气与使用约束：将用户加入 gpio/i2c/spi/dialout 组并重新登录；或写 udev 规则；不要长期用 root 跑应用。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
8. **GPIO 4 / 17 / 27**（通用 GPIO（树莓派 40-pin 排针））：libgpiod v2：`gpioget gpiochip0 4`、`gpioset gpiochip0 4=1`（具体 chip 名用 `gpiodetect` 查）；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
9. **交叉编译** 支持 `aarch64-linux-gnu-gcc` / `arm-linux-gnueabihf-gcc`；边界条件：目标为 64-bit ARM 用 aarch64，32-bit 用 armhf；内核模块需用目标内核头文件 `/lib/modules/$(uname -r)/build`；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
10. **GPIO 10 / 9 / 11 / 8 / 7**：复用/功能为 SPI0 MOSI/MISO/SCLK/CE0/CE1；电气与使用约束：启用 `dtparam=spi=on` 或 overlay；`/dev/spidev0.0`；4 线模式注意 CS 数量。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
11. **下载与调试接口（Linux pinmux/设备树/工具）**（config.txt / extlinux.conf / SSH / UART console）：记录 Linux pinmux/设备树/工具下载/调试引脚、电平与工具链（libgpiod v2.x / gpiozero / i2c-tools / spidev / can-utils / dtc 1.7.x）；保留测试点/排针与恢复路径；避免外围电路把 BOOT/复位脚拉错；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
12. **电源与去耦（Linux pinmux/设备树/工具）** 支持 VDD/GND/VDDA/IO 电压域与去耦；边界条件：统一注意：GPIO 3.3V 逻辑，外设 5V 信号需电平转换或确认 5V 容忍；每路电源就近 100nF + 1uF/10uF；模拟/射频电源滤波；大电流外设独立供电并与主控共地；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。

## 对照表

| 引脚/焊盘 | 复用与功能 | 电气/约束 | 使用建议 |
| --- | --- | --- | --- |
| GPIO 2 (I2C1 SDA) | RPi / 类树莓派排针常用 I2C1 SDA | 3.3V 逻辑；上拉 4.7kΩ；'gpioinfo' 查看 line 占用；libgpiod v2 用 'gpioset' 注意参数格式 | 按 Linux pinmux/设备树/工具数据手册确认默认功能/上下拉后使用 |
| GPIO 0 / 1 | ID_SD / ID_SC（HAT EEPROM I2C） | 默认保留给 HAT 识别；不要随便占用；若确认无 HAT 需在 config.txt 禁用自动探测 | 按 Linux pinmux/设备树/工具数据手册确认默认功能/上下拉后使用 |
| libgpiod v1 vs v2 | v1: 'gpioset gpiochip0 17=1'；v2: 'gpioset -c gpiochip0 17=1'（按发行版版本） | Debian 12/Ubuntu 24 可能默认 v1，较新版本 v2 语法变化；脚本先 'gpioset --version' | 按 Linux pinmux/设备树/工具数据手册确认默认功能/上下拉后使用 |
| CAN 设备 | can0（SocketCAN）；'ip link set can0 up type can bitrate 500000' | 需要 CAN 控制器驱动/overlay（如 MCP2515 SPI HAT）；总线两端 120Ω 终端电阻；'candump can0' 验证 | 按 Linux pinmux/设备树/工具数据手册确认默认功能/上下拉后使用 |
| PWM/定时器资源（Linux pinmux/设备树/工具） | ARM64/ARM32/RISC-V Linux 单板机（统一 libgpiod/设备树生态） 的定时器/PWM 通道 | 按数据手册核对定时器通道与引脚复用；计算频率/分辨率/占空比；注意库/RTOS/系统节拍占用定时器；先 GPIO 翻转验证时基 | 按 Linux pinmux/设备树/工具数据手册确认默认功能/上下拉后使用 |
| 串口/总线默认引脚（Linux pinmux/设备树/工具） | UART TX=UART TX、RX=UART RX；I2C SDA=I2C1（/dev/i2c-1）、SCL=I2C1（/dev/i2c-1）；SPI MOSI=SPI0 MOSI、SCK=SPI0 SCLK | 默认引脚仅作起点；实际复用/重映射需按数据手册/设备树核对；3.3V TTL 电平、I2C 4.7kΩ 上拉、SPI 片选上拉与共地 | 按 Linux pinmux/设备树/工具数据手册确认默认功能/上下拉后使用 |

## 命令 / 代码片段

```bash
# Linux pinmux/设备树/工具 引脚与总线排查片段
gpiodetect
gpioinfo | head -40
i2cdetect -y 1 2>/dev/null || true
ls /dev/spidev* /dev/i2c-* 2>/dev/null || true
cat /proc/device-tree/model 2>/dev/null || true
# 备注：GPIO 2 (I2C1 SDA)；修改 /boot/firmware/config.txt 或设备树 overlay 后需重启
```

## 使用与核验建议

阅读顺序建议：先看 12 个核心要点建立 Linux pinmux/设备树/工具「GPIO 2 (I2C1 SDA)」边界，再查对照表定位引脚/寄存器/命令，最后按命令片段在 Raspberry Pi 4B/5 上小步验证并记录版本与日期。

## 易错点与边界条件

- 易错点：3.3V 逻辑；上拉 4.7kΩ；`gpioinfo` 查看 line 占用；libgpiod v2 用 `gpioset` 注意参数格式。
- 边界条件：默认保留给 HAT 识别；不要随便占用；若确认无 HAT 需在 config.txt 禁用自动探测。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 Linux pinmux/设备树/工具对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 RK3568/RK3566/RK3588 迁到全志 H3/H6/A64/D1 时：先核对目标平台 Pin Definitions/设备树中与「GPIO 2 (I2C1 SDA)」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「GPIO 2 (I2C1 SDA)」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：引脚映射 / r01-linux-tools-pinout-003](./r01-linux-tools-pinout-003.md)

---

**上一篇**：[Linux pinmux/设备树/工具外设/寄存器速查表：SPI（Orange Pi (All](./r01-linux-tools-periph-008.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[Linux pinmux/设备树/工具引脚映射速查表：ADC / IIO（Radxa Rock](./r01-linux-tools-pinout-002.md)
