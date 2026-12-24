---
title: "全志 H3/H6/A64/D1 错误码速查表：内核模块 insmod 报 invalid module forma…（MangoPi MQ-R (D1)）"
description: "全志 H3/H6/A64/D1 错误码速查表：内核模块 insmod 报 invalid module forma…；适用 MangoPi MQ-R (D1) 与 Armbian / Debian / Tina Linux (D1) / OpenWrt；libgpiod v2.x；sunxi-fel。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/错误码"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "错误码"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "全志 H3/H6/A64/D1 / MangoPi MQ-R (D1) / Armbian / Debian / Tina Linux (D1) / OpenWrt；libgpiod v2.x；sunxi-fel"
sources:
  - "Allwinner H3/H6/A64 User Manual & Datasheet（GPIO / pinctrl / CCU）"
  - "Allwinner D1 User Manual（RISC-V，GPIO / pinctrl / 外设）"
  - "Linux kernel sunxi-pinctrl & Allwinner devicetree bindings"
  - "全志 H3/H6/A64/D1 官方 Errata / Troubleshooting 与工具错误码文档（2026-12 核验）"
---

# 全志 H3/H6/A64/D1 错误码速查表：内核模块 insmod 报 invalid module forma…（MangoPi MQ-R (D1)）

> **适用型号/版本**：全志 H3/H6/A64/D1（代表型号：MangoPi MQ-R (D1)）｜ **SDK/工具链**：Armbian / Debian / Tina Linux (D1) / OpenWrt；libgpiod v2.x；sunxi-fel ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：MangoPi MQ-R (D1)（全志 H3/H6/A64/D1）
- 芯片/内核：Cortex-A7 (H3/A64) / A53 (H6) / RISC-V XuanTie C906 (D1)
- 存储/SDK 版本：512 MB–4 GB DDR3/LPDDR3；microSD / eMMC / SPI NOR 启动；Armbian / Debian / Tina Linux (D1) / OpenWrt；libgpiod v2.x；sunxi-fel
- 文档版本：Allwinner H3/H6/A64 User Manual & Datasheet（GPIO / pinctrl / CCU）
- 表型/平台组：错误码（linux-sbc）
- 核验日期：2026-12-16

## 12 个核心要点

