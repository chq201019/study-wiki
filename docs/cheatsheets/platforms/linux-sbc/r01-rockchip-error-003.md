---
title: "RK3568/RK3566/RK3588 错误码速查表：i2cdetect: command not found / gpi…（Rock 5B (RK3588)）"
description: "RK3568/RK3566/RK3588 错误码速查表：i2cdetect: command not found / gpi…；适用 Rock 5B (RK3588) 与 Debian 11/12 / Armbian / Rockchip Linux 5.10/6.1；libgpiod v2.x；rkdeveloptool。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/错误码"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "错误码"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "RK3568/RK3566/RK3588 / Rock 5B (RK3588) / Debian 11/12 / Armbian / Rockchip Linux 5.10/6.1；libgpiod v2.x；rkdeveloptool"
sources:
  - "Rockchip RK3568 Technical Reference Manual Part1/Part2（GPIO / IOMUX / PMU / 外设）"
  - "Rockchip RK3588 Technical Reference Manual（2026-12 核验版）"
  - "Rockchip Linux SDK Documentation: pinctrl, dts, rkdeveloptool"
  - "RK3568/RK3566/RK3588 官方 Errata / Troubleshooting 与工具错误码文档（2026-12 核验）"
---

# RK3568/RK3566/RK3588 错误码速查表：i2cdetect: command not found / gpi…（Rock 5B (RK3588)）

> **适用型号/版本**：RK3568/RK3566/RK3588（代表型号：Rock 5B (RK3588)）｜ **SDK/工具链**：Debian 11/12 / Armbian / Rockchip Linux 5.10/6.1；libgpiod v2.x；rkdeveloptool ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：Rock 5B (RK3588)（RK3568/RK3566/RK3588）
- 芯片/内核：RK3568 4×Cortex-A55 2.0GHz；RK3588 4×A76 + 4×A55
- 存储/SDK 版本：2–16 GB LPDDR4/4X；eMMC / SPI NOR / microSD 启动；Debian 11/12 / Armbian / Rockchip Linux 5.10/6.1；libgpiod v2.x；rkdeveloptool
- 文档版本：Rockchip RK3568 Technical Reference Manual Part1/Part2（GPIO / IOMUX / PMU / 外设）
- 表型/平台组：错误码（linux-sbc）
- 核验日期：2026-12-16

## 12 个核心要点

