---
title: "树莓派 3/4/5/Zero API 对照速查表：固件/启动配置（Raspberry Pi 5 (4/8GB)）"
description: "树莓派 3/4/5/Zero API 对照速查表：固件/启动配置；适用 Raspberry Pi 5 (4/8GB) 与 Raspberry Pi OS Bookworm/Trixie 64-bit / kernel 6.6/6.12；libgpiod v2.x / gpiozero。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/API 对照"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "API 对照"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "树莓派 3/4/5/Zero / Raspberry Pi 5 (4/8GB) / Raspberry Pi OS Bookworm/Trixie 64-bit / kernel 6.6/6.12；libgpiod v2.x / gpiozero"
sources:
  - "Raspberry Pi Documentation: GPIO, Device Trees, config.txt（raspberrypi.com/documentation, 2026-12 核验）"
  - "BCM2711 ARM Peripherals Datasheet / BCM2712 & RP1 Documentation"
  - "Raspberry Pi OS Bookworm/Trixie Release Notes & Linux kernel 6.6/6.12 pinctrl docs"
  - "树莓派 3/4/5/Zero 官方 SDK API 参考与例程（2026-12 核验）"
---

# 树莓派 3/4/5/Zero API 对照速查表：固件/启动配置（Raspberry Pi 5 (4/8GB)）

> **适用型号/版本**：树莓派 3/4/5/Zero（代表型号：Raspberry Pi 5 (4/8GB)）｜ **SDK/工具链**：Raspberry Pi OS Bookworm/Trixie 64-bit / kernel 6.6/6.12；libgpiod v2.x / gpiozero ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：Raspberry Pi 5 (4/8GB)（树莓派 3/4/5/Zero）
- 芯片/内核：BCM2837 (A53) / BCM2711 (A72) / BCM2712 (A76) + RP1（Pi 5）
- 存储/SDK 版本：512 MB–8 GB LPDDR；启动介质 microSD / USB / NVMe（Pi 5）；Raspberry Pi OS Bookworm/Trixie 64-bit / kernel 6.6/6.12；libgpiod v2.x / gpiozero
- 文档版本：Raspberry Pi Documentation: GPIO, Device Trees, config.txt（raspberrypi.com/documentation, 2026-12 核验）
- 表型/平台组：API 对照（linux-sbc）
- 核验日期：2026-12-16

## 12 个核心要点

