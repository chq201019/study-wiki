---
title: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 错误码速查表：rkdeveloptool / sunxi-fel 检测不到设备（NanoPi R5S）"
description: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 错误码速查表：rkdeveloptool / sunxi-fel 检测不到设备；适用 NanoPi R5S 与 Debian / Ubuntu / Armbian / JetPack 6.x；libgpiod v2.x；config-pin / Jetson.GPIO。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/错误码"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "错误码"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson / NanoPi R5S / Debian / Ubuntu / Armbian / JetPack 6.x；libgpiod v2.x；config-pin / Jetson.GPIO"
sources:
  - "BeagleBone Black System Reference Manual Rev C（P8/P9 header & pinmux）"
  - "NVIDIA Jetson Linux Developer Guide & Jetson Orin Nano Carrier Board Spec（2026-12 核验）"
  - "LicheeRV Dock / NanoPi / Orange Pi Hardware Documentation（2026-12 核验）"
  - "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 官方 Errata / Troubleshooting 与工具错误码文档（2026-12 核验）"
---

# BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 错误码速查表：rkdeveloptool / sunxi-fel 检测不到设备（NanoPi R5S）

> **适用型号/版本**：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson（代表型号：NanoPi R5S）｜ **SDK/工具链**：Debian / Ubuntu / Armbian / JetPack 6.x；libgpiod v2.x；config-pin / Jetson.GPIO ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：NanoPi R5S（BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson）
- 芯片/内核：Cortex-A7/A53/A55/A76/A78 + RISC-V（按板卡）
- 存储/SDK 版本：512 MB–16 GB LPDDR/DDR；microSD / eMMC / NVMe 启动；Debian / Ubuntu / Armbian / JetPack 6.x；libgpiod v2.x；config-pin / Jetson.GPIO
- 文档版本：BeagleBone Black System Reference Manual Rev C（P8/P9 header & pinmux）
- 表型/平台组：错误码（linux-sbc）
- 核验日期：2026-12-16

## 12 个核心要点

