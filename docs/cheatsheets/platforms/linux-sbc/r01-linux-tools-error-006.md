---
title: "Linux pinmux/设备树/工具错误码速查表：dtc: command not found / dtoverlay…（Raspberry Pi 4B/5）"
description: "Linux pinmux/设备树/工具错误码速查表：dtc: command not found / dtoverlay…；适用 Raspberry Pi 4B/5 与 libgpiod v2.x / gpiozero / i2c-tools / spidev / can-utils / dtc 1.7.x。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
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

# Linux pinmux/设备树/工具错误码速查表：dtc: command not found / dtoverlay…（Raspberry Pi 4B/5）

> **适用型号/版本**：Linux pinmux/设备树/工具（代表型号：Raspberry Pi 4B/5）｜ **SDK/工具链**：libgpiod v2.x / gpiozero / i2c-tools / spidev / can-utils / dtc 1.7.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：Raspberry Pi 4B/5（Linux pinmux/设备树/工具）
- 芯片/内核：ARM64/ARM32/RISC-V Linux 单板机（统一 libgpiod/设备树生态）
- 存储/SDK 版本：1–16 GB RAM；rootfs 在 microSD/eMMC/NVMe；libgpiod v2.x / gpiozero / i2c-tools / spidev / can-utils / dtc 1.7.x
- 文档版本：Linux kernel Documentation: gpio, pinctrl, devicetree, i2c, spi, serial（2026-12 核验）
- 表型/平台组：错误码（linux-sbc）
- 核验日期：2026-12-16

## 12 个核心要点

