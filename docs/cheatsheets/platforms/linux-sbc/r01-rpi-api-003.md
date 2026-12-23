---
title: "树莓派 3/4/5/Zero API 对照速查表：UART（shell）（Raspberry Pi 5 (4/8GB)）"
description: "树莓派 3/4/5/Zero API 对照速查表：UART（shell）；适用 Raspberry Pi 5 (4/8GB) 与 Raspberry Pi OS Bookworm/Trixie 64-bit / kernel 6.6/6.12；libgpiod v2.x / gpiozero。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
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

# 树莓派 3/4/5/Zero API 对照速查表：UART（shell）（Raspberry Pi 5 (4/8GB)）

> **适用型号/版本**：树莓派 3/4/5/Zero（代表型号：Raspberry Pi 5 (4/8GB)）｜ **SDK/工具链**：Raspberry Pi OS Bookworm/Trixie 64-bit / kernel 6.6/6.12；libgpiod v2.x / gpiozero ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：Raspberry Pi 5 (4/8GB)（树莓派 3/4/5/Zero）
- 芯片/内核：BCM2837 (A53) / BCM2711 (A72) / BCM2712 (A76) + RP1（Pi 5）
- 存储/SDK 版本：512 MB–8 GB LPDDR；启动介质 microSD / USB / NVMe（Pi 5）；Raspberry Pi OS Bookworm/Trixie 64-bit / kernel 6.6/6.12；libgpiod v2.x / gpiozero
- 文档版本：Raspberry Pi Documentation: GPIO, Device Trees, config.txt（raspberrypi.com/documentation, 2026-12 核验）
- 表型/平台组：API 对照（linux-sbc）
- 核验日期：2026-12-16

## 12 个核心要点

1. **UART（shell）**：Shell 工具：`stty -F /dev/ttyS0 115200 cs8 -cstopb -parenb raw -echo；cat /dev/ttyS0；minicom -D /dev/ttyUSB0 -b 115200`；C/Python 库：`C: open + termios tcsetattr/tcgetattr + read/write；Python pyserial.Serial(port, baudrate)`；差异/注意：释放 console；TX/RX 交叉与共地；3.3V TTL；权限 dialout；USB-TTL 驱动。
2. **树莓派/板卡信息** — Shell 工具写法：vcgencmd measure_temp/measure_volts/get_throttled；cat /proc/device-tree/model；C/Python 库写法：其他板卡: cat /sys/class/thermal/thermal_zone0/temp；lscpu；dmesg；迁移边界：vcgencmd 仅 Pi；温度单位 m°C；供电不足/过热会 throttle；型号/设备树核对；注意初始化顺序/时钟与错误返回。
3. **设备树 overlay（config.txt vs dtc）**：Shell 工具 → Pi: /boot/firmware/config.txt 中 dtoverlay=...；手动编译 dtc/fdtoverlay；C/Python 库 → RK/Allwinner: extlinux.conf/dts/dtb 或 uEnv.txt；设备树源在 SDK；关键差异：不同平台引导配置路径不同；备份原文件；修改后重启 dmesg 验证；封装时保留统一错误码与超时。
4. **UART/串口（termios vs pyserial）**：Shell 工具：`Shell: stty -F /dev/ttyS0 115200 raw -echo；C: termios/cfsetispeed；Python: serial.Serial('/dev/ttyS0', 115200)`；C/Python 库：`console 占用需释放；/dev/serial0 软链接；3.3V TTL`；差异/注意：波特率/TX-RX 交叉/GND；权限 dialout；minicom/picocom 交互。
5. **GPIO 输入/中断** — Shell 工具写法：shell: gpioget -c gpiochip0 17 / gpiomon -c gpiochip0 17；C/Python 库写法：Python: gpiozero Button(17).when_pressed / libgpiod edge events；sysfs（旧）；迁移边界：Linux 非硬实时，事件延迟/去抖需考虑；libgpiod v2 监视器/事件；sysfs 已弃用；注意初始化顺序/时钟与错误返回。
6. **网络配置**：Shell 工具 → nmcli device wifi connect SSID password ...；ip a；ssh user@host；C/Python 库 → systemd-networkd .network/.link 文件；/etc/network/interfaces（旧）；wpa_supplicant；关键差异：首次启动可能需 importer/串口配置；IP 用 ip a/router；SSH 密钥；防火墙；封装时保留统一错误码与超时。
7. **PWM 配置（sysfs vs 库）**：Shell 工具：`Shell: /sys/class/pwm/pwmchip0；Python: 读写 sysfs；C: sysfs/新 pwm cdev`；C/Python 库：`设备树 overlay（如 dtoverlay=pwm-2chan）；Pi 5 RP1 差异`；差异/注意：period/duty_cycle 单位 ns；export/enable；不同内核/板卡 PWM 映射不同。
8. **固件/启动配置** — Shell 工具写法：vcgencmd get_throttled；rpi-eeprom-update；/boot/firmware/config.txt；C/Python 库写法：RK: extlinux.conf/rkdeveloptool/linker；Allwinner: sunxi-fel/SPL；Jetson: jetson-io/flash.sh；迁移边界：备份原引导/镜像；错 dtb/固件可能无法启动；串口 console 救砖；电源/散热；注意初始化顺序/时钟与错误返回。
9. **串口调试**：Shell 工具 → minicom -D /dev/ttyUSB0 -b 115200；picocom -b 115200 /dev/ttyUSB0；C/Python 库 → screen /dev/ttyUSB0 115200；stty；Python pyserial；关键差异：权限 dialout；console 占用；3.3V TTL vs RS232；TX/RX 交叉 + GND；退出快捷键；封装时保留统一错误码与超时。
10. **I2C（shell）**：Shell 工具：`i2cdetect -y 1；i2cget -y 1 0x3c 0x00；i2cset -y 1 0x3c 0x00 0xae；i2ctransfer -y 1 w1@0x3c 0x00 r2`；C/Python 库：`C: open /dev/i2c-1 + ioctl(I2C_SLAVE)/I2C_RDWR；Python smbus2.SMBus(1)/i2c_msg`；差异/注意：i2c-tools SMBus 限制（如 32 字节）；使用 i2ctransfer/ioctl 组合读写；上拉与地址；权限 i2c 组。
11. **PWM（sysfs）** — Shell 工具写法：echo 0 > /sys/class/pwm/pwmchip0/export；echo 1000000 > .../period；echo 500000 > .../duty_cycle；echo 1 > .../enable；C/Python 库写法：C/Python: 读写 sysfs 属性；新内核 PWM cdev ioctl/字符设备（按版本）；迁移边界：period/duty 单位 ns；通道需先 export；overlay/pinctrl 使能；不同 SoC PWM 映射；注意初始化顺序/时钟与错误返回。
12. **I2C 读写（i2ctransfer vs smbus2）**：Shell 工具 → Shell: i2ctransfer -y 1 w1@0x3c 0x00 r2；C: ioctl I2C_RDWR；Python: smbus2.SMBus(1).read_i2c_block_data；C/Python 库 → 旧 i2cget/i2cset：受 SMBus 32 字节/寄存器命令限制；关键差异：组合写读用 i2ctransfer/ioctl；地址 7-bit；上拉/电平；错误 EIO 排查；封装时保留统一错误码与超时。

