---
title: "Linux pinmux/设备树/工具 API 对照速查表：交叉编译（Orange Pi (Allwinner H3/H6)）"
description: "Linux pinmux/设备树/工具 API 对照速查表：交叉编译；适用 Orange Pi (Allwinner H3/H6) 与 libgpiod v2.x / gpiozero / i2c-tools / spidev / can-utils / dtc 1.7.x。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/API 对照"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "API 对照"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "Linux pinmux/设备树/工具 / Orange Pi (Allwinner H3/H6) / libgpiod v2.x / gpiozero / i2c-tools / spidev / can-utils / dtc 1.7.x"
sources:
  - "Linux kernel Documentation: gpio, pinctrl, devicetree, i2c, spi, serial（2026-12 核验）"
  - "Raspberry Pi / Rockchip / Allwinner / BeagleBone / Jetson 官方文档（2026-12 核验）"
  - "libgpiod v2.x Documentation & man pages (gpioinfo/gpioget/gpioset)"
  - "Linux pinmux/设备树/工具 官方 SDK API 参考与例程（2026-12 核验）"
---

# Linux pinmux/设备树/工具 API 对照速查表：交叉编译（Orange Pi (Allwinner H3/H6)）

> **适用型号/版本**：Linux pinmux/设备树/工具（代表型号：Orange Pi (Allwinner H3/H6)）｜ **SDK/工具链**：libgpiod v2.x / gpiozero / i2c-tools / spidev / can-utils / dtc 1.7.x ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：Orange Pi (Allwinner H3/H6)（Linux pinmux/设备树/工具）
- 芯片/内核：ARM64/ARM32/RISC-V Linux 单板机（统一 libgpiod/设备树生态）
- 存储/SDK 版本：1–16 GB RAM；rootfs 在 microSD/eMMC/NVMe；libgpiod v2.x / gpiozero / i2c-tools / spidev / can-utils / dtc 1.7.x
- 文档版本：Linux kernel Documentation: gpio, pinctrl, devicetree, i2c, spi, serial（2026-12 核验）
- 表型/平台组：API 对照（linux-sbc）
- 核验日期：2026-12-16

## 12 个核心要点

