---
title: "树莓派 3/4/5/Zero API 对照速查表：SPI 传输（spidev_test vs spidev 库）（Raspberry Pi Zero 2 W）"
description: "树莓派 3/4/5/Zero API 对照速查表：SPI 传输（spidev_test vs spidev 库）；适用 Raspberry Pi Zero 2 W 与 Raspberry Pi OS Bookworm/Trixie 64-bit / kernel 6.6/6.12；libgpiod v2.x / gpiozero。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/API 对照"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "API 对照"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "树莓派 3/4/5/Zero / Raspberry Pi Zero 2 W / Raspberry Pi OS Bookworm/Trixie 64-bit / kernel 6.6/6.12；libgpiod v2.x / gpiozero"
sources:
  - "Raspberry Pi Documentation: GPIO, Device Trees, config.txt（raspberrypi.com/documentation, 2026-12 核验）"
  - "BCM2711 ARM Peripherals Datasheet / BCM2712 & RP1 Documentation"
  - "Raspberry Pi OS Bookworm/Trixie Release Notes & Linux kernel 6.6/6.12 pinctrl docs"
  - "树莓派 3/4/5/Zero 官方 SDK API 参考与例程（2026-12 核验）"
---

# 树莓派 3/4/5/Zero API 对照速查表：SPI 传输（spidev_test vs spidev 库）（Raspberry Pi Zero 2 W）

> **适用型号/版本**：树莓派 3/4/5/Zero（代表型号：Raspberry Pi Zero 2 W）｜ **SDK/工具链**：Raspberry Pi OS Bookworm/Trixie 64-bit / kernel 6.6/6.12；libgpiod v2.x / gpiozero ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：Raspberry Pi Zero 2 W（树莓派 3/4/5/Zero）
- 芯片/内核：BCM2837 (A53) / BCM2711 (A72) / BCM2712 (A76) + RP1（Pi 5）
- 存储/SDK 版本：512 MB–8 GB LPDDR；启动介质 microSD / USB / NVMe（Pi 5）；Raspberry Pi OS Bookworm/Trixie 64-bit / kernel 6.6/6.12；libgpiod v2.x / gpiozero
- 文档版本：Raspberry Pi Documentation: GPIO, Device Trees, config.txt（raspberrypi.com/documentation, 2026-12 核验）
- 表型/平台组：API 对照（linux-sbc）
- 核验日期：2026-12-16

## 12 个核心要点

