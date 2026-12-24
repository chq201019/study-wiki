---
title: "RK3568/RK3566/RK3588 错误码速查表：SD 卡损坏/EXT4-fs error/只读根文件系统（Firefly ITX-3568JQ）"
description: "RK3568/RK3566/RK3588 错误码速查表：SD 卡损坏/EXT4-fs error/只读根文件系统；适用 Firefly ITX-3568JQ 与 Debian 11/12 / Armbian / Rockchip Linux 5.10/6.1；libgpiod v2.x；rkdeveloptool。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/错误码"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "错误码"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "RK3568/RK3566/RK3588 / Firefly ITX-3568JQ / Debian 11/12 / Armbian / Rockchip Linux 5.10/6.1；libgpiod v2.x；rkdeveloptool"
sources:
  - "Rockchip RK3568 Technical Reference Manual Part1/Part2（GPIO / IOMUX / PMU / 外设）"
  - "Rockchip RK3588 Technical Reference Manual（2026-12 核验版）"
  - "Rockchip Linux SDK Documentation: pinctrl, dts, rkdeveloptool"
  - "RK3568/RK3566/RK3588 官方 Errata / Troubleshooting 与工具错误码文档（2026-12 核验）"
---

# RK3568/RK3566/RK3588 错误码速查表：SD 卡损坏/EXT4-fs error/只读根文件系统（Firefly ITX-3568JQ）

> **适用型号/版本**：RK3568/RK3566/RK3588（代表型号：Firefly ITX-3568JQ）｜ **SDK/工具链**：Debian 11/12 / Armbian / Rockchip Linux 5.10/6.1；libgpiod v2.x；rkdeveloptool ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：Firefly ITX-3568JQ（RK3568/RK3566/RK3588）
- 芯片/内核：RK3568 4×Cortex-A55 2.0GHz；RK3588 4×A76 + 4×A55
- 存储/SDK 版本：2–16 GB LPDDR4/4X；eMMC / SPI NOR / microSD 启动；Debian 11/12 / Armbian / Rockchip Linux 5.10/6.1；libgpiod v2.x；rkdeveloptool
- 文档版本：Rockchip RK3568 Technical Reference Manual Part1/Part2（GPIO / IOMUX / PMU / 外设）
- 表型/平台组：错误码（linux-sbc）
- 核验日期：2026-12-16

## 12 个核心要点

