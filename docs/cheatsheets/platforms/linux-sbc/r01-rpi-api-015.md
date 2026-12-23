---
title: "树莓派 3/4/5/Zero API 对照速查表：网络配置（Raspberry Pi Zero W）"
description: "树莓派 3/4/5/Zero API 对照速查表：网络配置；适用 Raspberry Pi Zero W 与 Raspberry Pi OS Bookworm/Trixie 64-bit / kernel 6.6/6.12；libgpiod v2.x / gpiozero。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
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

# 树莓派 3/4/5/Zero API 对照速查表：网络配置（Raspberry Pi Zero W）

> **适用型号/版本**：树莓派 3/4/5/Zero（代表型号：Raspberry Pi Zero W）｜ **SDK/工具链**：Raspberry Pi OS Bookworm/Trixie 64-bit / kernel 6.6/6.12；libgpiod v2.x / gpiozero ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：Raspberry Pi Zero W（树莓派 3/4/5/Zero）
- 芯片/内核：BCM2837 (A53) / BCM2711 (A72) / BCM2712 (A76) + RP1（Pi 5）
- 存储/SDK 版本：512 MB–8 GB LPDDR；启动介质 microSD / USB / NVMe（Pi 5）；Raspberry Pi OS Bookworm/Trixie 64-bit / kernel 6.6/6.12；libgpiod v2.x / gpiozero
- 文档版本：Raspberry Pi Documentation: GPIO, Device Trees, config.txt（raspberrypi.com/documentation, 2026-12 核验）
- 表型/平台组：API 对照（linux-sbc）
- 核验日期：2026-12-16

## 12 个核心要点

1. **网络配置**：Shell 工具：`nmcli device wifi connect SSID password ...；ip a；ssh user@host`；C/Python 库：`systemd-networkd .network/.link 文件；/etc/network/interfaces（旧）；wpa_supplicant`；差异/注意：首次启动可能需 importer/串口配置；IP 用 ip a/router；SSH 密钥；防火墙。
2. **设备树 overlay（config.txt vs dtc）** — Shell 工具写法：Pi: /boot/firmware/config.txt 中 dtoverlay=...；手动编译 dtc/fdtoverlay；C/Python 库写法：RK/Allwinner: extlinux.conf/dts/dtb 或 uEnv.txt；设备树源在 SDK；迁移边界：不同平台引导配置路径不同；备份原文件；修改后重启 dmesg 验证；注意初始化顺序/时钟与错误返回。
3. **I2C（shell）**：Shell 工具 → i2cdetect -y 1；i2cget -y 1 0x3c 0x00；i2cset -y 1 0x3c 0x00 0xae；i2ctransfer -y 1 w1@0x3c 0x00 r2；C/Python 库 → C: open /dev/i2c-1 + ioctl(I2C_SLAVE)/I2C_RDWR；Python smbus2.SMBus(1)/i2c_msg；关键差异：i2c-tools SMBus 限制（如 32 字节）；使用 i2ctransfer/ioctl 组合读写；上拉与地址；权限 i2c 组；封装时保留统一错误码与超时。
4. **PWM 配置（sysfs vs 库）**：Shell 工具：`Shell: /sys/class/pwm/pwmchip0；Python: 读写 sysfs；C: sysfs/新 pwm cdev`；C/Python 库：`设备树 overlay（如 dtoverlay=pwm-2chan）；Pi 5 RP1 差异`；差异/注意：period/duty_cycle 单位 ns；export/enable；不同内核/板卡 PWM 映射不同。
5. **UART/串口（termios vs pyserial）** — Shell 工具写法：Shell: stty -F /dev/ttyS0 115200 raw -echo；C: termios/cfsetispeed；Python: serial.Serial('/dev/ttyS0', 115200)；C/Python 库写法：console 占用需释放；/dev/serial0 软链接；3.3V TTL；迁移边界：波特率/TX-RX 交叉/GND；权限 dialout；minicom/picocom 交互；注意初始化顺序/时钟与错误返回。
6. **GPIO 输出（shell/libgpiod）**：Shell 工具 → libgpiod v2: gpioset -c gpiochip0 17=1 / v1: gpioset gpiochip0 17=1；C/Python 库 → 斜杠: Python gpiozero LED(17).on / C libgpiod gpiod_line_request_set_value；关键差异：先 gpiodetect/gpioinfo 确认 chip/line；版本语法/API 差异；引脚可能被占用；权限组；封装时保留统一错误码与超时。
7. **CAN（shell）**：Shell 工具：`ip link set can0 up type can bitrate 500000；candump can0；cansend can0 123#1122`；C/Python 库：`C: socket(PF_CAN, SOCK_RAW, CAN_RAW) + bind + struct can_frame；Python python-can`；差异/注意：需 can-utils；CAN 控制器/overlay；120Ω 终端；bus-off；权限/网络命名空间。
8. **GPIO 输入/中断** — Shell 工具写法：shell: gpioget -c gpiochip0 17 / gpiomon -c gpiochip0 17；C/Python 库写法：Python: gpiozero Button(17).when_pressed / libgpiod edge events；sysfs（旧）；迁移边界：Linux 非硬实时，事件延迟/去抖需考虑；libgpiod v2 监视器/事件；sysfs 已弃用；注意初始化顺序/时钟与错误返回。
9. **ADC/IIO 读取**：Shell 工具 → cat /sys/bus/iio/devices/iio:device0/in_voltage0_raw；cat .../in_voltage_scale；C/Python 库 → Python: pyiio/直接读 sysfs；C: libiio iio_buffer；外接 ADS1115 走 I2C；关键差异：电压 = raw*scale；BBB ADC 最大 1.8V；驱动 probe 后才有 iio 设备；量程/分压；封装时保留统一错误码与超时。
10. **PWM（sysfs）**：Shell 工具：`echo 0 > /sys/class/pwm/pwmchip0/export；echo 1000000 > .../period；echo 500000 > .../duty_cycle；echo 1 > .../enable`；C/Python 库：`C/Python: 读写 sysfs 属性；新内核 PWM cdev ioctl/字符设备（按版本）`；差异/注意：period/duty 单位 ns；通道需先 export；overlay/pinctrl 使能；不同 SoC PWM 映射。
11. **UART（shell）** — Shell 工具写法：stty -F /dev/ttyS0 115200 cs8 -cstopb -parenb raw -echo；cat /dev/ttyS0；minicom -D /dev/ttyUSB0 -b 115200；C/Python 库写法：C: open + termios tcsetattr/tcgetattr + read/write；Python pyserial.Serial(port, baudrate)；迁移边界：释放 console；TX/RX 交叉与共地；3.3V TTL；权限 dialout；USB-TTL 驱动；注意初始化顺序/时钟与错误返回。
12. **GPIO 引脚/功能查询**：Shell 工具 → gpioinfo；pinctrl（若安装）；cat /proc/device-tree/...；C/Python 库 → sysfs（旧）；设备树节点查看；厂商工具（raspi-gpio 旧/beaglebone config-pin）；关键差异：不同 SoC 工具/命名不同；复用功能需设备树/pinctrl 配置；引脚冲突先查占用；封装时保留统一错误码与超时。

