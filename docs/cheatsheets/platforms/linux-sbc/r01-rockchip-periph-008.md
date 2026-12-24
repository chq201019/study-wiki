---
title: "RK3568/RK3566/RK3588 外设/寄存器速查表：I2C（Firefly ITX-3568JQ）"
description: "RK3568/RK3566/RK3588 外设/寄存器速查表：I2C；适用 Firefly ITX-3568JQ 与 Debian 11/12 / Armbian / Rockchip Linux 5.10/6.1；libgpiod v2.x；rkdeveloptool。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/外设/寄存器"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "外设/寄存器"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "RK3568/RK3566/RK3588 / Firefly ITX-3568JQ / Debian 11/12 / Armbian / Rockchip Linux 5.10/6.1；libgpiod v2.x；rkdeveloptool"
sources:
  - "Rockchip RK3568 Technical Reference Manual Part1/Part2（GPIO / IOMUX / PMU / 外设）"
  - "Rockchip RK3588 Technical Reference Manual（2026-12 核验版）"
  - "Rockchip Linux SDK Documentation: pinctrl, dts, rkdeveloptool"
  - "RK3568/RK3566/RK3588 Reference Manual / TRM 外设寄存器章节（2026-12 核验）"
---

# RK3568/RK3566/RK3588 外设/寄存器速查表：I2C（Firefly ITX-3568JQ）

> **适用型号/版本**：RK3568/RK3566/RK3588（代表型号：Firefly ITX-3568JQ）｜ **SDK/工具链**：Debian 11/12 / Armbian / Rockchip Linux 5.10/6.1；libgpiod v2.x；rkdeveloptool ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：Firefly ITX-3568JQ（RK3568/RK3566/RK3588）
- 芯片/内核：RK3568 4×Cortex-A55 2.0GHz；RK3588 4×A76 + 4×A55
- 存储/SDK 版本：2–16 GB LPDDR4/4X；eMMC / SPI NOR / microSD 启动；Debian 11/12 / Armbian / Rockchip Linux 5.10/6.1；libgpiod v2.x；rkdeveloptool
- 文档版本：Rockchip RK3568 Technical Reference Manual Part1/Part2（GPIO / IOMUX / PMU / 外设）
- 表型/平台组：外设/寄存器（linux-sbc）
- 核验日期：2026-12-16

## 12 个核心要点

