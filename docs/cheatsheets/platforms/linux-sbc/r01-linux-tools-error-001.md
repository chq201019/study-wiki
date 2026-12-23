---
title: "Linux pinmux/设备树/工具错误码速查表：SD 卡损坏/EXT4-fs error/只读根文件系统（Raspberry Pi 4B/5）"
description: "Linux pinmux/设备树/工具错误码速查表：SD 卡损坏/EXT4-fs error/只读根文件系统；适用 Raspberry Pi 4B/5 与 libgpiod v2.x / gpiozero / i2c-tools / spidev / can-utils / dtc 1.7.x。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/错误码"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "错误码"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "Linux pinmux/设备树/工具 / Raspberry Pi 4B/5 / libgpiod v2.x / gpiozero / i2c-tools / spidev / can-utils / dtc 1.7.x"
sources:
  - "Linux kernel Documentation: gpio, pinctrl, devicetree, i2c, spi, serial（2026-12 核验）"
  - "Raspberry Pi / Rockchip / Allwinner / BeagleBone / Jetson 官方文档（2026-12 核验）"
  - "libgpiod v2.x Documentation & man pages (gpioinfo/gpioget/gpioset)"
  - "Linux pinmux/设备树/工具 官方 Errata / Troubleshooting 与工具错误码文档（2026-12 核验）"
---

# Linux pinmux/设备树/工具错误码速查表：SD 卡损坏/EXT4-fs error/只读根文件系统（Raspberry Pi 4B/5）

> **适用型号/版本**：Linux pinmux/设备树/工具（代表型号：Raspberry Pi 4B/5）｜ **SDK/工具链**：libgpiod v2.x / gpiozero / i2c-tools / spidev / can-utils / dtc 1.7.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：Raspberry Pi 4B/5（Linux pinmux/设备树/工具）
- 芯片/内核：ARM64/ARM32/RISC-V Linux 单板机（统一 libgpiod/设备树生态）
- 存储/SDK 版本：1–16 GB RAM；rootfs 在 microSD/eMMC/NVMe；libgpiod v2.x / gpiozero / i2c-tools / spidev / can-utils / dtc 1.7.x
- 文档版本：Linux kernel Documentation: gpio, pinctrl, devicetree, i2c, spi, serial（2026-12 核验）
- 表型/平台组：错误码（linux-sbc）
- 核验日期：2026-12-16

## 12 个核心要点

