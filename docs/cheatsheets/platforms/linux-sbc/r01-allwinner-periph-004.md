---
title: "全志 H3/H6/A64/D1 外设/寄存器速查表：CAN / SocketCAN（MangoPi MQ-R (D1)）"
description: "全志 H3/H6/A64/D1 外设/寄存器速查表：CAN / SocketCAN；适用 MangoPi MQ-R (D1) 与 Armbian / Debian / Tina Linux (D1) / OpenWrt；libgpiod v2.x；sunxi-fel。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/外设/寄存器"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "外设/寄存器"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "全志 H3/H6/A64/D1 / MangoPi MQ-R (D1) / Armbian / Debian / Tina Linux (D1) / OpenWrt；libgpiod v2.x；sunxi-fel"
sources:
  - "Allwinner H3/H6/A64 User Manual & Datasheet（GPIO / pinctrl / CCU）"
  - "Allwinner D1 User Manual（RISC-V，GPIO / pinctrl / 外设）"
  - "Linux kernel sunxi-pinctrl & Allwinner devicetree bindings"
  - "全志 H3/H6/A64/D1 Reference Manual / TRM 外设寄存器章节（2026-12 核验）"
---

# 全志 H3/H6/A64/D1 外设/寄存器速查表：CAN / SocketCAN（MangoPi MQ-R (D1)）

> **适用型号/版本**：全志 H3/H6/A64/D1（代表型号：MangoPi MQ-R (D1)）｜ **SDK/工具链**：Armbian / Debian / Tina Linux (D1) / OpenWrt；libgpiod v2.x；sunxi-fel ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：MangoPi MQ-R (D1)（全志 H3/H6/A64/D1）
- 芯片/内核：Cortex-A7 (H3/A64) / A53 (H6) / RISC-V XuanTie C906 (D1)
- 存储/SDK 版本：512 MB–4 GB DDR3/LPDDR3；microSD / eMMC / SPI NOR 启动；Armbian / Debian / Tina Linux (D1) / OpenWrt；libgpiod v2.x；sunxi-fel
- 文档版本：Allwinner H3/H6/A64 User Manual & Datasheet（GPIO / pinctrl / CCU）
- 表型/平台组：外设/寄存器（linux-sbc）
- 核验日期：2026-12-16

## 12 个核心要点

