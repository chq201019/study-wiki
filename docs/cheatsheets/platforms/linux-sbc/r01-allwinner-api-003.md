---
title: "全志 H3/H6/A64/D1 API 对照速查表：交叉编译（Pine64 A64-LTS）"
description: "全志 H3/H6/A64/D1 API 对照速查表：交叉编译；适用 Pine64 A64-LTS 与 Armbian / Debian / Tina Linux (D1) / OpenWrt；libgpiod v2.x；sunxi-fel。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/API 对照"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "API 对照"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "全志 H3/H6/A64/D1 / Pine64 A64-LTS / Armbian / Debian / Tina Linux (D1) / OpenWrt；libgpiod v2.x；sunxi-fel"
sources:
  - "Allwinner H3/H6/A64 User Manual & Datasheet（GPIO / pinctrl / CCU）"
  - "Allwinner D1 User Manual（RISC-V，GPIO / pinctrl / 外设）"
  - "Linux kernel sunxi-pinctrl & Allwinner devicetree bindings"
  - "全志 H3/H6/A64/D1 官方 SDK API 参考与例程（2026-12 核验）"
---

# 全志 H3/H6/A64/D1 API 对照速查表：交叉编译（Pine64 A64-LTS）

> **适用型号/版本**：全志 H3/H6/A64/D1（代表型号：Pine64 A64-LTS）｜ **SDK/工具链**：Armbian / Debian / Tina Linux (D1) / OpenWrt；libgpiod v2.x；sunxi-fel ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：Pine64 A64-LTS（全志 H3/H6/A64/D1）
- 芯片/内核：Cortex-A7 (H3/A64) / A53 (H6) / RISC-V XuanTie C906 (D1)
- 存储/SDK 版本：512 MB–4 GB DDR3/LPDDR3；microSD / eMMC / SPI NOR 启动；Armbian / Debian / Tina Linux (D1) / OpenWrt；libgpiod v2.x；sunxi-fel
- 文档版本：Allwinner H3/H6/A64 User Manual & Datasheet（GPIO / pinctrl / CCU）
- 表型/平台组：API 对照（linux-sbc）
- 核验日期：2026-12-16

## 12 个核心要点

1. **交叉编译**：Shell 工具：`aarch64-linux-gnu-gcc -O2 app.c -o app；arm-linux-gnueabihf-gcc（32-bit armhf）；riscv64-linux-gnu-gcc（D1）`；C/Python 库：`CMake toolchain 文件；容器/sysroot；Python 纯脚本可直接运行`；差异/注意：架构/libc 匹配；依赖库拷贝/sysroot；内核模块需目标内核头文件。
2. **GPIO 输入/中断** — Shell 工具写法：shell: gpioget -c gpiochip0 17 / gpiomon -c gpiochip0 17；C/Python 库写法：Python: gpiozero Button(17).when_pressed / libgpiod edge events；sysfs（旧）；迁移边界：Linux 非硬实时，事件延迟/去抖需考虑；libgpiod v2 监视器/事件；sysfs 已弃用；注意初始化顺序/时钟与错误返回。
3. **网络配置**：Shell 工具 → nmcli device wifi connect SSID password ...；ip a；ssh user@host；C/Python 库 → systemd-networkd .network/.link 文件；/etc/network/interfaces（旧）；wpa_supplicant；关键差异：首次启动可能需 importer/串口配置；IP 用 ip a/router；SSH 密钥；防火墙；封装时保留统一错误码与超时。
4. **UART（shell）**：Shell 工具：`stty -F /dev/ttyS0 115200 cs8 -cstopb -parenb raw -echo；cat /dev/ttyS0；minicom -D /dev/ttyUSB0 -b 115200`；C/Python 库：`C: open + termios tcsetattr/tcgetattr + read/write；Python pyserial.Serial(port, baudrate)`；差异/注意：释放 console；TX/RX 交叉与共地；3.3V TTL；权限 dialout；USB-TTL 驱动。
5. **树莓派/板卡信息** — Shell 工具写法：vcgencmd measure_temp/measure_volts/get_throttled；cat /proc/device-tree/model；C/Python 库写法：其他板卡: cat /sys/class/thermal/thermal_zone0/temp；lscpu；dmesg；迁移边界：vcgencmd 仅 Pi；温度单位 m°C；供电不足/过热会 throttle；型号/设备树核对；注意初始化顺序/时钟与错误返回。
6. **用户/权限管理**：Shell 工具 → usermod -aG gpio,i2c,spi,dialout,video,render \$USER；newgrp gpio；C/Python 库 → udev 规则 /etc/udev/rules.d/99-mydev.rules；sudo 最小权限；关键差异：组变更需重新登录；root 运行服务有风险；udev 触发/权限需 reload/reboot；封装时保留统一错误码与超时。
7. **GPIO 引脚/功能查询**：Shell 工具：`gpioinfo；pinctrl（若安装）；cat /proc/device-tree/...`；C/Python 库：`sysfs（旧）；设备树节点查看；厂商工具（raspi-gpio 旧/beaglebone config-pin）`；差异/注意：不同 SoC 工具/命名不同；复用功能需设备树/pinctrl 配置；引脚冲突先查占用。
8. **CAN（shell）** — Shell 工具写法：ip link set can0 up type can bitrate 500000；candump can0；cansend can0 123#1122；C/Python 库写法：C: socket(PF_CAN, SOCK_RAW, CAN_RAW) + bind + struct can_frame；Python python-can；迁移边界：需 can-utils；CAN 控制器/overlay；120Ω 终端；bus-off；权限/网络命名空间；注意初始化顺序/时钟与错误返回。
9. **GPIO 输出（shell/libgpiod）**：Shell 工具 → libgpiod v2: gpioset -c gpiochip0 17=1 / v1: gpioset gpiochip0 17=1；C/Python 库 → 斜杠: Python gpiozero LED(17).on / C libgpiod gpiod_line_request_set_value；关键差异：先 gpiodetect/gpioinfo 确认 chip/line；版本语法/API 差异；引脚可能被占用；权限组；封装时保留统一错误码与超时。
10. **系统服务**：Shell 工具：`systemd unit: /etc/systemd/system/app.service；systemctl daemon-reload；systemctl enable --now app`；C/Python 库：`cron: crontab -e；SysV init（旧）；supervisord`；差异/注意：systemd 管理依赖/重启/日志；环境变量/工作目录；journalctl -u app -f；不要用 rc.local 管理新服务。
11. **I2C（shell）** — Shell 工具写法：i2cdetect -y 1；i2cget -y 1 0x3c 0x00；i2cset -y 1 0x3c 0x00 0xae；i2ctransfer -y 1 w1@0x3c 0x00 r2；C/Python 库写法：C: open /dev/i2c-1 + ioctl(I2C_SLAVE)/I2C_RDWR；Python smbus2.SMBus(1)/i2c_msg；迁移边界：i2c-tools SMBus 限制（如 32 字节）；使用 i2ctransfer/ioctl 组合读写；上拉与地址；权限 i2c 组；注意初始化顺序/时钟与错误返回。
12. **SPI（shell）**：Shell 工具 → spidev_test -D /dev/spidev0.0 -v -s 1000000；ls /dev/spidev*；C/Python 库 → C: open /dev/spidev0.0 + ioctl SPI_IOC_WR_MODE/SPI_IOC_MESSAGE；Python spidev.SpiDev(0,0)；关键差异：设备树启 spidev；模式/速率/位宽；CS 数量；回环测试 MOSI-MISO；权限 spi 组；封装时保留统一错误码与超时。

