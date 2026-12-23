---
title: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson API 对照速查表：CAN（shell）（BeagleBone Black）"
description: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson API 对照速查表：CAN（shell）；适用 BeagleBone Black 与 Debian / Ubuntu / Armbian / JetPack 6.x；libgpiod v2.x；config-pin / Jetson.GPIO。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/API 对照"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "API 对照"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson / BeagleBone Black / Debian / Ubuntu / Armbian / JetPack 6.x；libgpiod v2.x；config-pin / Jetson.GPIO"
sources:
  - "BeagleBone Black System Reference Manual Rev C（P8/P9 header & pinmux）"
  - "NVIDIA Jetson Linux Developer Guide & Jetson Orin Nano Carrier Board Spec（2026-12 核验）"
  - "LicheeRV Dock / NanoPi / Orange Pi Hardware Documentation（2026-12 核验）"
  - "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 官方 SDK API 参考与例程（2026-12 核验）"
---

# BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson API 对照速查表：CAN（shell）（BeagleBone Black）

> **适用型号/版本**：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson（代表型号：BeagleBone Black）｜ **SDK/工具链**：Debian / Ubuntu / Armbian / JetPack 6.x；libgpiod v2.x；config-pin / Jetson.GPIO ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：BeagleBone Black（BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson）
- 芯片/内核：Cortex-A7/A53/A55/A76/A78 + RISC-V（按板卡）
- 存储/SDK 版本：512 MB–16 GB LPDDR/DDR；microSD / eMMC / NVMe 启动；Debian / Ubuntu / Armbian / JetPack 6.x；libgpiod v2.x；config-pin / Jetson.GPIO
- 文档版本：BeagleBone Black System Reference Manual Rev C（P8/P9 header & pinmux）
- 表型/平台组：API 对照（linux-sbc）
- 核验日期：2026-12-16

## 12 个核心要点

1. **CAN（shell）**：Shell 工具：`ip link set can0 up type can bitrate 500000；candump can0；cansend can0 123#1122`；C/Python 库：`C: socket(PF_CAN, SOCK_RAW, CAN_RAW) + bind + struct can_frame；Python python-can`；差异/注意：需 can-utils；CAN 控制器/overlay；120Ω 终端；bus-off；权限/网络命名空间。
2. **ADC/IIO 读取** — Shell 工具写法：cat /sys/bus/iio/devices/iio:device0/in_voltage0_raw；cat .../in_voltage_scale；C/Python 库写法：Python: pyiio/直接读 sysfs；C: libiio iio_buffer；外接 ADS1115 走 I2C；迁移边界：电压 = raw*scale；BBB ADC 最大 1.8V；驱动 probe 后才有 iio 设备；量程/分压；注意初始化顺序/时钟与错误返回。
3. **GPIO 输入/中断**：Shell 工具 → shell: gpioget -c gpiochip0 17 / gpiomon -c gpiochip0 17；C/Python 库 → Python: gpiozero Button(17).when_pressed / libgpiod edge events；sysfs（旧）；关键差异：Linux 非硬实时，事件延迟/去抖需考虑；libgpiod v2 监视器/事件；sysfs 已弃用；封装时保留统一错误码与超时。
4. **UART（shell）**：Shell 工具：`stty -F /dev/ttyS0 115200 cs8 -cstopb -parenb raw -echo；cat /dev/ttyS0；minicom -D /dev/ttyUSB0 -b 115200`；C/Python 库：`C: open + termios tcsetattr/tcgetattr + read/write；Python pyserial.Serial(port, baudrate)`；差异/注意：释放 console；TX/RX 交叉与共地；3.3V TTL；权限 dialout；USB-TTL 驱动。
5. **GPIO 引脚/功能查询** — Shell 工具写法：gpioinfo；pinctrl（若安装）；cat /proc/device-tree/...；C/Python 库写法：sysfs（旧）；设备树节点查看；厂商工具（raspi-gpio 旧/beaglebone config-pin）；迁移边界：不同 SoC 工具/命名不同；复用功能需设备树/pinctrl 配置；引脚冲突先查占用；注意初始化顺序/时钟与错误返回。
6. **SPI（shell）**：Shell 工具 → spidev_test -D /dev/spidev0.0 -v -s 1000000；ls /dev/spidev*；C/Python 库 → C: open /dev/spidev0.0 + ioctl SPI_IOC_WR_MODE/SPI_IOC_MESSAGE；Python spidev.SpiDev(0,0)；关键差异：设备树启 spidev；模式/速率/位宽；CS 数量；回环测试 MOSI-MISO；权限 spi 组；封装时保留统一错误码与超时。
7. **用户/权限管理**：Shell 工具：`usermod -aG gpio,i2c,spi,dialout,video,render $USER；newgrp gpio`；C/Python 库：`udev 规则 /etc/udev/rules.d/99-mydev.rules；sudo 最小权限`；差异/注意：组变更需重新登录；root 运行服务有风险；udev 触发/权限需 reload/reboot。
8. **网络配置** — Shell 工具写法：nmcli device wifi connect SSID password ...；ip a；ssh user@host；C/Python 库写法：systemd-networkd .network/.link 文件；/etc/network/interfaces（旧）；wpa_supplicant；迁移边界：首次启动可能需 importer/串口配置；IP 用 ip a/router；SSH 密钥；防火墙；注意初始化顺序/时钟与错误返回。
9. **PWM（sysfs）**：Shell 工具 → echo 0 > /sys/class/pwm/pwmchip0/export；echo 1000000 > .../period；echo 500000 > .../duty_cycle；echo 1 > .../enable；C/Python 库 → C/Python: 读写 sysfs 属性；新内核 PWM cdev ioctl/字符设备（按版本）；关键差异：period/duty 单位 ns；通道需先 export；overlay/pinctrl 使能；不同 SoC PWM 映射；封装时保留统一错误码与超时。
10. **固件/启动配置**：Shell 工具：`vcgencmd get_throttled；rpi-eeprom-update；/boot/firmware/config.txt`；C/Python 库：`RK: extlinux.conf/rkdeveloptool/linker；Allwinner: sunxi-fel/SPL；Jetson: jetson-io/flash.sh`；差异/注意：备份原引导/镜像；错 dtb/固件可能无法启动；串口 console 救砖；电源/散热。
11. **GPIO 输出（shell/libgpiod）** — Shell 工具写法：libgpiod v2: gpioset -c gpiochip0 17=1 / v1: gpioset gpiochip0 17=1；C/Python 库写法：斜杠: Python gpiozero LED(17).on / C libgpiod gpiod_line_request_set_value；迁移边界：先 gpiodetect/gpioinfo 确认 chip/line；版本语法/API 差异；引脚可能被占用；权限组；注意初始化顺序/时钟与错误返回。
12. **设备树 overlay（config.txt）**：Shell 工具 → Pi: `dtoverlay=pwm,pin=12,func=4` 写入 /boot/firmware/config.txt；reboot；C/Python 库 → 其他平台: extlinux.conf / uEnv / dtb 覆盖；configfs overlay；dtc 编译；关键差异：Pi 4/5/旧系统路径差异；overlay 参数查文档；修改前备份；dmesg 验证；封装时保留统一错误码与超时。

