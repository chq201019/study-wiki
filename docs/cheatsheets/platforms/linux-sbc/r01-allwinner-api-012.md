---
title: "全志 H3/H6/A64/D1 API 对照速查表：GPIO 输入/中断（Orange Pi 3 LTS (H6)）"
description: "全志 H3/H6/A64/D1 API 对照速查表：GPIO 输入/中断；适用 Orange Pi 3 LTS (H6) 与 Armbian / Debian / Tina Linux (D1) / OpenWrt；libgpiod v2.x；sunxi-fel。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/API 对照"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "API 对照"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "全志 H3/H6/A64/D1 / Orange Pi 3 LTS (H6) / Armbian / Debian / Tina Linux (D1) / OpenWrt；libgpiod v2.x；sunxi-fel"
sources:
  - "Allwinner H3/H6/A64 User Manual & Datasheet（GPIO / pinctrl / CCU）"
  - "Allwinner D1 User Manual（RISC-V，GPIO / pinctrl / 外设）"
  - "Linux kernel sunxi-pinctrl & Allwinner devicetree bindings"
  - "全志 H3/H6/A64/D1 官方 SDK API 参考与例程（2026-12 核验）"
---

# 全志 H3/H6/A64/D1 API 对照速查表：GPIO 输入/中断（Orange Pi 3 LTS (H6)）

> **适用型号/版本**：全志 H3/H6/A64/D1（代表型号：Orange Pi 3 LTS (H6)）｜ **SDK/工具链**：Armbian / Debian / Tina Linux (D1) / OpenWrt；libgpiod v2.x；sunxi-fel ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：Orange Pi 3 LTS (H6)（全志 H3/H6/A64/D1）
- 芯片/内核：Cortex-A7 (H3/A64) / A53 (H6) / RISC-V XuanTie C906 (D1)
- 存储/SDK 版本：512 MB–4 GB DDR3/LPDDR3；microSD / eMMC / SPI NOR 启动；Armbian / Debian / Tina Linux (D1) / OpenWrt；libgpiod v2.x；sunxi-fel
- 文档版本：Allwinner H3/H6/A64 User Manual & Datasheet（GPIO / pinctrl / CCU）
- 表型/平台组：API 对照（linux-sbc）
- 核验日期：2026-12-16

## 12 个核心要点

