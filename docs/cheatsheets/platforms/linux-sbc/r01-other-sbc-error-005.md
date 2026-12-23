---
title: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 错误码速查表：系统随机重启/掉盘/USB 设备掉线（Jetson Orin Nano）"
description: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 错误码速查表：系统随机重启/掉盘/USB 设备掉线；适用 Jetson Orin Nano 与 Debian / Ubuntu / Armbian / JetPack 6.x；libgpiod v2.x；config-pin / Jetson.GPIO。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/错误码"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "错误码"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson / Jetson Orin Nano / Debian / Ubuntu / Armbian / JetPack 6.x；libgpiod v2.x；config-pin / Jetson.GPIO"
sources:
  - "BeagleBone Black System Reference Manual Rev C（P8/P9 header & pinmux）"
  - "NVIDIA Jetson Linux Developer Guide & Jetson Orin Nano Carrier Board Spec（2026-12 核验）"
  - "LicheeRV Dock / NanoPi / Orange Pi Hardware Documentation（2026-12 核验）"
  - "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 官方 Errata / Troubleshooting 与工具错误码文档（2026-12 核验）"
---

# BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 错误码速查表：系统随机重启/掉盘/USB 设备掉线（Jetson Orin Nano）

> **适用型号/版本**：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson（代表型号：Jetson Orin Nano）｜ **SDK/工具链**：Debian / Ubuntu / Armbian / JetPack 6.x；libgpiod v2.x；config-pin / Jetson.GPIO ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：Jetson Orin Nano（BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson）
- 芯片/内核：Cortex-A7/A53/A55/A76/A78 + RISC-V（按板卡）
- 存储/SDK 版本：512 MB–16 GB LPDDR/DDR；microSD / eMMC / NVMe 启动；Debian / Ubuntu / Armbian / JetPack 6.x；libgpiod v2.x；config-pin / Jetson.GPIO
- 文档版本：BeagleBone Black System Reference Manual Rev C（P8/P9 header & pinmux）
- 表型/平台组：错误码（linux-sbc）
- 核验日期：2026-12-16

## 12 个核心要点