1. **SD 卡损坏/EXT4-fs error/只读根文件系统**：可能原因：异常断电/劣质卡/供电不足/写入过多卡寿命到；排查与修复：备份数据；`fsck`（需卸载/只读）；重新烧录镜像或换卡；使用高质量 endurance SD/SSD/USB 启动；确保电源稳定；避免强制断电；边界/易误判：树莓派/单板机 SD 卡易损，日志/swap 可关闭或外置；只读根文件系统可提高可靠性。
2. **i2c transfer failed: Remote I/O error (EIO) / NACK** — 触发条件：地址错/接线松动/上拉缺失/供电/电平/从机忙/时钟拉伸不支持；处理步骤：确认地址 7-bit 与命令；检查 SDA/SCL/GND/VCC；上拉 4.7kΩ 到 3.3V；示波器看/逻辑分析仪；降速 100kHz；确认从机支持该速率与时钟拉伸；注意：5V 从机与 3.3V 主控电平不匹配/上拉到 5V 可能异常；长杜邦线/面包板接触不良常见；先保留原始日志/错误码再修改。
3. **I2C/SPI 外设驱动 probe 失败**：原因设备树 clock/reset/中断/供电/pinctrl 缺失或错误/驱动未编入内核；修复 `dmesg | grep -i <driver>` 查 probe 错误；核对 dts 节点 compatible/reg/interrupts/clocks/pinctrl/status；确认驱动=`y`/模块；检查硬件供电与复位脚；边界条件/易错：设备树节点虽写但时钟/复位未使能会 probe 失败；厂商内核与主线驱动绑定/属性名可能不同；若修复无效，回到供电、时钟、共地与接线四项复测。
4. **i2c-tools 操作后设备异常/总线卡死**：可能原因：从机不支持该操作/寄存器写错/地址冲突/上拉/热插拔/速率过高；排查与修复：断电重启/隔离从机；用逻辑分析仪检查波形与 ACK；核对芯片手册寄存器/时序；降低速率；避免带电插拔；恢复总线后重新扫描；边界/易误判：某些传感器写配置寄存器会改变地址/进入 bootloader；EEPROM 页写边界/写周期需等待。
5. **rkdeveloptool / sunxi-fel 检测不到设备** — 触发条件：未进入 Maskrom/FEL 模式/USB 驱动/权限/线缆/OTG 口；处理步骤：按板卡说明进入 Maskrom（按键+上电）或 FEL；换 USB 数据线/OTG 口；Linux udev 权限/驱动；`lsusb` 查设备；D1/全志工具不同；核对板卡烧录文档；注意：RK 板卡 Maskrom 按键位置/上电时序不同；Loader/镜像必须匹配板卡 DDR/存储；FEL 模式与正常启动不同；先保留原始日志/错误码再修改。
6. **Kernel panic - not syncing / 启动卡住**：原因内核/设备树/initramfs/引导配置不匹配或镜像损坏；修复接串口 console 看完整启动日志（早期 console=ttyS0/ttyAMA0）；确认内核与 dtb 成对；检查 cmdline/rootfs UUID；恢复备份镜像/重新烧录；换 SD/eMMC；边界条件/易错：刷错架构（arm64/armhf/riscv）或不匹配的 dtb 会启动失败；串口是救砖关键；若修复无效，回到供电、时钟、共地与接线四项复测。
7. **can0: error -ENODEV / ip link set can0 报错**：可能原因：CAN 控制器驱动未加载/overlay 未配置/SPI CAN HAT 未识别/内核模块缺失；排查与修复：确认设备树 overlay（如 mcp2515-can0）与中断/振荡器频率；`dmesg | grep -i can/mcp2515`；`lsmod` 查驱动；加载模块；检查 SPI 接线/供电；核对总线设备；边界/易误判：MCP2515 需要正确晶振频率配置（8/16MHz），overlay 参数错会 probe 失败；CAN 收发器供电。
8. **交叉编译/运行报 Exec format error / GLIBC 不匹配** — 触发条件：架构不匹配（arm64 vs armhf vs riscv64）/libc 版本不兼容/动态库缺失；处理步骤：`uname -m`/`file` 确认目标架构；使用对应交叉编译器（aarch64/armhf/riscv64）；在目标或匹配 sysroot/容器中编译/链接；静态链接或用较旧 GLIBC 构建；注意：树莓派 64-bit 系统需 aarch64；32-bit 需 armhf；Python 扩展/C++ 库需在目标环境验证；先保留原始日志/错误码再修改。
9. **Device or resource busy (GPIO/pinmux)**：原因引脚已被内核驱动/其他进程/overlay 占用，或 pinctrl 复用给外设；修复 `gpioinfo` 看 line used-by；`lsof /dev/gpiochip*`；检查设备树/overlay 是否启用冲突外设；关闭占用进程；修改 dts 释放引脚；边界条件/易错：同一物理引脚只能一个功能；GPIO 与 I2C/SPI/UART/PWM 复用不能同时启用；若修复无效，回到供电、时钟、共地与接线四项复测。
10. **Unable to open /dev/spidev0.0: No such file or directory**：可能原因：SPI 未启用/设备树 overlay 未加载/CS 未配置/内核模块缺失；排查与修复：树莓派在 config.txt 加 `dtparam=spi=on` 并重启；其他板卡确认设备树 spidev/status；`dmesg | grep spi`；查看 `/dev/spidev*`；确认 spidev 驱动编译；边界/易误判：Pi 5 SPI 由 RP1 管理，overlay 名称/参数可能不同；多 CS 需 spi0-1cs/2cs 等 overlay。
11. **Permission denied: /dev/i2c-1 / dev/gpiochip0 / dev/spidev0.0** — 触发条件：用户不在相应组/无 udev 规则/以非 root 运行；处理步骤：`sudo usermod -aG i2c,spi,gpio,dialout $USER` 后重新登录；或写 udev 规则；检查设备权限 `ls -l`；不要在脚本中长期 sudo；注意：组成员变更需重新登录/reboot 才生效；不同发行版组名/udev 策略可能不同；先保留原始日志/错误码再修改。
12. **vcgencmd: command not found / get_throttled 显示欠压**：原因非树莓派系统无 vcgencmd / 供电不足/线缆压降/过热；修复仅 Pi 可用 vcgencmd；`get_throttled` 非 0 查 bit 含义（欠压/过热/降频）；更换 5V/3A+（Pi 5 5V/5A 或 PD）电源与短线；改善散热；读 thermal sysfs；边界条件/易错：树莓派 4/5 对电源要求高；普通手机充电线/小电流适配器会导致掉 USB/重启/降频；其他板卡用 thermal sysfs/厂商工具；若修复无效，回到供电、时钟、共地与接线四项复测。

## 对照表