1. **i2cdetect: command not found / gpioinfo: command not found**：可能原因：未安装 i2c-tools/libgpiod 工具包；排查与修复：`sudo apt install i2c-tools gpiod`（或系统对应包）；`gpiodetect`/`gpioinfo` 版本确认；使用 Python 库时也要安装依赖；边界/易误判：Debian/Ubuntu 包名 gpiod 含 v1/v2 工具，`gpioset --version` 确认语法；Yocto/Buildroot 可能精简。
2. **vcgencmd: command not found / get_throttled 显示欠压** — 触发条件：非树莓派系统无 vcgencmd / 供电不足/线缆压降/过热；处理步骤：仅 Pi 可用 vcgencmd；`get_throttled` 非 0 查 bit 含义（欠压/过热/降频）；更换 5V/3A+（Pi 5 5V/5A 或 PD）电源与短线；改善散热；读 thermal sysfs；注意：树莓派 4/5 对电源要求高；普通手机充电线/小电流适配器会导致掉 USB/重启/降频；其他板卡用 thermal sysfs/厂商工具；先保留原始日志/错误码再修改。
3. **i2c transfer failed: Remote I/O error (EIO) / NACK**：原因地址错/接线松动/上拉缺失/供电/电平/从机忙/时钟拉伸不支持；修复确认地址 7-bit 与命令；检查 SDA/SCL/GND/VCC；上拉 4.7kΩ 到 3.3V；示波器看/逻辑分析仪；降速 100kHz；确认从机支持该速率与时钟拉伸；边界条件/易错：5V 从机与 3.3V 主控电平不匹配/上拉到 5V 可能异常；长杜邦线/面包板接触不良常见；若修复无效，回到供电、时钟、共地与接线四项复测。
4. **can0: error -ENODEV / ip link set can0 报错**：可能原因：CAN 控制器驱动未加载/overlay 未配置/SPI CAN HAT 未识别/内核模块缺失；排查与修复：确认设备树 overlay（如 mcp2515-can0）与中断/振荡器频率；`dmesg | grep -i can/mcp2515`；`lsmod` 查驱动；加载模块；检查 SPI 接线/供电；核对总线设备；边界/易误判：MCP2515 需要正确晶振频率配置（8/16MHz），overlay 参数错会 probe 失败；CAN 收发器供电。
5. **内核模块 insmod 报 invalid module format / vermagic** — 触发条件：模块针对的内核版本与运行内核不一致/配置/SMP/预抢占签名差异/安全启动；处理步骤：使用目标机 `/lib/modules/$(uname -r)/build` 头文件重新编译；核对 `uname -r` 与 Makefile；确保 ARCH/CROSS_COMPILE 正确；检查内核配置签名/模块签名要求；注意：升级内核后必须重编外部模块；容器/chroot 内核与宿主不同；`modinfo` 查看 vermagic；先保留原始日志/错误码再修改。
6. **rkdeveloptool 无法进入 Maskrom**：原因 Maskrom 按键/上电时序/USB OTG 口/驱动/权限/Loader；修复确认板卡 Maskrom 进入方式（按键/短路）；换 USB 数据线/OTG 口；Linux udev 权限；`rkdeveloptool ld` 查设备；核对 Loader/镜像与 DDR；边界条件/易错：不同板卡 Recovery/Maskrom 按键不同；Loader 与板卡 DDR/存储必须匹配；刷错可能需短接救砖；若修复无效，回到供电、时钟、共地与接线四项复测。
7. **minicom: cannot open /dev/ttyS0: Permission denied / Device or resource busy**：可能原因：权限/控制台占用/getty 占用/设备名错/驱动未加载；排查与修复：加入 dialout 组重新登录；移除 console=serial0/ttyS0 启动参数并重启（释放串口）；停用 serial-getty@ttyS0；确认 /dev/ttyAMA0 vs ttyS0 vs ttyUSB0；边界/易误判：树莓派默认串口用于 console；启用 UART 需 `enable_uart=1` 并释放 console 才能给应用；3.3V TTL。
8. **系统随机重启/掉盘/USB 设备掉线** — 触发条件：供电不足/电源线压降/过热/存储卡损坏/内核驱动；处理步骤：换足额电源/短线；查 `dmesg` 欠压/过流/thermal；`vcgencmd get_throttled`；换 SD 卡/重新烧录系统；检查 USB 外设总电流；改善散热；注意：外接 USB 硬盘/摄像头/屏幕耗电大；使用带供电 USB HUB；dmesg 是首要诊断点；先保留原始日志/错误码再修改。
9. **交叉编译/运行报 Exec format error / GLIBC 不匹配**：原因架构不匹配（arm64 vs armhf vs riscv64）/libc 版本不兼容/动态库缺失；修复 `uname -m`/`file` 确认目标架构；使用对应交叉编译器（aarch64/armhf/riscv64）；在目标或匹配 sysroot/容器中编译/链接；静态链接或用较旧 GLIBC 构建；边界条件/易错：树莓派 64-bit 系统需 aarch64；32-bit 需 armhf；Python 扩展/C++ 库需在目标环境验证；若修复无效，回到供电、时钟、共地与接线四项复测。
10. **dtc: command not found / dtoverlay: Error applying overlay**：可能原因：未安装 device-tree-compiler/overlay 名称路径错误/内核版本不匹配/参数错误；排查与修复：安装 `device-tree-compiler`；`dtoverlay -h <name>` 查参数；确认 `/boot/firmware/overlays` 存在对应 dtbo；检查 config.txt 语法；升级系统/固件；dmesg 看错误；边界/易误判：Pi 4/Pi 5/旧系统 config 路径差异（/boot vs /boot/firmware）；overlay 与内核版本绑定。
11. **Kernel panic - not syncing / 启动卡住** — 触发条件：内核/设备树/initramfs/引导配置不匹配或镜像损坏；处理步骤：接串口 console 看完整启动日志（早期 console=ttyS0/ttyAMA0）；确认内核与 dtb 成对；检查 cmdline/rootfs UUID；恢复备份镜像/重新烧录；换 SD/eMMC；注意：刷错架构（arm64/armhf/riscv）或不匹配的 dtb 会启动失败；串口是救砖关键；先保留原始日志/错误码再修改。
12. **SD 卡损坏/EXT4-fs error/只读根文件系统**：原因异常断电/劣质卡/供电不足/写入过多卡寿命到；修复备份数据；`fsck`（需卸载/只读）；重新烧录镜像或换卡；使用高质量 endurance SD/SSD/USB 启动；确保电源稳定；避免强制断电；边界条件/易错：树莓派/单板机 SD 卡易损，日志/swap 可关闭或外置；只读根文件系统可提高可靠性；若修复无效，回到供电、时钟、共地与接线四项复测。

## 对照表