1. **系统随机重启/掉盘/USB 设备掉线**：可能原因：供电不足/电源线压降/过热/存储卡损坏/内核驱动；排查与修复：换足额电源/短线；查 `dmesg` 欠压/过流/thermal；`vcgencmd get_throttled`；换 SD 卡/重新烧录系统；检查 USB 外设总电流；改善散热；边界/易误判：外接 USB 硬盘/摄像头/屏幕耗电大；使用带供电 USB HUB；dmesg 是首要诊断点。
2. **i2c-tools 操作后设备异常/总线卡死** — 触发条件：从机不支持该操作/寄存器写错/地址冲突/上拉/热插拔/速率过高；处理步骤：断电重启/隔离从机；用逻辑分析仪检查波形与 ACK；核对芯片手册寄存器/时序；降低速率；避免带电插拔；恢复总线后重新扫描；注意：某些传感器写配置寄存器会改变地址/进入 bootloader；EEPROM 页写边界/写周期需等待；先保留原始日志/错误码再修改。
3. **i2c transfer failed: Remote I/O error (EIO) / NACK**：原因地址错/接线松动/上拉缺失/供电/电平/从机忙/时钟拉伸不支持；修复确认地址 7-bit 与命令；检查 SDA/SCL/GND/VCC；上拉 4.7kΩ 到 3.3V；示波器看/逻辑分析仪；降速 100kHz；确认从机支持该速率与时钟拉伸；边界条件/易错：5V 从机与 3.3V 主控电平不匹配/上拉到 5V 可能异常；长杜邦线/面包板接触不良常见；若修复无效，回到供电、时钟、共地与接线四项复测。
4. **gpioset/gpioget: unknown option / invalid argument**：可能原因：libgpiod v1 与 v2 命令行语法不同（-c/--chip、line=value 等）；排查与修复：`gpioset --version`/`gpioinfo --version` 确认版本；v2 使用新语法/上下文；参考 `--help`；脚本兼容两种版本或固定依赖；边界/易误判：Debian 12 与 Ubuntu 24 的 libgpiod 版本/工具包可能不同；v2 API 也变化大。
5. **SD 卡损坏/EXT4-fs error/只读根文件系统** — 触发条件：异常断电/劣质卡/供电不足/写入过多卡寿命到；处理步骤：备份数据；`fsck`（需卸载/只读）；重新烧录镜像或换卡；使用高质量 endurance SD/SSD/USB 启动；确保电源稳定；避免强制断电；注意：树莓派/单板机 SD 卡易损，日志/swap 可关闭或外置；只读根文件系统可提高可靠性；先保留原始日志/错误码再修改。
6. **rkdeveloptool / sunxi-fel 检测不到设备**：原因未进入 Maskrom/FEL 模式/USB 驱动/权限/线缆/OTG 口；修复按板卡说明进入 Maskrom（按键+上电）或 FEL；换 USB 数据线/OTG 口；Linux udev 权限/驱动；`lsusb` 查设备；D1/全志工具不同；核对板卡烧录文档；边界条件/易错：RK 板卡 Maskrom 按键位置/上电时序不同；Loader/镜像必须匹配板卡 DDR/存储；FEL 模式与正常启动不同；若修复无效，回到供电、时钟、共地与接线四项复测。
7. **Device or resource busy (GPIO/pinmux)**：可能原因：引脚已被内核驱动/其他进程/overlay 占用，或 pinctrl 复用给外设；排查与修复：`gpioinfo` 看 line used-by；`lsof /dev/gpiochip*`；检查设备树/overlay 是否启用冲突外设；关闭占用进程；修改 dts 释放引脚；边界/易误判：同一物理引脚只能一个功能；GPIO 与 I2C/SPI/UART/PWM 复用不能同时启用。
8. **dtc: command not found / dtoverlay: Error applying overlay** — 触发条件：未安装 device-tree-compiler/overlay 名称路径错误/内核版本不匹配/参数错误；处理步骤：安装 `device-tree-compiler`；`dtoverlay -h <name>` 查参数；确认 `/boot/firmware/overlays` 存在对应 dtbo；检查 config.txt 语法；升级系统/固件；dmesg 看错误；注意：Pi 4/Pi 5/旧系统 config 路径差异（/boot vs /boot/firmware）；overlay 与内核版本绑定；先保留原始日志/错误码再修改。
9. **Unable to open /dev/spidev0.0: No such file or directory**：原因 SPI 未启用/设备树 overlay 未加载/CS 未配置/内核模块缺失；修复树莓派在 config.txt 加 `dtparam=spi=on` 并重启；其他板卡确认设备树 spidev/status；`dmesg | grep spi`；查看 `/dev/spidev*`；确认 spidev 驱动编译；边界条件/易错：Pi 5 SPI 由 RP1 管理，overlay 名称/参数可能不同；多 CS 需 spi0-1cs/2cs 等 overlay；若修复无效，回到供电、时钟、共地与接线四项复测。
10. **Kernel panic - not syncing / 启动卡住**：可能原因：内核/设备树/initramfs/引导配置不匹配或镜像损坏；排查与修复：接串口 console 看完整启动日志（早期 console=ttyS0/ttyAMA0）；确认内核与 dtb 成对；检查 cmdline/rootfs UUID；恢复备份镜像/重新烧录；换 SD/eMMC；边界/易误判：刷错架构（arm64/armhf/riscv）或不匹配的 dtb 会启动失败；串口是救砖关键。
11. **交叉编译/运行报 Exec format error / GLIBC 不匹配** — 触发条件：架构不匹配（arm64 vs armhf vs riscv64）/libc 版本不兼容/动态库缺失；处理步骤：`uname -m`/`file` 确认目标架构；使用对应交叉编译器（aarch64/armhf/riscv64）；在目标或匹配 sysroot/容器中编译/链接；静态链接或用较旧 GLIBC 构建；注意：树莓派 64-bit 系统需 aarch64；32-bit 需 armhf；Python 扩展/C++ 库需在目标环境验证；先保留原始日志/错误码再修改。
12. **设备树修改后外设仍不可用 / 引脚未复用**：原因实际加载的 dtb 不对/overlay 未生效/status=disabled/驱动缺失/pinctrl 冲突；修复确认 `/proc/device-tree/model` 与启动配置；`dmesg | grep pinctrl/overlay`；查看 `/sys/kernel/debug/pinctrl` 与 `gpioinfo`；核对 dts pinctrl 节点；重新编译 dtb 并部署到正确分区；边界条件/易错：Rockchip/Allwinner 启动配置在 extlinux.conf/uEnv/SPL，改错 dtb 不生效；overlay 路径/名称必须匹配；若修复无效，回到供电、时钟、共地与接线四项复测。

## 对照表