1. **I2C**：关键寄存器/接口 /dev/i2c-N；i2c-dev ioctl I2C_SLAVE/I2C_RDWR；smbus2；i2c-tools；配置与用法：需要内核 I2C 控制器驱动与设备树启用；外接 4.7kΩ 上拉；`i2cdetect -y N` 扫描；易错/边界：Remote I/O error 常见于地址错/接线/上拉/时钟拉伸；i2c-tools 需安装且用户有 i2c 组权限。
2. **交叉编译/部署** 寄存器组：工具链前缀 aarch64-linux-gnu- / arm-linux-gnueabihf- / riscv64-linux-gnu-；CMake toolchain；qemu-user；使用要点：确认目标架构（arm64/armhf/riscv64）与 libc 版本；静态编译或拷贝所需库；限制条件：Exec format error 多为架构不匹配；GLIBC 版本不匹配需在目标或容器中编译；初始化前先确认外设时钟/引脚复用与复位值。
3. **交叉编译 / 部署** — 配置入口 aarch64-linux-gnu-* / arm-linux-gnueabihf-* / riscv64-linux-gnu-*；CMake toolchain；scp/rsync；目标架构与 libc 匹配；内核模块需目标内核头文件；容器/qemu-user 构建；边界条件：Exec format error 架构不对；GLIBC 版本不兼容；内核模块 vermagic 不匹配；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
4. **系统服务 / 日志**：关键寄存器/接口 systemd unit；journalctl；cron；/etc/rc.local（旧）；配置与用法：开机自启应用服务；Restart=on-failure；日志持久化；易错/边界：服务环境变量/工作目录；权限；死循环脚本占满 CPU；看门狗/自动重启。
5. **ADC / IIO** 寄存器组：/sys/bus/iio/devices/iio:deviceN/in_voltageX_raw/scale；libiio；外接 ADS1115；使用要点：读取 raw 与 scale 换算；BBB 内部 ADC 上限 1.8V；外接 ADC 通过 I2C/SPI；限制条件：输入必须限幅；ADC 参考电压/分压比影响结果；不要直接把 5V 接入 3.3V ADC；初始化前先确认外设时钟/引脚复用与复位值。
6. **GPIO 字符设备（libgpiod）** — 配置入口 /dev/gpiochipN；libgpiod v2 line request（offset/direction/bias/edge）；`gpiodetect`/`gpioinfo` 查 chip/line；v2 API 使用 line settings 请求输出/输入/中断；边界条件：不同发行版 libgpiod v1/v2 语法/API 不同；引脚可能被内核驱动占用（Device or resource busy）；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
7. **设备树 DT / Overlay**：关键寄存器/接口 dts/dtsi/dtb；dtc / fdtdump / fdtoverlay；/proc/device-tree；config.txt（Pi）/extlinux.conf（RK）；配置与用法：描述引脚复用、外设节点、GPIO 极性、status = "okay"；overlay 动态修改；易错/边界：dtb/内核版本匹配；overlay 名称/路径/兼容字符串；修改后重启验证。
8. **pinctrl / pinmux** 寄存器组：设备树 pinctrl 节点（rockchip,pins / sunxi-pins / brcm,pins）；config.txt/dtoverlay；config-pin（BBB）；使用要点：复用功能选择与上下拉/驱动强度；不同 SoC 的 pinmux 控制器与引脚命名不同；限制条件：同一引脚冲突导致驱动 probe 失败；修改设备树需重新编译 dtb/overlay 并重启；初始化前先确认外设时钟/引脚复用与复位值。
9. **设备树** — 配置入口 dts/dtsi/dtb；`dtc -I dtb -O dts`；overlay；/proc/device-tree；设备树描述引脚复用、外设使能与 GPIO 极性/编号；修改后需部署到 boot 分区；边界条件：dtb 与内核版本不匹配会导致启动失败；overlay 路径/文件名/兼容字符串错误会静默不生效；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
10. **启动与固件**：关键寄存器/接口 Bootloader（U-Boot/EEPROM/bootrom）；Pi config.txt / RK u-boot / sunxi boot0+u-boot / Jetson UEFI；配置与用法：不同板卡引导链不同；刷机/救砖工具（rpi-eeprom-update、rkdeveloptool、sunxi-fel、jetson flash）；易错/边界：刷写错误镜像可能无法启动；先备份原镜像/EEPROM；Maskrom/FEL 模式需要正确按键与 USB 驱动。
11. **内核模块** 寄存器组：/lib/modules/\$(uname -r)/build；insmod/modprobe/lsmod/depmod/modinfo；dmesg；使用要点：out-of-tree 模块编译；设备树匹配 compatible；platform/i2c/spi 驱动框架；限制条件：内核头文件缺失/版本不匹配；模块签名/安全启动限制；probe 顺序；初始化前先确认外设时钟/引脚复用与复位值。
12. **pinctrl / pinmux** — 配置入口设备树 pinctrl 节点；RK/util `pinctrl`；Allwinner `sunxi-pinctrl`；RPi config.txt overlay；设备树中 pinctrl 状态需 okay；复用功能（GPIO/I2C/SPI/UART/PWM）互斥；改 dts 后重建 dtb/overlay；边界条件：同一引脚多个功能同时启用会冲突；dts 修改未生效先查实际加载 dtb 与 /proc/device-tree；调试时先用最小寄存器读回/状态寄存器确认外设就绪。

## 对照表

