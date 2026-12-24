---
title: "树莓派 3/4/5/Zero 错误码速查表：SPI 传输返回 -1 / 数据全 0xFF 或全 0（Raspberry Pi 5 (4/8GB)）"
description: "树莓派 3/4/5/Zero 错误码速查表：SPI 传输返回 -1 / 数据全 0xFF 或全 0；适用 Raspberry Pi 5 (4/8GB) 与 Raspberry Pi OS Bookworm/Trixie 64-bit / kernel 6.6/6.12；libgpiod v2.x / gpiozero。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/错误码"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "错误码"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "树莓派 3/4/5/Zero / Raspberry Pi 5 (4/8GB) / Raspberry Pi OS Bookworm/Trixie 64-bit / kernel 6.6/6.12；libgpiod v2.x / gpiozero"
sources:
  - "Raspberry Pi Documentation: GPIO, Device Trees, config.txt（raspberrypi.com/documentation, 2026-12 核验）"
  - "BCM2711 ARM Peripherals Datasheet / BCM2712 & RP1 Documentation"
  - "Raspberry Pi OS Bookworm/Trixie Release Notes & Linux kernel 6.6/6.12 pinctrl docs"
  - "树莓派 3/4/5/Zero 官方 Errata / Troubleshooting 与工具错误码文档（2026-12 核验）"
---

# 树莓派 3/4/5/Zero 错误码速查表：SPI 传输返回 -1 / 数据全 0xFF 或全 0（Raspberry Pi 5 (4/8GB)）

> **适用型号/版本**：树莓派 3/4/5/Zero（代表型号：Raspberry Pi 5 (4/8GB)）｜ **SDK/工具链**：Raspberry Pi OS Bookworm/Trixie 64-bit / kernel 6.6/6.12；libgpiod v2.x / gpiozero ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：Raspberry Pi 5 (4/8GB)（树莓派 3/4/5/Zero）
- 芯片/内核：BCM2837 (A53) / BCM2711 (A72) / BCM2712 (A76) + RP1（Pi 5）
- 存储/SDK 版本：512 MB–8 GB LPDDR；启动介质 microSD / USB / NVMe（Pi 5）；Raspberry Pi OS Bookworm/Trixie 64-bit / kernel 6.6/6.12；libgpiod v2.x / gpiozero
- 文档版本：Raspberry Pi Documentation: GPIO, Device Trees, config.txt（raspberrypi.com/documentation, 2026-12 核验）
- 表型/平台组：错误码（linux-sbc）
- 核验日期：2026-12-16

## 12 个核心要点