## 对照表

| 功能 | API A（Shell 工具） | API B（C/Python 库） | 差异/注意 |
| --- | --- | --- | --- |
| CAN（shell） | ip link set can0 up type can bitrate 500000；candump can0；cansend can0 123#1122 | C: socket(PF_CAN, SOCK_RAW, CAN_RAW) + bind + struct can_frame；Python python-can | 需 can-utils；CAN 控制器/overlay；120Ω 终端；bus-off；权限/网络命名空间 |
| ADC/IIO 读取 | cat /sys/bus/iio/devices/iio:device0/in_voltage0_raw；cat .../in_voltage_scale | Python: pyiio/直接读 sysfs；C: libiio iio_buffer；外接 ADS1115 走 I2C | 电压 = raw*scale；BBB ADC 最大 1.8V；驱动 probe 后才有 iio 设备；量程/分压 |
| GPIO 输入/中断 | shell: gpioget -c gpiochip0 17 / gpiomon -c gpiochip0 17 | Python: gpiozero Button(17).when_pressed / libgpiod edge events；sysfs（旧） | Linux 非硬实时，事件延迟/去抖需考虑；libgpiod v2 监视器/事件；sysfs 已弃用 |
| UART（shell） | stty -F /dev/ttyS0 115200 cs8 -cstopb -parenb raw -echo；cat /dev/ttyS0；minicom -D /dev/ttyUSB0 -b 115200 | C: open + termios tcsetattr/tcgetattr + read/write；Python pyserial.Serial(port, baudrate) | 释放 console；TX/RX 交叉与共地；3.3V TTL；权限 dialout；USB-TTL 驱动 |
| GPIO 引脚/功能查询 | gpioinfo；pinctrl（若安装）；cat /proc/device-tree/... | sysfs（旧）；设备树节点查看；厂商工具（raspi-gpio 旧/beaglebone config-pin） | 不同 SoC 工具/命名不同；复用功能需设备树/pinctrl 配置；引脚冲突先查占用 |
| SPI（shell） | spidev_test -D /dev/spidev0.0 -v -s 1000000；ls /dev/spidev* | C: open /dev/spidev0.0 + ioctl SPI_IOC_WR_MODE/SPI_IOC_MESSAGE；Python spidev.SpiDev(0,0) | 设备树启 spidev；模式/速率/位宽；CS 数量；回环测试 MOSI-MISO；权限 spi 组 |

## 命令 / 代码片段

```bash
# BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 引脚与总线排查片段
gpiodetect
gpioinfo | head -40
i2cdetect -y 1 2>/dev/null || true
ls /dev/spidev* /dev/i2c-* 2>/dev/null || true
cat /proc/device-tree/model 2>/dev/null || true
# 备注：CAN（shell）；修改 /boot/firmware/config.txt 或设备树 overlay 后需重启
```

## 使用与核验建议

用于 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 项目评审时，可按「CAN（shell）」逐条对照本表：每条给出设计依据/测试记录/责任人，并确认 BeagleBone Black 的引脚占用、电平与 SDK 版本一致后再冻结方案。

## 易错点与边界条件

- 易错点：需 can-utils；CAN 控制器/overlay；120Ω 终端；bus-off；权限/网络命名空间。
- 边界条件：电压 = raw*scale；BBB ADC 最大 1.8V；驱动 probe 后才有 iio 设备；量程/分压。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 迁到 Linux pinmux/设备树/工具时：先核对目标平台 Pin Definitions/设备树中与「CAN（shell）」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「CAN（shell）」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

## 来源与口径

- BeagleBone Black System Reference Manual Rev C（P8/P9 header & pinmux）
- NVIDIA Jetson Linux Developer Guide & Jetson Orin Nano Carrier Board Spec（2026-12 核验）
- LicheeRV Dock / NanoPi / Orange Pi Hardware Documentation（2026-12 核验）
- BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 官方 SDK API 参考与例程（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：API 对照 / r01-other-sbc-api-006](./r01-other-sbc-api-006.md)

---

**上一篇**：[BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson API 对](./r01-other-sbc-api-010.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson API 对](./r01-other-sbc-api-012.md)