1. **dtc: command not found / dtoverlay: Error applying overlay**：可能原因：未安装 device-tree-compiler/overlay 名称路径错误/内核版本不匹配/参数错误；排查与修复：安装 `device-tree-compiler`；`dtoverlay -h <name>` 查参数；确认 `/boot/firmware/overlays` 存在对应 dtbo；检查 config.txt 语法；升级系统/固件；dmesg 看错误；边界/易误判：Pi 4/Pi 5/旧系统 config 路径差异（/boot vs /boot/firmware）；overlay 与内核版本绑定。
2. **系统随机重启/掉盘/USB 设备掉线** — 触发条件：供电不足/电源线压降/过热/存储卡损坏/内核驱动；处理步骤：换足额电源/短线；查 `dmesg` 欠压/过流/thermal；`vcgencmd get_throttled`；换 SD 卡/重新烧录系统；检查 USB 外设总电流；改善散热；注意：外接 USB 硬盘/摄像头/屏幕耗电大；使用带供电 USB HUB；dmesg 是首要诊断点；先保留原始日志/错误码再修改。
3. **minicom: cannot open /dev/ttyS0: Permission denied / Device or resource busy**：原因权限/控制台占用/getty 占用/设备名错/驱动未加载；修复加入 dialout 组重新登录；移除 console=serial0/ttyS0 启动参数并重启（释放串口）；停用 serial-getty@ttyS0；确认 /dev/ttyAMA0 vs ttyS0 vs ttyUSB0；边界条件/易错：树莓派默认串口用于 console；启用 UART 需 `enable_uart=1` 并释放 console 才能给应用；3.3V TTL；若修复无效，回到供电、时钟、共地与接线四项复测。
4. **i2c transfer failed: Remote I/O error (EIO) / NACK**：可能原因：地址错/接线松动/上拉缺失/供电/电平/从机忙/时钟拉伸不支持；排查与修复：确认地址 7-bit 与命令；检查 SDA/SCL/GND/VCC；上拉 4.7kΩ 到 3.3V；示波器看/逻辑分析仪；降速 100kHz；确认从机支持该速率与时钟拉伸；边界/易误判：5V 从机与 3.3V 主控电平不匹配/上拉到 5V 可能异常；长杜邦线/面包板接触不良常见。
5. **Kernel panic - not syncing / 启动卡住** — 触发条件：内核/设备树/initramfs/引导配置不匹配或镜像损坏；处理步骤：接串口 console 看完整启动日志（早期 console=ttyS0/ttyAMA0）；确认内核与 dtb 成对；检查 cmdline/rootfs UUID；恢复备份镜像/重新烧录；换 SD/eMMC；注意：刷错架构（arm64/armhf/riscv）或不匹配的 dtb 会启动失败；串口是救砖关键；先保留原始日志/错误码再修改。
6. **can0: error -ENODEV / ip link set can0 报错**：原因 CAN 控制器驱动未加载/overlay 未配置/SPI CAN HAT 未识别/内核模块缺失；修复确认设备树 overlay（如 mcp2515-can0）与中断/振荡器频率；`dmesg | grep -i can/mcp2515`；`lsmod` 查驱动；加载模块；检查 SPI 接线/供电；核对总线设备；边界条件/易错：MCP2515 需要正确晶振频率配置（8/16MHz），overlay 参数错会 probe 失败；CAN 收发器供电；若修复无效，回到供电、时钟、共地与接线四项复测。
7. **I2C/SPI 外设驱动 probe 失败**：可能原因：设备树 clock/reset/中断/供电/pinctrl 缺失或错误/驱动未编入内核；排查与修复：`dmesg | grep -i <driver>` 查 probe 错误；核对 dts 节点 compatible/reg/interrupts/clocks/pinctrl/status；确认驱动=`y`/模块；检查硬件供电与复位脚；边界/易误判：设备树节点虽写但时钟/复位未使能会 probe 失败；厂商内核与主线驱动绑定/属性名可能不同。
8. **gpioset: error: gpiochip 'gpiochip0' not found / line busy** — 触发条件：chip 名随内核/板卡变化（如 Pi 5 的 RP1）/引脚被驱动占用/权限；处理步骤：`gpiodetect` 查实际 chip 名；`gpioinfo` 查 line 名称与占用；释放冲突 overlay/驱动；换 GPIO；检查设备树 pinctrl 是否把引脚给了其他外设；注意：不要跨板硬编码 gpiochip0/17；Pi 5 等新平台芯片命名/编号不同；设备树占用先释放；先保留原始日志/错误码再修改。
9. **交叉编译/运行报 Exec format error / GLIBC 不匹配**：原因架构不匹配（arm64 vs armhf vs riscv64）/libc 版本不兼容/动态库缺失；修复 `uname -m`/`file` 确认目标架构；使用对应交叉编译器（aarch64/armhf/riscv64）；在目标或匹配 sysroot/容器中编译/链接；静态链接或用较旧 GLIBC 构建；边界条件/易错：树莓派 64-bit 系统需 aarch64；32-bit 需 armhf；Python 扩展/C++ 库需在目标环境验证；若修复无效，回到供电、时钟、共地与接线四项复测。
10. **vcgencmd: command not found / get_throttled 显示欠压**：可能原因：非树莓派系统无 vcgencmd / 供电不足/线缆压降/过热；排查与修复：仅 Pi 可用 vcgencmd；`get_throttled` 非 0 查 bit 含义（欠压/过热/降频）；更换 5V/3A+（Pi 5 5V/5A 或 PD）电源与短线；改善散热；读 thermal sysfs；边界/易误判：树莓派 4/5 对电源要求高；普通手机充电线/小电流适配器会导致掉 USB/重启/降频；其他板卡用 thermal sysfs/厂商工具。
11. **设备树修改后外设仍不可用 / 引脚未复用** — 触发条件：实际加载的 dtb 不对/overlay 未生效/status=disabled/驱动缺失/pinctrl 冲突；处理步骤：确认 `/proc/device-tree/model` 与启动配置；`dmesg | grep pinctrl/overlay`；查看 `/sys/kernel/debug/pinctrl` 与 `gpioinfo`；核对 dts pinctrl 节点；重新编译 dtb 并部署到正确分区；注意：Rockchip/Allwinner 启动配置在 extlinux.conf/uEnv/SPL，改错 dtb 不生效；overlay 路径/名称必须匹配；先保留原始日志/错误码再修改。
12. **i2c-tools 操作后设备异常/总线卡死**：原因从机不支持该操作/寄存器写错/地址冲突/上拉/热插拔/速率过高；修复断电重启/隔离从机；用逻辑分析仪检查波形与 ACK；核对芯片手册寄存器/时序；降低速率；避免带电插拔；恢复总线后重新扫描；边界条件/易错：某些传感器写配置寄存器会改变地址/进入 bootloader；EEPROM 页写边界/写周期需等待；若修复无效，回到供电、时钟、共地与接线四项复测。

## 对照表

