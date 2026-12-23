---
title: "全志 H3/H6/A64/D1 外设/寄存器速查表：网络与远程访问（Orange Pi 3 LTS (H6)）"
description: "全志 H3/H6/A64/D1 外设/寄存器速查表：网络与远程访问；适用 Orange Pi 3 LTS (H6) 与 Armbian / Debian / Tina Linux (D1) / OpenWrt；libgpiod v2.x；sunxi-fel。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/外设/寄存器"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "外设/寄存器"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "全志 H3/H6/A64/D1 / Orange Pi 3 LTS (H6) / Armbian / Debian / Tina Linux (D1) / OpenWrt；libgpiod v2.x；sunxi-fel"
sources:
  - "Allwinner H3/H6/A64 User Manual & Datasheet（GPIO / pinctrl / CCU）"
  - "Allwinner D1 User Manual（RISC-V，GPIO / pinctrl / 外设）"
  - "Linux kernel sunxi-pinctrl & Allwinner devicetree bindings"
  - "全志 H3/H6/A64/D1 Reference Manual / TRM 外设寄存器章节（2026-12 核验）"
---

# 全志 H3/H6/A64/D1 外设/寄存器速查表：网络与远程访问（Orange Pi 3 LTS (H6)）

> **适用型号/版本**：全志 H3/H6/A64/D1（代表型号：Orange Pi 3 LTS (H6)）｜ **SDK/工具链**：Armbian / Debian / Tina Linux (D1) / OpenWrt；libgpiod v2.x；sunxi-fel ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：Orange Pi 3 LTS (H6)（全志 H3/H6/A64/D1）
- 芯片/内核：Cortex-A7 (H3/A64) / A53 (H6) / RISC-V XuanTie C906 (D1)
- 存储/SDK 版本：512 MB–4 GB DDR3/LPDDR3；microSD / eMMC / SPI NOR 启动；Armbian / Debian / Tina Linux (D1) / OpenWrt；libgpiod v2.x；sunxi-fel
- 文档版本：Allwinner H3/H6/A64 User Manual & Datasheet（GPIO / pinctrl / CCU）
- 表型/平台组：外设/寄存器（linux-sbc）
- 核验日期：2026-12-16

## 12 个核心要点