1. **SPI 传输（spidev_test vs spidev 库）**：Shell 工具：`Shell: spidev_test -D /dev/spidev0.0 -s 1000000 -v；C: ioctl SPI_IOC_MESSAGE；Python: spidev.SpiDev(0,0)`；C/Python 库：`设备树 spidev 节点/overlay；max_speed_hz/mode/bits_per_word`；差异/注意：节点不存在先查 overlay；全双工收发全 0/FF 查模式/CS/接线/电平。
2. **GPIO 中断/事件（libgpiod）** — Shell 工具写法：Shell: gpiomon -c gpiochip0 17；Python: gpiozero Button(17).when_pressed；C: libgpiod edge request；C/Python 库写法：sysfs: /sys/class/gpio/gpioN/edge + poll（旧，已弃用）；迁移边界：Linux 非硬实时；libgpiod v2 请求/事件 API；去抖与回调线程；用户组权限；注意初始化顺序/时钟与错误返回。
3. **串口调试**：Shell 工具 → minicom -D /dev/ttyUSB0 -b 115200；picocom -b 115200 /dev/ttyUSB0；C/Python 库 → screen /dev/ttyUSB0 115200；stty；Python pyserial；关键差异：权限 dialout；console 占用；3.3V TTL vs RS232；TX/RX 交叉 + GND；退出快捷键；封装时保留统一错误码与超时。
4. **I2C 读写（i2ctransfer vs smbus2）**：Shell 工具：`Shell: i2ctransfer -y 1 w1@0x3c 0x00 r2；C: ioctl I2C_RDWR；Python: smbus2.SMBus(1).read_i2c_block_data()`；C/Python 库：`旧 i2cget/i2cset：受 SMBus 32 字节/寄存器命令限制`；差异/注意：组合写读用 i2ctransfer/ioctl；地址 7-bit；上拉/电平；错误 EIO 排查。
5. **UART/串口（termios vs pyserial）** — Shell 工具写法：Shell: stty -F /dev/ttyS0 115200 raw -echo；C: termios/cfsetispeed；Python: serial.Serial('/dev/ttyS0', 115200)；C/Python 库写法：console 占用需释放；/dev/serial0 软链接；3.3V TTL；迁移边界：波特率/TX-RX 交叉/GND；权限 dialout；minicom/picocom 交互；注意初始化顺序/时钟与错误返回。
6. **树莓派/板卡信息**：Shell 工具 → vcgencmd measure_temp/measure_volts/get_throttled；cat /proc/device-tree/model；C/Python 库 → 其他板卡: cat /sys/class/thermal/thermal_zone0/temp；lscpu；dmesg；关键差异：vcgencmd 仅 Pi；温度单位 m°C；供电不足/过热会 throttle；型号/设备树核对；封装时保留统一错误码与超时。
7. **GPIO 输入/中断**：Shell 工具：`shell: gpioget -c gpiochip0 17 / gpiomon -c gpiochip0 17`；C/Python 库：`Python: gpiozero Button(17).when_pressed / libgpiod edge events；sysfs（旧）`；差异/注意：Linux 非硬实时，事件延迟/去抖需考虑；libgpiod v2 监视器/事件；sysfs 已弃用。
8. **GPIO 输出（shell/libgpiod）** — Shell 工具写法：libgpiod v2: gpioset -c gpiochip0 17=1 / v1: gpioset gpiochip0 17=1；C/Python 库写法：斜杠: Python gpiozero LED(17).on / C libgpiod gpiod_line_request_set_value；迁移边界：先 gpiodetect/gpioinfo 确认 chip/line；版本语法/API 差异；引脚可能被占用；权限组；注意初始化顺序/时钟与错误返回。
9. **SPI（shell）**：Shell 工具 → spidev_test -D /dev/spidev0.0 -v -s 1000000；ls /dev/spidev*；C/Python 库 → C: open /dev/spidev0.0 + ioctl SPI_IOC_WR_MODE/SPI_IOC_MESSAGE；Python spidev.SpiDev(0,0)；关键差异：设备树启 spidev；模式/速率/位宽；CS 数量；回环测试 MOSI-MISO；权限 spi 组；封装时保留统一错误码与超时。
10. **PWM 配置（sysfs vs 库）**：Shell 工具：`Shell: /sys/class/pwm/pwmchip0；Python: 读写 sysfs；C: sysfs/新 pwm cdev`；C/Python 库：`设备树 overlay（如 dtoverlay=pwm-2chan）；Pi 5 RP1 差异`；差异/注意：period/duty_cycle 单位 ns；export/enable；不同内核/板卡 PWM 映射不同。
11. **固件/启动配置** — Shell 工具写法：vcgencmd get_throttled；rpi-eeprom-update；/boot/firmware/config.txt；C/Python 库写法：RK: extlinux.conf/rkdeveloptool/linker；Allwinner: sunxi-fel/SPL；Jetson: jetson-io/flash.sh；迁移边界：备份原引导/镜像；错 dtb/固件可能无法启动；串口 console 救砖；电源/散热；注意初始化顺序/时钟与错误返回。
12. **交叉编译**：Shell 工具 → aarch64-linux-gnu-gcc -O2 app.c -o app；arm-linux-gnueabihf-gcc（32-bit armhf）；riscv64-linux-gnu-gcc（D1）；C/Python 库 → CMake toolchain 文件；容器/sysroot；Python 纯脚本可直接运行；关键差异：架构/libc 匹配；依赖库拷贝/sysroot；内核模块需目标内核头文件；封装时保留统一错误码与超时。

## 对照表