| 错误码/现象 | 可能原因 | 排查与修复 | 边界/易误判 |
| --- | --- | --- | --- |
| SD 卡损坏/EXT4-fs error/只读根文件系统 | 异常断电/劣质卡/供电不足/写入过多卡寿命到 | 备份数据；'fsck'（需卸载/只读）；重新烧录镜像或换卡；使用高质量 endurance SD/SSD/USB 启动；确保电源稳定；避免强制断电 | 树莓派/单板机 SD 卡易损，日志/swap 可关闭或外置；只读根文件系统可提高可靠性 |
| i2c transfer failed: Remote I/O error (EIO) / NACK | 地址错/接线松动/上拉缺失/供电/电平/从机忙/时钟拉伸不支持 | 确认地址 7-bit 与命令；检查 SDA/SCL/GND/VCC；上拉 4.7kΩ 到 3.3V；示波器看/逻辑分析仪；降速 100kHz；确认从机支持该速率与时钟拉伸 | 5V 从机与 3.3V 主控电平不匹配/上拉到 5V 可能异常；长杜邦线/面包板接触不良常见 |
| I2C/SPI 外设驱动 probe 失败 | 设备树 clock/reset/中断/供电/pinctrl 缺失或错误/驱动未编入内核 | 'dmesg \| grep -i <driver>' 查 probe 错误；核对 dts 节点 compatible/reg/interrupts/clocks/pinctrl/status；确认驱动='y'/模块；检查硬件供电与复位脚 | 设备树节点虽写但时钟/复位未使能会 probe 失败；厂商内核与主线驱动绑定/属性名可能不同 |
| i2c-tools 操作后设备异常/总线卡死 | 从机不支持该操作/寄存器写错/地址冲突/上拉/热插拔/速率过高 | 断电重启/隔离从机；用逻辑分析仪检查波形与 ACK；核对芯片手册寄存器/时序；降低速率；避免带电插拔；恢复总线后重新扫描 | 某些传感器写配置寄存器会改变地址/进入 bootloader；EEPROM 页写边界/写周期需等待 |
| rkdeveloptool / sunxi-fel 检测不到设备 | 未进入 Maskrom/FEL 模式/USB 驱动/权限/线缆/OTG 口 | 按板卡说明进入 Maskrom（按键+上电）或 FEL；换 USB 数据线/OTG 口；Linux udev 权限/驱动；'lsusb' 查设备；D1/全志工具不同；核对板卡烧录文档 | RK 板卡 Maskrom 按键位置/上电时序不同；Loader/镜像必须匹配板卡 DDR/存储；FEL 模式与正常启动不同 |
| Kernel panic - not syncing / 启动卡住 | 内核/设备树/initramfs/引导配置不匹配或镜像损坏 | 接串口 console 看完整启动日志（早期 console=ttyS0/ttyAMA0）；确认内核与 dtb 成对；检查 cmdline/rootfs UUID；恢复备份镜像/重新烧录；换 SD/eMMC | 刷错架构（arm64/armhf/riscv）或不匹配的 dtb 会启动失败；串口是救砖关键 |

## 命令 / 代码片段

```bash
# Linux pinmux/设备树/工具 引脚与总线排查片段
gpiodetect
gpioinfo | head -40
i2cdetect -y 1 2>/dev/null || true
ls /dev/spidev* /dev/i2c-* 2>/dev/null || true
cat /proc/device-tree/model 2>/dev/null || true
# 备注：SD 卡损坏/EXT4-fs error/只读根文件系统；修改 /boot/firmware/config.txt 或设备树 overlay 后需重启
```

## 使用与核验建议

把本表当作 Linux pinmux/设备树/工具的「SD 卡损坏/EXT4-fs error/只读根文件系统」检查单：硬件上先查 Raspberry Pi 4B/5 的引脚复用/电平与去耦，软件上再核对时钟、初始化顺序与错误处理，最后用逻辑分析仪或示波器复测。

## 易错点与边界条件

- 易误判：树莓派/单板机 SD 卡易损，日志/swap 可关闭或外置；只读根文件系统可提高可靠性。
- 边界条件：确认地址 7-bit 与命令；检查 SDA/SCL/GND/VCC；上拉 4.7kΩ 到 3.3V；示波器看/逻辑分析仪；降速 100kHz；确认从机支持该速率与时钟拉伸。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 Linux pinmux/设备树/工具对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 迁到 Linux pinmux/设备树/工具时：先核对目标平台 Pin Definitions/设备树中与「SD 卡损坏/EXT4-fs error/只读根文件系统」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「SD 卡损坏/EXT4-fs error/只读根文件系统」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

## 来源与口径

- Linux kernel Documentation: gpio, pinctrl, devicetree, i2c, spi, serial（2026-12 核验）
- Raspberry Pi / Rockchip / Allwinner / BeagleBone / Jetson 官方文档（2026-12 核验）
- libgpiod v2.x Documentation & man pages (gpioinfo/gpioget/gpioset)
- Linux pinmux/设备树/工具官方 Errata / Troubleshooting 与工具错误码文档（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：错误码 / r01-linux-tools-error-004](./r01-linux-tools-error-004.md)

---

**上一篇**：[Linux pinmux/设备树/工具 API 对照速查表：ADC/IIO 读取（Raspber](./r01-linux-tools-api-006.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[Linux pinmux/设备树/工具错误码速查表：gpioset/gpioget: unkn](./r01-linux-tools-error-002.md)