| 错误码/现象 | 可能原因 | 排查与修复 | 边界/易误判 |
| --- | --- | --- | --- |
| 系统随机重启/掉盘/USB 设备掉线 | 供电不足/电源线压降/过热/存储卡损坏/内核驱动 | 换足额电源/短线；查 'dmesg' 欠压/过流/thermal；'vcgencmd get_throttled'；换 SD 卡/重新烧录系统；检查 USB 外设总电流；改善散热 | 外接 USB 硬盘/摄像头/屏幕耗电大；使用带供电 USB HUB；dmesg 是首要诊断点 |
| i2c-tools 操作后设备异常/总线卡死 | 从机不支持该操作/寄存器写错/地址冲突/上拉/热插拔/速率过高 | 断电重启/隔离从机；用逻辑分析仪检查波形与 ACK；核对芯片手册寄存器/时序；降低速率；避免带电插拔；恢复总线后重新扫描 | 某些传感器写配置寄存器会改变地址/进入 bootloader；EEPROM 页写边界/写周期需等待 |
| i2c transfer failed: Remote I/O error (EIO) / NACK | 地址错/接线松动/上拉缺失/供电/电平/从机忙/时钟拉伸不支持 | 确认地址 7-bit 与命令；检查 SDA/SCL/GND/VCC；上拉 4.7kΩ 到 3.3V；示波器看/逻辑分析仪；降速 100kHz；确认从机支持该速率与时钟拉伸 | 5V 从机与 3.3V 主控电平不匹配/上拉到 5V 可能异常；长杜邦线/面包板接触不良常见 |
| gpioset/gpioget: unknown option / invalid argument | libgpiod v1 与 v2 命令行语法不同（-c/--chip、line=value 等） | 'gpioset --version'/'gpioinfo --version' 确认版本；v2 使用新语法/上下文；参考 '--help'；脚本兼容两种版本或固定依赖 | Debian 12 与 Ubuntu 24 的 libgpiod 版本/工具包可能不同；v2 API 也变化大 |
| SD 卡损坏/EXT4-fs error/只读根文件系统 | 异常断电/劣质卡/供电不足/写入过多卡寿命到 | 备份数据；'fsck'（需卸载/只读）；重新烧录镜像或换卡；使用高质量 endurance SD/SSD/USB 启动；确保电源稳定；避免强制断电 | 树莓派/单板机 SD 卡易损，日志/swap 可关闭或外置；只读根文件系统可提高可靠性 |
| rkdeveloptool / sunxi-fel 检测不到设备 | 未进入 Maskrom/FEL 模式/USB 驱动/权限/线缆/OTG 口 | 按板卡说明进入 Maskrom（按键+上电）或 FEL；换 USB 数据线/OTG 口；Linux udev 权限/驱动；'lsusb' 查设备；D1/全志工具不同；核对板卡烧录文档 | RK 板卡 Maskrom 按键位置/上电时序不同；Loader/镜像必须匹配板卡 DDR/存储；FEL 模式与正常启动不同 |

## 命令 / 代码片段

```bash
# BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 引脚与总线排查片段
gpiodetect
gpioinfo | head -40
i2cdetect -y 1 2>/dev/null || true
ls /dev/spidev* /dev/i2c-* 2>/dev/null || true
cat /proc/device-tree/model 2>/dev/null || true
# 备注：系统随机重启/掉盘/USB 设备掉线；修改 /boot/firmware/config.txt 或设备树 overlay 后需重启
```

## 使用与核验建议

阅读顺序建议：先看 12 个核心要点建立 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson「系统随机重启/掉盘/USB 设备掉线」边界，再查对照表定位引脚/寄存器/命令，最后按命令片段在 Jetson Orin Nano 上小步验证并记录版本与日期。

## 易错点与边界条件

- 易误判：外接 USB 硬盘/摄像头/屏幕耗电大；使用带供电 USB HUB；dmesg 是首要诊断点。
- 边界条件：断电重启/隔离从机；用逻辑分析仪检查波形与 ACK；核对芯片手册寄存器/时序；降低速率；避免带电插拔；恢复总线后重新扫描。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从全志 H3/H6/A64/D1 迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 时：先核对目标平台 Pin Definitions/设备树中与「系统随机重启/掉盘/USB 设备掉线」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「系统随机重启/掉盘/USB 设备掉线」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

## 来源与口径

- BeagleBone Black System Reference Manual Rev C（P8/P9 header & pinmux）
- NVIDIA Jetson Linux Developer Guide & Jetson Orin Nano Carrier Board Spec（2026-12 核验）
- LicheeRV Dock / NanoPi / Orange Pi Hardware Documentation（2026-12 核验）
- BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 官方 Errata / Troubleshooting 与工具错误码文档（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：错误码 / r01-other-sbc-error-010](./r01-other-sbc-error-010.md)

---

**上一篇**：[BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 错误码速查](./r01-other-sbc-error-004.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 错误码速查](./r01-other-sbc-error-006.md)
