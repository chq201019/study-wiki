---
title: "树莓派 3/4/5/Zero API 对照速查表：网络配置（Raspberry Pi 3B+）"
description: "树莓派 3/4/5/Zero API 对照速查表：网络配置；适用 Raspberry Pi 3B+ 与 Raspberry Pi OS Bookworm/Trixie 64-bit / kernel 6.6/6.12；libgpiod v2.x / gpiozero。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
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

# 树莓派 3/4/5/Zero API 对照速查表：网络配置（Raspberry Pi 3B+）

> **适用型号/版本**：树莓派 3/4/5/Zero（代表型号：Raspberry Pi 3B+）｜ **SDK/工具链**：Raspberry Pi OS Bookworm/Trixie 64-bit / kernel 6.6/6.12；libgpiod v2.x / gpiozero ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：Raspberry Pi 3B+（树莓派 3/4/5/Zero）
- 芯片/内核：BCM2837 (A53) / BCM2711 (A72) / BCM2712 (A76) + RP1（Pi 5）
- 存储/SDK 版本：512 MB–8 GB LPDDR；启动介质 microSD / USB / NVMe（Pi 5）；Raspberry Pi OS Bookworm/Trixie 64-bit / kernel 6.6/6.12；libgpiod v2.x / gpiozero
- 文档版本：Raspberry Pi Documentation: GPIO, Device Trees, config.txt（raspberrypi.com/documentation, 2026-12 核验）
- 表型/平台组：API 对照（linux-sbc）
- 核验日期：2026-12-16

## 12 个核心要点

1. **网络配置**：Shell 工具：`nmcli device wifi connect SSID password ...；ip a；ssh user@host`；C/Python 库：`systemd-networkd .network/.link 文件；/etc/network/interfaces（旧）；wpa_supplicant`；差异/注意：首次启动可能需 importer/串口配置；IP 用 ip a/router；SSH 密钥；防火墙。
2. **PWM 配置（sysfs vs 库）** — Shell 工具写法：Shell: /sys/class/pwm/pwmchip0；Python: 读写 sysfs；C: sysfs/新 pwm cdev；C/Python 库写法：设备树 overlay（如 dtoverlay=pwm-2chan）；Pi 5 RP1 差异；迁移边界：period/duty_cycle 单位 ns；export/enable；不同内核/板卡 PWM 映射不同；注意初始化顺序/时钟与错误返回。
3. **GPIO 中断/事件（libgpiod）**：Shell 工具 → Shell: gpiomon -c gpiochip0 17；Python: gpiozero Button(17).when_pressed；C: libgpiod edge request；C/Python 库 → sysfs: /sys/class/gpio/gpioN/edge + poll（旧，已弃用）；关键差异：Linux 非硬实时；libgpiod v2 请求/事件 API；去抖与回调线程；用户组权限；封装时保留统一错误码与超时。
4. **GPIO 输入/中断**：Shell 工具：`shell: gpioget -c gpiochip0 17 / gpiomon -c gpiochip0 17`；C/Python 库：`Python: gpiozero Button(17).when_pressed / libgpiod edge events；sysfs（旧）`；差异/注意：Linux 非硬实时，事件延迟/去抖需考虑；libgpiod v2 监视器/事件；sysfs 已弃用。
5. **交叉编译** — Shell 工具写法：aarch64-linux-gnu-gcc -O2 app.c -o app；arm-linux-gnueabihf-gcc（32-bit armhf）；riscv64-linux-gnu-gcc（D1）；C/Python 库写法：CMake toolchain 文件；容器/sysroot；Python 纯脚本可直接运行；迁移边界：架构/libc 匹配；依赖库拷贝/sysroot；内核模块需目标内核头文件；注意初始化顺序/时钟与错误返回。
6. **设备树 overlay（config.txt）**：Shell 工具 → Pi: `dtoverlay=pwm,pin=12,func=4` 写入 /boot/firmware/config.txt；reboot；C/Python 库 → 其他平台: extlinux.conf / uEnv / dtb 覆盖；configfs overlay；dtc 编译；关键差异：Pi 4/5/旧系统路径差异；overlay 参数查文档；修改前备份；dmesg 验证；封装时保留统一错误码与超时。
7. **GPIO 引脚/功能查询**：Shell 工具：`gpioinfo；pinctrl（若安装）；cat /proc/device-tree/...`；C/Python 库：`sysfs（旧）；设备树节点查看；厂商工具（raspi-gpio 旧/beaglebone config-pin）`；差异/注意：不同 SoC 工具/命名不同；复用功能需设备树/pinctrl 配置；引脚冲突先查占用。
8. **UART/串口（termios vs pyserial）** — Shell 工具写法：Shell: stty -F /dev/ttyS0 115200 raw -echo；C: termios/cfsetispeed；Python: serial.Serial('/dev/ttyS0', 115200)；C/Python 库写法：console 占用需释放；/dev/serial0 软链接；3.3V TTL；迁移边界：波特率/TX-RX 交叉/GND；权限 dialout；minicom/picocom 交互；注意初始化顺序/时钟与错误返回。
9. **PWM（sysfs）**：Shell 工具 → echo 0 > /sys/class/pwm/pwmchip0/export；echo 1000000 > .../period；echo 500000 > .../duty_cycle；echo 1 > .../enable；C/Python 库 → C/Python: 读写 sysfs 属性；新内核 PWM cdev ioctl/字符设备（按版本）；关键差异：period/duty 单位 ns；通道需先 export；overlay/pinctrl 使能；不同 SoC PWM 映射；封装时保留统一错误码与超时。
10. **UART（shell）**：Shell 工具：`stty -F /dev/ttyS0 115200 cs8 -cstopb -parenb raw -echo；cat /dev/ttyS0；minicom -D /dev/ttyUSB0 -b 115200`；C/Python 库：`C: open + termios tcsetattr/tcgetattr + read/write；Python pyserial.Serial(port, baudrate)`；差异/注意：释放 console；TX/RX 交叉与共地；3.3V TTL；权限 dialout；USB-TTL 驱动。
11. **I2C 读写（i2ctransfer vs smbus2）** — Shell 工具写法：Shell: i2ctransfer -y 1 w1@0x3c 0x00 r2；C: ioctl I2C_RDWR；Python: smbus2.SMBus(1).read_i2c_block_data；C/Python 库写法：旧 i2cget/i2cset：受 SMBus 32 字节/寄存器命令限制；迁移边界：组合写读用 i2ctransfer/ioctl；地址 7-bit；上拉/电平；错误 EIO 排查；注意初始化顺序/时钟与错误返回。
12. **系统服务**：Shell 工具 → systemd unit: /etc/systemd/system/app.service；systemctl daemon-reload；systemctl enable --now app；C/Python 库 → cron: crontab -e；SysV init（旧）；supervisord；关键差异：systemd 管理依赖/重启/日志；环境变量/工作目录；journalctl -u app -f；不要用 rc.local 管理新服务；封装时保留统一错误码与超时。