1. **SD 卡损坏/EXT4-fs error/只读根文件系统**：可能原因：异常断电/劣质卡/供电不足/写入过多卡寿命到；排查与修复：备份数据；`fsck`（需卸载/只读）；重新烧录镜像或换卡；使用高质量 endurance SD/SSD/USB 启动；确保电源稳定；避免强制断电；边界/易误判：树莓派/单板机 SD 卡易损，日志/swap 可关闭或外置；只读根文件系统可提高可靠性。
2. **设备树修改后外设仍不可用 / 引脚未复用** — 触发条件：实际加载的 dtb 不对/overlay 未生效/status=disabled/驱动缺失/pinctrl 冲突；处理步骤：确认 `/proc/device-tree/model` 与启动配置；`dmesg | grep pinctrl/overlay`；查看 `/sys/kernel/debug/pinctrl` 与 `gpioinfo`；核对 dts pinctrl 节点；重新编译 dtb 并部署到正确分区；注意：Rockchip/Allwinner 启动配置在 extlinux.conf/uEnv/SPL，改错 dtb 不生效；overlay 路径/名称必须匹配；先保留原始日志/错误码再修改。
3. **交叉编译/运行报 Exec format error / GLIBC 不匹配**：原因架构不匹配（arm64 vs armhf vs riscv64）/libc 版本不兼容/动态库缺失；修复 `uname -m`/`file` 确认目标架构；使用对应交叉编译器（aarch64/armhf/riscv64）；在目标或匹配 sysroot/容器中编译/链接；静态链接或用较旧 GLIBC 构建；边界条件/易错：树莓派 64-bit 系统需 aarch64；32-bit 需 armhf；Python 扩展/C++ 库需在目标环境验证；若修复无效，回到供电、时钟、共地与接线四项复测。
4. **Permission denied: /dev/i2c-1 / dev/gpiochip0 / dev/spidev0.0**：可能原因：用户不在相应组/无 udev 规则/以非 root 运行；排查与修复：`sudo usermod -aG i2c,spi,gpio,dialout $USER` 后重新登录；或写 udev 规则；检查设备权限 `ls -l`；不要在脚本中长期 sudo；边界/易误判：组成员变更需重新登录/reboot 才生效；不同发行版组名/udev 策略可能不同。
5. **Device or resource busy (GPIO/pinmux)** — 触发条件：引脚已被内核驱动/其他进程/overlay 占用，或 pinctrl 复用给外设；处理步骤：`gpioinfo` 看 line used-by；`lsof /dev/gpiochip*`；检查设备树/overlay 是否启用冲突外设；关闭占用进程；修改 dts 释放引脚；注意：同一物理引脚只能一个功能；GPIO 与 I2C/SPI/UART/PWM 复用不能同时启用；先保留原始日志/错误码再修改。
6. **i2c transfer failed: Remote I/O error (EIO) / NACK**：原因地址错/接线松动/上拉缺失/供电/电平/从机忙/时钟拉伸不支持；修复确认地址 7-bit 与命令；检查 SDA/SCL/GND/VCC；上拉 4.7kΩ 到 3.3V；示波器看/逻辑分析仪；降速 100kHz；确认从机支持该速率与时钟拉伸；边界条件/易错：5V 从机与 3.3V 主控电平不匹配/上拉到 5V 可能异常；长杜邦线/面包板接触不良常见；若修复无效，回到供电、时钟、共地与接线四项复测。
7. **minicom: cannot open /dev/ttyS0: Permission denied / Device or resource busy**：可能原因：权限/控制台占用/getty 占用/设备名错/驱动未加载；排查与修复：加入 dialout 组重新登录；移除 console=serial0/ttyS0 启动参数并重启（释放串口）；停用 serial-getty@ttyS0；确认 /dev/ttyAMA0 vs ttyS0 vs ttyUSB0；边界/易误判：树莓派默认串口用于 console；启用 UART 需 `enable_uart=1` 并释放 console 才能给应用；3.3V TTL。
8. **SPI 传输返回 -1 / 数据全 0xFF 或全 0** — 触发条件：模式/速率/CS/引脚复用/回环/电平/电源；处理步骤：确认 CPOL/CPHA/位宽与 max_speed_hz；CS 拉低有效并上拉；降低速率；短接 MOSI-MISO 回环测试；检查 3.3V 电平与从机供电；逻辑分析仪抓波形；注意：Linux spidev 默认 max_speed_hz 可能很高；部分从机不支持高速；CS 数量配置错会导致无片选；先保留原始日志/错误码再修改。
9. **can0: error -ENODEV / ip link set can0 报错**：原因 CAN 控制器驱动未加载/overlay 未配置/SPI CAN HAT 未识别/内核模块缺失；修复确认设备树 overlay（如 mcp2515-can0）与中断/振荡器频率；`dmesg | grep -i can/mcp2515`；`lsmod` 查驱动；加载模块；检查 SPI 接线/供电；核对总线设备；边界条件/易错：MCP2515 需要正确晶振频率配置（8/16MHz），overlay 参数错会 probe 失败；CAN 收发器供电；若修复无效，回到供电、时钟、共地与接线四项复测。
10. **vcgencmd: command not found / get_throttled 显示欠压**：可能原因：非树莓派系统无 vcgencmd / 供电不足/线缆压降/过热；排查与修复：仅 Pi 可用 vcgencmd；`get_throttled` 非 0 查 bit 含义（欠压/过热/降频）；更换 5V/3A+（Pi 5 5V/5A 或 PD）电源与短线；改善散热；读 thermal sysfs；边界/易误判：树莓派 4/5 对电源要求高；普通手机充电线/小电流适配器会导致掉 USB/重启/降频；其他板卡用 thermal sysfs/厂商工具。
11. **Unable to open /dev/spidev0.0: No such file or directory** — 触发条件：SPI 未启用/设备树 overlay 未加载/CS 未配置/内核模块缺失；处理步骤：树莓派在 config.txt 加 `dtparam=spi=on` 并重启；其他板卡确认设备树 spidev/status；`dmesg | grep spi`；查看 `/dev/spidev*`；确认 spidev 驱动编译；注意：Pi 5 SPI 由 RP1 管理，overlay 名称/参数可能不同；多 CS 需 spi0-1cs/2cs 等 overlay；先保留原始日志/错误码再修改。
12. **Kernel panic - not syncing / 启动卡住**：原因内核/设备树/initramfs/引导配置不匹配或镜像损坏；修复接串口 console 看完整启动日志（早期 console=ttyS0/ttyAMA0）；确认内核与 dtb 成对；检查 cmdline/rootfs UUID；恢复备份镜像/重新烧录；换 SD/eMMC；边界条件/易错：刷错架构（arm64/armhf/riscv）或不匹配的 dtb 会启动失败；串口是救砖关键；若修复无效，回到供电、时钟、共地与接线四项复测。

## 对照表

