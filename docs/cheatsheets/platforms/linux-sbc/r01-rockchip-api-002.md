---
title: "RK3568/RK3566/RK3588 API 对照速查表：CAN（shell）（Orange Pi 3B (RK3566)）"
description: "RK3568/RK3566/RK3588 API 对照速查表：CAN（shell）；适用 Orange Pi 3B (RK3566) 与 Debian 11/12 / Armbian / Rockchip Linux 5.10/6.1；libgpiod v2.x；rkdeveloptool。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/API 对照"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "API 对照"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "RK3568/RK3566/RK3588 / Orange Pi 3B (RK3566) / Debian 11/12 / Armbian / Rockchip Linux 5.10/6.1；libgpiod v2.x；rkdeveloptool"
sources:
  - "Rockchip RK3568 Technical Reference Manual Part1/Part2（GPIO / IOMUX / PMU / 外设）"
  - "Rockchip RK3588 Technical Reference Manual（2026-12 核验版）"
  - "Rockchip Linux SDK Documentation: pinctrl, dts, rkdeveloptool"
  - "RK3568/RK3566/RK3588 官方 SDK API 参考与例程（2026-12 核验）"
---

# RK3568/RK3566/RK3588 API 对照速查表：CAN（shell）（Orange Pi 3B (RK3566)）

> **适用型号/版本**：RK3568/RK3566/RK3588（代表型号：Orange Pi 3B (RK3566)）｜ **SDK/工具链**：Debian 11/12 / Armbian / Rockchip Linux 5.10/6.1；libgpiod v2.x；rkdeveloptool ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：Orange Pi 3B (RK3566)（RK3568/RK3566/RK3588）
- 芯片/内核：RK3568 4×Cortex-A55 2.0GHz；RK3588 4×A76 + 4×A55
- 存储/SDK 版本：2–16 GB LPDDR4/4X；eMMC / SPI NOR / microSD 启动；Debian 11/12 / Armbian / Rockchip Linux 5.10/6.1；libgpiod v2.x；rkdeveloptool
- 文档版本：Rockchip RK3568 Technical Reference Manual Part1/Part2（GPIO / IOMUX / PMU / 外设）
- 表型/平台组：API 对照（linux-sbc）
- 核验日期：2026-12-16

## 12 个核心要点