1. **SPI 传输返回 -1 / 数据全 0xFF 或全 0**：可能原因：模式/速率/CS/引脚复用/回环/电平/电源；排查与修复：确认 CPOL/CPHA/位宽与 max_speed_hz；CS 拉低有效并上拉；降低速率；短接 MOSI-MISO 回环测试；检查 3.3V 电平与从机供电；逻辑分析仪抓波形；边界/易误判：Linux spidev 默认 max_speed_hz 可能很高；部分从机不支持高速；CS 数量配置错会导致无片选。
2. **Kernel panic - not syncing / 启动卡住** — 触发条件：内核/设备树/initramfs/引导配置不匹配或镜像损坏；处理步骤：接串口 console 看完整启动日志（早期 console=ttyS0/ttyAMA0）；确认内核与 dtb 成对；检查 cmdline/rootfs UUID；恢复备份镜像/重新烧录；换 SD/eMMC；注意：刷错架构（arm64/armhf/riscv）或不匹配的 dtb 会启动失败；串口是救砖关键；先保留原始日志/错误码再修改。
3. **Permission denied: /dev/i2c-1 / dev/gpiochip0 / dev/spidev0.0**：原因用户不在相应组/无 udev 规则/以非 root 运行；修复 `sudo usermod -aG i2c,spi,gpio,dialout $USER` 后重新登录；或写 udev 规则；检查设备权限 `ls -l`；不要在脚本中长期 sudo；边界条件/易错：组成员变更需重新登录/reboot 才生效；不同发行版组名/udev 策略可能不同；若修复无效，回到供电、时钟、共地与接线四项复测。
4. **交叉编译/运行报 Exec format error / GLIBC 不匹配**：可能原因：架构不匹配（arm64 vs armhf vs riscv64）/libc 版本不兼容/动态库缺失；排查与修复：`uname -m`/`file` 确认目标架构；使用对应交叉编译器（aarch64/armhf/riscv64）；在目标或匹配 sysroot/容器中编译/链接；静态链接或用较旧 GLIBC 构建；边界/易误判：树莓派 64-bit 系统需 aarch64；32-bit 需 armhf；Python 扩展/C++ 库需在目标环境验证。
5. **i2c-tools 操作后设备异常/总线卡死** — 触发条件：从机不支持该操作/寄存器写错/地址冲突/上拉/热插拔/速率过高；处理步骤：断电重启/隔离从机；用逻辑分析仪检查波形与 ACK；核对芯片手册寄存器/时序；降低速率；避免带电插拔；恢复总线后重新扫描；注意：某些传感器写配置寄存器会改变地址/进入 bootloader；EEPROM 页写边界/写周期需等待；先保留原始日志/错误码再修改。
6. **Device or resource busy (GPIO/pinmux)**：原因引脚已被内核驱动/其他进程/overlay 占用，或 pinctrl 复用给外设；修复 `gpioinfo` 看 line used-by；`lsof /dev/gpiochip*`；检查设备树/overlay 是否启用冲突外设；关闭占用进程；修改 dts 释放引脚；边界条件/易错：同一物理引脚只能一个功能；GPIO 与 I2C/SPI/UART/PWM 复用不能同时启用；若修复无效，回到供电、时钟、共地与接线四项复测。
7. **ADC/IIO 读数为 0 或设备不存在**：可能原因：ADC 驱动/overlay 未启用/通道 pinmux 未设/输入超量程/参考电压/fixed 分压；排查与修复：查看 `/sys/bus/iio/devices`；`iio_info`；确认 dts adc 节点 status=okay 与 pinctrl；BBB AIN 输入 ≤1.8V；外接 ADC（ADS1115）走 I2C；检查分压/接线；边界/易误判：BBB ADC 1.8V 上限，接 3.3V 传感器需分压；很多 SoC 内置 ADC 只用于按键/电压监测范围受限。
8. **ssh: connect to host ... port 22: Connection refused / No route to host** — 触发条件：系统未启动完/网络未配置/IP 变化/SSH 未安装/防火墙/主机名解析；处理步骤：串口 console/HDMI 查看启动与 IP（`ip a`）；确认 Wi-Fi/以太网配置；`ping`/`arp`；路由器查看客户端；检查 ssh 服务与防火墙；使用 mDNS `hostname.local`；注意：首次启动可能需在 HDMI/串口配置 Wi-Fi/用户；不同系统默认无 SSH/默认密码策略；电源不足也会导致网络异常；先保留原始日志/错误码再修改。
9. **I2C/SPI 外设驱动 probe 失败**：原因设备树 clock/reset/中断/供电/pinctrl 缺失或错误/驱动未编入内核；修复 `dmesg | grep -i <driver>` 查 probe 错误；核对 dts 节点 compatible/reg/interrupts/clocks/pinctrl/status；确认驱动=`y`/模块；检查硬件供电与复位脚；边界条件/易错：设备树节点虽写但时钟/复位未使能会 probe 失败；厂商内核与主线驱动绑定/属性名可能不同；若修复无效，回到供电、时钟、共地与接线四项复测。
10. **vcgencmd: command not found / get_throttled 显示欠压**：可能原因：非树莓派系统无 vcgencmd / 供电不足/线缆压降/过热；排查与修复：仅 Pi 可用 vcgencmd；`get_throttled` 非 0 查 bit 含义（欠压/过热/降频）；更换 5V/3A+（Pi 5 5V/5A 或 PD）电源与短线；改善散热；读 thermal sysfs；边界/易误判：树莓派 4/5 对电源要求高；普通手机充电线/小电流适配器会导致掉 USB/重启/降频；其他板卡用 thermal sysfs/厂商工具。
11. **树莓派 I2C/SPI 设备不存在** — 触发条件：overlay 未启用/config.txt 路径错误/内核版本/引脚被占用；处理步骤：`raspi-config` 或 /boot/firmware/config.txt 启用 i2c/spi；检查 dmesg/ls /dev；备份 config；重启；Pi 5 检查 RP1 支持；注意：Bookworm 路径 /boot/firmware；旧系统 /boot；overlay 与内核版本绑定；HAT EEPROM 占用 ID 引脚；先保留原始日志/错误码再修改。
12. **i2cdetect: command not found / gpioinfo: command not found**：原因未安装 i2c-tools/libgpiod 工具包；修复 `sudo apt install i2c-tools gpiod`（或系统对应包）；`gpiodetect`/`gpioinfo` 版本确认；使用 Python 库时也要安装依赖；边界条件/易错：Debian/Ubuntu 包名 gpiod 含 v1/v2 工具，`gpioset --version` 确认语法；Yocto/Buildroot 可能精简；若修复无效，回到供电、时钟、共地与接线四项复测。

## 对照表

