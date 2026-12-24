---
title: "树莓派 3/4/5/Zero API 对照速查表：CAN（shell）（Raspberry Pi Zero W）"
description: "树莓派 3/4/5/Zero API 对照速查表：CAN（shell）；适用 Raspberry Pi Zero W 与 Raspberry Pi OS Bookworm/Trixie 64-bit / kernel 6.6/6.12；libgpiod v2.x / gpiozero。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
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

# 树莓派 3/4/5/Zero API 对照速查表：CAN（shell）（Raspberry Pi Zero W）

> **适用型号/版本**：树莓派 3/4/5/Zero（代表型号：Raspberry Pi Zero W）｜ **SDK/工具链**：Raspberry Pi OS Bookworm/Trixie 64-bit / kernel 6.6/6.12；libgpiod v2.x / gpiozero ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：Raspberry Pi Zero W（树莓派 3/4/5/Zero）
- 芯片/内核：BCM2837 (A53) / BCM2711 (A72) / BCM2712 (A76) + RP1（Pi 5）
- 存储/SDK 版本：512 MB–8 GB LPDDR；启动介质 microSD / USB / NVMe（Pi 5）；Raspberry Pi OS Bookworm/Trixie 64-bit / kernel 6.6/6.12；libgpiod v2.x / gpiozero
- 文档版本：Raspberry Pi Documentation: GPIO, Device Trees, config.txt（raspberrypi.com/documentation, 2026-12 核验）
- 表型/平台组：API 对照（linux-sbc）
- 核验日期：2026-12-16

## 12 个核心要点

1. **CAN（shell）**：Shell 工具：`ip link set can0 up type can bitrate 500000；candump can0；cansend can0 123#1122`；C/Python 库：`C: socket(PF_CAN, SOCK_RAW, CAN_RAW) + bind + struct can_frame；Python python-can`；差异/注意：需 can-utils；CAN 控制器/overlay；120Ω 终端；bus-off；权限/网络命名空间。
2. **系统服务** — Shell 工具写法：systemd unit: /etc/systemd/system/app.service；systemctl daemon-reload；systemctl enable --now app；C/Python 库写法：cron: crontab -e；SysV init（旧）；supervisord；迁移边界：systemd 管理依赖/重启/日志；环境变量/工作目录；journalctl -u app -f；不要用 rc.local 管理新服务；注意初始化顺序/时钟与错误返回。
3. **I2C 读写（i2ctransfer vs smbus2）**：Shell 工具 → Shell: i2ctransfer -y 1 w1@0x3c 0x00 r2；C: ioctl I2C_RDWR；Python: smbus2.SMBus(1).read_i2c_block_data；C/Python 库 → 旧 i2cget/i2cset：受 SMBus 32 字节/寄存器命令限制；关键差异：组合写读用 i2ctransfer/ioctl；地址 7-bit；上拉/电平；错误 EIO 排查；封装时保留统一错误码与超时。
4. **串口调试**：Shell 工具：`minicom -D /dev/ttyUSB0 -b 115200；picocom -b 115200 /dev/ttyUSB0`；C/Python 库：`screen /dev/ttyUSB0 115200；stty；Python pyserial`；差异/注意：权限 dialout；console 占用；3.3V TTL vs RS232；TX/RX 交叉 + GND；退出快捷键。
5. **本机编译/打包** — Shell 工具写法：gcc -O2 app.c -o app；cmake -B build && cmake --build build；scp app user@host:~/；C/Python 库写法：交叉工具链/静态链接；容器 arm64v8/debian；qemu-user chroot；迁移边界：目标架构/libc；动态库依赖用 ldd 查；权限/执行位；systemd 启动路径；注意初始化顺序/时钟与错误返回。
6. **GPIO 引脚/功能查询**：Shell 工具 → gpioinfo；pinctrl（若安装）；cat /proc/device-tree/...；C/Python 库 → sysfs（旧）；设备树节点查看；厂商工具（raspi-gpio 旧/beaglebone config-pin）；关键差异：不同 SoC 工具/命名不同；复用功能需设备树/pinctrl 配置；引脚冲突先查占用；封装时保留统一错误码与超时。
7. **GPIO 中断/事件（libgpiod）**：Shell 工具：`Shell: gpiomon -c gpiochip0 17；Python: gpiozero Button(17).when_pressed；C: libgpiod edge request`；C/Python 库：`sysfs: /sys/class/gpio/gpioN/edge + poll（旧，已弃用）`；差异/注意：Linux 非硬实时；libgpiod v2 请求/事件 API；去抖与回调线程；用户组权限。
8. **用户/权限管理** — Shell 工具写法：usermod -aG gpio,i2c,spi,dialout,video,render \$USER；newgrp gpio；C/Python 库写法：udev 规则 /etc/udev/rules.d/99-mydev.rules；sudo 最小权限；迁移边界：组变更需重新登录；root 运行服务有风险；udev 触发/权限需 reload/reboot；注意初始化顺序/时钟与错误返回。
9. **GPIO 输入/中断**：Shell 工具 → shell: gpioget -c gpiochip0 17 / gpiomon -c gpiochip0 17；C/Python 库 → Python: gpiozero Button(17).when_pressed / libgpiod edge events；sysfs（旧）；关键差异：Linux 非硬实时，事件延迟/去抖需考虑；libgpiod v2 监视器/事件；sysfs 已弃用；封装时保留统一错误码与超时。
10. **内核模块**：Shell 工具：`make -C /lib/modules/$(uname -r)/build M=$PWD modules；sudo insmod app.ko；dmesg | tail`；C/Python 库：`内核树内驱动：Kconfig/Makefile + dt compatible；modprobe 依赖/别名`；差异/注意：内核头文件/版本匹配；MODULE_LICENSE；probe 错误看 dmesg；安全启动签名。
11. **PWM（sysfs）** — Shell 工具写法：echo 0 > /sys/class/pwm/pwmchip0/export；echo 1000000 > .../period；echo 500000 > .../duty_cycle；echo 1 > .../enable；C/Python 库写法：C/Python: 读写 sysfs 属性；新内核 PWM cdev ioctl/字符设备（按版本）；迁移边界：period/duty 单位 ns；通道需先 export；overlay/pinctrl 使能；不同 SoC PWM 映射；注意初始化顺序/时钟与错误返回。
12. **PWM 配置（sysfs vs 库）**：Shell 工具 → Shell: /sys/class/pwm/pwmchip0；Python: 读写 sysfs；C: sysfs/新 pwm cdev；C/Python 库 → 设备树 overlay（如 dtoverlay=pwm-2chan）；Pi 5 RP1 差异；关键差异：period/duty_cycle 单位 ns；export/enable；不同内核/板卡 PWM 映射不同；封装时保留统一错误码与超时。