## 对照表

| 功能 | API A（Shell 工具） | API B（C/Python 库） | 差异/注意 |
| --- | --- | --- | --- |
| 交叉编译 | aarch64-linux-gnu-gcc -O2 app.c -o app；arm-linux-gnueabihf-gcc（32-bit armhf）；riscv64-linux-gnu-gcc（D1） | CMake toolchain 文件；容器/sysroot；Python 纯脚本可直接运行 | 架构/libc 匹配；依赖库拷贝/sysroot；内核模块需目标内核头文件 |
| GPIO 输入/中断 | shell: gpioget -c gpiochip0 17 / gpiomon -c gpiochip0 17 | Python: gpiozero Button(17).when_pressed / libgpiod edge events；sysfs（旧） | Linux 非硬实时，事件延迟/去抖需考虑；libgpiod v2 监视器/事件；sysfs 已弃用 |
| 网络配置 | nmcli device wifi connect SSID password ...；ip a；ssh user@host | systemd-networkd .network/.link 文件；/etc/network/interfaces（旧）；wpa_supplicant | 首次启动可能需 importer/串口配置；IP 用 ip a/router；SSH 密钥；防火墙 |
| UART（shell） | stty -F /dev/ttyS0 115200 cs8 -cstopb -parenb raw -echo；cat /dev/ttyS0；minicom -D /dev/ttyUSB0 -b 115200 | C: open + termios tcsetattr/tcgetattr + read/write；Python pyserial.Serial(port, baudrate) | 释放 console；TX/RX 交叉与共地；3.3V TTL；权限 dialout；USB-TTL 驱动 |
| 树莓派/板卡信息 | vcgencmd measure_temp/measure_volts/get_throttled；cat /proc/device-tree/model | 其他板卡: cat /sys/class/thermal/thermal_zone0/temp；lscpu；dmesg | vcgencmd 仅 Pi；温度单位 m°C；供电不足/过热会 throttle；型号/设备树核对 |
| 用户/权限管理 | usermod -aG gpio,i2c,spi,dialout,video,render \$USER；newgrp gpio | udev 规则 /etc/udev/rules.d/99-mydev.rules；sudo 最小权限 | 组变更需重新登录；root 运行服务有风险；udev 触发/权限需 reload/reboot |

## 命令 / 代码片段

```bash
# 全志 H3/H6/A64/D1 引脚与总线排查片段
gpiodetect
gpioinfo | head -40
i2cdetect -y 1 2>/dev/null || true
ls /dev/spidev* /dev/i2c-* 2>/dev/null || true
cat /proc/device-tree/model 2>/dev/null || true
# 备注：交叉编译；修改 /boot/firmware/config.txt 或设备树 overlay 后需重启
```

## 使用与核验建议

把本表当作全志 H3/H6/A64/D1 的「交叉编译」检查单：硬件上先查 Pine64 A64-LTS 的引脚复用/电平与去耦，软件上再核对时钟、初始化顺序与错误处理，最后用逻辑分析仪或示波器复测。

## 易错点与边界条件

- 易错点：架构/libc 匹配；依赖库拷贝/sysroot；内核模块需目标内核头文件。
- 边界条件：Linux 非硬实时，事件延迟/去抖需考虑；libgpiod v2 监视器/事件；sysfs 已弃用。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以全志 H3/H6/A64/D1 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 RK3568/RK3566/RK3588 迁到全志 H3/H6/A64/D1 时：先核对目标平台 Pin Definitions/设备树中与「交叉编译」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「交叉编译」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：API 对照 / r01-allwinner-api-007](./r01-allwinner-api-007.md)

---

**上一篇**：[全志 H3/H6/A64/D1 API 对照速查表：系统服务（Orange Pi 3 LTS (](./r01-allwinner-api-002.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[全志 H3/H6/A64/D1 API 对照速查表：树莓派/板卡信息（MangoPi MQ-R](./r01-allwinner-api-004.md)