| 错误码/现象 | 可能原因 | 排查与修复 | 边界/易误判 |
| --- | --- | --- | --- |
| SD 卡损坏/EXT4-fs error/只读根文件系统 | 异常断电/劣质卡/供电不足/写入过多卡寿命到 | 备份数据；'fsck'（需卸载/只读）；重新烧录镜像或换卡；使用高质量 endurance SD/SSD/USB 启动；确保电源稳定；避免强制断电 | 树莓派/单板机 SD 卡易损，日志/swap 可关闭或外置；只读根文件系统可提高可靠性 |
| 设备树修改后外设仍不可用 / 引脚未复用 | 实际加载的 dtb 不对/overlay 未生效/status=disabled/驱动缺失/pinctrl 冲突 | 确认 '/proc/device-tree/model' 与启动配置；'dmesg \| grep pinctrl/overlay'；查看 '/sys/kernel/debug/pinctrl' 与 'gpioinfo'；核对 dts pinctrl 节点；重新编译 dtb 并部署到正确分区 | Rockchip/Allwinner 启动配置在 extlinux.conf/uEnv/SPL，改错 dtb 不生效；overlay 路径/名称必须匹配 |
| 交叉编译/运行报 Exec format error / GLIBC 不匹配 | 架构不匹配（arm64 vs armhf vs riscv64）/libc 版本不兼容/动态库缺失 | 'uname -m'/'file' 确认目标架构；使用对应交叉编译器（aarch64/armhf/riscv64）；在目标或匹配 sysroot/容器中编译/链接；静态链接或用较旧 GLIBC 构建 | 树莓派 64-bit 系统需 aarch64；32-bit 需 armhf；Python 扩展/C++ 库需在目标环境验证 |
| Permission denied: /dev/i2c-1 / dev/gpiochip0 / dev/spidev0.0 | 用户不在相应组/无 udev 规则/以非 root 运行 | 'sudo usermod -aG i2c,spi,gpio,dialout \$USER' 后重新登录；或写 udev 规则；检查设备权限 'ls -l'；不要在脚本中长期 sudo | 组成员变更需重新登录/reboot 才生效；不同发行版组名/udev 策略可能不同 |
| Device or resource busy (GPIO/pinmux) | 引脚已被内核驱动/其他进程/overlay 占用，或 pinctrl 复用给外设 | 'gpioinfo' 看 line used-by；'lsof /dev/gpiochip*'；检查设备树/overlay 是否启用冲突外设；关闭占用进程；修改 dts 释放引脚 | 同一物理引脚只能一个功能；GPIO 与 I2C/SPI/UART/PWM 复用不能同时启用 |
| i2c transfer failed: Remote I/O error (EIO) / NACK | 地址错/接线松动/上拉缺失/供电/电平/从机忙/时钟拉伸不支持 | 确认地址 7-bit 与命令；检查 SDA/SCL/GND/VCC；上拉 4.7kΩ 到 3.3V；示波器看/逻辑分析仪；降速 100kHz；确认从机支持该速率与时钟拉伸 | 5V 从机与 3.3V 主控电平不匹配/上拉到 5V 可能异常；长杜邦线/面包板接触不良常见 |

## 命令 / 代码片段

```bash
# RK3568/RK3566/RK3588 引脚与总线排查片段
gpiodetect
gpioinfo | head -40
i2cdetect -y 1 2>/dev/null || true
ls /dev/spidev* /dev/i2c-* 2>/dev/null || true
cat /proc/device-tree/model 2>/dev/null || true
# 备注：SD 卡损坏/EXT4-fs error/只读根文件系统；修改 /boot/firmware/config.txt 或设备树 overlay 后需重启
```

## 使用与核验建议

把本表当作 RK3568/RK3566/RK3588 的「SD 卡损坏/EXT4-fs error/只读根文件系统」检查单：硬件上先查 Firefly ITX-3568JQ 的引脚复用/电平与去耦，软件上再核对时钟、初始化顺序与错误处理，最后用逻辑分析仪或示波器复测。

## 易错点与边界条件

- 易误判：树莓派/单板机 SD 卡易损，日志/swap 可关闭或外置；只读根文件系统可提高可靠性。
- 边界条件：确认 `/proc/device-tree/model` 与启动配置；`dmesg | grep pinctrl/overlay`；查看 `/sys/kernel/debug/pinctrl` 与 `gpioinfo`；核对 dts pinctrl 节点；重新编译 dtb 并部署到正确分区。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 RK3568/RK3566/RK3588 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 RK3568/RK3566/RK3588 迁到 Linux pinmux/设备树/工具时：先核对目标平台 Pin Definitions/设备树中与「SD 卡损坏/EXT4-fs error/只读根文件系统」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「SD 卡损坏/EXT4-fs error/只读根文件系统」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

## 来源与口径

- Rockchip RK3568 Technical Reference Manual Part1/Part2（GPIO / IOMUX / PMU / 外设）
- Rockchip RK3588 Technical Reference Manual（2026-12 核验版）
- Rockchip Linux SDK Documentation: pinctrl, dts, rkdeveloptool
- RK3568/RK3566/RK3588 官方 Errata / Troubleshooting 与工具错误码文档（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：错误码 / r01-rockchip-error-002](./r01-rockchip-error-002.md)

---

**上一篇**：[RK3568/RK3566/RK3588 错误码速查表：i2cdetect: command n](./r01-rockchip-error-011.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[RK3568/RK3566/RK3588 错误码速查表：i2cdetect 显示大量 UU /](./r01-rockchip-error-013.md)