1. **固件/启动配置**：Shell 工具：`vcgencmd get_throttled；rpi-eeprom-update；/boot/firmware/config.txt`；C/Python 库：`RK: extlinux.conf/rkdeveloptool/linker；Allwinner: sunxi-fel/SPL；Jetson: jetson-io/flash.sh`；差异/注意：备份原引导/镜像；错 dtb/固件可能无法启动；串口 console 救砖；电源/散热。
2. **UART/串口（termios vs pyserial）** — Shell 工具写法：Shell: stty -F /dev/ttyS0 115200 raw -echo；C: termios/cfsetispeed；Python: serial.Serial('/dev/ttyS0', 115200)；C/Python 库写法：console 占用需释放；/dev/serial0 软链接；3.3V TTL；迁移边界：波特率/TX-RX 交叉/GND；权限 dialout；minicom/picocom 交互；注意初始化顺序/时钟与错误返回。
3. **CAN（shell）**：Shell 工具 → ip link set can0 up type can bitrate 500000；candump can0；cansend can0 123#1122；C/Python 库 → C: socket(PF_CAN, SOCK_RAW, CAN_RAW) + bind + struct can_frame；Python python-can；关键差异：需 can-utils；CAN 控制器/overlay；120Ω 终端；bus-off；权限/网络命名空间；封装时保留统一错误码与超时。
4. **SPI（shell）**：Shell 工具：`spidev_test -D /dev/spidev0.0 -v -s 1000000；ls /dev/spidev*`；C/Python 库：`C: open /dev/spidev0.0 + ioctl SPI_IOC_WR_MODE/SPI_IOC_MESSAGE；Python spidev.SpiDev(0,0)`；差异/注意：设备树启 spidev；模式/速率/位宽；CS 数量；回环测试 MOSI-MISO；权限 spi 组。
5. **I2C（shell）** — Shell 工具写法：i2cdetect -y 1；i2cget -y 1 0x3c 0x00；i2cset -y 1 0x3c 0x00 0xae；i2ctransfer -y 1 w1@0x3c 0x00 r2；C/Python 库写法：C: open /dev/i2c-1 + ioctl(I2C_SLAVE)/I2C_RDWR；Python smbus2.SMBus(1)/i2c_msg；迁移边界：i2c-tools SMBus 限制（如 32 字节）；使用 i2ctransfer/ioctl 组合读写；上拉与地址；权限 i2c 组；注意初始化顺序/时钟与错误返回。
6. **I2C 读写（i2ctransfer vs smbus2）**：Shell 工具 → Shell: i2ctransfer -y 1 w1@0x3c 0x00 r2；C: ioctl I2C_RDWR；Python: smbus2.SMBus(1).read_i2c_block_data；C/Python 库 → 旧 i2cget/i2cset：受 SMBus 32 字节/寄存器命令限制；关键差异：组合写读用 i2ctransfer/ioctl；地址 7-bit；上拉/电平；错误 EIO 排查；封装时保留统一错误码与超时。
7. **ADC/IIO 读取**：Shell 工具：`cat /sys/bus/iio/devices/iio:device0/in_voltage0_raw；cat .../in_voltage_scale`；C/Python 库：`Python: pyiio/直接读 sysfs；C: libiio iio_buffer；外接 ADS1115 走 I2C`；差异/注意：电压 = raw*scale；BBB ADC 最大 1.8V；驱动 probe 后才有 iio 设备；量程/分压。
8. **GPIO 中断/事件（libgpiod）** — Shell 工具写法：Shell: gpiomon -c gpiochip0 17；Python: gpiozero Button(17).when_pressed；C: libgpiod edge request；C/Python 库写法：sysfs: /sys/class/gpio/gpioN/edge + poll（旧，已弃用）；迁移边界：Linux 非硬实时；libgpiod v2 请求/事件 API；去抖与回调线程；用户组权限；注意初始化顺序/时钟与错误返回。
9. **GPIO 引脚/功能查询**：Shell 工具 → gpioinfo；pinctrl（若安装）；cat /proc/device-tree/...；C/Python 库 → sysfs（旧）；设备树节点查看；厂商工具（raspi-gpio 旧/beaglebone config-pin）；关键差异：不同 SoC 工具/命名不同；复用功能需设备树/pinctrl 配置；引脚冲突先查占用；封装时保留统一错误码与超时。
10. **串口调试**：Shell 工具：`minicom -D /dev/ttyUSB0 -b 115200；picocom -b 115200 /dev/ttyUSB0`；C/Python 库：`screen /dev/ttyUSB0 115200；stty；Python pyserial`；差异/注意：权限 dialout；console 占用；3.3V TTL vs RS232；TX/RX 交叉 + GND；退出快捷键。
11. **用户/权限管理** — Shell 工具写法：usermod -aG gpio,i2c,spi,dialout,video,render \$USER；newgrp gpio；C/Python 库写法：udev 规则 /etc/udev/rules.d/99-mydev.rules；sudo 最小权限；迁移边界：组变更需重新登录；root 运行服务有风险；udev 触发/权限需 reload/reboot；注意初始化顺序/时钟与错误返回。
12. **本机编译/打包**：Shell 工具 → gcc -O2 app.c -o app；cmake -B build && cmake --build build；scp app user@host:~/；C/Python 库 → 交叉工具链/静态链接；容器 arm64v8/debian；qemu-user chroot；关键差异：目标架构/libc；动态库依赖用 ldd 查；权限/执行位；systemd 启动路径；封装时保留统一错误码与超时。

## 对照表