1. **rkdeveloptool / sunxi-fel 检测不到设备**：可能原因：未进入 Maskrom/FEL 模式/USB 驱动/权限/线缆/OTG 口；排查与修复：按板卡说明进入 Maskrom（按键+上电）或 FEL；换 USB 数据线/OTG 口；Linux udev 权限/驱动；`lsusb` 查设备；D1/全志工具不同；核对板卡烧录文档；边界/易误判：RK 板卡 Maskrom 按键位置/上电时序不同；Loader/镜像必须匹配板卡 DDR/存储；FEL 模式与正常启动不同。
2. **vcgencmd: command not found / get_throttled 显示欠压** — 触发条件：非树莓派系统无 vcgencmd / 供电不足/线缆压降/过热；处理步骤：仅 Pi 可用 vcgencmd；`get_throttled` 非 0 查 bit 含义（欠压/过热/降频）；更换 5V/3A+（Pi 5 5V/5A 或 PD）电源与短线；改善散热；读 thermal sysfs；注意：树莓派 4/5 对电源要求高；普通手机充电线/小电流适配器会导致掉 USB/重启/降频；其他板卡用 thermal sysfs/厂商工具；先保留原始日志/错误码再修改。
3. **Kernel panic - not syncing / 启动卡住**：原因内核/设备树/initramfs/引导配置不匹配或镜像损坏；修复接串口 console 看完整启动日志（早期 console=ttyS0/ttyAMA0）；确认内核与 dtb 成对；检查 cmdline/rootfs UUID；恢复备份镜像/重新烧录；换 SD/eMMC；边界条件/易错：刷错架构（arm64/armhf/riscv）或不匹配的 dtb 会启动失败；串口是救砖关键；若修复无效，回到供电、时钟、共地与接线四项复测。
4. **gpioset: error: gpiochip 'gpiochip0' not found / line busy**：可能原因：chip 名随内核/板卡变化（如 Pi 5 的 RP1）/引脚被驱动占用/权限；排查与修复：`gpiodetect` 查实际 chip 名；`gpioinfo` 查 line 名称与占用；释放冲突 overlay/驱动；换 GPIO；检查设备树 pinctrl 是否把引脚给了其他外设；边界/易误判：不要跨板硬编码 gpiochip0/17；Pi 5 等新平台芯片命名/编号不同；设备树占用先释放。
5. **BeagleBone config-pin 报错/引脚不可用** — 触发条件：universal-io 未安装/引脚被 capemgr/设备树占用/HDMI 冲突；处理步骤：安装 beaglebone-universal-io；查看 `config-pin -q`/`config-pin -l`；禁用冲突 overlay/HDMI（nopending）；重启后查 dmesg；注意：BBB 部分引脚默认用于 HDMI/eMMC/ADC；P8/P9 排针复用需按 SRM 核对；先保留原始日志/错误码再修改。
6. **ADC/IIO 读数为 0 或设备不存在**：原因 ADC 驱动/overlay 未启用/通道 pinmux 未设/输入超量程/参考电压/fixed 分压；修复查看 `/sys/bus/iio/devices`；`iio_info`；确认 dts adc 节点 status=okay 与 pinctrl；BBB AIN 输入 ≤1.8V；外接 ADC（ADS1115）走 I2C；检查分压/接线；边界条件/易错：BBB ADC 1.8V 上限，接 3.3V 传感器需分压；很多 SoC 内置 ADC 只用于按键/电压监测范围受限；若修复无效，回到供电、时钟、共地与接线四项复测。
7. **内核模块 insmod 报 invalid module format / vermagic**：可能原因：模块针对的内核版本与运行内核不一致/配置/SMP/预抢占签名差异/安全启动；排查与修复：使用目标机 `/lib/modules/$(uname -r)/build` 头文件重新编译；核对 `uname -r` 与 Makefile；确保 ARCH/CROSS_COMPILE 正确；检查内核配置签名/模块签名要求；边界/易误判：升级内核后必须重编外部模块；容器/chroot 内核与宿主不同；`modinfo` 查看 vermagic。
8. **Unable to open /dev/spidev0.0: No such file or directory** — 触发条件：SPI 未启用/设备树 overlay 未加载/CS 未配置/内核模块缺失；处理步骤：树莓派在 config.txt 加 `dtparam=spi=on` 并重启；其他板卡确认设备树 spidev/status；`dmesg | grep spi`；查看 `/dev/spidev*`；确认 spidev 驱动编译；注意：Pi 5 SPI 由 RP1 管理，overlay 名称/参数可能不同；多 CS 需 spi0-1cs/2cs 等 overlay；先保留原始日志/错误码再修改。
9. **minicom: cannot open /dev/ttyS0: Permission denied / Device or resource busy**：原因权限/控制台占用/getty 占用/设备名错/驱动未加载；修复加入 dialout 组重新登录；移除 console=serial0/ttyS0 启动参数并重启（释放串口）；停用 serial-getty@ttyS0；确认 /dev/ttyAMA0 vs ttyS0 vs ttyUSB0；边界条件/易错：树莓派默认串口用于 console；启用 UART 需 `enable_uart=1` 并释放 console 才能给应用；3.3V TTL；若修复无效，回到供电、时钟、共地与接线四项复测。
10. **设备树修改后外设仍不可用 / 引脚未复用**：可能原因：实际加载的 dtb 不对/overlay 未生效/status=disabled/驱动缺失/pinctrl 冲突；排查与修复：确认 `/proc/device-tree/model` 与启动配置；`dmesg | grep pinctrl/overlay`；查看 `/sys/kernel/debug/pinctrl` 与 `gpioinfo`；核对 dts pinctrl 节点；重新编译 dtb 并部署到正确分区；边界/易误判：Rockchip/Allwinner 启动配置在 extlinux.conf/uEnv/SPL，改错 dtb 不生效；overlay 路径/名称必须匹配。
11. **SPI 传输返回 -1 / 数据全 0xFF 或全 0** — 触发条件：模式/速率/CS/引脚复用/回环/电平/电源；处理步骤：确认 CPOL/CPHA/位宽与 max_speed_hz；CS 拉低有效并上拉；降低速率；短接 MOSI-MISO 回环测试；检查 3.3V 电平与从机供电；逻辑分析仪抓波形；注意：Linux spidev 默认 max_speed_hz 可能很高；部分从机不支持高速；CS 数量配置错会导致无片选；先保留原始日志/错误码再修改。
12. **dtc: command not found / dtoverlay: Error applying overlay**：原因未安装 device-tree-compiler/overlay 名称路径错误/内核版本不匹配/参数错误；修复安装 `device-tree-compiler`；`dtoverlay -h <name>` 查参数；确认 `/boot/firmware/overlays` 存在对应 dtbo；检查 config.txt 语法；升级系统/固件；dmesg 看错误；边界条件/易错：Pi 4/Pi 5/旧系统 config 路径差异（/boot vs /boot/firmware）；overlay 与内核版本绑定；若修复无效，回到供电、时钟、共地与接线四项复测。

## 对照表

