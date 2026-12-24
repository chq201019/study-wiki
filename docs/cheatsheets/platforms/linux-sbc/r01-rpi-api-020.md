---
title: "树莓派 3/4/5/Zero API 对照速查表：ADC/IIO 读取（Raspberry Pi Zero W）"
description: "树莓派 3/4/5/Zero API 对照速查表：ADC/IIO 读取；适用 Raspberry Pi Zero W 与 Raspberry Pi OS Bookworm/Trixie 64-bit / kernel 6.6/6.12；libgpiod v2.x / gpiozero。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/API 对照"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "API 对照"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "树莓派 3/4/5/Zero / Raspberry Pi Zero W / Raspberry Pi OS Bookworm/Trixie 64-bit / kernel 6.6/6.12；libgpiod v2.x / gpiozero"
sources:
  - "Raspberry Pi Documentation: GPIO, Device Trees, config.txt（raspberrypi.com/documentation, 2026-12 核验）"
  - "BCM2711 ARM Peripherals Datasheet / BCM2712 & RP1 Documentation"
  - "Raspberry Pi OS Bookworm/Trixie Release Notes & Linux kernel 6.6/6.12 pinctrl docs"
  - "树莓派 3/4/5/Zero 官方 SDK API 参考与例程（2026-12 核验）"
---

# 树莓派 3/4/5/Zero API 对照速查表：ADC/IIO 读取（Raspberry Pi Zero W）

> **适用型号/版本**：树莓派 3/4/5/Zero（代表型号：Raspberry Pi Zero W）｜ **SDK/工具链**：Raspberry Pi OS Bookworm/Trixie 64-bit / kernel 6.6/6.12；libgpiod v2.x / gpiozero ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：Raspberry Pi Zero W（树莓派 3/4/5/Zero）
- 芯片/内核：BCM2837 (A53) / BCM2711 (A72) / BCM2712 (A76) + RP1（Pi 5）
- 存储/SDK 版本：512 MB–8 GB LPDDR；启动介质 microSD / USB / NVMe（Pi 5）；Raspberry Pi OS Bookworm/Trixie 64-bit / kernel 6.6/6.12；libgpiod v2.x / gpiozero
- 文档版本：Raspberry Pi Documentation: GPIO, Device Trees, config.txt（raspberrypi.com/documentation, 2026-12 核验）
- 表型/平台组：API 对照（linux-sbc）
- 核验日期：2026-12-16

## 12 个核心要点