## 对照表

| 功能 | API A（Shell 工具） | API B（C/Python 库） | 差异/注意 |
| --- | --- | --- | --- |
| UART（shell） | stty -F /dev/ttyS0 115200 cs8 -cstopb -parenb raw -echo；cat /dev/ttyS0；minicom -D /dev/ttyUSB0 -b 115200 | C: open + termios tcsetattr/tcgetattr + read/write；Python pyserial.Serial(port, baudrate) | 释放 console；TX/RX 交叉与共地；3.3V TTL；权限 dialout；USB-TTL 驱动 |
| 树莓派/板卡信息 | vcgencmd measure_temp/measure_volts/get_throttled；cat /proc/device-tree/model | 其他板卡: cat /sys/class/thermal/thermal_zone0/temp；lscpu；dmesg | vcgencmd 仅 Pi；温度单位 m°C；供电不足/过热会 throttle；型号/设备树核对 |
| 设备树 overlay（config.txt vs dtc） | Pi: /boot/firmware/config.txt 中 dtoverlay=...；手动编译 dtc/fdtoverlay | RK/Allwinner: extlinux.conf/dts/dtb 或 uEnv.txt；设备树源在 SDK | 不同平台引导配置路径不同；备份原文件；修改后重启 dmesg 验证 |
| UART/串口（termios vs pyserial） | Shell: stty -F /dev/ttyS0 115200 raw -echo；C: termios/cfsetispeed；Python: serial.Serial('/dev/ttyS0', 115200) | console 占用需释放；/dev/serial0 软链接；3.3V TTL | 波特率/TX-RX 交叉/GND；权限 dialout；minicom/picocom 交互 |
| GPIO 输入/中断 | shell: gpioget -c gpiochip0 17 / gpiomon -c gpiochip0 17 | Python: gpiozero Button(17).when_pressed / libgpiod edge events；sysfs（旧） | Linux 非硬实时，事件延迟/去抖需考虑；libgpiod v2 监视器/事件；sysfs 已弃用 |
| 网络配置 | nmcli device wifi connect SSID password ...；ip a；ssh user@host | systemd-networkd .network/.link 文件；/etc/network/interfaces（旧）；wpa_supplicant | 首次启动可能需 importer/串口配置；IP 用 ip a/router；SSH 密钥；防火墙 |

## 命令 / 代码片段

```bash
# 树莓派 3/4/5/Zero 引脚与总线排查片段
gpiodetect
gpioinfo | head -40
i2cdetect -y 1 2>/dev/null || true
ls /dev/spidev* /dev/i2c-* 2>/dev/null || true
cat /proc/device-tree/model 2>/dev/null || true
# 备注：UART（shell）；修改 /boot/firmware/config.txt 或设备树 overlay 后需重启
```

## 使用与核验建议

本表用于树莓派 3/4/5/Zero 的「UART（shell）」核对：先确认供电/共地与 Raspberry Pi 5 (4/8GB) 的默认引脚状态，再按 12 个要点逐项打勾；每改一项只引入一个变量并记录测量结果。

## 易错点与边界条件

- 易错点：释放 console；TX/RX 交叉与共地；3.3V TTL；权限 dialout；USB-TTL 驱动。
- 边界条件：vcgencmd 仅 Pi；温度单位 m°C；供电不足/过热会 throttle；型号/设备树核对。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以树莓派 3/4/5/Zero 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从树莓派 3/4/5/Zero 迁到 RK3568/RK3566/RK3588 时：先核对目标平台 Pin Definitions/设备树中与「UART（shell）」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「UART（shell）」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：API 对照 / r01-rpi-api-015](./r01-rpi-api-015.md)

---

**上一篇**：[树莓派 3/4/5/Zero API 对照速查表：GPIO 中断/事件（libgpiod）（Ra](./r01-rpi-api-002.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[树莓派 3/4/5/Zero API 对照速查表：本机编译/打包（Raspberry Pi Ze](./r01-rpi-api-004.md)