## 对照表

| 功能 | API A（Shell 工具） | API B（C/Python 库） | 差异/注意 |
| --- | --- | --- | --- |
| CAN（shell） | ip link set can0 up type can bitrate 500000；candump can0；cansend can0 123#1122 | C: socket(PF_CAN, SOCK_RAW, CAN_RAW) + bind + struct can_frame；Python python-can | 需 can-utils；CAN 控制器/overlay；120Ω 终端；bus-off；权限/网络命名空间 |
| 系统服务 | systemd unit: /etc/systemd/system/app.service；systemctl daemon-reload；systemctl enable --now app | cron: crontab -e；SysV init（旧）；supervisord | systemd 管理依赖/重启/日志；环境变量/工作目录；journalctl -u app -f；不要用 rc.local 管理新服务 |
| I2C 读写（i2ctransfer vs smbus2） | Shell: i2ctransfer -y 1 w1@0x3c 0x00 r2；C: ioctl I2C_RDWR；Python: smbus2.SMBus(1).read_i2c_block_data | 旧 i2cget/i2cset：受 SMBus 32 字节/寄存器命令限制 | 组合写读用 i2ctransfer/ioctl；地址 7-bit；上拉/电平；错误 EIO 排查 |
| 串口调试 | minicom -D /dev/ttyUSB0 -b 115200；picocom -b 115200 /dev/ttyUSB0 | screen /dev/ttyUSB0 115200；stty；Python pyserial | 权限 dialout；console 占用；3.3V TTL vs RS232；TX/RX 交叉 + GND；退出快捷键 |
| 本机编译/打包 | gcc -O2 app.c -o app；cmake -B build && cmake --build build；scp app user@host:~/ | 交叉工具链/静态链接；容器 arm64v8/debian；qemu-user chroot | 目标架构/libc；动态库依赖用 ldd 查；权限/执行位；systemd 启动路径 |
| GPIO 引脚/功能查询 | gpioinfo；pinctrl（若安装）；cat /proc/device-tree/... | sysfs（旧）；设备树节点查看；厂商工具（raspi-gpio 旧/beaglebone config-pin） | 不同 SoC 工具/命名不同；复用功能需设备树/pinctrl 配置；引脚冲突先查占用 |

## 命令 / 代码片段

```bash
# 树莓派 3/4/5/Zero 引脚与总线排查片段
gpiodetect
gpioinfo | head -40
i2cdetect -y 1 2>/dev/null || true
ls /dev/spidev* /dev/i2c-* 2>/dev/null || true
cat /proc/device-tree/model 2>/dev/null || true
# 备注：CAN（shell）；修改 /boot/firmware/config.txt 或设备树 overlay 后需重启
```

## 使用与核验建议

把本表与相邻的引脚映射/外设/错误码表配合使用：树莓派 3/4/5/Zero 的「CAN（shell）」往往牵涉时钟、复用与电平三处约束，Raspberry Pi Zero W 上板前请逐项核对并保存测量截图/日志摘要。

## 易错点与边界条件

- 易错点：需 can-utils；CAN 控制器/overlay；120Ω 终端；bus-off；权限/网络命名空间。
- 边界条件：systemd 管理依赖/重启/日志；环境变量/工作目录；journalctl -u app -f；不要用 rc.local 管理新服务。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以树莓派 3/4/5/Zero 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从全志 H3/H6/A64/D1 迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 时：先核对目标平台 Pin Definitions/设备树中与「CAN（shell）」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「CAN（shell）」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：API 对照 / r01-rpi-api-009](./r01-rpi-api-009.md)

---

**上一篇**：[树莓派 3/4/5/Zero API 对照速查表：用户/权限管理（Raspberry Pi Ze](./r01-rpi-api-009.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[树莓派 3/4/5/Zero API 对照速查表：UART/串口（termios vs pyse](./r01-rpi-api-011.md)