## 对照表

| 功能 | API A（Shell 工具） | API B（C/Python 库） | 差异/注意 |
| --- | --- | --- | --- |
| 网络配置 | nmcli device wifi connect SSID password ...；ip a；ssh user@host | systemd-networkd .network/.link 文件；/etc/network/interfaces（旧）；wpa_supplicant | 首次启动可能需 importer/串口配置；IP 用 ip a/router；SSH 密钥；防火墙 |
| 设备树 overlay（config.txt vs dtc） | Pi: /boot/firmware/config.txt 中 dtoverlay=...；手动编译 dtc/fdtoverlay | RK/Allwinner: extlinux.conf/dts/dtb 或 uEnv.txt；设备树源在 SDK | 不同平台引导配置路径不同；备份原文件；修改后重启 dmesg 验证 |
| I2C（shell） | i2cdetect -y 1；i2cget -y 1 0x3c 0x00；i2cset -y 1 0x3c 0x00 0xae；i2ctransfer -y 1 w1@0x3c 0x00 r2 | C: open /dev/i2c-1 + ioctl(I2C_SLAVE)/I2C_RDWR；Python smbus2.SMBus(1)/i2c_msg | i2c-tools SMBus 限制（如 32 字节）；使用 i2ctransfer/ioctl 组合读写；上拉与地址；权限 i2c 组 |
| PWM 配置（sysfs vs 库） | Shell: /sys/class/pwm/pwmchip0；Python: 读写 sysfs；C: sysfs/新 pwm cdev | 设备树 overlay（如 dtoverlay=pwm-2chan）；Pi 5 RP1 差异 | period/duty_cycle 单位 ns；export/enable；不同内核/板卡 PWM 映射不同 |
| UART/串口（termios vs pyserial） | Shell: stty -F /dev/ttyS0 115200 raw -echo；C: termios/cfsetispeed；Python: serial.Serial('/dev/ttyS0', 115200) | console 占用需释放；/dev/serial0 软链接；3.3V TTL | 波特率/TX-RX 交叉/GND；权限 dialout；minicom/picocom 交互 |
| GPIO 输出（shell/libgpiod） | libgpiod v2: gpioset -c gpiochip0 17=1 / v1: gpioset gpiochip0 17=1 | 斜杠: Python gpiozero LED(17).on / C libgpiod gpiod_line_request_set_value | 先 gpiodetect/gpioinfo 确认 chip/line；版本语法/API 差异；引脚可能被占用；权限组 |

## 命令 / 代码片段

```bash
# 树莓派 3/4/5/Zero 引脚与总线排查片段
gpiodetect
gpioinfo | head -40
i2cdetect -y 1 2>/dev/null || true
ls /dev/spidev* /dev/i2c-* 2>/dev/null || true
cat /proc/device-tree/model 2>/dev/null || true
# 备注：网络配置；修改 /boot/firmware/config.txt 或设备树 overlay 后需重启
```

## 使用与核验建议

用于树莓派 3/4/5/Zero 项目评审时，可按「网络配置」逐条对照本表：每条给出设计依据/测试记录/责任人，并确认 Raspberry Pi Zero W 的引脚占用、电平与 SDK 版本一致后再冻结方案。

## 易错点与边界条件

- 易错点：首次启动可能需 importer/串口配置；IP 用 ip a/router；SSH 密钥；防火墙。
- 边界条件：不同平台引导配置路径不同；备份原文件；修改后重启 dmesg 验证。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以树莓派 3/4/5/Zero 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从树莓派 3/4/5/Zero 迁到 RK3568/RK3566/RK3588 时：先核对目标平台 Pin Definitions/设备树中与「网络配置」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「网络配置」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：API 对照 / r01-rpi-api-020](./r01-rpi-api-020.md)

---

**上一篇**：[树莓派 3/4/5/Zero API 对照速查表：UART（shell）（Raspberry P](./r01-rpi-api-014.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[树莓派 3/4/5/Zero API 对照速查表：UART/串口（termios vs pyse](./r01-rpi-api-016.md)