| 错误码/现象 | 可能原因 | 排查与修复 | 边界/易误判 |
| --- | --- | --- | --- |
| SPI 传输返回 -1 / 数据全 0xFF 或全 0 | 模式/速率/CS/引脚复用/回环/电平/电源 | 确认 CPOL/CPHA/位宽与 max_speed_hz；CS 拉低有效并上拉；降低速率；短接 MOSI-MISO 回环测试；检查 3.3V 电平与从机供电；逻辑分析仪抓波形 | Linux spidev 默认 max_speed_hz 可能很高；部分从机不支持高速；CS 数量配置错会导致无片选 |
| Kernel panic - not syncing / 启动卡住 | 内核/设备树/initramfs/引导配置不匹配或镜像损坏 | 接串口 console 看完整启动日志（早期 console=ttyS0/ttyAMA0）；确认内核与 dtb 成对；检查 cmdline/rootfs UUID；恢复备份镜像/重新烧录；换 SD/eMMC | 刷错架构（arm64/armhf/riscv）或不匹配的 dtb 会启动失败；串口是救砖关键 |
| Permission denied: /dev/i2c-1 / dev/gpiochip0 / dev/spidev0.0 | 用户不在相应组/无 udev 规则/以非 root 运行 | 'sudo usermod -aG i2c,spi,gpio,dialout \$USER' 后重新登录；或写 udev 规则；检查设备权限 'ls -l'；不要在脚本中长期 sudo | 组成员变更需重新登录/reboot 才生效；不同发行版组名/udev 策略可能不同 |
| 交叉编译/运行报 Exec format error / GLIBC 不匹配 | 架构不匹配（arm64 vs armhf vs riscv64）/libc 版本不兼容/动态库缺失 | 'uname -m'/'file' 确认目标架构；使用对应交叉编译器（aarch64/armhf/riscv64）；在目标或匹配 sysroot/容器中编译/链接；静态链接或用较旧 GLIBC 构建 | 树莓派 64-bit 系统需 aarch64；32-bit 需 armhf；Python 扩展/C++ 库需在目标环境验证 |
| i2c-tools 操作后设备异常/总线卡死 | 从机不支持该操作/寄存器写错/地址冲突/上拉/热插拔/速率过高 | 断电重启/隔离从机；用逻辑分析仪检查波形与 ACK；核对芯片手册寄存器/时序；降低速率；避免带电插拔；恢复总线后重新扫描 | 某些传感器写配置寄存器会改变地址/进入 bootloader；EEPROM 页写边界/写周期需等待 |
| Device or resource busy (GPIO/pinmux) | 引脚已被内核驱动/其他进程/overlay 占用，或 pinctrl 复用给外设 | 'gpioinfo' 看 line used-by；'lsof /dev/gpiochip*'；检查设备树/overlay 是否启用冲突外设；关闭占用进程；修改 dts 释放引脚 | 同一物理引脚只能一个功能；GPIO 与 I2C/SPI/UART/PWM 复用不能同时启用 |

## 命令 / 代码片段

```bash
# 树莓派 3/4/5/Zero 引脚与总线排查片段
gpiodetect
gpioinfo | head -40
i2cdetect -y 1 2>/dev/null || true
ls /dev/spidev* /dev/i2c-* 2>/dev/null || true
cat /proc/device-tree/model 2>/dev/null || true
# 备注：SPI 传输返回 -1 / 数据全 0xFF 或全 0；修改 /boot/firmware/config.txt 或设备树 overlay 后需重启
```

## 使用与核验建议

排查树莓派 3/4/5/Zero 的「SPI 传输返回 -1 / 数据全 0xFF 或全 0」问题时，先对照本表确认 Raspberry Pi 5 (4/8GB) 的默认态与硬件连接，再验证软件配置；不要一次修改多个寄存器/接线，修复后补一条回归测试防止复发。

## 易错点与边界条件

- 易误判：Linux spidev 默认 max_speed_hz 可能很高；部分从机不支持高速；CS 数量配置错会导致无片选。
- 边界条件：接串口 console 看完整启动日志（早期 console=ttyS0/ttyAMA0）；确认内核与 dtb 成对；检查 cmdline/rootfs UUID；恢复备份镜像/重新烧录；换 SD/eMMC。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以树莓派 3/4/5/Zero 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从树莓派 3/4/5/Zero 迁到 RK3568/RK3566/RK3588 时：先核对目标平台 Pin Definitions/设备树中与「SPI 传输返回 -1 / 数据全 0xFF 或全 0」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「SPI 传输返回 -1 / 数据全 0xFF 或全 0」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

## 来源与口径

- Raspberry Pi Documentation: GPIO, Device Trees, config.txt（raspberrypi.com/documentation, 2026-12 核验）
- BCM2711 ARM Peripherals Datasheet / BCM2712 & RP1 Documentation
- Raspberry Pi OS Bookworm/Trixie Release Notes & Linux kernel 6.6/6.12 pinctrl docs
- 树莓派 3/4/5/Zero 官方 Errata / Troubleshooting 与工具错误码文档（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：错误码 / r01-rpi-error-013](./r01-rpi-error-013.md)

---

**上一篇**：[树莓派 3/4/5/Zero 错误码速查表：minicom: cannot open /dev/](./r01-rpi-error-007.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[树莓派 3/4/5/Zero 错误码速查表：树莓派 SSH 无法连接/首次启动无网络（Raspb](./r01-rpi-error-009.md)