1. **ADC/IIO 读取**：Shell 工具：`cat /sys/bus/iio/devices/iio:device0/in_voltage0_raw；cat .../in_voltage_scale`；C/Python 库：`Python: pyiio/直接读 sysfs；C: libiio iio_buffer；外接 ADS1115 走 I2C`；差异/注意：电压 = raw*scale；BBB ADC 最大 1.8V；驱动 probe 后才有 iio 设备；量程/分压。
2. **设备树 overlay（config.txt vs dtc）** — Shell 工具写法：Pi: /boot/firmware/config.txt 中 dtoverlay=...；手动编译 dtc/fdtoverlay；C/Python 库写法：RK/Allwinner: extlinux.conf/dts/dtb 或 uEnv.txt；设备树源在 SDK；迁移边界：不同平台引导配置路径不同；备份原文件；修改后重启 dmesg 验证；注意初始化顺序/时钟与错误返回。
3. **SPI（shell）**：Shell 工具 → spidev_test -D /dev/spidev0.0 -v -s 1000000；ls /dev/spidev*；C/Python 库 → C: open /dev/spidev0.0 + ioctl SPI_IOC_WR_MODE/SPI_IOC_MESSAGE；Python spidev.SpiDev(0,0)；关键差异：设备树启 spidev；模式/速率/位宽；CS 数量；回环测试 MOSI-MISO；权限 spi 组；封装时保留统一错误码与超时。
4. **UART/串口（termios vs pyserial）**：Shell 工具：`Shell: stty -F /dev/ttyS0 115200 raw -echo；C: termios/cfsetispeed；Python: serial.Serial('/dev/ttyS0', 115200)`；C/Python 库：`console 占用需释放；/dev/serial0 软链接；3.3V TTL`；差异/注意：波特率/TX-RX 交叉/GND；权限 dialout；minicom/picocom 交互。
5. **串口调试** — Shell 工具写法：minicom -D /dev/ttyUSB0 -b 115200；picocom -b 115200 /dev/ttyUSB0；C/Python 库写法：screen /dev/ttyUSB0 115200；stty；Python pyserial；迁移边界：权限 dialout；console 占用；3.3V TTL vs RS232；TX/RX 交叉 + GND；退出快捷键；注意初始化顺序/时钟与错误返回。
6. **内核模块**：Shell 工具 → make -C /lib/modules/\$(uname -r)/build M=\$PWD modules；sudo insmod app.ko；dmesg | tail；C/Python 库 → 内核树内驱动：Kconfig/Makefile + dt compatible；modprobe 依赖/别名；关键差异：内核头文件/版本匹配；MODULE_LICENSE；probe 错误看 dmesg；安全启动签名；封装时保留统一错误码与超时。
7. **SPI 传输（spidev_test vs spidev 库）**：Shell 工具：`Shell: spidev_test -D /dev/spidev0.0 -s 1000000 -v；C: ioctl SPI_IOC_MESSAGE；Python: spidev.SpiDev(0,0)`；C/Python 库：`设备树 spidev 节点/overlay；max_speed_hz/mode/bits_per_word`；差异/注意：节点不存在先查 overlay；全双工收发全 0/FF 查模式/CS/接线/电平。
8. **设备树 overlay（config.txt）** — Shell 工具写法：Pi: `dtoverlay=pwm,pin=12,func=4` 写入 /boot/firmware/config.txt；reboot；C/Python 库写法：其他平台: extlinux.conf / uEnv / dtb 覆盖；configfs overlay；dtc 编译；迁移边界：Pi 4/5/旧系统路径差异；overlay 参数查文档；修改前备份；dmesg 验证；注意初始化顺序/时钟与错误返回。
9. **I2C 读写（i2ctransfer vs smbus2）**：Shell 工具 → Shell: i2ctransfer -y 1 w1@0x3c 0x00 r2；C: ioctl I2C_RDWR；Python: smbus2.SMBus(1).read_i2c_block_data；C/Python 库 → 旧 i2cget/i2cset：受 SMBus 32 字节/寄存器命令限制；关键差异：组合写读用 i2ctransfer/ioctl；地址 7-bit；上拉/电平；错误 EIO 排查；封装时保留统一错误码与超时。
10. **交叉编译**：Shell 工具：`aarch64-linux-gnu-gcc -O2 app.c -o app；arm-linux-gnueabihf-gcc（32-bit armhf）；riscv64-linux-gnu-gcc（D1）`；C/Python 库：`CMake toolchain 文件；容器/sysroot；Python 纯脚本可直接运行`；差异/注意：架构/libc 匹配；依赖库拷贝/sysroot；内核模块需目标内核头文件。
11. **PWM（sysfs）** — Shell 工具写法：echo 0 > /sys/class/pwm/pwmchip0/export；echo 1000000 > .../period；echo 500000 > .../duty_cycle；echo 1 > .../enable；C/Python 库写法：C/Python: 读写 sysfs 属性；新内核 PWM cdev ioctl/字符设备（按版本）；迁移边界：period/duty 单位 ns；通道需先 export；overlay/pinctrl 使能；不同 SoC PWM 映射；注意初始化顺序/时钟与错误返回。
12. **I2C（shell）**：Shell 工具 → i2cdetect -y 1；i2cget -y 1 0x3c 0x00；i2cset -y 1 0x3c 0x00 0xae；i2ctransfer -y 1 w1@0x3c 0x00 r2；C/Python 库 → C: open /dev/i2c-1 + ioctl(I2C_SLAVE)/I2C_RDWR；Python smbus2.SMBus(1)/i2c_msg；关键差异：i2c-tools SMBus 限制（如 32 字节）；使用 i2ctransfer/ioctl 组合读写；上拉与地址；权限 i2c 组；封装时保留统一错误码与超时。

