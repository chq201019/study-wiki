---
title: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson API 对照速查表：GPIO 输入/中断（NanoPi R5S）"
description: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson API 对照速查表：GPIO 输入/中断；适用 NanoPi R5S 与 Debian / Ubuntu / Armbian / JetPack 6.x；libgpiod v2.x；config-pin / Jetson.GPIO。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/API 对照"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "API 对照"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson / NanoPi R5S / Debian / Ubuntu / Armbian / JetPack 6.x；libgpiod v2.x；config-pin / Jetson.GPIO"
sources:
  - "BeagleBone Black System Reference Manual Rev C（P8/P9 header & pinmux）"
  - "NVIDIA Jetson Linux Developer Guide & Jetson Orin Nano Carrier Board Spec（2026-12 核验）"
  - "LicheeRV Dock / NanoPi / Orange Pi Hardware Documentation（2026-12 核验）"
  - "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 官方 SDK API 参考与例程（2026-12 核验）"
---

# BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson API 对照速查表：GPIO 输入/中断（NanoPi R5S）

> **适用型号/版本**：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson（代表型号：NanoPi R5S）｜ **SDK/工具链**：Debian / Ubuntu / Armbian / JetPack 6.x；libgpiod v2.x；config-pin / Jetson.GPIO ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：NanoPi R5S（BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson）
- 芯片/内核：Cortex-A7/A53/A55/A76/A78 + RISC-V（按板卡）
- 存储/SDK 版本：512 MB–16 GB LPDDR/DDR；microSD / eMMC / NVMe 启动；Debian / Ubuntu / Armbian / JetPack 6.x；libgpiod v2.x；config-pin / Jetson.GPIO
- 文档版本：BeagleBone Black System Reference Manual Rev C（P8/P9 header & pinmux）
- 表型/平台组：API 对照（linux-sbc）
- 核验日期：2026-12-16

## 12 个核心要点

1. **GPIO 输入/中断**：Shell 工具：`shell: gpioget -c gpiochip0 17 / gpiomon -c gpiochip0 17`；C/Python 库：`Python: gpiozero Button(17).when_pressed / libgpiod edge events；sysfs（旧）`；差异/注意：Linux 非硬实时，事件延迟/去抖需考虑；libgpiod v2 监视器/事件；sysfs 已弃用。
2. **UART（shell）** — Shell 工具写法：stty -F /dev/ttyS0 115200 cs8 -cstopb -parenb raw -echo；cat /dev/ttyS0；minicom -D /dev/ttyUSB0 -b 115200；C/Python 库写法：C: open + termios tcsetattr/tcgetattr + read/write；Python pyserial.Serial(port, baudrate)；迁移边界：释放 console；TX/RX 交叉与共地；3.3V TTL；权限 dialout；USB-TTL 驱动；注意初始化顺序/时钟与错误返回。
3. **内核模块**：Shell 工具 → make -C /lib/modules/\$(uname -r)/build M=\$PWD modules；sudo insmod app.ko；dmesg | tail；C/Python 库 → 内核树内驱动：Kconfig/Makefile + dt compatible；modprobe 依赖/别名；关键差异：内核头文件/版本匹配；MODULE_LICENSE；probe 错误看 dmesg；安全启动签名；封装时保留统一错误码与超时。
4. **PWM（sysfs）**：Shell 工具：`echo 0 > /sys/class/pwm/pwmchip0/export；echo 1000000 > .../period；echo 500000 > .../duty_cycle；echo 1 > .../enable`；C/Python 库：`C/Python: 读写 sysfs 属性；新内核 PWM cdev ioctl/字符设备（按版本）`；差异/注意：period/duty 单位 ns；通道需先 export；overlay/pinctrl 使能；不同 SoC PWM 映射。
5. **系统服务** — Shell 工具写法：systemd unit: /etc/systemd/system/app.service；systemctl daemon-reload；systemctl enable --now app；C/Python 库写法：cron: crontab -e；SysV init（旧）；supervisord；迁移边界：systemd 管理依赖/重启/日志；环境变量/工作目录；journalctl -u app -f；不要用 rc.local 管理新服务；注意初始化顺序/时钟与错误返回。
6. **交叉编译**：Shell 工具 → aarch64-linux-gnu-gcc -O2 app.c -o app；arm-linux-gnueabihf-gcc（32-bit armhf）；riscv64-linux-gnu-gcc（D1）；C/Python 库 → CMake toolchain 文件；容器/sysroot；Python 纯脚本可直接运行；关键差异：架构/libc 匹配；依赖库拷贝/sysroot；内核模块需目标内核头文件；封装时保留统一错误码与超时。
7. **固件/启动配置**：Shell 工具：`vcgencmd get_throttled；rpi-eeprom-update；/boot/firmware/config.txt`；C/Python 库：`RK: extlinux.conf/rkdeveloptool/linker；Allwinner: sunxi-fel/SPL；Jetson: jetson-io/flash.sh`；差异/注意：备份原引导/镜像；错 dtb/固件可能无法启动；串口 console 救砖；电源/散热。
8. **串口调试** — Shell 工具写法：minicom -D /dev/ttyUSB0 -b 115200；picocom -b 115200 /dev/ttyUSB0；C/Python 库写法：screen /dev/ttyUSB0 115200；stty；Python pyserial；迁移边界：权限 dialout；console 占用；3.3V TTL vs RS232；TX/RX 交叉 + GND；退出快捷键；注意初始化顺序/时钟与错误返回。
9. **GPIO 引脚/功能查询**：Shell 工具 → gpioinfo；pinctrl（若安装）；cat /proc/device-tree/...；C/Python 库 → sysfs（旧）；设备树节点查看；厂商工具（raspi-gpio 旧/beaglebone config-pin）；关键差异：不同 SoC 工具/命名不同；复用功能需设备树/pinctrl 配置；引脚冲突先查占用；封装时保留统一错误码与超时。
10. **树莓派/板卡信息**：Shell 工具：`vcgencmd measure_temp/measure_volts/get_throttled；cat /proc/device-tree/model`；C/Python 库：`其他板卡: cat /sys/class/thermal/thermal_zone0/temp；lscpu；dmesg`；差异/注意：vcgencmd 仅 Pi；温度单位 m°C；供电不足/过热会 throttle；型号/设备树核对。
11. **网络配置** — Shell 工具写法：nmcli device wifi connect SSID password ...；ip a；ssh user@host；C/Python 库写法：systemd-networkd .network/.link 文件；/etc/network/interfaces（旧）；wpa_supplicant；迁移边界：首次启动可能需 importer/串口配置；IP 用 ip a/router；SSH 密钥；防火墙；注意初始化顺序/时钟与错误返回。
12. **设备树 overlay（config.txt）**：Shell 工具 → Pi: `dtoverlay=pwm,pin=12,func=4` 写入 /boot/firmware/config.txt；reboot；C/Python 库 → 其他平台: extlinux.conf / uEnv / dtb 覆盖；configfs overlay；dtc 编译；关键差异：Pi 4/5/旧系统路径差异；overlay 参数查文档；修改前备份；dmesg 验证；封装时保留统一错误码与超时。

