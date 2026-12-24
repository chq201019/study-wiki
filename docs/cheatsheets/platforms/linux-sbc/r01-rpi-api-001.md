---
title: "树莓派 3/4/5/Zero API 对照速查表：固件/启动配置（Raspberry Pi 3B+）"
description: "树莓派 3/4/5/Zero API 对照速查表：固件/启动配置；适用 Raspberry Pi 3B+ 与 Raspberry Pi OS Bookworm/Trixie 64-bit / kernel 6.6/6.12；libgpiod v2.x / gpiozero。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/API 对照"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "API 对照"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "树莓派 3/4/5/Zero / Raspberry Pi 3B+ / Raspberry Pi OS Bookworm/Trixie 64-bit / kernel 6.6/6.12；libgpiod v2.x / gpiozero"
sources:
  - "Raspberry Pi Documentation: GPIO, Device Trees, config.txt（raspberrypi.com/documentation, 2026-12 核验）"
  - "BCM2711 ARM Peripherals Datasheet / BCM2712 & RP1 Documentation"
  - "Raspberry Pi OS Bookworm/Trixie Release Notes & Linux kernel 6.6/6.12 pinctrl docs"
  - "树莓派 3/4/5/Zero 官方 SDK API 参考与例程（2026-12 核验）"
---

# 树莓派 3/4/5/Zero API 对照速查表：固件/启动配置（Raspberry Pi 3B+）

> **适用型号/版本**：树莓派 3/4/5/Zero（代表型号：Raspberry Pi 3B+）｜ **SDK/工具链**：Raspberry Pi OS Bookworm/Trixie 64-bit / kernel 6.6/6.12；libgpiod v2.x / gpiozero ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：Raspberry Pi 3B+（树莓派 3/4/5/Zero）
- 芯片/内核：BCM2837 (A53) / BCM2711 (A72) / BCM2712 (A76) + RP1（Pi 5）
- 存储/SDK 版本：512 MB–8 GB LPDDR；启动介质 microSD / USB / NVMe（Pi 5）；Raspberry Pi OS Bookworm/Trixie 64-bit / kernel 6.6/6.12；libgpiod v2.x / gpiozero
- 文档版本：Raspberry Pi Documentation: GPIO, Device Trees, config.txt（raspberrypi.com/documentation, 2026-12 核验）
- 表型/平台组：API 对照（linux-sbc）
- 核验日期：2026-12-16

## 12 个核心要点

1. **固件/启动配置**：Shell 工具：`vcgencmd get_throttled；rpi-eeprom-update；/boot/firmware/config.txt`；C/Python 库：`RK: extlinux.conf/rkdeveloptool/linker；Allwinner: sunxi-fel/SPL；Jetson: jetson-io/flash.sh`；差异/注意：备份原引导/镜像；错 dtb/固件可能无法启动；串口 console 救砖；电源/散热。
2. **设备树 overlay（config.txt）** — Shell 工具写法：Pi: `dtoverlay=pwm,pin=12,func=4` 写入 /boot/firmware/config.txt；reboot；C/Python 库写法：其他平台: extlinux.conf / uEnv / dtb 覆盖；configfs overlay；dtc 编译；迁移边界：Pi 4/5/旧系统路径差异；overlay 参数查文档；修改前备份；dmesg 验证；注意初始化顺序/时钟与错误返回。
3. **PWM 配置（sysfs vs 库）**：Shell 工具 → Shell: /sys/class/pwm/pwmchip0；Python: 读写 sysfs；C: sysfs/新 pwm cdev；C/Python 库 → 设备树 overlay（如 dtoverlay=pwm-2chan）；Pi 5 RP1 差异；关键差异：period/duty_cycle 单位 ns；export/enable；不同内核/板卡 PWM 映射不同；封装时保留统一错误码与超时。
4. **CAN（shell）**：Shell 工具：`ip link set can0 up type can bitrate 500000；candump can0；cansend can0 123#1122`；C/Python 库：`C: socket(PF_CAN, SOCK_RAW, CAN_RAW) + bind + struct can_frame；Python python-can`；差异/注意：需 can-utils；CAN 控制器/overlay；120Ω 终端；bus-off；权限/网络命名空间。
5. **UART（shell）** — Shell 工具写法：stty -F /dev/ttyS0 115200 cs8 -cstopb -parenb raw -echo；cat /dev/ttyS0；minicom -D /dev/ttyUSB0 -b 115200；C/Python 库写法：C: open + termios tcsetattr/tcgetattr + read/write；Python pyserial.Serial(port, baudrate)；迁移边界：释放 console；TX/RX 交叉与共地；3.3V TTL；权限 dialout；USB-TTL 驱动；注意初始化顺序/时钟与错误返回。
6. **GPIO 输入/中断**：Shell 工具 → shell: gpioget -c gpiochip0 17 / gpiomon -c gpiochip0 17；C/Python 库 → Python: gpiozero Button(17).when_pressed / libgpiod edge events；sysfs（旧）；关键差异：Linux 非硬实时，事件延迟/去抖需考虑；libgpiod v2 监视器/事件；sysfs 已弃用；封装时保留统一错误码与超时。
7. **PWM（sysfs）**：Shell 工具：`echo 0 > /sys/class/pwm/pwmchip0/export；echo 1000000 > .../period；echo 500000 > .../duty_cycle；echo 1 > .../enable`；C/Python 库：`C/Python: 读写 sysfs 属性；新内核 PWM cdev ioctl/字符设备（按版本）`；差异/注意：period/duty 单位 ns；通道需先 export；overlay/pinctrl 使能；不同 SoC PWM 映射。
8. **I2C（shell）** — Shell 工具写法：i2cdetect -y 1；i2cget -y 1 0x3c 0x00；i2cset -y 1 0x3c 0x00 0xae；i2ctransfer -y 1 w1@0x3c 0x00 r2；C/Python 库写法：C: open /dev/i2c-1 + ioctl(I2C_SLAVE)/I2C_RDWR；Python smbus2.SMBus(1)/i2c_msg；迁移边界：i2c-tools SMBus 限制（如 32 字节）；使用 i2ctransfer/ioctl 组合读写；上拉与地址；权限 i2c 组；注意初始化顺序/时钟与错误返回。
9. **设备树 overlay（config.txt vs dtc）**：Shell 工具 → Pi: /boot/firmware/config.txt 中 dtoverlay=...；手动编译 dtc/fdtoverlay；C/Python 库 → RK/Allwinner: extlinux.conf/dts/dtb 或 uEnv.txt；设备树源在 SDK；关键差异：不同平台引导配置路径不同；备份原文件；修改后重启 dmesg 验证；封装时保留统一错误码与超时。
10. **网络配置**：Shell 工具：`nmcli device wifi connect SSID password ...；ip a；ssh user@host`；C/Python 库：`systemd-networkd .network/.link 文件；/etc/network/interfaces（旧）；wpa_supplicant`；差异/注意：首次启动可能需 importer/串口配置；IP 用 ip a/router；SSH 密钥；防火墙。
11. **用户/权限管理** — Shell 工具写法：usermod -aG gpio,i2c,spi,dialout,video,render \$USER；newgrp gpio；C/Python 库写法：udev 规则 /etc/udev/rules.d/99-mydev.rules；sudo 最小权限；迁移边界：组变更需重新登录；root 运行服务有风险；udev 触发/权限需 reload/reboot；注意初始化顺序/时钟与错误返回。
12. **系统服务**：Shell 工具 → systemd unit: /etc/systemd/system/app.service；systemctl daemon-reload；systemctl enable --now app；C/Python 库 → cron: crontab -e；SysV init（旧）；supervisord；关键差异：systemd 管理依赖/重启/日志；环境变量/工作目录；journalctl -u app -f；不要用 rc.local 管理新服务；封装时保留统一错误码与超时。

