---
title: "RK3568/RK3566/RK3588 API 对照速查表：系统服务（Firefly ITX-3568JQ）"
description: "RK3568/RK3566/RK3588 API 对照速查表：系统服务；适用 Firefly ITX-3568JQ 与 Debian 11/12 / Armbian / Rockchip Linux 5.10/6.1；libgpiod v2.x；rkdeveloptool。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/API 对照"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "API 对照"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "RK3568/RK3566/RK3588 / Firefly ITX-3568JQ / Debian 11/12 / Armbian / Rockchip Linux 5.10/6.1；libgpiod v2.x；rkdeveloptool"
sources:
  - "Rockchip RK3568 Technical Reference Manual Part1/Part2（GPIO / IOMUX / PMU / 外设）"
  - "Rockchip RK3588 Technical Reference Manual（2026-12 核验版）"
  - "Rockchip Linux SDK Documentation: pinctrl, dts, rkdeveloptool"
  - "RK3568/RK3566/RK3588 官方 SDK API 参考与例程（2026-12 核验）"
---

# RK3568/RK3566/RK3588 API 对照速查表：系统服务（Firefly ITX-3568JQ）

> **适用型号/版本**：RK3568/RK3566/RK3588（代表型号：Firefly ITX-3568JQ）｜ **SDK/工具链**：Debian 11/12 / Armbian / Rockchip Linux 5.10/6.1；libgpiod v2.x；rkdeveloptool ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：Firefly ITX-3568JQ（RK3568/RK3566/RK3588）
- 芯片/内核：RK3568 4×Cortex-A55 2.0GHz；RK3588 4×A76 + 4×A55
- 存储/SDK 版本：2–16 GB LPDDR4/4X；eMMC / SPI NOR / microSD 启动；Debian 11/12 / Armbian / Rockchip Linux 5.10/6.1；libgpiod v2.x；rkdeveloptool
- 文档版本：Rockchip RK3568 Technical Reference Manual Part1/Part2（GPIO / IOMUX / PMU / 外设）
- 表型/平台组：API 对照（linux-sbc）
- 核验日期：2026-12-16

## 12 个核心要点

1. **系统服务**：Shell 工具：`systemd unit: /etc/systemd/system/app.service；systemctl daemon-reload；systemctl enable --now app`；C/Python 库：`cron: crontab -e；SysV init（旧）；supervisord`；差异/注意：systemd 管理依赖/重启/日志；环境变量/工作目录；journalctl -u app -f；不要用 rc.local 管理新服务。
2. **CAN（shell）** — Shell 工具写法：ip link set can0 up type can bitrate 500000；candump can0；cansend can0 123#1122；C/Python 库写法：C: socket(PF_CAN, SOCK_RAW, CAN_RAW) + bind + struct can_frame；Python python-can；迁移边界：需 can-utils；CAN 控制器/overlay；120Ω 终端；bus-off；权限/网络命名空间；注意初始化顺序/时钟与错误返回。
3. **PWM（sysfs）**：Shell 工具 → echo 0 > /sys/class/pwm/pwmchip0/export；echo 1000000 > .../period；echo 500000 > .../duty_cycle；echo 1 > .../enable；C/Python 库 → C/Python: 读写 sysfs 属性；新内核 PWM cdev ioctl/字符设备（按版本）；关键差异：period/duty 单位 ns；通道需先 export；overlay/pinctrl 使能；不同 SoC PWM 映射；封装时保留统一错误码与超时。
4. **树莓派/板卡信息**：Shell 工具：`vcgencmd measure_temp/measure_volts/get_throttled；cat /proc/device-tree/model`；C/Python 库：`其他板卡: cat /sys/class/thermal/thermal_zone0/temp；lscpu；dmesg`；差异/注意：vcgencmd 仅 Pi；温度单位 m°C；供电不足/过热会 throttle；型号/设备树核对。
5. **固件/启动配置** — Shell 工具写法：vcgencmd get_throttled；rpi-eeprom-update；/boot/firmware/config.txt；C/Python 库写法：RK: extlinux.conf/rkdeveloptool/linker；Allwinner: sunxi-fel/SPL；Jetson: jetson-io/flash.sh；迁移边界：备份原引导/镜像；错 dtb/固件可能无法启动；串口 console 救砖；电源/散热；注意初始化顺序/时钟与错误返回。
6. **交叉编译**：Shell 工具 → aarch64-linux-gnu-gcc -O2 app.c -o app；arm-linux-gnueabihf-gcc（32-bit armhf）；riscv64-linux-gnu-gcc（D1）；C/Python 库 → CMake toolchain 文件；容器/sysroot；Python 纯脚本可直接运行；关键差异：架构/libc 匹配；依赖库拷贝/sysroot；内核模块需目标内核头文件；封装时保留统一错误码与超时。
7. **I2C（shell）**：Shell 工具：`i2cdetect -y 1；i2cget -y 1 0x3c 0x00；i2cset -y 1 0x3c 0x00 0xae；i2ctransfer -y 1 w1@0x3c 0x00 r2`；C/Python 库：`C: open /dev/i2c-1 + ioctl(I2C_SLAVE)/I2C_RDWR；Python smbus2.SMBus(1)/i2c_msg`；差异/注意：i2c-tools SMBus 限制（如 32 字节）；使用 i2ctransfer/ioctl 组合读写；上拉与地址；权限 i2c 组。
8. **UART（shell）** — Shell 工具写法：stty -F /dev/ttyS0 115200 cs8 -cstopb -parenb raw -echo；cat /dev/ttyS0；minicom -D /dev/ttyUSB0 -b 115200；C/Python 库写法：C: open + termios tcsetattr/tcgetattr + read/write；Python pyserial.Serial(port, baudrate)；迁移边界：释放 console；TX/RX 交叉与共地；3.3V TTL；权限 dialout；USB-TTL 驱动；注意初始化顺序/时钟与错误返回。
9. **ADC/IIO 读取**：Shell 工具 → cat /sys/bus/iio/devices/iio:device0/in_voltage0_raw；cat .../in_voltage_scale；C/Python 库 → Python: pyiio/直接读 sysfs；C: libiio iio_buffer；外接 ADS1115 走 I2C；关键差异：电压 = raw*scale；BBB ADC 最大 1.8V；驱动 probe 后才有 iio 设备；量程/分压；封装时保留统一错误码与超时。
10. **串口调试**：Shell 工具：`minicom -D /dev/ttyUSB0 -b 115200；picocom -b 115200 /dev/ttyUSB0`；C/Python 库：`screen /dev/ttyUSB0 115200；stty；Python pyserial`；差异/注意：权限 dialout；console 占用；3.3V TTL vs RS232；TX/RX 交叉 + GND；退出快捷键。
11. **GPIO 输入/中断** — Shell 工具写法：shell: gpioget -c gpiochip0 17 / gpiomon -c gpiochip0 17；C/Python 库写法：Python: gpiozero Button(17).when_pressed / libgpiod edge events；sysfs（旧）；迁移边界：Linux 非硬实时，事件延迟/去抖需考虑；libgpiod v2 监视器/事件；sysfs 已弃用；注意初始化顺序/时钟与错误返回。
12. **本机编译/打包**：Shell 工具 → gcc -O2 app.c -o app；cmake -B build && cmake --build build；scp app user@host:~/；C/Python 库 → 交叉工具链/静态链接；容器 arm64v8/debian；qemu-user chroot；关键差异：目标架构/libc；动态库依赖用 ldd 查；权限/执行位；systemd 启动路径；封装时保留统一错误码与超时。

