---
title: "全志 H3/H6/A64/D1 错误码速查表：Permission denied: /dev/i2c-1 / d…（Allwinner D1）"
description: "全志 H3/H6/A64/D1 错误码速查表：Permission denied: /dev/i2c-1 / d…；适用 Allwinner D1 与 Armbian / Debian / Tina Linux (D1) / OpenWrt；libgpiod v2.x；sunxi-fel。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/错误码"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "错误码"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "全志 H3/H6/A64/D1 / Allwinner D1 / Armbian / Debian / Tina Linux (D1) / OpenWrt；libgpiod v2.x；sunxi-fel"
sources:
  - "Allwinner H3/H6/A64 User Manual & Datasheet（GPIO / pinctrl / CCU）"
  - "Allwinner D1 User Manual（RISC-V，GPIO / pinctrl / 外设）"
  - "Linux kernel sunxi-pinctrl & Allwinner devicetree bindings"
  - "全志 H3/H6/A64/D1 官方 Errata / Troubleshooting 与工具错误码文档（2026-12 核验）"
---

# 全志 H3/H6/A64/D1 错误码速查表：Permission denied: /dev/i2c-1 / d…（Allwinner D1）

> **适用型号/版本**：全志 H3/H6/A64/D1（代表型号：Allwinner D1）｜ **SDK/工具链**：Armbian / Debian / Tina Linux (D1) / OpenWrt；libgpiod v2.x；sunxi-fel ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：Allwinner D1（全志 H3/H6/A64/D1）
- 芯片/内核：Cortex-A7 (H3/A64) / A53 (H6) / RISC-V XuanTie C906 (D1)
- 存储/SDK 版本：512 MB–4 GB DDR3/LPDDR3；microSD / eMMC / SPI NOR 启动；Armbian / Debian / Tina Linux (D1) / OpenWrt；libgpiod v2.x；sunxi-fel
- 文档版本：Allwinner H3/H6/A64 User Manual & Datasheet（GPIO / pinctrl / CCU）
- 表型/平台组：错误码（linux-sbc）
- 核验日期：2026-12-16

## 12 个核心要点

