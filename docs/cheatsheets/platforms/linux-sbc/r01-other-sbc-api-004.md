---
title: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson API 对照速查表：UART（shell）（LicheeRV Dock (D1)）"
description: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson API 对照速查表：UART（shell）；适用 LicheeRV Dock (D1) 与 Debian / Ubuntu / Armbian / JetPack 6.x；libgpiod v2.x；config-pin / Jetson.GPIO。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/API 对照"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "API 对照"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson / LicheeRV Dock (D1) / Debian / Ubuntu / Armbian / JetPack 6.x；libgpiod v2.x；config-pin / Jetson.GPIO"
sources:
  - "BeagleBone Black System Reference Manual Rev C（P8/P9 header & pinmux）"
  - "NVIDIA Jetson Linux Developer Guide & Jetson Orin Nano Carrier Board Spec（2026-12 核验）"
  - "LicheeRV Dock / NanoPi / Orange Pi Hardware Documentation（2026-12 核验）"
  - "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 官方 SDK API 参考与例程（2026-12 核验）"
---

# BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson API 对照速查表：UART（shell）（LicheeRV Dock (D1)）

> **适用型号/版本**：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson（代表型号：LicheeRV Dock (D1)）｜ **SDK/工具链**：Debian / Ubuntu / Armbian / JetPack 6.x；libgpiod v2.x；config-pin / Jetson.GPIO ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：LicheeRV Dock (D1)（BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson）
- 芯片/内核：Cortex-A7/A53/A55/A76/A78 + RISC-V（按板卡）
- 存储/SDK 版本：512 MB–16 GB LPDDR/DDR；microSD / eMMC / NVMe 启动；Debian / Ubuntu / Armbian / JetPack 6.x；libgpiod v2.x；config-pin / Jetson.GPIO
- 文档版本：BeagleBone Black System Reference Manual Rev C（P8/P9 header & pinmux）
- 表型/平台组：API 对照（linux-sbc）
- 核验日期：2026-12-16

## 12 个核心要点

1. **UART（shell）**：Shell 工具：`stty -F /dev/ttyS0 115200 cs8 -cstopb -parenb raw -echo；cat /dev/ttyS0；minicom -D /dev/ttyUSB0 -b 115200`；C/Python 库：`C: open + termios tcsetattr/tcgetattr + read/write；Python pyserial.Serial(port, baudrate)`；差异/注意：释放 console；TX/RX 交叉与共地；3.3V TTL；权限 dialout；USB-TTL 驱动。
2. **交叉编译** — Shell 工具写法：aarch64-linux-gnu-gcc -O2 app.c -o app；arm-linux-gnueabihf-gcc（32-bit armhf）；riscv64-linux-gnu-gcc（D1）；C/Python 库写法：CMake toolchain 文件；容器/sysroot；Python 纯脚本可直接运行；迁移边界：架构/libc 匹配；依赖库拷贝/sysroot；内核模块需目标内核头文件；注意初始化顺序/时钟与错误返回。
3. **系统服务**：Shell 工具 → systemd unit: /etc/systemd/system/app.service；systemctl daemon-reload；systemctl enable --now app；C/Python 库 → cron: crontab -e；SysV init（旧）；supervisord；关键差异：systemd 管理依赖/重启/日志；环境变量/工作目录；journalctl -u app -f；不要用 rc.local 管理新服务；封装时保留统一错误码与超时。
4. **固件/启动配置**：Shell 工具：`vcgencmd get_throttled；rpi-eeprom-update；/boot/firmware/config.txt`；C/Python 库：`RK: extlinux.conf/rkdeveloptool/linker；Allwinner: sunxi-fel/SPL；Jetson: jetson-io/flash.sh`；差异/注意：备份原引导/镜像；错 dtb/固件可能无法启动；串口 console 救砖；电源/散热。
5. **GPIO 引脚/功能查询** — Shell 工具写法：gpioinfo；pinctrl（若安装）；cat /proc/device-tree/...；C/Python 库写法：sysfs（旧）；设备树节点查看；厂商工具（raspi-gpio 旧/beaglebone config-pin）；迁移边界：不同 SoC 工具/命名不同；复用功能需设备树/pinctrl 配置；引脚冲突先查占用；注意初始化顺序/时钟与错误返回。
6. **SPI（shell）**：Shell 工具 → spidev_test -D /dev/spidev0.0 -v -s 1000000；ls /dev/spidev*；C/Python 库 → C: open /dev/spidev0.0 + ioctl SPI_IOC_WR_MODE/SPI_IOC_MESSAGE；Python spidev.SpiDev(0,0)；关键差异：设备树启 spidev；模式/速率/位宽；CS 数量；回环测试 MOSI-MISO；权限 spi 组；封装时保留统一错误码与超时。
7. **用户/权限管理**：Shell 工具：`usermod -aG gpio,i2c,spi,dialout,video,render $USER；newgrp gpio`；C/Python 库：`udev 规则 /etc/udev/rules.d/99-mydev.rules；sudo 最小权限`；差异/注意：组变更需重新登录；root 运行服务有风险；udev 触发/权限需 reload/reboot。
8. **GPIO 输入/中断** — Shell 工具写法：shell: gpioget -c gpiochip0 17 / gpiomon -c gpiochip0 17；C/Python 库写法：Python: gpiozero Button(17).when_pressed / libgpiod edge events；sysfs（旧）；迁移边界：Linux 非硬实时，事件延迟/去抖需考虑；libgpiod v2 监视器/事件；sysfs 已弃用；注意初始化顺序/时钟与错误返回。
9. **本机编译/打包**：Shell 工具 → gcc -O2 app.c -o app；cmake -B build && cmake --build build；scp app user@host:~/；C/Python 库 → 交叉工具链/静态链接；容器 arm64v8/debian；qemu-user chroot；关键差异：目标架构/libc；动态库依赖用 ldd 查；权限/执行位；systemd 启动路径；封装时保留统一错误码与超时。
10. **CAN（shell）**：Shell 工具：`ip link set can0 up type can bitrate 500000；candump can0；cansend can0 123#1122`；C/Python 库：`C: socket(PF_CAN, SOCK_RAW, CAN_RAW) + bind + struct can_frame；Python python-can`；差异/注意：需 can-utils；CAN 控制器/overlay；120Ω 终端；bus-off；权限/网络命名空间。
11. **网络配置** — Shell 工具写法：nmcli device wifi connect SSID password ...；ip a；ssh user@host；C/Python 库写法：systemd-networkd .network/.link 文件；/etc/network/interfaces（旧）；wpa_supplicant；迁移边界：首次启动可能需 importer/串口配置；IP 用 ip a/router；SSH 密钥；防火墙；注意初始化顺序/时钟与错误返回。
12. **ADC/IIO 读取**：Shell 工具 → cat /sys/bus/iio/devices/iio:device0/in_voltage0_raw；cat .../in_voltage_scale；C/Python 库 → Python: pyiio/直接读 sysfs；C: libiio iio_buffer；外接 ADS1115 走 I2C；关键差异：电压 = raw*scale；BBB ADC 最大 1.8V；驱动 probe 后才有 iio 设备；量程/分压；封装时保留统一错误码与超时。