| 错误码/现象 | 可能原因 | 排查与修复 | 边界/易误判 |
| --- | --- | --- | --- |
| i2cdetect: command not found / gpioinfo: command not found | 未安装 i2c-tools/libgpiod 工具包 | 'sudo apt install i2c-tools gpiod'（或系统对应包）；'gpiodetect'/'gpioinfo' 版本确认；使用 Python 库时也要安装依赖 | Debian/Ubuntu 包名 gpiod 含 v1/v2 工具，'gpioset --version' 确认语法；Yocto/Buildroot 可能精简 |
| vcgencmd: command not found / get_throttled 显示欠压 | 非树莓派系统无 vcgencmd / 供电不足/线缆压降/过热 | 仅 Pi 可用 vcgencmd；'get_throttled' 非 0 查 bit 含义（欠压/过热/降频）；更换 5V/3A+（Pi 5 5V/5A 或 PD）电源与短线；改善散热；读 thermal sysfs | 树莓派 4/5 对电源要求高；普通手机充电线/小电流适配器会导致掉 USB/重启/降频；其他板卡用 thermal sysfs/厂商工具 |
| i2c transfer failed: Remote I/O error (EIO) / NACK | 地址错/接线松动/上拉缺失/供电/电平/从机忙/时钟拉伸不支持 | 确认地址 7-bit 与命令；检查 SDA/SCL/GND/VCC；上拉 4.7kΩ 到 3.3V；示波器看/逻辑分析仪；降速 100kHz；确认从机支持该速率与时钟拉伸 | 5V 从机与 3.3V 主控电平不匹配/上拉到 5V 可能异常；长杜邦线/面包板接触不良常见 |
| can0: error -ENODEV / ip link set can0 报错 | CAN 控制器驱动未加载/overlay 未配置/SPI CAN HAT 未识别/内核模块缺失 | 确认设备树 overlay（如 mcp2515-can0）与中断/振荡器频率；'dmesg \| grep -i can/mcp2515'；'lsmod' 查驱动；加载模块；检查 SPI 接线/供电；核对总线设备 | MCP2515 需要正确晶振频率配置（8/16MHz），overlay 参数错会 probe 失败；CAN 收发器供电 |
| 内核模块 insmod 报 invalid module format / vermagic | 模块针对的内核版本与运行内核不一致/配置/SMP/预抢占签名差异/安全启动 | 使用目标机 '/lib/modules/\$(uname -r)/build' 头文件重新编译；核对 'uname -r' 与 Makefile；确保 ARCH/CROSS_COMPILE 正确；检查内核配置签名/模块签名要求 | 升级内核后必须重编外部模块；容器/chroot 内核与宿主不同；'modinfo' 查看 vermagic |
| rkdeveloptool 无法进入 Maskrom | Maskrom 按键/上电时序/USB OTG 口/驱动/权限/Loader | 确认板卡 Maskrom 进入方式（按键/短路）；换 USB 数据线/OTG 口；Linux udev 权限；'rkdeveloptool ld' 查设备；核对 Loader/镜像与 DDR | 不同板卡 Recovery/Maskrom 按键不同；Loader 与板卡 DDR/存储必须匹配；刷错可能需短接救砖 |

## 命令 / 代码片段

```bash
# RK3568/RK3566/RK3588 引脚与总线排查片段
gpiodetect
gpioinfo | head -40
i2cdetect -y 1 2>/dev/null || true
ls /dev/spidev* /dev/i2c-* 2>/dev/null || true
cat /proc/device-tree/model 2>/dev/null || true
# 备注：i2cdetect: command not found / gpi…；修改 /boot/firmware/config.txt 或设备树 overlay 后需重启
```

## 使用与核验建议

本表用于 RK3568/RK3566/RK3588 的「i2cdetect: command not found / gpi…」核对：先确认供电/共地与 Rock 5B (RK3588) 的默认引脚状态，再按 12 个要点逐项打勾；每改一项只引入一个变量并记录测量结果。

## 易错点与边界条件

- 易误判：Debian/Ubuntu 包名 gpiod 含 v1/v2 工具，`gpioset --version` 确认语法；Yocto/Buildroot 可能精简。
- 边界条件：仅 Pi 可用 vcgencmd；`get_throttled` 非 0 查 bit 含义（欠压/过热/降频）；更换 5V/3A+（Pi 5 5V/5A 或 PD）电源与短线；改善散热；读 thermal sysfs。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 RK3568/RK3566/RK3588 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 RK3568/RK3566/RK3588 迁到全志 H3/H6/A64/D1 时：先核对目标平台 Pin Definitions/设备树中与「i2cdetect: command not found / gpi…」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「i2cdetect: command not found / gpi…」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：错误码 / r01-rockchip-error-009](./r01-rockchip-error-009.md)

---

**上一篇**：[RK3568/RK3566/RK3588 错误码速查表：dtc: command not fou](./r01-rockchip-error-002.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[RK3568/RK3566/RK3588 错误码速查表：内核模块 insmod 报 invali](./r01-rockchip-error-004.md)