| 错误码/现象 | 可能原因 | 排查与修复 | 边界/易误判 |
| --- | --- | --- | --- |
| rkdeveloptool / sunxi-fel 检测不到设备 | 未进入 Maskrom/FEL 模式/USB 驱动/权限/线缆/OTG 口 | 按板卡说明进入 Maskrom（按键+上电）或 FEL；换 USB 数据线/OTG 口；Linux udev 权限/驱动；'lsusb' 查设备；D1/全志工具不同；核对板卡烧录文档 | RK 板卡 Maskrom 按键位置/上电时序不同；Loader/镜像必须匹配板卡 DDR/存储；FEL 模式与正常启动不同 |
| vcgencmd: command not found / get_throttled 显示欠压 | 非树莓派系统无 vcgencmd / 供电不足/线缆压降/过热 | 仅 Pi 可用 vcgencmd；'get_throttled' 非 0 查 bit 含义（欠压/过热/降频）；更换 5V/3A+（Pi 5 5V/5A 或 PD）电源与短线；改善散热；读 thermal sysfs | 树莓派 4/5 对电源要求高；普通手机充电线/小电流适配器会导致掉 USB/重启/降频；其他板卡用 thermal sysfs/厂商工具 |
| Kernel panic - not syncing / 启动卡住 | 内核/设备树/initramfs/引导配置不匹配或镜像损坏 | 接串口 console 看完整启动日志（早期 console=ttyS0/ttyAMA0）；确认内核与 dtb 成对；检查 cmdline/rootfs UUID；恢复备份镜像/重新烧录；换 SD/eMMC | 刷错架构（arm64/armhf/riscv）或不匹配的 dtb 会启动失败；串口是救砖关键 |
| gpioset: error: gpiochip 'gpiochip0' not found / line busy | chip 名随内核/板卡变化（如 Pi 5 的 RP1）/引脚被驱动占用/权限 | 'gpiodetect' 查实际 chip 名；'gpioinfo' 查 line 名称与占用；释放冲突 overlay/驱动；换 GPIO；检查设备树 pinctrl 是否把引脚给了其他外设 | 不要跨板硬编码 gpiochip0/17；Pi 5 等新平台芯片命名/编号不同；设备树占用先释放 |
| BeagleBone config-pin 报错/引脚不可用 | universal-io 未安装/引脚被 capemgr/设备树占用/HDMI 冲突 | 安装 beaglebone-universal-io；查看 'config-pin -q'/'config-pin -l'；禁用冲突 overlay/HDMI（nopending）；重启后查 dmesg | BBB 部分引脚默认用于 HDMI/eMMC/ADC；P8/P9 排针复用需按 SRM 核对 |
| ADC/IIO 读数为 0 或设备不存在 | ADC 驱动/overlay 未启用/通道 pinmux 未设/输入超量程/参考电压/fixed 分压 | 查看 '/sys/bus/iio/devices'；'iio_info'；确认 dts adc 节点 status=okay 与 pinctrl；BBB AIN 输入 ≤1.8V；外接 ADC（ADS1115）走 I2C；检查分压/接线 | BBB ADC 1.8V 上限，接 3.3V 传感器需分压；很多 SoC 内置 ADC 只用于按键/电压监测范围受限 |

## 命令 / 代码片段

```bash
# BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 引脚与总线排查片段
gpiodetect
gpioinfo | head -40
i2cdetect -y 1 2>/dev/null || true
ls /dev/spidev* /dev/i2c-* 2>/dev/null || true
cat /proc/device-tree/model 2>/dev/null || true
# 备注：rkdeveloptool / sunxi-fel 检测不到设备；修改 /boot/firmware/config.txt 或设备树 overlay 后需重启
```

## 使用与核验建议

把本表当作 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 的「rkdeveloptool / sunxi-fel 检测不到设备」检查单：硬件上先查 NanoPi R5S 的引脚复用/电平与去耦，软件上再核对时钟、初始化顺序与错误处理，最后用逻辑分析仪或示波器复测。

## 易错点与边界条件

- 易误判：RK 板卡 Maskrom 按键位置/上电时序不同；Loader/镜像必须匹配板卡 DDR/存储；FEL 模式与正常启动不同。
- 边界条件：仅 Pi 可用 vcgencmd；`get_throttled` 非 0 查 bit 含义（欠压/过热/降频）；更换 5V/3A+（Pi 5 5V/5A 或 PD）电源与短线；改善散热；读 thermal sysfs。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从树莓派 3/4/5/Zero 迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 时：先核对目标平台 Pin Definitions/设备树中与「rkdeveloptool / sunxi-fel 检测不到设备」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「rkdeveloptool / sunxi-fel 检测不到设备」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：错误码 / r01-other-sbc-error-004](./r01-other-sbc-error-004.md)

---

**上一篇**：[BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 错误码速查](./r01-other-sbc-error-007.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 错误码速查](./r01-other-sbc-error-009.md)