1. **内核模块 insmod 报 invalid module format / vermagic**：可能原因：模块针对的内核版本与运行内核不一致/配置/SMP/预抢占签名差异/安全启动；排查与修复：使用目标机 `/lib/modules/$(uname -r)/build` 头文件重新编译；核对 `uname -r` 与 Makefile；确保 ARCH/CROSS_COMPILE 正确；检查内核配置签名/模块签名要求；边界/易误判：升级内核后必须重编外部模块；容器/chroot 内核与宿主不同；`modinfo` 查看 vermagic。
2. **i2cdetect: command not found / gpioinfo: command not found** — 触发条件：未安装 i2c-tools/libgpiod 工具包；处理步骤：`sudo apt install i2c-tools gpiod`（或系统对应包）；`gpiodetect`/`gpioinfo` 版本确认；使用 Python 库时也要安装依赖；注意：Debian/Ubuntu 包名 gpiod 含 v1/v2 工具，`gpioset --version` 确认语法；Yocto/Buildroot 可能精简；先保留原始日志/错误码再修改。
3. **Device or resource busy (GPIO/pinmux)**：原因引脚已被内核驱动/其他进程/overlay 占用，或 pinctrl 复用给外设；修复 `gpioinfo` 看 line used-by；`lsof /dev/gpiochip*`；检查设备树/overlay 是否启用冲突外设；关闭占用进程；修改 dts 释放引脚；边界条件/易错：同一物理引脚只能一个功能；GPIO 与 I2C/SPI/UART/PWM 复用不能同时启用；若修复无效，回到供电、时钟、共地与接线四项复测。
4. **Kernel panic - not syncing / 启动卡住**：可能原因：内核/设备树/initramfs/引导配置不匹配或镜像损坏；排查与修复：接串口 console 看完整启动日志（早期 console=ttyS0/ttyAMA0）；确认内核与 dtb 成对；检查 cmdline/rootfs UUID；恢复备份镜像/重新烧录；换 SD/eMMC；边界/易误判：刷错架构（arm64/armhf/riscv）或不匹配的 dtb 会启动失败；串口是救砖关键。
5. **Unable to open /dev/spidev0.0: No such file or directory** — 触发条件：SPI 未启用/设备树 overlay 未加载/CS 未配置/内核模块缺失；处理步骤：树莓派在 config.txt 加 `dtparam=spi=on` 并重启；其他板卡确认设备树 spidev/status；`dmesg | grep spi`；查看 `/dev/spidev*`；确认 spidev 驱动编译；注意：Pi 5 SPI 由 RP1 管理，overlay 名称/参数可能不同；多 CS 需 spi0-1cs/2cs 等 overlay；先保留原始日志/错误码再修改。
6. **串口乱码/无输出**：原因波特率/RX-TX 交叉/GND/电平（3.3V vs 5V/RS232）/console；修复确认波特率 115200/9600；TX↔RX 交叉且共地；USB-TTL 电平 3.3V；检查是否为 console 输出；示波器看 TX 波形；不要接 RS232 ±12V；边界条件/易错：USB-TTL 的 VCC 不要直接给目标板供电导致倒灌；地线未接是常见原因；若修复无效，回到供电、时钟、共地与接线四项复测。
7. **rkdeveloptool / sunxi-fel 检测不到设备**：可能原因：未进入 Maskrom/FEL 模式/USB 驱动/权限/线缆/OTG 口；排查与修复：按板卡说明进入 Maskrom（按键+上电）或 FEL；换 USB 数据线/OTG 口；Linux udev 权限/驱动；`lsusb` 查设备；D1/全志工具不同；核对板卡烧录文档；边界/易误判：RK 板卡 Maskrom 按键位置/上电时序不同；Loader/镜像必须匹配板卡 DDR/存储；FEL 模式与正常启动不同。
8. **dtc: command not found / dtoverlay: Error applying overlay** — 触发条件：未安装 device-tree-compiler/overlay 名称路径错误/内核版本不匹配/参数错误；处理步骤：安装 `device-tree-compiler`；`dtoverlay -h <name>` 查参数；确认 `/boot/firmware/overlays` 存在对应 dtbo；检查 config.txt 语法；升级系统/固件；dmesg 看错误；注意：Pi 4/Pi 5/旧系统 config 路径差异（/boot vs /boot/firmware）；overlay 与内核版本绑定；先保留原始日志/错误码再修改。
9. **gpioset: error: gpiochip 'gpiochip0' not found / line busy**：原因 chip 名随内核/板卡变化（如 Pi 5 的 RP1）/引脚被驱动占用/权限；修复 `gpiodetect` 查实际 chip 名；`gpioinfo` 查 line 名称与占用；释放冲突 overlay/驱动；换 GPIO；检查设备树 pinctrl 是否把引脚给了其他外设；边界条件/易错：不要跨板硬编码 gpiochip0/17；Pi 5 等新平台芯片命名/编号不同；设备树占用先释放；若修复无效，回到供电、时钟、共地与接线四项复测。
10. **Permission denied: /dev/i2c-1 / dev/gpiochip0 / dev/spidev0.0**：可能原因：用户不在相应组/无 udev 规则/以非 root 运行；排查与修复：`sudo usermod -aG i2c,spi,gpio,dialout $USER` 后重新登录；或写 udev 规则；检查设备权限 `ls -l`；不要在脚本中长期 sudo；边界/易误判：组成员变更需重新登录/reboot 才生效；不同发行版组名/udev 策略可能不同。
11. **gpioset/gpioget: unknown option / invalid argument** — 触发条件：libgpiod v1 与 v2 命令行语法不同（-c/--chip、line=value 等）；处理步骤：`gpioset --version`/`gpioinfo --version` 确认版本；v2 使用新语法/上下文；参考 `--help`；脚本兼容两种版本或固定依赖；注意：Debian 12 与 Ubuntu 24 的 libgpiod 版本/工具包可能不同；v2 API 也变化大；先保留原始日志/错误码再修改。
12. **i2c-tools 操作后设备异常/总线卡死**：原因从机不支持该操作/寄存器写错/地址冲突/上拉/热插拔/速率过高；修复断电重启/隔离从机；用逻辑分析仪检查波形与 ACK；核对芯片手册寄存器/时序；降低速率；避免带电插拔；恢复总线后重新扫描；边界条件/易错：某些传感器写配置寄存器会改变地址/进入 bootloader；EEPROM 页写边界/写周期需等待；若修复无效，回到供电、时钟、共地与接线四项复测。

## 对照表