1. **交叉编译**：Shell 工具：`aarch64-linux-gnu-gcc -O2 app.c -o app；arm-linux-gnueabihf-gcc（32-bit armhf）；riscv64-linux-gnu-gcc（D1）`；C/Python 库：`CMake toolchain 文件；容器/sysroot；Python 纯脚本可直接运行`；差异/注意：架构/libc 匹配；依赖库拷贝/sysroot；内核模块需目标内核头文件。
2. **CAN（shell）** — Shell 工具写法：ip link set can0 up type can bitrate 500000；candump can0；cansend can0 123#1122；C/Python 库写法：C: socket(PF_CAN, SOCK_RAW, CAN_RAW) + bind + struct can_frame；Python python-can；迁移边界：需 can-utils；CAN 控制器/overlay；120Ω 终端；bus-off；权限/网络命名空间；注意初始化顺序/时钟与错误返回。
3. **固件/启动配置**：Shell 工具 → vcgencmd get_throttled；rpi-eeprom-update；/boot/firmware/config.txt；C/Python 库 → RK: extlinux.conf/rkdeveloptool/linker；Allwinner: sunxi-fel/SPL；Jetson: jetson-io/flash.sh；关键差异：备份原引导/镜像；错 dtb/固件可能无法启动；串口 console 救砖；电源/散热；封装时保留统一错误码与超时。
4. **GPIO 输入/中断**：Shell 工具：`shell: gpioget -c gpiochip0 17 / gpiomon -c gpiochip0 17`；C/Python 库：`Python: gpiozero Button(17).when_pressed / libgpiod edge events；sysfs（旧）`；差异/注意：Linux 非硬实时，事件延迟/去抖需考虑；libgpiod v2 监视器/事件；sysfs 已弃用。
5. **网络配置** — Shell 工具写法：nmcli device wifi connect SSID password ...；ip a；ssh user@host；C/Python 库写法：systemd-networkd .network/.link 文件；/etc/network/interfaces（旧）；wpa_supplicant；迁移边界：首次启动可能需 importer/串口配置；IP 用 ip a/router；SSH 密钥；防火墙；注意初始化顺序/时钟与错误返回。
6. **SPI（shell）**：Shell 工具 → spidev_test -D /dev/spidev0.0 -v -s 1000000；ls /dev/spidev*；C/Python 库 → C: open /dev/spidev0.0 + ioctl SPI_IOC_WR_MODE/SPI_IOC_MESSAGE；Python spidev.SpiDev(0,0)；关键差异：设备树启 spidev；模式/速率/位宽；CS 数量；回环测试 MOSI-MISO；权限 spi 组；封装时保留统一错误码与超时。
7. **PWM（sysfs）**：Shell 工具：`echo 0 > /sys/class/pwm/pwmchip0/export；echo 1000000 > .../period；echo 500000 > .../duty_cycle；echo 1 > .../enable`；C/Python 库：`C/Python: 读写 sysfs 属性；新内核 PWM cdev ioctl/字符设备（按版本）`；差异/注意：period/duty 单位 ns；通道需先 export；overlay/pinctrl 使能；不同 SoC PWM 映射。
8. **串口调试** — Shell 工具写法：minicom -D /dev/ttyUSB0 -b 115200；picocom -b 115200 /dev/ttyUSB0；C/Python 库写法：screen /dev/ttyUSB0 115200；stty；Python pyserial；迁移边界：权限 dialout；console 占用；3.3V TTL vs RS232；TX/RX 交叉 + GND；退出快捷键；注意初始化顺序/时钟与错误返回。
9. **树莓派/板卡信息**：Shell 工具 → vcgencmd measure_temp/measure_volts/get_throttled；cat /proc/device-tree/model；C/Python 库 → 其他板卡: cat /sys/class/thermal/thermal_zone0/temp；lscpu；dmesg；关键差异：vcgencmd 仅 Pi；温度单位 m°C；供电不足/过热会 throttle；型号/设备树核对；封装时保留统一错误码与超时。
10. **系统服务**：Shell 工具：`systemd unit: /etc/systemd/system/app.service；systemctl daemon-reload；systemctl enable --now app`；C/Python 库：`cron: crontab -e；SysV init（旧）；supervisord`；差异/注意：systemd 管理依赖/重启/日志；环境变量/工作目录；journalctl -u app -f；不要用 rc.local 管理新服务。
11. **内核模块** — Shell 工具写法：make -C /lib/modules/\$(uname -r)/build M=\$PWD modules；sudo insmod app.ko；dmesg | tail；C/Python 库写法：内核树内驱动：Kconfig/Makefile + dt compatible；modprobe 依赖/别名；迁移边界：内核头文件/版本匹配；MODULE_LICENSE；probe 错误看 dmesg；安全启动签名；注意初始化顺序/时钟与错误返回。
12. **GPIO 引脚/功能查询**：Shell 工具 → gpioinfo；pinctrl（若安装）；cat /proc/device-tree/...；C/Python 库 → sysfs（旧）；设备树节点查看；厂商工具（raspi-gpio 旧/beaglebone config-pin）；关键差异：不同 SoC 工具/命名不同；复用功能需设备树/pinctrl 配置；引脚冲突先查占用；封装时保留统一错误码与超时。

## 对照表

