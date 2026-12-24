---
title: "全志 H3/H6/A64/D1 外设/寄存器速查表：系统服务 / 日志（Orange Pi PC (H3)）"
description: "全志 H3/H6/A64/D1 外设/寄存器速查表：系统服务 / 日志；适用 Orange Pi PC (H3) 与 Armbian / Debian / Tina Linux (D1) / OpenWrt；libgpiod v2.x；sunxi-fel。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/外设/寄存器"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "外设/寄存器"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "全志 H3/H6/A64/D1 / Orange Pi PC (H3) / Armbian / Debian / Tina Linux (D1) / OpenWrt；libgpiod v2.x；sunxi-fel"
sources:
  - "Allwinner H3/H6/A64 User Manual & Datasheet（GPIO / pinctrl / CCU）"
  - "Allwinner D1 User Manual（RISC-V，GPIO / pinctrl / 外设）"
  - "Linux kernel sunxi-pinctrl & Allwinner devicetree bindings"
  - "全志 H3/H6/A64/D1 Reference Manual / TRM 外设寄存器章节（2026-12 核验）"
---

# 全志 H3/H6/A64/D1 外设/寄存器速查表：系统服务 / 日志（Orange Pi PC (H3)）

> **适用型号/版本**：全志 H3/H6/A64/D1（代表型号：Orange Pi PC (H3)）｜ **SDK/工具链**：Armbian / Debian / Tina Linux (D1) / OpenWrt；libgpiod v2.x；sunxi-fel ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：Orange Pi PC (H3)（全志 H3/H6/A64/D1）
- 芯片/内核：Cortex-A7 (H3/A64) / A53 (H6) / RISC-V XuanTie C906 (D1)
- 存储/SDK 版本：512 MB–4 GB DDR3/LPDDR3；microSD / eMMC / SPI NOR 启动；Armbian / Debian / Tina Linux (D1) / OpenWrt；libgpiod v2.x；sunxi-fel
- 文档版本：Allwinner H3/H6/A64 User Manual & Datasheet（GPIO / pinctrl / CCU）
- 表型/平台组：外设/寄存器（linux-sbc）
- 核验日期：2026-12-16

## 12 个核心要点