| 错误码/现象 | 可能原因 | 排查与修复 | 边界/易误判 |
| --- | --- | --- | --- |
| 内核模块 insmod 报 invalid module format / vermagic | 模块针对的内核版本与运行内核不一致/配置/SMP/预抢占签名差异/安全启动 | 使用目标机 '/lib/modules/\$(uname -r)/build' 头文件重新编译；核对 'uname -r' 与 Makefile；确保 ARCH/CROSS_COMPILE 正确；检查内核配置签名/模块签名要求 | 升级内核后必须重编外部模块；容器/chroot 内核与宿主不同；'modinfo' 查看 vermagic |
| i2cdetect: command not found / gpioinfo: command not found | 未安装 i2c-tools/libgpiod 工具包 | 'sudo apt install i2c-tools gpiod'（或系统对应包）；'gpiodetect'/'gpioinfo' 版本确认；使用 Python 库时也要安装依赖 | Debian/Ubuntu 包名 gpiod 含 v1/v2 工具，'gpioset --version' 确认语法；Yocto/Buildroot 可能精简 |
| Device or resource busy (GPIO/pinmux) | 引脚已被内核驱动/其他进程/overlay 占用，或 pinctrl 复用给外设 | 'gpioinfo' 看 line used-by；'lsof /dev/gpiochip*'；检查设备树/overlay 是否启用冲突外设；关闭占用进程；修改 dts 释放引脚 | 同一物理引脚只能一个功能；GPIO 与 I2C/SPI/UART/PWM 复用不能同时启用 |
| Kernel panic - not syncing / 启动卡住 | 内核/设备树/initramfs/引导配置不匹配或镜像损坏 | 接串口 console 看完整启动日志（早期 console=ttyS0/ttyAMA0）；确认内核与 dtb 成对；检查 cmdline/rootfs UUID；恢复备份镜像/重新烧录；换 SD/eMMC | 刷错架构（arm64/armhf/riscv）或不匹配的 dtb 会启动失败；串口是救砖关键 |
| Unable to open /dev/spidev0.0: No such file or directory | SPI 未启用/设备树 overlay 未加载/CS 未配置/内核模块缺失 | 树莓派在 config.txt 加 'dtparam=spi=on' 并重启；其他板卡确认设备树 spidev/status；'dmesg \| grep spi'；查看 '/dev/spidev*'；确认 spidev 驱动编译 | Pi 5 SPI 由 RP1 管理，overlay 名称/参数可能不同；多 CS 需 spi0-1cs/2cs 等 overlay |
| 串口乱码/无输出 | 波特率/RX-TX 交叉/GND/电平（3.3V vs 5V/RS232）/console | 确认波特率 115200/9600；TX↔RX 交叉且共地；USB-TTL 电平 3.3V；检查是否为 console 输出；示波器看 TX 波形；不要接 RS232 ±12V | USB-TTL 的 VCC 不要直接给目标板供电导致倒灌；地线未接是常见原因 |

## 命令 / 代码片段

```bash
# 全志 H3/H6/A64/D1 引脚与总线排查片段
gpiodetect
gpioinfo | head -40
i2cdetect -y 1 2>/dev/null || true
ls /dev/spidev* /dev/i2c-* 2>/dev/null || true
cat /proc/device-tree/model 2>/dev/null || true
# 备注：内核模块 insmod 报 invalid module forma…；修改 /boot/firmware/config.txt 或设备树 overlay 后需重启
```

## 使用与核验建议

把本表与相邻的引脚映射/外设/错误码表配合使用：全志 H3/H6/A64/D1 的「内核模块 insmod 报 invalid module forma…」往往牵涉时钟、复用与电平三处约束，MangoPi MQ-R (D1) 上板前请逐项核对并保存测量截图/日志摘要。

## 易错点与边界条件

- 易误判：升级内核后必须重编外部模块；容器/chroot 内核与宿主不同；`modinfo` 查看 vermagic。
- 边界条件：`sudo apt install i2c-tools gpiod`（或系统对应包）；`gpiodetect`/`gpioinfo` 版本确认；使用 Python 库时也要安装依赖。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以全志 H3/H6/A64/D1 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 RK3568/RK3566/RK3588 迁到全志 H3/H6/A64/D1 时：先核对目标平台 Pin Definitions/设备树中与「内核模块 insmod 报 invalid module forma…」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「内核模块 insmod 报 invalid module forma…」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：错误码 / r01-allwinner-error-011](./r01-allwinner-error-011.md)

---

**上一篇**：[全志 H3/H6/A64/D1 错误码速查表：Permission denied: /dev/i](./r01-allwinner-error-008.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[全志 H3/H6/A64/D1 错误码速查表：Permission denied: /dev/i](./r01-allwinner-error-010.md)