| 外设/寄存器组 | 关键寄存器/地址/位域 | 配置/用法要点 | 易错与边界 |
| --- | --- | --- | --- |
| I2C | /dev/i2c-N；i2c-dev ioctl I2C_SLAVE/I2C_RDWR；smbus2；i2c-tools | 需要内核 I2C 控制器驱动与设备树启用；外接 4.7kΩ 上拉；'i2cdetect -y N' 扫描 | Remote I/O error 常见于地址错/接线/上拉/时钟拉伸；i2c-tools 需安装且用户有 i2c 组权限 |
| 交叉编译/部署 | 工具链前缀 aarch64-linux-gnu- / arm-linux-gnueabihf- / riscv64-linux-gnu-；CMake toolchain；qemu-user | 确认目标架构（arm64/armhf/riscv64）与 libc 版本；静态编译或拷贝所需库 | Exec format error 多为架构不匹配；GLIBC 版本不匹配需在目标或容器中编译 |
| 交叉编译 / 部署 | aarch64-linux-gnu-* / arm-linux-gnueabihf-* / riscv64-linux-gnu-*；CMake toolchain；scp/rsync | 目标架构与 libc 匹配；内核模块需目标内核头文件；容器/qemu-user 构建 | Exec format error 架构不对；GLIBC 版本不兼容；内核模块 vermagic 不匹配 |
| 系统服务 / 日志 | systemd unit；journalctl；cron；/etc/rc.local（旧） | 开机自启应用服务；Restart=on-failure；日志持久化 | 服务环境变量/工作目录；权限；死循环脚本占满 CPU；看门狗/自动重启 |
| ADC / IIO | /sys/bus/iio/devices/iio:deviceN/in_voltageX_raw/scale；libiio；外接 ADS1115 | 读取 raw 与 scale 换算；BBB 内部 ADC 上限 1.8V；外接 ADC 通过 I2C/SPI | 输入必须限幅；ADC 参考电压/分压比影响结果；不要直接把 5V 接入 3.3V ADC |
| GPIO 字符设备（libgpiod） | /dev/gpiochipN；libgpiod v2 line request（offset/direction/bias/edge） | 'gpiodetect'/'gpioinfo' 查 chip/line；v2 API 使用 line settings 请求输出/输入/中断 | 不同发行版 libgpiod v1/v2 语法/API 不同；引脚可能被内核驱动占用（Device or resource busy） |

## 命令 / 代码片段

```bash
# RK3568/RK3566/RK3588 引脚与总线排查片段
gpiodetect
gpioinfo | head -40
i2cdetect -y 1 2>/dev/null || true
ls /dev/spidev* /dev/i2c-* 2>/dev/null || true
cat /proc/device-tree/model 2>/dev/null || true
# 备注：I2C；修改 /boot/firmware/config.txt 或设备树 overlay 后需重启
```

## 使用与核验建议

把本表与相邻的引脚映射/外设/错误码表配合使用：RK3568/RK3566/RK3588 的「I2C」往往牵涉时钟、复用与电平三处约束，Firefly ITX-3568JQ 上板前请逐项核对并保存测量截图/日志摘要。

## 易错点与边界条件

- 易错点：Remote I/O error 常见于地址错/接线/上拉/时钟拉伸；i2c-tools 需安装且用户有 i2c 组权限。
- 边界条件：Exec format error 多为架构不匹配；GLIBC 版本不匹配需在目标或容器中编译。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 RK3568/RK3566/RK3588 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从全志 H3/H6/A64/D1 迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 时：先核对目标平台 Pin Definitions/设备树中与「I2C」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「I2C」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

## 来源与口径

- Rockchip RK3568 Technical Reference Manual Part1/Part2（GPIO / IOMUX / PMU / 外设）
- Rockchip RK3588 Technical Reference Manual（2026-12 核验版）
- Rockchip Linux SDK Documentation: pinctrl, dts, rkdeveloptool
- RK3568/RK3566/RK3588 Reference Manual / TRM 外设寄存器章节（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：外设/寄存器 / r01-rockchip-periph-012](./r01-rockchip-periph-012.md)

---

**上一篇**：[RK3568/RK3566/RK3588 外设/寄存器速查表：交叉编译/部署（Rock 5B (](./r01-rockchip-periph-007.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[RK3568/RK3566/RK3588 外设/寄存器速查表：ADC / IIO（Radxa R](./r01-rockchip-periph-009.md)