## 对照表

| 功能 | API A（Shell 工具） | API B（C/Python 库） | 差异/注意 |
| --- | --- | --- | --- |
| 固件/启动配置 | vcgencmd get_throttled；rpi-eeprom-update；/boot/firmware/config.txt | RK: extlinux.conf/rkdeveloptool/linker；Allwinner: sunxi-fel/SPL；Jetson: jetson-io/flash.sh | 备份原引导/镜像；错 dtb/固件可能无法启动；串口 console 救砖；电源/散热 |
| 设备树 overlay（config.txt） | Pi: 'dtoverlay=pwm,pin=12,func=4' 写入 /boot/firmware/config.txt；reboot | 其他平台: extlinux.conf / uEnv / dtb 覆盖；configfs overlay；dtc 编译 | Pi 4/5/旧系统路径差异；overlay 参数查文档；修改前备份；dmesg 验证 |
| PWM 配置（sysfs vs 库） | Shell: /sys/class/pwm/pwmchip0；Python: 读写 sysfs；C: sysfs/新 pwm cdev | 设备树 overlay（如 dtoverlay=pwm-2chan）；Pi 5 RP1 差异 | period/duty_cycle 单位 ns；export/enable；不同内核/板卡 PWM 映射不同 |
| CAN（shell） | ip link set can0 up type can bitrate 500000；candump can0；cansend can0 123#1122 | C: socket(PF_CAN, SOCK_RAW, CAN_RAW) + bind + struct can_frame；Python python-can | 需 can-utils；CAN 控制器/overlay；120Ω 终端；bus-off；权限/网络命名空间 |
| UART（shell） | stty -F /dev/ttyS0 115200 cs8 -cstopb -parenb raw -echo；cat /dev/ttyS0；minicom -D /dev/ttyUSB0 -b 115200 | C: open + termios tcsetattr/tcgetattr + read/write；Python pyserial.Serial(port, baudrate) | 释放 console；TX/RX 交叉与共地；3.3V TTL；权限 dialout；USB-TTL 驱动 |
| GPIO 输入/中断 | shell: gpioget -c gpiochip0 17 / gpiomon -c gpiochip0 17 | Python: gpiozero Button(17).when_pressed / libgpiod edge events；sysfs（旧） | Linux 非硬实时，事件延迟/去抖需考虑；libgpiod v2 监视器/事件；sysfs 已弃用 |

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

阅读顺序建议：先看 12 个核心要点建立树莓派 3/4/5/Zero「固件/启动配置」边界，再查对照表定位引脚/寄存器/命令，最后按命令片段在 Raspberry Pi 3B+ 上小步验证并记录版本与日期。

## 易错点与边界条件

- 易错点：备份原引导/镜像；错 dtb/固件可能无法启动；串口 console 救砖；电源/散热。
- 边界条件：Pi 4/5/旧系统路径差异；overlay 参数查文档；修改前备份；dmesg 验证。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以树莓派 3/4/5/Zero 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从树莓派 3/4/5/Zero 迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 时：先核对目标平台 Pin Definitions/设备树中与「固件/启动配置」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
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
- [相关速查表：API 对照 / r01-rpi-api-011](./r01-rpi-api-011.md)

---

**上一篇**：[RK3568/RK3566/RK3588 模块接线速查表：I2S 音频 codec/功放（Fir](./r01-rockchip-wiring-012.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[树莓派 3/4/5/Zero API 对照速查表：GPIO 中断/事件（libgpiod）（Ra](./r01-rpi-api-002.md)