1. **GPIO 输入/中断**：Shell 工具：`shell: gpioget -c gpiochip0 17 / gpiomon -c gpiochip0 17`；C/Python 库：`Python: gpiozero Button(17).when_pressed / libgpiod edge events；sysfs（旧）`；差异/注意：Linux 非硬实时，事件延迟/去抖需考虑；libgpiod v2 监视器/事件；sysfs 已弃用。
2. **ADC/IIO 读取** — Shell 工具写法：cat /sys/bus/iio/devices/iio:device0/in_voltage0_raw；cat .../in_voltage_scale；C/Python 库写法：Python: pyiio/直接读 sysfs；C: libiio iio_buffer；外接 ADS1115 走 I2C；迁移边界：电压 = raw*scale；BBB ADC 最大 1.8V；驱动 probe 后才有 iio 设备；量程/分压；注意初始化顺序/时钟与错误返回。
3. **设备树 overlay（config.txt）**：Shell 工具 → Pi: `dtoverlay=pwm,pin=12,func=4` 写入 /boot/firmware/config.txt；reboot；C/Python 库 → 其他平台: extlinux.conf / uEnv / dtb 覆盖；configfs overlay；dtc 编译；关键差异：Pi 4/5/旧系统路径差异；overlay 参数查文档；修改前备份；dmesg 验证；封装时保留统一错误码与超时。
4. **SPI（shell）**：Shell 工具：`spidev_test -D /dev/spidev0.0 -v -s 1000000；ls /dev/spidev*`；C/Python 库：`C: open /dev/spidev0.0 + ioctl SPI_IOC_WR_MODE/SPI_IOC_MESSAGE；Python spidev.SpiDev(0,0)`；差异/注意：设备树启 spidev；模式/速率/位宽；CS 数量；回环测试 MOSI-MISO；权限 spi 组。
5. **固件/启动配置** — Shell 工具写法：vcgencmd get_throttled；rpi-eeprom-update；/boot/firmware/config.txt；C/Python 库写法：RK: extlinux.conf/rkdeveloptool/linker；Allwinner: sunxi-fel/SPL；Jetson: jetson-io/flash.sh；迁移边界：备份原引导/镜像；错 dtb/固件可能无法启动；串口 console 救砖；电源/散热；注意初始化顺序/时钟与错误返回。
6. **I2C（shell）**：Shell 工具 → i2cdetect -y 1；i2cget -y 1 0x3c 0x00；i2cset -y 1 0x3c 0x00 0xae；i2ctransfer -y 1 w1@0x3c 0x00 r2；C/Python 库 → C: open /dev/i2c-1 + ioctl(I2C_SLAVE)/I2C_RDWR；Python smbus2.SMBus(1)/i2c_msg；关键差异：i2c-tools SMBus 限制（如 32 字节）；使用 i2ctransfer/ioctl 组合读写；上拉与地址；权限 i2c 组；封装时保留统一错误码与超时。
7. **GPIO 输出（shell/libgpiod）**：Shell 工具：`libgpiod v2: gpioset -c gpiochip0 17=1 / v1: gpioset gpiochip0 17=1`；C/Python 库：`斜杠: Python gpiozero LED(17).on() / C libgpiod gpiod_line_request_set_value()`；差异/注意：先 gpiodetect/gpioinfo 确认 chip/line；版本语法/API 差异；引脚可能被占用；权限组。
8. **用户/权限管理** — Shell 工具写法：usermod -aG gpio,i2c,spi,dialout,video,render \$USER；newgrp gpio；C/Python 库写法：udev 规则 /etc/udev/rules.d/99-mydev.rules；sudo 最小权限；迁移边界：组变更需重新登录；root 运行服务有风险；udev 触发/权限需 reload/reboot；注意初始化顺序/时钟与错误返回。
9. **UART（shell）**：Shell 工具 → stty -F /dev/ttyS0 115200 cs8 -cstopb -parenb raw -echo；cat /dev/ttyS0；minicom -D /dev/ttyUSB0 -b 115200；C/Python 库 → C: open + termios tcsetattr/tcgetattr + read/write；Python pyserial.Serial(port, baudrate)；关键差异：释放 console；TX/RX 交叉与共地；3.3V TTL；权限 dialout；USB-TTL 驱动；封装时保留统一错误码与超时。
10. **本机编译/打包**：Shell 工具：`gcc -O2 app.c -o app；cmake -B build && cmake --build build；scp app user@host:~/`；C/Python 库：`交叉工具链/静态链接；容器 arm64v8/debian；qemu-user chroot`；差异/注意：目标架构/libc；动态库依赖用 ldd 查；权限/执行位；systemd 启动路径。
11. **内核模块** — Shell 工具写法：make -C /lib/modules/\$(uname -r)/build M=\$PWD modules；sudo insmod app.ko；dmesg | tail；C/Python 库写法：内核树内驱动：Kconfig/Makefile + dt compatible；modprobe 依赖/别名；迁移边界：内核头文件/版本匹配；MODULE_LICENSE；probe 错误看 dmesg；安全启动签名；注意初始化顺序/时钟与错误返回。
12. **系统服务**：Shell 工具 → systemd unit: /etc/systemd/system/app.service；systemctl daemon-reload；systemctl enable --now app；C/Python 库 → cron: crontab -e；SysV init（旧）；supervisord；关键差异：systemd 管理依赖/重启/日志；环境变量/工作目录；journalctl -u app -f；不要用 rc.local 管理新服务；封装时保留统一错误码与超时。

## 对照表