1. **系统服务 / 日志**：关键寄存器/接口 systemd unit；journalctl；cron；/etc/rc.local（旧）；配置与用法：开机自启应用服务；Restart=on-failure；日志持久化；易错/边界：服务环境变量/工作目录；权限；死循环脚本占满 CPU；看门狗/自动重启。
2. **内核模块与驱动** 寄存器组：`insmod`/`modprobe`/`lsmod`/`modinfo`；/lib/modules/\$(uname -r)/build；使用要点：编写 out-of-tree 模块需目标内核头文件与正确 ARCH/CROSS_COMPILE；限制条件：内核版本升级后外部模块需重新编译(A Vermagic)；dmesg 查 probe 错误；初始化前先确认外设时钟/引脚复用与复位值。
3. **pinctrl / pinmux** — 配置入口设备树 pinctrl 节点（rockchip,pins / sunxi-pins / brcm,pins）；config.txt/dtoverlay；config-pin（BBB）；复用功能选择与上下拉/驱动强度；不同 SoC 的 pinmux 控制器与引脚命名不同；边界条件：同一引脚冲突导致驱动 probe 失败；修改设备树需重新编译 dtb/overlay 并重启；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
4. **设备树 DT / Overlay**：关键寄存器/接口 dts/dtsi/dtb；dtc / fdtdump / fdtoverlay；/proc/device-tree；config.txt（Pi）/extlinux.conf（RK）；配置与用法：描述引脚复用、外设节点、GPIO 极性、status = "okay"；overlay 动态修改；易错/边界：dtb/内核版本匹配；overlay 名称/路径/兼容字符串；修改后重启验证。
5. **I2C** 寄存器组：/dev/i2c-N；i2c-dev ioctl I2C_SLAVE/I2C_RDWR；smbus2；i2c-tools；使用要点：需要内核 I2C 控制器驱动与设备树启用；外接 4.7kΩ 上拉；`i2cdetect -y N` 扫描；限制条件：Remote I/O error 常见于地址错/接线/上拉/时钟拉伸；i2c-tools 需安装且用户有 i2c 组权限；初始化前先确认外设时钟/引脚复用与复位值。
6. **CAN / SocketCAN** — 配置入口 can0；`ip link set can0 up type can bitrate 500000`；cansend/candump；python-can；需要 CAN 控制器驱动/SPI CAN HAT 与设备树 overlay；总线 120Ω 终端；边界条件：bus-off 需检查终端/波特率/接线；`ip link` 报错看 dmesg 驱动 probe；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
7. **交叉编译 / 部署**：关键寄存器/接口 aarch64-linux-gnu-* / arm-linux-gnueabihf-* / riscv64-linux-gnu-*；CMake toolchain；scp/rsync；配置与用法：目标架构与 libc 匹配；内核模块需目标内核头文件；容器/qemu-user 构建；易错/边界：Exec format error 架构不对；GLIBC 版本不兼容；内核模块 vermagic 不匹配。
8. **网络与远程访问** 寄存器组：`ssh`/`scp`/`rsync`；systemd-networkd/NetworkManager/ifupdown；`ip a`；使用要点：首次启动可能需串口/HDMI 配置 Wi-Fi；SSH 密钥登录更安全；注意防火墙；限制条件：找不到主机：IP 变化/mDNS/路由器 DHCP 租约；串口 console 可查启动日志与 IP；初始化前先确认外设时钟/引脚复用与复位值。
9. **ADC / IIO** — 配置入口 IIO 子系统 /sys/bus/iio/devices/iio:deviceN/；libiio；外接 ADS1115/SPI ADC；读取 raw/scale/offset；触发缓冲；BBB 内部 ADC（1.8V 上限）；边界条件：输入限幅；参考电压/分压；驱动未 probe 时 /sys/bus/iio 不存在；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
10. **交叉编译/部署**：关键寄存器/接口工具链前缀 aarch64-linux-gnu- / arm-linux-gnueabihf- / riscv64-linux-gnu-；CMake toolchain；qemu-user；配置与用法：确认目标架构（arm64/armhf/riscv64）与 libc 版本；静态编译或拷贝所需库；易错/边界：Exec format error 多为架构不匹配；GLIBC 版本不匹配需在目标或容器中编译。
11. **音频 / 显示 / 摄像头** 寄存器组：ALSA/PulseAudio/PipeWire；DRM/KMS、libcamera、V4L2；使用要点：HDMI/DSI 显示；CSI 摄像头；I2S 音频 codec 设备树；限制条件：设备树/overlay 配置；权限 video/render 组；摄像头驱动与 libcamera 栈差异；初始化前先确认外设时钟/引脚复用与复位值。
12. **ADC / IIO** — 配置入口 /sys/bus/iio/devices/iio:deviceN/in_voltageX_raw/scale；libiio；外接 ADS1115；读取 raw 与 scale 换算；BBB 内部 ADC 上限 1.8V；外接 ADC 通过 I2C/SPI；边界条件：输入必须限幅；ADC 参考电压/分压比影响结果；不要直接把 5V 接入 3.3V ADC；调试时先用最小寄存器读回/状态寄存器确认外设就绪。

## 对照表