## 对照表

| 功能 | API A（Shell 工具） | API B（C/Python 库） | 差异/注意 |
| --- | --- | --- | --- |
| 系统服务 | systemd unit: /etc/systemd/system/app.service；systemctl daemon-reload；systemctl enable --now app | cron: crontab -e；SysV init（旧）；supervisord | systemd 管理依赖/重启/日志；环境变量/工作目录；journalctl -u app -f；不要用 rc.local 管理新服务 |
| CAN（shell） | ip link set can0 up type can bitrate 500000；candump can0；cansend can0 123#1122 | C: socket(PF_CAN, SOCK_RAW, CAN_RAW) + bind + struct can_frame；Python python-can | 需 can-utils；CAN 控制器/overlay；120Ω 终端；bus-off；权限/网络命名空间 |
| PWM（sysfs） | echo 0 > /sys/class/pwm/pwmchip0/export；echo 1000000 > .../period；echo 500000 > .../duty_cycle；echo 1 > .../enable | C/Python: 读写 sysfs 属性；新内核 PWM cdev ioctl/字符设备（按版本） | period/duty 单位 ns；通道需先 export；overlay/pinctrl 使能；不同 SoC PWM 映射 |
| 树莓派/板卡信息 | vcgencmd measure_temp/measure_volts/get_throttled；cat /proc/device-tree/model | 其他板卡: cat /sys/class/thermal/thermal_zone0/temp；lscpu；dmesg | vcgencmd 仅 Pi；温度单位 m°C；供电不足/过热会 throttle；型号/设备树核对 |
| 固件/启动配置 | vcgencmd get_throttled；rpi-eeprom-update；/boot/firmware/config.txt | RK: extlinux.conf/rkdeveloptool/linker；Allwinner: sunxi-fel/SPL；Jetson: jetson-io/flash.sh | 备份原引导/镜像；错 dtb/固件可能无法启动；串口 console 救砖；电源/散热 |
| 交叉编译 | aarch64-linux-gnu-gcc -O2 app.c -o app；arm-linux-gnueabihf-gcc（32-bit armhf）；riscv64-linux-gnu-gcc（D1） | CMake toolchain 文件；容器/sysroot；Python 纯脚本可直接运行 | 架构/libc 匹配；依赖库拷贝/sysroot；内核模块需目标内核头文件 |

## 命令 / 代码片段

```bash
# RK3568/RK3566/RK3588 引脚与总线排查片段
gpiodetect
gpioinfo | head -40
i2cdetect -y 1 2>/dev/null || true
ls /dev/spidev* /dev/i2c-* 2>/dev/null || true
cat /proc/device-tree/model 2>/dev/null || true
# 备注：系统服务；修改 /boot/firmware/config.txt 或设备树 overlay 后需重启
```

## 使用与核验建议

排查 RK3568/RK3566/RK3588 的「系统服务」问题时，先对照本表确认 Firefly ITX-3568JQ 的默认态与硬件连接，再验证软件配置；不要一次修改多个寄存器/接线，修复后补一条回归测试防止复发。

## 易错点与边界条件

- 易错点：systemd 管理依赖/重启/日志；环境变量/工作目录；journalctl -u app -f；不要用 rc.local 管理新服务。
- 边界条件：需 can-utils；CAN 控制器/overlay；120Ω 终端；bus-off；权限/网络命名空间。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 RK3568/RK3566/RK3588 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 RK3568/RK3566/RK3588 迁到全志 H3/H6/A64/D1 时：先核对目标平台 Pin Definitions/设备树中与「系统服务」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「系统服务」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：API 对照 / r01-rockchip-api-010](./r01-rockchip-api-010.md)

---

**上一篇**：[RK3568/RK3566/RK3588 API 对照速查表：GPIO 输出（shell/lib](./r01-rockchip-api-007.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[RK3568/RK3566/RK3588 API 对照速查表：I2C（shell）（Radxa](./r01-rockchip-api-009.md)