## 对照表

| 功能 | API A（Shell 工具） | API B（C/Python 库） | 差异/注意 |
| --- | --- | --- | --- |
| 网络配置 | nmcli device wifi connect SSID password ...；ip a；ssh user@host | systemd-networkd .network/.link 文件；/etc/network/interfaces（旧）；wpa_supplicant | 首次启动可能需 importer/串口配置；IP 用 ip a/router；SSH 密钥；防火墙 |
| PWM 配置（sysfs vs 库） | Shell: /sys/class/pwm/pwmchip0；Python: 读写 sysfs；C: sysfs/新 pwm cdev | 设备树 overlay（如 dtoverlay=pwm-2chan）；Pi 5 RP1 差异 | period/duty_cycle 单位 ns；export/enable；不同内核/板卡 PWM 映射不同 |
| GPIO 中断/事件（libgpiod） | Shell: gpiomon -c gpiochip0 17；Python: gpiozero Button(17).when_pressed；C: libgpiod edge request | sysfs: /sys/class/gpio/gpioN/edge + poll（旧，已弃用） | Linux 非硬实时；libgpiod v2 请求/事件 API；去抖与回调线程；用户组权限 |
| GPIO 输入/中断 | shell: gpioget -c gpiochip0 17 / gpiomon -c gpiochip0 17 | Python: gpiozero Button(17).when_pressed / libgpiod edge events；sysfs（旧） | Linux 非硬实时，事件延迟/去抖需考虑；libgpiod v2 监视器/事件；sysfs 已弃用 |
| 交叉编译 | aarch64-linux-gnu-gcc -O2 app.c -o app；arm-linux-gnueabihf-gcc（32-bit armhf）；riscv64-linux-gnu-gcc（D1） | CMake toolchain 文件；容器/sysroot；Python 纯脚本可直接运行 | 架构/libc 匹配；依赖库拷贝/sysroot；内核模块需目标内核头文件 |
| 设备树 overlay（config.txt） | Pi: 'dtoverlay=pwm,pin=12,func=4' 写入 /boot/firmware/config.txt；reboot | 其他平台: extlinux.conf / uEnv / dtb 覆盖；configfs overlay；dtc 编译 | Pi 4/5/旧系统路径差异；overlay 参数查文档；修改前备份；dmesg 验证 |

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

本页聚焦树莓派 3/4/5/Zero 的「网络配置」：设计/调试阶段先核对数据手册对应章节与板卡原理图，保留 Raspberry Pi 3B+ 的调试与恢复入口；量产前对电气边界、错误码与命令版本做二次复核。

## 易错点与边界条件

- 易错点：首次启动可能需 importer/串口配置；IP 用 ip a/router；SSH 密钥；防火墙。
- 边界条件：period/duty_cycle 单位 ns；export/enable；不同内核/板卡 PWM 映射不同。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以树莓派 3/4/5/Zero 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 迁到 Linux pinmux/设备树/工具时：先核对目标平台 Pin Definitions/设备树中与「网络配置」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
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
- [相关速查表：API 对照 / r01-rpi-api-001](./r01-rpi-api-001.md)

---

**上一篇**：[树莓派 3/4/5/Zero API 对照速查表：GPIO 引脚/功能查询（Raspberry](./r01-rpi-api-005.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[树莓派 3/4/5/Zero API 对照速查表：I2C（shell）（Raspberry Pi](./r01-rpi-api-007.md)