1. **CAN（shell）**：Shell 工具：`ip link set can0 up type can bitrate 500000；candump can0；cansend can0 123#1122`；C/Python 库：`C: socket(PF_CAN, SOCK_RAW, CAN_RAW) + bind + struct can_frame；Python python-can`；差异/注意：需 can-utils；CAN 控制器/overlay；120Ω 终端；bus-off；权限/网络命名空间。
2. **GPIO 输入/中断** — Shell 工具写法：shell: gpioget -c gpiochip0 17 / gpiomon -c gpiochip0 17；C/Python 库写法：Python: gpiozero Button(17).when_pressed / libgpiod edge events；sysfs（旧）；迁移边界：Linux 非硬实时，事件延迟/去抖需考虑；libgpiod v2 监视器/事件；sysfs 已弃用；注意初始化顺序/时钟与错误返回。
3. **I2C（shell）**：Shell 工具 → i2cdetect -y 1；i2cget -y 1 0x3c 0x00；i2cset -y 1 0x3c 0x00 0xae；i2ctransfer -y 1 w1@0x3c 0x00 r2；C/Python 库 → C: open /dev/i2c-1 + ioctl(I2C_SLAVE)/I2C_RDWR；Python smbus2.SMBus(1)/i2c_msg；关键差异：i2c-tools SMBus 限制（如 32 字节）；使用 i2ctransfer/ioctl 组合读写；上拉与地址；权限 i2c 组；封装时保留统一错误码与超时。
4. **网络配置**：Shell 工具：`nmcli device wifi connect SSID password ...；ip a；ssh user@host`；C/Python 库：`systemd-networkd .network/.link 文件；/etc/network/interfaces（旧）；wpa_supplicant`；差异/注意：首次启动可能需 importer/串口配置；IP 用 ip a/router；SSH 密钥；防火墙。
5. **ADC/IIO 读取** — Shell 工具写法：cat /sys/bus/iio/devices/iio:device0/in_voltage0_raw；cat .../in_voltage_scale；C/Python 库写法：Python: pyiio/直接读 sysfs；C: libiio iio_buffer；外接 ADS1115 走 I2C；迁移边界：电压 = raw*scale；BBB ADC 最大 1.8V；驱动 probe 后才有 iio 设备；量程/分压；注意初始化顺序/时钟与错误返回。
6. **固件/启动配置**：Shell 工具 → vcgencmd get_throttled；rpi-eeprom-update；/boot/firmware/config.txt；C/Python 库 → RK: extlinux.conf/rkdeveloptool/linker；Allwinner: sunxi-fel/SPL；Jetson: jetson-io/flash.sh；关键差异：备份原引导/镜像；错 dtb/固件可能无法启动；串口 console 救砖；电源/散热；封装时保留统一错误码与超时。
7. **SPI（shell）**：Shell 工具：`spidev_test -D /dev/spidev0.0 -v -s 1000000；ls /dev/spidev*`；C/Python 库：`C: open /dev/spidev0.0 + ioctl SPI_IOC_WR_MODE/SPI_IOC_MESSAGE；Python spidev.SpiDev(0,0)`；差异/注意：设备树启 spidev；模式/速率/位宽；CS 数量；回环测试 MOSI-MISO；权限 spi 组。
8. **串口调试** — Shell 工具写法：minicom -D /dev/ttyUSB0 -b 115200；picocom -b 115200 /dev/ttyUSB0；C/Python 库写法：screen /dev/ttyUSB0 115200；stty；Python pyserial；迁移边界：权限 dialout；console 占用；3.3V TTL vs RS232；TX/RX 交叉 + GND；退出快捷键；注意初始化顺序/时钟与错误返回。
9. **内核模块**：Shell 工具 → make -C /lib/modules/\$(uname -r)/build M=\$PWD modules；sudo insmod app.ko；dmesg | tail；C/Python 库 → 内核树内驱动：Kconfig/Makefile + dt compatible；modprobe 依赖/别名；关键差异：内核头文件/版本匹配；MODULE_LICENSE；probe 错误看 dmesg；安全启动签名；封装时保留统一错误码与超时。
10. **系统服务**：Shell 工具：`systemd unit: /etc/systemd/system/app.service；systemctl daemon-reload；systemctl enable --now app`；C/Python 库：`cron: crontab -e；SysV init（旧）；supervisord`；差异/注意：systemd 管理依赖/重启/日志；环境变量/工作目录；journalctl -u app -f；不要用 rc.local 管理新服务。
11. **PWM（sysfs）** — Shell 工具写法：echo 0 > /sys/class/pwm/pwmchip0/export；echo 1000000 > .../period；echo 500000 > .../duty_cycle；echo 1 > .../enable；C/Python 库写法：C/Python: 读写 sysfs 属性；新内核 PWM cdev ioctl/字符设备（按版本）；迁移边界：period/duty 单位 ns；通道需先 export；overlay/pinctrl 使能；不同 SoC PWM 映射；注意初始化顺序/时钟与错误返回。
12. **本机编译/打包**：Shell 工具 → gcc -O2 app.c -o app；cmake -B build && cmake --build build；scp app user@host:~/；C/Python 库 → 交叉工具链/静态链接；容器 arm64v8/debian；qemu-user chroot；关键差异：目标架构/libc；动态库依赖用 ldd 查；权限/执行位；systemd 启动路径；封装时保留统一错误码与超时。

## 对照表