1. **CAN / SocketCAN**：关键寄存器/接口 can0；ip link set can0 up type can bitrate；cansend/candump；python-can；配置与用法：SocketCAN 帧结构；CAN 控制器驱动/SPI CAN HAT 设备树节点；120Ω 终端；易错/边界：bus-off/被动错误；终端/波特率；驱动 probe 失败看 dmesg。
2. **网络与远程访问** 寄存器组：`ssh`/`scp`/`rsync`；systemd-networkd/NetworkManager/ifupdown；`ip a`；使用要点：首次启动可能需串口/HDMI 配置 Wi-Fi；SSH 密钥登录更安全；注意防火墙；限制条件：找不到主机：IP 变化/mDNS/路由器 DHCP 租约；串口 console 可查启动日志与 IP；初始化前先确认外设时钟/引脚复用与复位值。
3. **设备树 DT / Overlay** — 配置入口 dts/dtsi/dtb；dtc / fdtdump / fdtoverlay；/proc/device-tree；config.txt（Pi）/extlinux.conf（RK）；描述引脚复用、外设节点、GPIO 极性、status = "okay"；overlay 动态修改；边界条件：dtb/内核版本匹配；overlay 名称/路径/兼容字符串；修改后重启验证；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
4. **系统服务 / 日志**：关键寄存器/接口 systemd unit；journalctl；cron；/etc/rc.local（旧）；配置与用法：开机自启应用服务；Restart=on-failure；日志持久化；易错/边界：服务环境变量/工作目录；权限；死循环脚本占满 CPU；看门狗/自动重启。
5. **PWM** 寄存器组：/sys/class/pwm/pwmchipN/pwmX/{period,duty_cycle,enable}；新内核 pwm cdev；使用要点：PWM 由 SoC 控制器与 pinctrl 提供；period 单位 ns；duty_cycle ≤ period；限制条件：节点无法 export：pinctrl 未配置/被占用；不同板卡 PWM 引脚与通道映射不同；初始化前先确认外设时钟/引脚复用与复位值。
6. **UART** — 配置入口 /dev/ttySx、/dev/ttyAMAx、/dev/ttyUSBx；termios；minicom/picocom/stty；设备树 uart 节点；波特率/校验/流控；控制台占用串口需释放；边界条件：console 占用；权限 dialout；3.3V TTL vs RS232；TX/RX/GND 接法；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
7. **I2C**：关键寄存器/接口 /dev/i2c-N；i2c-dev ioctl I2C_SLAVE/I2C_RDWR；smbus2；i2c-tools；配置与用法：需要内核 I2C 控制器驱动与设备树启用；外接 4.7kΩ 上拉；`i2cdetect -y N` 扫描；易错/边界：Remote I/O error 常见于地址错/接线/上拉/时钟拉伸；i2c-tools 需安装且用户有 i2c 组权限。
8. **设备树** 寄存器组：dts/dtsi/dtb；`dtc -I dtb -O dts`；overlay；/proc/device-tree；使用要点：设备树描述引脚复用、外设使能与 GPIO 极性/编号；修改后需部署到 boot 分区；限制条件：dtb 与内核版本不匹配会导致启动失败；overlay 路径/文件名/兼容字符串错误会静默不生效；初始化前先确认外设时钟/引脚复用与复位值。
9. **权限与 udev** — 配置入口 gpio/i2c/spi/dialout 组；/etc/udev/rules.d/*.rules；将用户加入对应组并重新登录；为自定义 USB 设备写 udev 规则；边界条件：只改组未重新登录不生效；root 运行 GUI 应用可能带来环境差异；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
10. **pinctrl / pinmux**：关键寄存器/接口设备树 pinctrl 节点（rockchip,pins / sunxi-pins / brcm,pins）；config.txt/dtoverlay；config-pin（BBB）；配置与用法：复用功能选择与上下拉/驱动强度；不同 SoC 的 pinmux 控制器与引脚命名不同；易错/边界：同一引脚冲突导致驱动 probe 失败；修改设备树需重新编译 dtb/overlay 并重启。
11. **存储与启动** 寄存器组：microSD/eMMC/NVMe/SPI NOR；bootloader（U-Boot/UEFI/EEPROM/bootrom）；刷机工具；使用要点：镜像烧录（dd/rpi-imager/rkdeveloptool/sunxi-fel/balenaEtcher）；备份原系统；限制条件：写错设备名会覆盖系统盘；供电不足掉盘；启动介质顺序/引导配置；初始化前先确认外设时钟/引脚复用与复位值。
12. **启动与固件** — 配置入口 Bootloader（U-Boot/EEPROM/bootrom）；Pi config.txt / RK u-boot / sunxi boot0+u-boot / Jetson UEFI；不同板卡引导链不同；刷机/救砖工具（rpi-eeprom-update、rkdeveloptool、sunxi-fel、jetson flash）；边界条件：刷写错误镜像可能无法启动；先备份原镜像/EEPROM；Maskrom/FEL 模式需要正确按键与 USB 驱动；调试时先用最小寄存器读回/状态寄存器确认外设就绪。

## 对照表

| 外设/寄存器组 | 关键寄存器/地址/位域 | 配置/用法要点 | 易错与边界 |
| --- | --- | --- | --- |
| CAN / SocketCAN | can0；ip link set can0 up type can bitrate；cansend/candump；python-can | SocketCAN 帧结构；CAN 控制器驱动/SPI CAN HAT 设备树节点；120Ω 终端 | bus-off/被动错误；终端/波特率；驱动 probe 失败看 dmesg |
| 网络与远程访问 | 'ssh'/'scp'/'rsync'；systemd-networkd/NetworkManager/ifupdown；'ip a' | 首次启动可能需串口/HDMI 配置 Wi-Fi；SSH 密钥登录更安全；注意防火墙 | 找不到主机：IP 变化/mDNS/路由器 DHCP 租约；串口 console 可查启动日志与 IP |
| 设备树 DT / Overlay | dts/dtsi/dtb；dtc / fdtdump / fdtoverlay；/proc/device-tree；config.txt（Pi）/extlinux.conf（RK） | 描述引脚复用、外设节点、GPIO 极性、status = "okay"；overlay 动态修改 | dtb/内核版本匹配；overlay 名称/路径/兼容字符串；修改后重启验证 |
| 系统服务 / 日志 | systemd unit；journalctl；cron；/etc/rc.local（旧） | 开机自启应用服务；Restart=on-failure；日志持久化 | 服务环境变量/工作目录；权限；死循环脚本占满 CPU；看门狗/自动重启 |
| PWM | /sys/class/pwm/pwmchipN/pwmX/{period,duty_cycle,enable}；新内核 pwm cdev | PWM 由 SoC 控制器与 pinctrl 提供；period 单位 ns；duty_cycle ≤ period | 节点无法 export：pinctrl 未配置/被占用；不同板卡 PWM 引脚与通道映射不同 |
| UART | /dev/ttySx、/dev/ttyAMAx、/dev/ttyUSBx；termios；minicom/picocom/stty | 设备树 uart 节点；波特率/校验/流控；控制台占用串口需释放 | console 占用；权限 dialout；3.3V TTL vs RS232；TX/RX/GND 接法 |

## 命令 / 代码片段

```bash
# 全志 H3/H6/A64/D1 引脚与总线排查片段
gpiodetect
gpioinfo | head -40
i2cdetect -y 1 2>/dev/null || true
ls /dev/spidev* /dev/i2c-* 2>/dev/null || true
cat /proc/device-tree/model 2>/dev/null || true
# 备注：CAN / SocketCAN；修改 /boot/firmware/config.txt 或设备树 overlay 后需重启
```

## 使用与核验建议

用于全志 H3/H6/A64/D1 项目评审时，可按「CAN / SocketCAN」逐条对照本表：每条给出设计依据/测试记录/责任人，并确认 MangoPi MQ-R (D1) 的引脚占用、电平与 SDK 版本一致后再冻结方案。

## 易错点与边界条件

- 易错点：bus-off/被动错误；终端/波特率；驱动 probe 失败看 dmesg。
- 边界条件：找不到主机：IP 变化/mDNS/路由器 DHCP 租约；串口 console 可查启动日志与 IP。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以全志 H3/H6/A64/D1 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 迁到 Linux pinmux/设备树/工具时：先核对目标平台 Pin Definitions/设备树中与「CAN / SocketCAN」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「CAN / SocketCAN」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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

**上一篇**：[全志 H3/H6/A64/D1 外设/寄存器速查表：设备树（Pine64 A64-LTS · R](./r01-allwinner-periph-003.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[全志 H3/H6/A64/D1 外设/寄存器速查表：UART / console（Allwinn](./r01-allwinner-periph-005.md)