1. **Permission denied: /dev/i2c-1 / dev/gpiochip0 / dev/spidev0.0**：可能原因：用户不在相应组/无 udev 规则/以非 root 运行；排查与修复：`sudo usermod -aG i2c,spi,gpio,dialout $USER` 后重新登录；或写 udev 规则；检查设备权限 `ls -l`；不要在脚本中长期 sudo；边界/易误判：组成员变更需重新登录/reboot 才生效；不同发行版组名/udev 策略可能不同。
2. **can0: error -ENODEV / ip link set can0 报错** — 触发条件：CAN 控制器驱动未加载/overlay 未配置/SPI CAN HAT 未识别/内核模块缺失；处理步骤：确认设备树 overlay（如 mcp2515-can0）与中断/振荡器频率；`dmesg | grep -i can/mcp2515`；`lsmod` 查驱动；加载模块；检查 SPI 接线/供电；核对总线设备；注意：MCP2515 需要正确晶振频率配置（8/16MHz），overlay 参数错会 probe 失败；CAN 收发器供电；先保留原始日志/错误码再修改。
3. **内核模块 insmod 报 invalid module format / vermagic**：原因模块针对的内核版本与运行内核不一致/配置/SMP/预抢占签名差异/安全启动；修复使用目标机 `/lib/modules/$(uname -r)/build` 头文件重新编译；核对 `uname -r` 与 Makefile；确保 ARCH/CROSS_COMPILE 正确；检查内核配置签名/模块签名要求；边界条件/易错：升级内核后必须重编外部模块；容器/chroot 内核与宿主不同；`modinfo` 查看 vermagic；若修复无效，回到供电、时钟、共地与接线四项复测。
4. **i2cdetect: command not found / gpioinfo: command not found**：可能原因：未安装 i2c-tools/libgpiod 工具包；排查与修复：`sudo apt install i2c-tools gpiod`（或系统对应包）；`gpiodetect`/`gpioinfo` 版本确认；使用 Python 库时也要安装依赖；边界/易误判：Debian/Ubuntu 包名 gpiod 含 v1/v2 工具，`gpioset --version` 确认语法；Yocto/Buildroot 可能精简。
5. **串口乱码/无输出** — 触发条件：波特率/RX-TX 交叉/GND/电平（3.3V vs 5V/RS232）/console；处理步骤：确认波特率 115200/9600；TX↔RX 交叉且共地；USB-TTL 电平 3.3V；检查是否为 console 输出；示波器看 TX 波形；不要接 RS232 ±12V；注意：USB-TTL 的 VCC 不要直接给目标板供电导致倒灌；地线未接是常见原因；先保留原始日志/错误码再修改。
6. **Device or resource busy (GPIO/pinmux)**：原因引脚已被内核驱动/其他进程/overlay 占用，或 pinctrl 复用给外设；修复 `gpioinfo` 看 line used-by；`lsof /dev/gpiochip*`；检查设备树/overlay 是否启用冲突外设；关闭占用进程；修改 dts 释放引脚；边界条件/易错：同一物理引脚只能一个功能；GPIO 与 I2C/SPI/UART/PWM 复用不能同时启用；若修复无效，回到供电、时钟、共地与接线四项复测。
7. **交叉编译/运行报 Exec format error / GLIBC 不匹配**：可能原因：架构不匹配（arm64 vs armhf vs riscv64）/libc 版本不兼容/动态库缺失；排查与修复：`uname -m`/`file` 确认目标架构；使用对应交叉编译器（aarch64/armhf/riscv64）；在目标或匹配 sysroot/容器中编译/链接；静态链接或用较旧 GLIBC 构建；边界/易误判：树莓派 64-bit 系统需 aarch64；32-bit 需 armhf；Python 扩展/C++ 库需在目标环境验证。
8. **minicom: cannot open /dev/ttyS0: Permission denied / Device or resource busy** — 触发条件：权限/控制台占用/getty 占用/设备名错/驱动未加载；处理步骤：加入 dialout 组重新登录；移除 console=serial0/ttyS0 启动参数并重启（释放串口）；停用 serial-getty@ttyS0；确认 /dev/ttyAMA0 vs ttyS0 vs ttyUSB0；注意：树莓派默认串口用于 console；启用 UART 需 `enable_uart=1` 并释放 console 才能给应用；3.3V TTL；先保留原始日志/错误码再修改。
9. **vcgencmd: command not found / get_throttled 显示欠压**：原因非树莓派系统无 vcgencmd / 供电不足/线缆压降/过热；修复仅 Pi 可用 vcgencmd；`get_throttled` 非 0 查 bit 含义（欠压/过热/降频）；更换 5V/3A+（Pi 5 5V/5A 或 PD）电源与短线；改善散热；读 thermal sysfs；边界条件/易错：树莓派 4/5 对电源要求高；普通手机充电线/小电流适配器会导致掉 USB/重启/降频；其他板卡用 thermal sysfs/厂商工具；若修复无效，回到供电、时钟、共地与接线四项复测。
10. **i2c transfer failed: Remote I/O error (EIO) / NACK**：可能原因：地址错/接线松动/上拉缺失/供电/电平/从机忙/时钟拉伸不支持；排查与修复：确认地址 7-bit 与命令；检查 SDA/SCL/GND/VCC；上拉 4.7kΩ 到 3.3V；示波器看/逻辑分析仪；降速 100kHz；确认从机支持该速率与时钟拉伸；边界/易误判：5V 从机与 3.3V 主控电平不匹配/上拉到 5V 可能异常；长杜邦线/面包板接触不良常见。
11. **i2cdetect 显示大量 UU / 扫描变慢或总线挂死** — 触发条件：地址被内核驱动占用（UU）/总线电容过大/某从机拉死 SDA/上拉缺失/时钟拉伸；处理步骤：看 dmesg 驱动占用；用逻辑分析仪查 SDA/SCL；断开怀疑从机；降低速率/上拉；恢复总线发 9 时钟；只扫描需要的地址；注意：UU 表示地址已被内核驱动使用，不是坏设备；有些设备/地址扫描会影响系统（如 PMIC/EEPROM）；先保留原始日志/错误码再修改。
12. **Unable to open /dev/spidev0.0: No such file or directory**：原因 SPI 未启用/设备树 overlay 未加载/CS 未配置/内核模块缺失；修复树莓派在 config.txt 加 `dtparam=spi=on` 并重启；其他板卡确认设备树 spidev/status；`dmesg | grep spi`；查看 `/dev/spidev*`；确认 spidev 驱动编译；边界条件/易错：Pi 5 SPI 由 RP1 管理，overlay 名称/参数可能不同；多 CS 需 spi0-1cs/2cs 等 overlay；若修复无效，回到供电、时钟、共地与接线四项复测。

## 对照表