## 对照表

| 功能 | API A（Shell 工具） | API B（C/Python 库） | 差异/注意 |
| --- | --- | --- | --- |
| ADC/IIO 读取 | cat /sys/bus/iio/devices/iio:device0/in_voltage0_raw；cat .../in_voltage_scale | Python: pyiio/直接读 sysfs；C: libiio iio_buffer；外接 ADS1115 走 I2C | 电压 = raw*scale；BBB ADC 最大 1.8V；驱动 probe 后才有 iio 设备；量程/分压 |
| 设备树 overlay（config.txt vs dtc） | Pi: /boot/firmware/config.txt 中 dtoverlay=...；手动编译 dtc/fdtoverlay | RK/Allwinner: extlinux.conf/dts/dtb 或 uEnv.txt；设备树源在 SDK | 不同平台引导配置路径不同；备份原文件；修改后重启 dmesg 验证 |
| SPI（shell） | spidev_test -D /dev/spidev0.0 -v -s 1000000；ls /dev/spidev* | C: open /dev/spidev0.0 + ioctl SPI_IOC_WR_MODE/SPI_IOC_MESSAGE；Python spidev.SpiDev(0,0) | 设备树启 spidev；模式/速率/位宽；CS 数量；回环测试 MOSI-MISO；权限 spi 组 |
| UART/串口（termios vs pyserial） | Shell: stty -F /dev/ttyS0 115200 raw -echo；C: termios/cfsetispeed；Python: serial.Serial('/dev/ttyS0', 115200) | console 占用需释放；/dev/serial0 软链接；3.3V TTL | 波特率/TX-RX 交叉/GND；权限 dialout；minicom/picocom 交互 |
| 串口调试 | minicom -D /dev/ttyUSB0 -b 115200；picocom -b 115200 /dev/ttyUSB0 | screen /dev/ttyUSB0 115200；stty；Python pyserial | 权限 dialout；console 占用；3.3V TTL vs RS232；TX/RX 交叉 + GND；退出快捷键 |
| 内核模块 | make -C /lib/modules/\$(uname -r)/build M=\$PWD modules；sudo insmod app.ko；dmesg \| tail | 内核树内驱动：Kconfig/Makefile + dt compatible；modprobe 依赖/别名 | 内核头文件/版本匹配；MODULE_LICENSE；probe 错误看 dmesg；安全启动签名 |

## 命令 / 代码片段

```bash
# 树莓派 3/4/5/Zero 引脚与总线排查片段
gpiodetect
gpioinfo | head -40
i2cdetect -y 1 2>/dev/null || true
ls /dev/spidev* /dev/i2c-* 2>/dev/null || true
cat /proc/device-tree/model 2>/dev/null || true
# 备注：ADC/IIO 读取；修改 /boot/firmware/config.txt 或设备树 overlay 后需重启
```

## 使用与核验建议

把本表当作树莓派 3/4/5/Zero 的「ADC/IIO 读取」检查单：硬件上先查 Raspberry Pi Zero W 的引脚复用/电平与去耦，软件上再核对时钟、初始化顺序与错误处理，最后用逻辑分析仪或示波器复测。

## 易错点与边界条件

- 易错点：电压 = raw*scale；BBB ADC 最大 1.8V；驱动 probe 后才有 iio 设备；量程/分压。
- 边界条件：不同平台引导配置路径不同；备份原文件；修改后重启 dmesg 验证。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以树莓派 3/4/5/Zero 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 RK3568/RK3566/RK3588 迁到全志 H3/H6/A64/D1 时：先核对目标平台 Pin Definitions/设备树中与「ADC/IIO 读取」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「ADC/IIO 读取」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：API 对照 / r01-rpi-api-010](./r01-rpi-api-010.md)

---

**上一篇**：[树莓派 3/4/5/Zero API 对照速查表：SPI 传输（spidev_test vs s](./r01-rpi-api-019.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[树莓派 3/4/5/Zero 错误码速查表：i2c transfer failed: Remot](./r01-rpi-error-001.md)