## 对照表

| 功能 | API A（Shell 工具） | API B（C/Python 库） | 差异/注意 |
| --- | --- | --- | --- |
| GPIO 输入/中断 | shell: gpioget -c gpiochip0 17 / gpiomon -c gpiochip0 17 | Python: gpiozero Button(17).when_pressed / libgpiod edge events；sysfs（旧） | Linux 非硬实时，事件延迟/去抖需考虑；libgpiod v2 监视器/事件；sysfs 已弃用 |
| UART（shell） | stty -F /dev/ttyS0 115200 cs8 -cstopb -parenb raw -echo；cat /dev/ttyS0；minicom -D /dev/ttyUSB0 -b 115200 | C: open + termios tcsetattr/tcgetattr + read/write；Python pyserial.Serial(port, baudrate) | 释放 console；TX/RX 交叉与共地；3.3V TTL；权限 dialout；USB-TTL 驱动 |
| 内核模块 | make -C /lib/modules/\$(uname -r)/build M=\$PWD modules；sudo insmod app.ko；dmesg \| tail | 内核树内驱动：Kconfig/Makefile + dt compatible；modprobe 依赖/别名 | 内核头文件/版本匹配；MODULE_LICENSE；probe 错误看 dmesg；安全启动签名 |
| PWM（sysfs） | echo 0 > /sys/class/pwm/pwmchip0/export；echo 1000000 > .../period；echo 500000 > .../duty_cycle；echo 1 > .../enable | C/Python: 读写 sysfs 属性；新内核 PWM cdev ioctl/字符设备（按版本） | period/duty 单位 ns；通道需先 export；overlay/pinctrl 使能；不同 SoC PWM 映射 |
| 系统服务 | systemd unit: /etc/systemd/system/app.service；systemctl daemon-reload；systemctl enable --now app | cron: crontab -e；SysV init（旧）；supervisord | systemd 管理依赖/重启/日志；环境变量/工作目录；journalctl -u app -f；不要用 rc.local 管理新服务 |
| 交叉编译 | aarch64-linux-gnu-gcc -O2 app.c -o app；arm-linux-gnueabihf-gcc（32-bit armhf）；riscv64-linux-gnu-gcc（D1） | CMake toolchain 文件；容器/sysroot；Python 纯脚本可直接运行 | 架构/libc 匹配；依赖库拷贝/sysroot；内核模块需目标内核头文件 |

## 命令 / 代码片段

```bash
# BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 引脚与总线排查片段
gpiodetect
gpioinfo | head -40
i2cdetect -y 1 2>/dev/null || true
ls /dev/spidev* /dev/i2c-* 2>/dev/null || true
cat /proc/device-tree/model 2>/dev/null || true
# 备注：GPIO 输入/中断；修改 /boot/firmware/config.txt 或设备树 overlay 后需重启
```

## 使用与核验建议

用于 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 项目评审时，可按「GPIO 输入/中断」逐条对照本表：每条给出设计依据/测试记录/责任人，并确认 NanoPi R5S 的引脚占用、电平与 SDK 版本一致后再冻结方案。

## 易错点与边界条件

- 易错点：Linux 非硬实时，事件延迟/去抖需考虑；libgpiod v2 监视器/事件；sysfs 已弃用。
- 边界条件：释放 console；TX/RX 交叉与共地；3.3V TTL；权限 dialout；USB-TTL 驱动。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从全志 H3/H6/A64/D1 迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 时：先核对目标平台 Pin Definitions/设备树中与「GPIO 输入/中断」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「GPIO 输入/中断」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：API 对照 / r01-other-sbc-api-002](./r01-other-sbc-api-002.md)

---

**上一篇**：[BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson API 对](./r01-other-sbc-api-002.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson API 对](./r01-other-sbc-api-004.md)