| 功能 | API A（Shell 工具） | API B（C/Python 库） | 差异/注意 |
| --- | --- | --- | --- |
| CAN（shell） | ip link set can0 up type can bitrate 500000；candump can0；cansend can0 123#1122 | C: socket(PF_CAN, SOCK_RAW, CAN_RAW) + bind + struct can_frame；Python python-can | 需 can-utils；CAN 控制器/overlay；120Ω 终端；bus-off；权限/网络命名空间 |
| GPIO 输入/中断 | shell: gpioget -c gpiochip0 17 / gpiomon -c gpiochip0 17 | Python: gpiozero Button(17).when_pressed / libgpiod edge events；sysfs（旧） | Linux 非硬实时，事件延迟/去抖需考虑；libgpiod v2 监视器/事件；sysfs 已弃用 |
| I2C（shell） | i2cdetect -y 1；i2cget -y 1 0x3c 0x00；i2cset -y 1 0x3c 0x00 0xae；i2ctransfer -y 1 w1@0x3c 0x00 r2 | C: open /dev/i2c-1 + ioctl(I2C_SLAVE)/I2C_RDWR；Python smbus2.SMBus(1)/i2c_msg | i2c-tools SMBus 限制（如 32 字节）；使用 i2ctransfer/ioctl 组合读写；上拉与地址；权限 i2c 组 |
| 网络配置 | nmcli device wifi connect SSID password ...；ip a；ssh user@host | systemd-networkd .network/.link 文件；/etc/network/interfaces（旧）；wpa_supplicant | 首次启动可能需 importer/串口配置；IP 用 ip a/router；SSH 密钥；防火墙 |
| ADC/IIO 读取 | cat /sys/bus/iio/devices/iio:device0/in_voltage0_raw；cat .../in_voltage_scale | Python: pyiio/直接读 sysfs；C: libiio iio_buffer；外接 ADS1115 走 I2C | 电压 = raw*scale；BBB ADC 最大 1.8V；驱动 probe 后才有 iio 设备；量程/分压 |
| 固件/启动配置 | vcgencmd get_throttled；rpi-eeprom-update；/boot/firmware/config.txt | RK: extlinux.conf/rkdeveloptool/linker；Allwinner: sunxi-fel/SPL；Jetson: jetson-io/flash.sh | 备份原引导/镜像；错 dtb/固件可能无法启动；串口 console 救砖；电源/散热 |

## 命令 / 代码片段

```bash
# RK3568/RK3566/RK3588 引脚与总线排查片段
gpiodetect
gpioinfo | head -40
i2cdetect -y 1 2>/dev/null || true
ls /dev/spidev* /dev/i2c-* 2>/dev/null || true
cat /proc/device-tree/model 2>/dev/null || true
# 备注：CAN（shell）；修改 /boot/firmware/config.txt 或设备树 overlay 后需重启
```

## 使用与核验建议

把本表与相邻的引脚映射/外设/错误码表配合使用：RK3568/RK3566/RK3588 的「CAN（shell）」往往牵涉时钟、复用与电平三处约束，Orange Pi 3B (RK3566) 上板前请逐项核对并保存测量截图/日志摘要。

## 易错点与边界条件

- 易错点：需 can-utils；CAN 控制器/overlay；120Ω 终端；bus-off；权限/网络命名空间。
- 边界条件：Linux 非硬实时，事件延迟/去抖需考虑；libgpiod v2 监视器/事件；sysfs 已弃用。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 RK3568/RK3566/RK3588 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 RK3568/RK3566/RK3588 迁到全志 H3/H6/A64/D1 时：先核对目标平台 Pin Definitions/设备树中与「CAN（shell）」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「CAN（shell）」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

## 来源与口径

- Rockchip RK3568 Technical Reference Manual Part1/Part2（GPIO / IOMUX / PMU / 外设）
- Rockchip RK3588 Technical Reference Manual（2026-12 核验版）
- Rockchip Linux SDK Documentation: pinctrl, dts, rkdeveloptool
- RK3568/RK3566/RK3588 官方 SDK API 参考与例程（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：API 对照 / r01-rockchip-api-011](./r01-rockchip-api-011.md)

---

**上一篇**：[RK3568/RK3566/RK3588 API 对照速查表：GPIO 输出（shell/lib](./r01-rockchip-api-001.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[RK3568/RK3566/RK3588 API 对照速查表：网络配置（Rock 5B (RK3](./r01-rockchip-api-003.md)