| 功能 | API A（Shell 工具） | API B（C/Python 库） | 差异/注意 |
| --- | --- | --- | --- |
| 固件/启动配置 | vcgencmd get_throttled；rpi-eeprom-update；/boot/firmware/config.txt | RK: extlinux.conf/rkdeveloptool/linker；Allwinner: sunxi-fel/SPL；Jetson: jetson-io/flash.sh | 备份原引导/镜像；错 dtb/固件可能无法启动；串口 console 救砖；电源/散热 |
| UART/串口（termios vs pyserial） | Shell: stty -F /dev/ttyS0 115200 raw -echo；C: termios/cfsetispeed；Python: serial.Serial('/dev/ttyS0', 115200) | console 占用需释放；/dev/serial0 软链接；3.3V TTL | 波特率/TX-RX 交叉/GND；权限 dialout；minicom/picocom 交互 |
| CAN（shell） | ip link set can0 up type can bitrate 500000；candump can0；cansend can0 123#1122 | C: socket(PF_CAN, SOCK_RAW, CAN_RAW) + bind + struct can_frame；Python python-can | 需 can-utils；CAN 控制器/overlay；120Ω 终端；bus-off；权限/网络命名空间 |
| SPI（shell） | spidev_test -D /dev/spidev0.0 -v -s 1000000；ls /dev/spidev* | C: open /dev/spidev0.0 + ioctl SPI_IOC_WR_MODE/SPI_IOC_MESSAGE；Python spidev.SpiDev(0,0) | 设备树启 spidev；模式/速率/位宽；CS 数量；回环测试 MOSI-MISO；权限 spi 组 |
| I2C（shell） | i2cdetect -y 1；i2cget -y 1 0x3c 0x00；i2cset -y 1 0x3c 0x00 0xae；i2ctransfer -y 1 w1@0x3c 0x00 r2 | C: open /dev/i2c-1 + ioctl(I2C_SLAVE)/I2C_RDWR；Python smbus2.SMBus(1)/i2c_msg | i2c-tools SMBus 限制（如 32 字节）；使用 i2ctransfer/ioctl 组合读写；上拉与地址；权限 i2c 组 |
| I2C 读写（i2ctransfer vs smbus2） | Shell: i2ctransfer -y 1 w1@0x3c 0x00 r2；C: ioctl I2C_RDWR；Python: smbus2.SMBus(1).read_i2c_block_data | 旧 i2cget/i2cset：受 SMBus 32 字节/寄存器命令限制 | 组合写读用 i2ctransfer/ioctl；地址 7-bit；上拉/电平；错误 EIO 排查 |

## 命令 / 代码片段

```bash
# 树莓派 3/4/5/Zero 引脚与总线排查片段
gpiodetect
gpioinfo | head -40
i2cdetect -y 1 2>/dev/null || true
ls /dev/spidev* /dev/i2c-* 2>/dev/null || true
cat /proc/device-tree/model 2>/dev/null || true
# 备注：固件/启动配置；修改 /boot/firmware/config.txt 或设备树 overlay 后需重启
```

## 使用与核验建议

把本表与相邻的引脚映射/外设/错误码表配合使用：树莓派 3/4/5/Zero 的「固件/启动配置」往往牵涉时钟、复用与电平三处约束，Raspberry Pi 5 (4/8GB) 上板前请逐项核对并保存测量截图/日志摘要。

## 易错点与边界条件

- 易错点：备份原引导/镜像；错 dtb/固件可能无法启动；串口 console 救砖；电源/散热。
- 边界条件：波特率/TX-RX 交叉/GND；权限 dialout；minicom/picocom 交互。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以树莓派 3/4/5/Zero 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 迁到 Linux pinmux/设备树/工具时：先核对目标平台 Pin Definitions/设备树中与「固件/启动配置」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「固件/启动配置」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：API 对照 / r01-rpi-api-006](./r01-rpi-api-006.md)

---

**上一篇**：[树莓派 3/4/5/Zero API 对照速查表：CAN（shell）（Raspberry Pi](./r01-rpi-api-017.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[树莓派 3/4/5/Zero API 对照速查表：SPI 传输（spidev_test vs s](./r01-rpi-api-019.md)