| 功能 | API A（Shell 工具） | API B（C/Python 库） | 差异/注意 |
| --- | --- | --- | --- |
| 交叉编译 | aarch64-linux-gnu-gcc -O2 app.c -o app；arm-linux-gnueabihf-gcc（32-bit armhf）；riscv64-linux-gnu-gcc（D1） | CMake toolchain 文件；容器/sysroot；Python 纯脚本可直接运行 | 架构/libc 匹配；依赖库拷贝/sysroot；内核模块需目标内核头文件 |
| CAN（shell） | ip link set can0 up type can bitrate 500000；candump can0；cansend can0 123#1122 | C: socket(PF_CAN, SOCK_RAW, CAN_RAW) + bind + struct can_frame；Python python-can | 需 can-utils；CAN 控制器/overlay；120Ω 终端；bus-off；权限/网络命名空间 |
| 固件/启动配置 | vcgencmd get_throttled；rpi-eeprom-update；/boot/firmware/config.txt | RK: extlinux.conf/rkdeveloptool/linker；Allwinner: sunxi-fel/SPL；Jetson: jetson-io/flash.sh | 备份原引导/镜像；错 dtb/固件可能无法启动；串口 console 救砖；电源/散热 |
| GPIO 输入/中断 | shell: gpioget -c gpiochip0 17 / gpiomon -c gpiochip0 17 | Python: gpiozero Button(17).when_pressed / libgpiod edge events；sysfs（旧） | Linux 非硬实时，事件延迟/去抖需考虑；libgpiod v2 监视器/事件；sysfs 已弃用 |
| 网络配置 | nmcli device wifi connect SSID password ...；ip a；ssh user@host | systemd-networkd .network/.link 文件；/etc/network/interfaces（旧）；wpa_supplicant | 首次启动可能需 importer/串口配置；IP 用 ip a/router；SSH 密钥；防火墙 |
| SPI（shell） | spidev_test -D /dev/spidev0.0 -v -s 1000000；ls /dev/spidev* | C: open /dev/spidev0.0 + ioctl SPI_IOC_WR_MODE/SPI_IOC_MESSAGE；Python spidev.SpiDev(0,0) | 设备树启 spidev；模式/速率/位宽；CS 数量；回环测试 MOSI-MISO；权限 spi 组 |

## 命令 / 代码片段

```bash
# Linux pinmux/设备树/工具 引脚与总线排查片段
gpiodetect
gpioinfo | head -40
i2cdetect -y 1 2>/dev/null || true
ls /dev/spidev* /dev/i2c-* 2>/dev/null || true
cat /proc/device-tree/model 2>/dev/null || true
# 备注：交叉编译；修改 /boot/firmware/config.txt 或设备树 overlay 后需重启
```

## 使用与核验建议

本页聚焦 Linux pinmux/设备树/工具的「交叉编译」：设计/调试阶段先核对数据手册对应章节与板卡原理图，保留 Orange Pi (Allwinner H3/H6) 的调试与恢复入口；量产前对电气边界、错误码与命令版本做二次复核。

## 易错点与边界条件

- 易错点：架构/libc 匹配；依赖库拷贝/sysroot；内核模块需目标内核头文件。
- 边界条件：需 can-utils；CAN 控制器/overlay；120Ω 终端；bus-off；权限/网络命名空间。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 Linux pinmux/设备树/工具对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 RK3568/RK3566/RK3588 迁到 Linux pinmux/设备树/工具时：先核对目标平台 Pin Definitions/设备树中与「交叉编译」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「交叉编译」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

## 来源与口径

- Linux kernel Documentation: gpio, pinctrl, devicetree, i2c, spi, serial（2026-12 核验）
- Raspberry Pi / Rockchip / Allwinner / BeagleBone / Jetson 官方文档（2026-12 核验）
- libgpiod v2.x Documentation & man pages (gpioinfo/gpioget/gpioset)
- Linux pinmux/设备树/工具官方 SDK API 参考与例程（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：API 对照 / r01-linux-tools-api-001](./r01-linux-tools-api-001.md)

---

**上一篇**：[Linux pinmux/设备树/工具 API 对照速查表：固件/启动配置（Radxa Rock](./r01-linux-tools-api-002.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[Linux pinmux/设备树/工具 API 对照速查表：SPI（shell）（BeagleB](./r01-linux-tools-api-004.md)