| 功能 | API A（Shell 工具） | API B（C/Python 库） | 差异/注意 |
| --- | --- | --- | --- |
| SPI 传输（spidev_test vs spidev 库） | Shell: spidev_test -D /dev/spidev0.0 -s 1000000 -v；C: ioctl SPI_IOC_MESSAGE；Python: spidev.SpiDev(0,0) | 设备树 spidev 节点/overlay；max_speed_hz/mode/bits_per_word | 节点不存在先查 overlay；全双工收发全 0/FF 查模式/CS/接线/电平 |
| GPIO 中断/事件（libgpiod） | Shell: gpiomon -c gpiochip0 17；Python: gpiozero Button(17).when_pressed；C: libgpiod edge request | sysfs: /sys/class/gpio/gpioN/edge + poll（旧，已弃用） | Linux 非硬实时；libgpiod v2 请求/事件 API；去抖与回调线程；用户组权限 |
| 串口调试 | minicom -D /dev/ttyUSB0 -b 115200；picocom -b 115200 /dev/ttyUSB0 | screen /dev/ttyUSB0 115200；stty；Python pyserial | 权限 dialout；console 占用；3.3V TTL vs RS232；TX/RX 交叉 + GND；退出快捷键 |
| I2C 读写（i2ctransfer vs smbus2） | Shell: i2ctransfer -y 1 w1@0x3c 0x00 r2；C: ioctl I2C_RDWR；Python: smbus2.SMBus(1).read_i2c_block_data | 旧 i2cget/i2cset：受 SMBus 32 字节/寄存器命令限制 | 组合写读用 i2ctransfer/ioctl；地址 7-bit；上拉/电平；错误 EIO 排查 |
| UART/串口（termios vs pyserial） | Shell: stty -F /dev/ttyS0 115200 raw -echo；C: termios/cfsetispeed；Python: serial.Serial('/dev/ttyS0', 115200) | console 占用需释放；/dev/serial0 软链接；3.3V TTL | 波特率/TX-RX 交叉/GND；权限 dialout；minicom/picocom 交互 |
| 树莓派/板卡信息 | vcgencmd measure_temp/measure_volts/get_throttled；cat /proc/device-tree/model | 其他板卡: cat /sys/class/thermal/thermal_zone0/temp；lscpu；dmesg | vcgencmd 仅 Pi；温度单位 m°C；供电不足/过热会 throttle；型号/设备树核对 |

## 命令 / 代码片段

```bash
# 树莓派 3/4/5/Zero 引脚与总线排查片段
gpiodetect
gpioinfo | head -40
i2cdetect -y 1 2>/dev/null || true
ls /dev/spidev* /dev/i2c-* 2>/dev/null || true
cat /proc/device-tree/model 2>/dev/null || true
# 备注：SPI 传输（spidev_test vs spidev 库）；修改 /boot/firmware/config.txt 或设备树 overlay 后需重启
```

## 使用与核验建议

本表用于树莓派 3/4/5/Zero 的「SPI 传输（spidev_test vs spidev 库）」核对：先确认供电/共地与 Raspberry Pi Zero 2 W 的默认引脚状态，再按 12 个要点逐项打勾；每改一项只引入一个变量并记录测量结果。

## 易错点与边界条件

- 易错点：节点不存在先查 overlay；全双工收发全 0/FF 查模式/CS/接线/电平。
- 边界条件：Linux 非硬实时；libgpiod v2 请求/事件 API；去抖与回调线程；用户组权限。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以树莓派 3/4/5/Zero 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从树莓派 3/4/5/Zero 迁到 RK3568/RK3566/RK3588 时：先核对目标平台 Pin Definitions/设备树中与「SPI 传输（spidev_test vs spidev 库）」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「SPI 传输（spidev_test vs spidev 库）」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

## 来源与口径

- Raspberry Pi Documentation: GPIO, Device Trees, config.txt（raspberrypi.com/documentation, 2026-12 核验）
- BCM2711 ARM Peripherals Datasheet / BCM2712 & RP1 Documentation
- Raspberry Pi OS Bookworm/Trixie Release Notes & Linux kernel 6.6/6.12 pinctrl docs
- 树莓派 3/4/5/Zero 官方 SDK API 参考与例程（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：API 对照 / r01-rpi-api-008](./r01-rpi-api-008.md)

---

**上一篇**：[树莓派 3/4/5/Zero API 对照速查表：固件/启动配置（Raspberry Pi 5](./r01-rpi-api-018.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[树莓派 3/4/5/Zero API 对照速查表：ADC/IIO 读取（Raspberry Pi](./r01-rpi-api-020.md)