| 外设/寄存器组 | 关键寄存器/地址/位域 | 配置/用法要点 | 易错与边界 |
| --- | --- | --- | --- |
| 系统服务 / 日志 | systemd unit；journalctl；cron；/etc/rc.local（旧） | 开机自启应用服务；Restart=on-failure；日志持久化 | 服务环境变量/工作目录；权限；死循环脚本占满 CPU；看门狗/自动重启 |
| 内核模块与驱动 | 'insmod'/'modprobe'/'lsmod'/'modinfo'；/lib/modules/\$(uname -r)/build | 编写 out-of-tree 模块需目标内核头文件与正确 ARCH/CROSS_COMPILE | 内核版本升级后外部模块需重新编译(A Vermagic)；dmesg 查 probe 错误 |
| pinctrl / pinmux | 设备树 pinctrl 节点（rockchip,pins / sunxi-pins / brcm,pins）；config.txt/dtoverlay；config-pin（BBB） | 复用功能选择与上下拉/驱动强度；不同 SoC 的 pinmux 控制器与引脚命名不同 | 同一引脚冲突导致驱动 probe 失败；修改设备树需重新编译 dtb/overlay 并重启 |
| 设备树 DT / Overlay | dts/dtsi/dtb；dtc / fdtdump / fdtoverlay；/proc/device-tree；config.txt（Pi）/extlinux.conf（RK） | 描述引脚复用、外设节点、GPIO 极性、status = "okay"；overlay 动态修改 | dtb/内核版本匹配；overlay 名称/路径/兼容字符串；修改后重启验证 |
| I2C | /dev/i2c-N；i2c-dev ioctl I2C_SLAVE/I2C_RDWR；smbus2；i2c-tools | 需要内核 I2C 控制器驱动与设备树启用；外接 4.7kΩ 上拉；'i2cdetect -y N' 扫描 | Remote I/O error 常见于地址错/接线/上拉/时钟拉伸；i2c-tools 需安装且用户有 i2c 组权限 |
| CAN / SocketCAN | can0；'ip link set can0 up type can bitrate 500000'；cansend/candump；python-can | 需要 CAN 控制器驱动/SPI CAN HAT 与设备树 overlay；总线 120Ω 终端 | bus-off 需检查终端/波特率/接线；'ip link' 报错看 dmesg 驱动 probe |

## 命令 / 代码片段

```bash
# 全志 H3/H6/A64/D1 引脚与总线排查片段
gpiodetect
gpioinfo | head -40
i2cdetect -y 1 2>/dev/null || true
ls /dev/spidev* /dev/i2c-* 2>/dev/null || true
cat /proc/device-tree/model 2>/dev/null || true
# 备注：系统服务 / 日志；修改 /boot/firmware/config.txt 或设备树 overlay 后需重启
```

## 使用与核验建议

本页聚焦全志 H3/H6/A64/D1 的「系统服务 / 日志」：设计/调试阶段先核对数据手册对应章节与板卡原理图，保留 Orange Pi PC (H3) 的调试与恢复入口；量产前对电气边界、错误码与命令版本做二次复核。

## 易错点与边界条件

- 易错点：服务环境变量/工作目录；权限；死循环脚本占满 CPU；看门狗/自动重启。
- 边界条件：内核版本升级后外部模块需重新编译(A Vermagic)；dmesg 查 probe 错误。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以全志 H3/H6/A64/D1 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 RK3568/RK3566/RK3588 迁到全志 H3/H6/A64/D1 时：先核对目标平台 Pin Definitions/设备树中与「系统服务 / 日志」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「系统服务 / 日志」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

## 来源与口径

- Allwinner H3/H6/A64 User Manual & Datasheet（GPIO / pinctrl / CCU）
- Allwinner D1 User Manual（RISC-V，GPIO / pinctrl / 外设）
- Linux kernel sunxi-pinctrl & Allwinner devicetree bindings
- 全志 H3/H6/A64/D1 Reference Manual / TRM 外设寄存器章节（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：外设/寄存器 / r01-allwinner-periph-006](./r01-allwinner-periph-006.md)

---

**上一篇**：[全志 H3/H6/A64/D1 外设/寄存器速查表：权限 / 用户 / 安全（Allwinner](./r01-allwinner-periph-010.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[全志 H3/H6/A64/D1 外设/寄存器速查表：电源与热管理（Orange Pi 3 LTS](./r01-allwinner-periph-012.md)