| 错误码/现象 | 可能原因 | 排查与修复 | 边界/易误判 |
| --- | --- | --- | --- |
| dtc: command not found / dtoverlay: Error applying overlay | 未安装 device-tree-compiler/overlay 名称路径错误/内核版本不匹配/参数错误 | 安装 'device-tree-compiler'；'dtoverlay -h <name>' 查参数；确认 '/boot/firmware/overlays' 存在对应 dtbo；检查 config.txt 语法；升级系统/固件；dmesg 看错误 | Pi 4/Pi 5/旧系统 config 路径差异（/boot vs /boot/firmware）；overlay 与内核版本绑定 |
| 系统随机重启/掉盘/USB 设备掉线 | 供电不足/电源线压降/过热/存储卡损坏/内核驱动 | 换足额电源/短线；查 'dmesg' 欠压/过流/thermal；'vcgencmd get_throttled'；换 SD 卡/重新烧录系统；检查 USB 外设总电流；改善散热 | 外接 USB 硬盘/摄像头/屏幕耗电大；使用带供电 USB HUB；dmesg 是首要诊断点 |
| minicom: cannot open /dev/ttyS0: Permission denied / Device or resource busy | 权限/控制台占用/getty 占用/设备名错/驱动未加载 | 加入 dialout 组重新登录；移除 console=serial0/ttyS0 启动参数并重启（释放串口）；停用 serial-getty@ttyS0；确认 /dev/ttyAMA0 vs ttyS0 vs ttyUSB0 | 树莓派默认串口用于 console；启用 UART 需 'enable_uart=1' 并释放 console 才能给应用；3.3V TTL |
| i2c transfer failed: Remote I/O error (EIO) / NACK | 地址错/接线松动/上拉缺失/供电/电平/从机忙/时钟拉伸不支持 | 确认地址 7-bit 与命令；检查 SDA/SCL/GND/VCC；上拉 4.7kΩ 到 3.3V；示波器看/逻辑分析仪；降速 100kHz；确认从机支持该速率与时钟拉伸 | 5V 从机与 3.3V 主控电平不匹配/上拉到 5V 可能异常；长杜邦线/面包板接触不良常见 |
| Kernel panic - not syncing / 启动卡住 | 内核/设备树/initramfs/引导配置不匹配或镜像损坏 | 接串口 console 看完整启动日志（早期 console=ttyS0/ttyAMA0）；确认内核与 dtb 成对；检查 cmdline/rootfs UUID；恢复备份镜像/重新烧录；换 SD/eMMC | 刷错架构（arm64/armhf/riscv）或不匹配的 dtb 会启动失败；串口是救砖关键 |
| can0: error -ENODEV / ip link set can0 报错 | CAN 控制器驱动未加载/overlay 未配置/SPI CAN HAT 未识别/内核模块缺失 | 确认设备树 overlay（如 mcp2515-can0）与中断/振荡器频率；'dmesg \| grep -i can/mcp2515'；'lsmod' 查驱动；加载模块；检查 SPI 接线/供电；核对总线设备 | MCP2515 需要正确晶振频率配置（8/16MHz），overlay 参数错会 probe 失败；CAN 收发器供电 |

## 命令 / 代码片段

```bash
# Linux pinmux/设备树/工具 引脚与总线排查片段
gpiodetect
gpioinfo | head -40
i2cdetect -y 1 2>/dev/null || true
ls /dev/spidev* /dev/i2c-* 2>/dev/null || true
cat /proc/device-tree/model 2>/dev/null || true
# 备注：dtc: command not found / dtoverlay…；修改 /boot/firmware/config.txt 或设备树 overlay 后需重启
```

## 使用与核验建议

阅读顺序建议：先看 12 个核心要点建立 Linux pinmux/设备树/工具「dtc: command not found / dtoverlay…」边界，再查对照表定位引脚/寄存器/命令，最后按命令片段在 Raspberry Pi 4B/5 上小步验证并记录版本与日期。

## 易错点与边界条件

- 易误判：Pi 4/Pi 5/旧系统 config 路径差异（/boot vs /boot/firmware）；overlay 与内核版本绑定。
- 边界条件：换足额电源/短线；查 `dmesg` 欠压/过流/thermal；`vcgencmd get_throttled`；换 SD 卡/重新烧录系统；检查 USB 外设总电流；改善散热。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 Linux pinmux/设备树/工具对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 迁到 Linux pinmux/设备树/工具时：先核对目标平台 Pin Definitions/设备树中与「dtc: command not found / dtoverlay…」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「dtc: command not found / dtoverlay…」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：错误码 / r01-linux-tools-error-003](./r01-linux-tools-error-003.md)

---

**上一篇**：[Linux pinmux/设备树/工具错误码速查表：ADC/IIO 读数为 0 或设备不存在（](./r01-linux-tools-error-005.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[Linux pinmux/设备树/工具外设/寄存器速查表：温度/供电/时钟（Raspberry](./r01-linux-tools-periph-001.md)