| 错误码/现象 | 可能原因 | 排查与修复 | 边界/易误判 |
| --- | --- | --- | --- |
| Permission denied: /dev/i2c-1 / dev/gpiochip0 / dev/spidev0.0 | 用户不在相应组/无 udev 规则/以非 root 运行 | 'sudo usermod -aG i2c,spi,gpio,dialout \$USER' 后重新登录；或写 udev 规则；检查设备权限 'ls -l'；不要在脚本中长期 sudo | 组成员变更需重新登录/reboot 才生效；不同发行版组名/udev 策略可能不同 |
| can0: error -ENODEV / ip link set can0 报错 | CAN 控制器驱动未加载/overlay 未配置/SPI CAN HAT 未识别/内核模块缺失 | 确认设备树 overlay（如 mcp2515-can0）与中断/振荡器频率；'dmesg \| grep -i can/mcp2515'；'lsmod' 查驱动；加载模块；检查 SPI 接线/供电；核对总线设备 | MCP2515 需要正确晶振频率配置（8/16MHz），overlay 参数错会 probe 失败；CAN 收发器供电 |
| 内核模块 insmod 报 invalid module format / vermagic | 模块针对的内核版本与运行内核不一致/配置/SMP/预抢占签名差异/安全启动 | 使用目标机 '/lib/modules/\$(uname -r)/build' 头文件重新编译；核对 'uname -r' 与 Makefile；确保 ARCH/CROSS_COMPILE 正确；检查内核配置签名/模块签名要求 | 升级内核后必须重编外部模块；容器/chroot 内核与宿主不同；'modinfo' 查看 vermagic |
| i2cdetect: command not found / gpioinfo: command not found | 未安装 i2c-tools/libgpiod 工具包 | 'sudo apt install i2c-tools gpiod'（或系统对应包）；'gpiodetect'/'gpioinfo' 版本确认；使用 Python 库时也要安装依赖 | Debian/Ubuntu 包名 gpiod 含 v1/v2 工具，'gpioset --version' 确认语法；Yocto/Buildroot 可能精简 |
| 串口乱码/无输出 | 波特率/RX-TX 交叉/GND/电平（3.3V vs 5V/RS232）/console | 确认波特率 115200/9600；TX↔RX 交叉且共地；USB-TTL 电平 3.3V；检查是否为 console 输出；示波器看 TX 波形；不要接 RS232 ±12V | USB-TTL 的 VCC 不要直接给目标板供电导致倒灌；地线未接是常见原因 |
| Device or resource busy (GPIO/pinmux) | 引脚已被内核驱动/其他进程/overlay 占用，或 pinctrl 复用给外设 | 'gpioinfo' 看 line used-by；'lsof /dev/gpiochip*'；检查设备树/overlay 是否启用冲突外设；关闭占用进程；修改 dts 释放引脚 | 同一物理引脚只能一个功能；GPIO 与 I2C/SPI/UART/PWM 复用不能同时启用 |

## 命令 / 代码片段

```bash
# 全志 H3/H6/A64/D1 引脚与总线排查片段
gpiodetect
gpioinfo | head -40
i2cdetect -y 1 2>/dev/null || true
ls /dev/spidev* /dev/i2c-* 2>/dev/null || true
cat /proc/device-tree/model 2>/dev/null || true
# 备注：Permission denied: /dev/i2c-1 / /d…；修改 /boot/firmware/config.txt 或设备树 overlay 后需重启
```

## 使用与核验建议

本表用于全志 H3/H6/A64/D1 的「Permission denied: /dev/i2c-1 / d…」核对：先确认供电/共地与 Allwinner D1 的默认引脚状态，再按 12 个要点逐项打勾；每改一项只引入一个变量并记录测量结果。

## 易错点与边界条件

- 易误判：组成员变更需重新登录/reboot 才生效；不同发行版组名/udev 策略可能不同。
- 边界条件：确认设备树 overlay（如 mcp2515-can0）与中断/振荡器频率；`dmesg | grep -i can/mcp2515`；`lsmod` 查驱动；加载模块；检查 SPI 接线/供电；核对总线设备。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以全志 H3/H6/A64/D1 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从全志 H3/H6/A64/D1 迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 时：先核对目标平台 Pin Definitions/设备树中与「Permission denied: /dev/i2c-1 / d…」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「Permission denied: /dev/i2c-1 / d…」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

## 来源与口径

- Allwinner H3/H6/A64 User Manual & Datasheet（GPIO / pinctrl / CCU）
- Allwinner D1 User Manual（RISC-V，GPIO / pinctrl / 外设）
- Linux kernel sunxi-pinctrl & Allwinner devicetree bindings
- 全志 H3/H6/A64/D1 官方 Errata / Troubleshooting 与工具错误码文档（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：错误码 / r01-allwinner-error-002](./r01-allwinner-error-002.md)

---

**上一篇**：[全志 H3/H6/A64/D1 错误码速查表：内核模块 insmod 报 invalid mod](./r01-allwinner-error-009.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[全志 H3/H6/A64/D1 错误码速查表：i2cdetect 显示大量 UU / 扫描变慢或](./r01-allwinner-error-011.md)