1. **网络与远程访问**：关键寄存器/接口 `ssh`/`scp`/`rsync`；systemd-networkd/NetworkManager/ifupdown；`ip a`；配置与用法：首次启动可能需串口/HDMI 配置 Wi-Fi；SSH 密钥登录更安全；注意防火墙；易错/边界：找不到主机：IP 变化/mDNS/路由器 DHCP 租约；串口 console 可查启动日志与 IP。
2. **pinctrl / pinmux** 寄存器组：设备树 pinctrl 节点（rockchip,pins / sunxi-pins / brcm,pins）；config.txt/dtoverlay；config-pin（BBB）；使用要点：复用功能选择与上下拉/驱动强度；不同 SoC 的 pinmux 控制器与引脚命名不同；限制条件：同一引脚冲突导致驱动 probe 失败；修改设备树需重新编译 dtb/overlay 并重启；初始化前先确认外设时钟/引脚复用与复位值。
3. **设备树 DT / Overlay** — 配置入口 dts/dtsi/dtb；dtc / fdtdump / fdtoverlay；/proc/device-tree；config.txt（Pi）/extlinux.conf（RK）；描述引脚复用、外设节点、GPIO 极性、status = "okay"；overlay 动态修改；边界条件：dtb/内核版本匹配；overlay 名称/路径/兼容字符串；修改后重启验证；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
4. **GPIO 字符设备（libgpiod）**：关键寄存器/接口 /dev/gpiochipN；libgpiod v2 line request（offset/direction/bias/edge）；配置与用法：`gpiodetect`/`gpioinfo` 查 chip/line；v2 API 使用 line settings 请求输出/输入/中断；易错/边界：不同发行版 libgpiod v1/v2 语法/API 不同；引脚可能被内核驱动占用（Device or resource busy）。
5. **权限与 udev** 寄存器组：gpio/i2c/spi/dialout 组；/etc/udev/rules.d/*.rules；使用要点：将用户加入对应组并重新登录；为自定义 USB 设备写 udev 规则；限制条件：只改组未重新登录不生效；root 运行 GUI 应用可能带来环境差异；初始化前先确认外设时钟/引脚复用与复位值。
6. **I2C** — 配置入口 /dev/i2c-N；i2c-dev ioctl I2C_SLAVE/I2C_RDWR；smbus2；i2c-tools；需要内核 I2C 控制器驱动与设备树启用；外接 4.7kΩ 上拉；`i2cdetect -y N` 扫描；边界条件：Remote I/O error 常见于地址错/接线/上拉/时钟拉伸；i2c-tools 需安装且用户有 i2c 组权限；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
7. **UART**：关键寄存器/接口 /dev/ttySx、/dev/ttyAMAx、/dev/ttyUSBx；termios；minicom/picocom/stty；配置与用法：设备树 uart 节点；波特率/校验/流控；控制台占用串口需释放；易错/边界：console 占用；权限 dialout；3.3V TTL vs RS232；TX/RX/GND 接法。
8. **SPI** 寄存器组：/dev/spidevB.C；spidev ioctl SPI_IOC_MESSAGE；spidev_test；使用要点：设备树启用 spidev 节点与 CS 数量；模式 0–3、max_speed_hz、bits_per_word 配置；限制条件：设备节点不存在多为 overlay/dts 未启用；多从机需多个 CS；长排线降频；初始化前先确认外设时钟/引脚复用与复位值。
9. **CAN / SocketCAN** — 配置入口 can0；`ip link set can0 up type can bitrate 500000`；cansend/candump；python-can；需要 CAN 控制器驱动/SPI CAN HAT 与设备树 overlay；总线 120Ω 终端；边界条件：bus-off 需检查终端/波特率/接线；`ip link` 报错看 dmesg 驱动 probe；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
10. **ADC / IIO**：关键寄存器/接口 IIO 子系统 /sys/bus/iio/devices/iio:deviceN/；libiio；外接 ADS1115/SPI ADC；配置与用法：读取 raw/scale/offset；触发缓冲；BBB 内部 ADC（1.8V 上限）；易错/边界：输入限幅；参考电压/分压；驱动未 probe 时 /sys/bus/iio 不存在。
11. **GPIO 字符设备** 寄存器组：/dev/gpiochipN；libgpiod v2 API（gpiod_chip_open / line request）；/sys/class/gpio（旧）；使用要点：request 输出/输入/中断线；bias 上拉/下拉/禁用；消费电子标签；限制条件：不同内核/libgpiod 版本 API 不同；引脚可能被驱动占用；权限/udev 组；初始化前先确认外设时钟/引脚复用与复位值。
12. **存储与启动** — 配置入口 microSD/eMMC/NVMe/SPI NOR；bootloader（U-Boot/UEFI/EEPROM/bootrom）；刷机工具；镜像烧录（dd/rpi-imager/rkdeveloptool/sunxi-fel/balenaEtcher）；备份原系统；边界条件：写错设备名会覆盖系统盘；供电不足掉盘；启动介质顺序/引导配置；调试时先用最小寄存器读回/状态寄存器确认外设就绪。

## 对照表

| 外设/寄存器组 | 关键寄存器/地址/位域 | 配置/用法要点 | 易错与边界 |
| --- | --- | --- | --- |
| 网络与远程访问 | 'ssh'/'scp'/'rsync'；systemd-networkd/NetworkManager/ifupdown；'ip a' | 首次启动可能需串口/HDMI 配置 Wi-Fi；SSH 密钥登录更安全；注意防火墙 | 找不到主机：IP 变化/mDNS/路由器 DHCP 租约；串口 console 可查启动日志与 IP |
| pinctrl / pinmux | 设备树 pinctrl 节点（rockchip,pins / sunxi-pins / brcm,pins）；config.txt/dtoverlay；config-pin（BBB） | 复用功能选择与上下拉/驱动强度；不同 SoC 的 pinmux 控制器与引脚命名不同 | 同一引脚冲突导致驱动 probe 失败；修改设备树需重新编译 dtb/overlay 并重启 |
| 设备树 DT / Overlay | dts/dtsi/dtb；dtc / fdtdump / fdtoverlay；/proc/device-tree；config.txt（Pi）/extlinux.conf（RK） | 描述引脚复用、外设节点、GPIO 极性、status = "okay"；overlay 动态修改 | dtb/内核版本匹配；overlay 名称/路径/兼容字符串；修改后重启验证 |
| GPIO 字符设备（libgpiod） | /dev/gpiochipN；libgpiod v2 line request（offset/direction/bias/edge） | 'gpiodetect'/'gpioinfo' 查 chip/line；v2 API 使用 line settings 请求输出/输入/中断 | 不同发行版 libgpiod v1/v2 语法/API 不同；引脚可能被内核驱动占用（Device or resource busy） |
| 权限与 udev | gpio/i2c/spi/dialout 组；/etc/udev/rules.d/*.rules | 将用户加入对应组并重新登录；为自定义 USB 设备写 udev 规则 | 只改组未重新登录不生效；root 运行 GUI 应用可能带来环境差异 |
| I2C | /dev/i2c-N；i2c-dev ioctl I2C_SLAVE/I2C_RDWR；smbus2；i2c-tools | 需要内核 I2C 控制器驱动与设备树启用；外接 4.7kΩ 上拉；'i2cdetect -y N' 扫描 | Remote I/O error 常见于地址错/接线/上拉/时钟拉伸；i2c-tools 需安装且用户有 i2c 组权限 |

## 命令 / 代码片段

```bash
# 全志 H3/H6/A64/D1 引脚与总线排查片段
gpiodetect
gpioinfo | head -40
i2cdetect -y 1 2>/dev/null || true
ls /dev/spidev* /dev/i2c-* 2>/dev/null || true
cat /proc/device-tree/model 2>/dev/null || true
# 备注：网络与远程访问；修改 /boot/firmware/config.txt 或设备树 overlay 后需重启
```

## 使用与核验建议

把本表与相邻的引脚映射/外设/错误码表配合使用：全志 H3/H6/A64/D1 的「网络与远程访问」往往牵涉时钟、复用与电平三处约束，Orange Pi 3 LTS (H6) 上板前请逐项核对并保存测量截图/日志摘要。

## 易错点与边界条件

- 易错点：找不到主机：IP 变化/mDNS/路由器 DHCP 租约；串口 console 可查启动日志与 IP。
- 边界条件：同一引脚冲突导致驱动 probe 失败；修改设备树需重新编译 dtb/overlay 并重启。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以全志 H3/H6/A64/D1 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 RK3568/RK3566/RK3588 迁到全志 H3/H6/A64/D1 时：先核对目标平台 Pin Definitions/设备树中与「网络与远程访问」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「网络与远程访问」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：外设/寄存器 / r01-allwinner-periph-012](./r01-allwinner-periph-012.md)

---

**上一篇**：[全志 H3/H6/A64/D1 外设/寄存器速查表：GPIO 字符设备（Orange Pi PC](./r01-allwinner-periph-006.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[全志 H3/H6/A64/D1 外设/寄存器速查表：网络与远程访问（Pine64 A64-LTS](./r01-allwinner-periph-008.md)