| 功能 | API A（Shell 工具） | API B（C/Python 库） | 差异/注意 |
| --- | --- | --- | --- |
| GPIO 输入/中断 | shell: gpioget -c gpiochip0 17 / gpiomon -c gpiochip0 17 | Python: gpiozero Button(17).when_pressed / libgpiod edge events；sysfs（旧） | Linux 非硬实时，事件延迟/去抖需考虑；libgpiod v2 监视器/事件；sysfs 已弃用 |
| ADC/IIO 读取 | cat /sys/bus/iio/devices/iio:device0/in_voltage0_raw；cat .../in_voltage_scale | Python: pyiio/直接读 sysfs；C: libiio iio_buffer；外接 ADS1115 走 I2C | 电压 = raw*scale；BBB ADC 最大 1.8V；驱动 probe 后才有 iio 设备；量程/分压 |
| 设备树 overlay（config.txt） | Pi: 'dtoverlay=pwm,pin=12,func=4' 写入 /boot/firmware/config.txt；reboot | 其他平台: extlinux.conf / uEnv / dtb 覆盖；configfs overlay；dtc 编译 | Pi 4/5/旧系统路径差异；overlay 参数查文档；修改前备份；dmesg 验证 |
| SPI（shell） | spidev_test -D /dev/spidev0.0 -v -s 1000000；ls /dev/spidev* | C: open /dev/spidev0.0 + ioctl SPI_IOC_WR_MODE/SPI_IOC_MESSAGE；Python spidev.SpiDev(0,0) | 设备树启 spidev；模式/速率/位宽；CS 数量；回环测试 MOSI-MISO；权限 spi 组 |
| 固件/启动配置 | vcgencmd get_throttled；rpi-eeprom-update；/boot/firmware/config.txt | RK: extlinux.conf/rkdeveloptool/linker；Allwinner: sunxi-fel/SPL；Jetson: jetson-io/flash.sh | 备份原引导/镜像；错 dtb/固件可能无法启动；串口 console 救砖；电源/散热 |
| I2C（shell） | i2cdetect -y 1；i2cget -y 1 0x3c 0x00；i2cset -y 1 0x3c 0x00 0xae；i2ctransfer -y 1 w1@0x3c 0x00 r2 | C: open /dev/i2c-1 + ioctl(I2C_SLAVE)/I2C_RDWR；Python smbus2.SMBus(1)/i2c_msg | i2c-tools SMBus 限制（如 32 字节）；使用 i2ctransfer/ioctl 组合读写；上拉与地址；权限 i2c 组 |

## 命令 / 代码片段

```bash
# 全志 H3/H6/A64/D1 引脚与总线排查片段
gpiodetect
gpioinfo | head -40
i2cdetect -y 1 2>/dev/null || true
ls /dev/spidev* /dev/i2c-* 2>/dev/null || true
cat /proc/device-tree/model 2>/dev/null || true
# 备注：GPIO 输入/中断；修改 /boot/firmware/config.txt 或设备树 overlay 后需重启
```

## 使用与核验建议

在 Orange Pi 3 LTS (H6) 上落实「GPIO 输入/中断」时，建议先跑最小例程验证时钟与串口，再接入本表列出的外设/命令；遇到异常按「供电→时钟→复位/BOOT→引脚复用→电平→协议」顺序排除。

## 易错点与边界条件

- 易错点：Linux 非硬实时，事件延迟/去抖需考虑；libgpiod v2 监视器/事件；sysfs 已弃用。
- 边界条件：电压 = raw*scale；BBB ADC 最大 1.8V；驱动 probe 后才有 iio 设备；量程/分压。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以全志 H3/H6/A64/D1 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 迁到 Linux pinmux/设备树/工具时：先核对目标平台 Pin Definitions/设备树中与「GPIO 输入/中断」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「GPIO 输入/中断」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

## 来源与口径

- Allwinner H3/H6/A64 User Manual & Datasheet（GPIO / pinctrl / CCU）
- Allwinner D1 User Manual（RISC-V，GPIO / pinctrl / 外设）
- Linux kernel sunxi-pinctrl & Allwinner devicetree bindings
- 全志 H3/H6/A64/D1 官方 SDK API 参考与例程（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：API 对照 / r01-allwinner-api-002](./r01-allwinner-api-002.md)

---

**上一篇**：[全志 H3/H6/A64/D1 API 对照速查表：PWM（sysfs）（Orange Pi P](./r01-allwinner-api-011.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[全志 H3/H6/A64/D1 错误码速查表：i2cdetect 显示大量 UU / 扫描变慢或](./r01-allwinner-error-001.md)