## 对照表

| 功能 | API A（Shell 工具） | API B（C/Python 库） | 差异/注意 |
| --- | --- | --- | --- |
| UART（shell） | stty -F /dev/ttyS0 115200 cs8 -cstopb -parenb raw -echo；cat /dev/ttyS0；minicom -D /dev/ttyUSB0 -b 115200 | C: open + termios tcsetattr/tcgetattr + read/write；Python pyserial.Serial(port, baudrate) | 释放 console；TX/RX 交叉与共地；3.3V TTL；权限 dialout；USB-TTL 驱动 |
| 交叉编译 | aarch64-linux-gnu-gcc -O2 app.c -o app；arm-linux-gnueabihf-gcc（32-bit armhf）；riscv64-linux-gnu-gcc（D1） | CMake toolchain 文件；容器/sysroot；Python 纯脚本可直接运行 | 架构/libc 匹配；依赖库拷贝/sysroot；内核模块需目标内核头文件 |
| 系统服务 | systemd unit: /etc/systemd/system/app.service；systemctl daemon-reload；systemctl enable --now app | cron: crontab -e；SysV init（旧）；supervisord | systemd 管理依赖/重启/日志；环境变量/工作目录；journalctl -u app -f；不要用 rc.local 管理新服务 |
| 固件/启动配置 | vcgencmd get_throttled；rpi-eeprom-update；/boot/firmware/config.txt | RK: extlinux.conf/rkdeveloptool/linker；Allwinner: sunxi-fel/SPL；Jetson: jetson-io/flash.sh | 备份原引导/镜像；错 dtb/固件可能无法启动；串口 console 救砖；电源/散热 |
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
# 备注：UART（shell）；修改 /boot/firmware/config.txt 或设备树 overlay 后需重启
```

## 使用与核验建议

排查 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 的「UART（shell）」问题时，先对照本表确认 LicheeRV Dock (D1) 的默认态与硬件连接，再验证软件配置；不要一次修改多个寄存器/接线，修复后补一条回归测试防止复发。

## 易错点与边界条件

- 易错点：释放 console；TX/RX 交叉与共地；3.3V TTL；权限 dialout；USB-TTL 驱动。
- 边界条件：架构/libc 匹配；依赖库拷贝/sysroot；内核模块需目标内核头文件。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从全志 H3/H6/A64/D1 迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 时：先核对目标平台 Pin Definitions/设备树中与「UART（shell）」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「UART（shell）」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：API 对照 / r01-other-sbc-api-005](./r01-other-sbc-api-005.md)

---

**上一篇**：[BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson API 对](./r01-other-sbc-api-003.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson API 对](./r01-other-sbc-api-005.md)
