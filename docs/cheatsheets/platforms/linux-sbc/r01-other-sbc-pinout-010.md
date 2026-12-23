---
title: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 引脚映射速查表：BeagleBone P9_14（Jetson Orin Nano）"
description: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 引脚映射速查表：BeagleBone P9_14；适用 Jetson Orin Nano 与 Debian / Ubuntu / Armbian / JetPack 6.x；libgpiod v2.x；config-pin / Jetson.GPIO。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/引脚映射"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "引脚映射"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson / Jetson Orin Nano / Debian / Ubuntu / Armbian / JetPack 6.x；libgpiod v2.x；config-pin / Jetson.GPIO"
sources:
  - "BeagleBone Black System Reference Manual Rev C（P8/P9 header & pinmux）"
  - "NVIDIA Jetson Linux Developer Guide & Jetson Orin Nano Carrier Board Spec（2026-12 核验）"
  - "LicheeRV Dock / NanoPi / Orange Pi Hardware Documentation（2026-12 核验）"
  - "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson Datasheet Pin Definitions / TRM GPIO 章节（2026-12 核验）"
---

# BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 引脚映射速查表：BeagleBone P9_14（Jetson Orin Nano）

> **适用型号/版本**：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson（代表型号：Jetson Orin Nano）｜ **SDK/工具链**：Debian / Ubuntu / Armbian / JetPack 6.x；libgpiod v2.x；config-pin / Jetson.GPIO ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：Jetson Orin Nano（BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson）
- 芯片/内核：Cortex-A7/A53/A55/A76/A78 + RISC-V（按板卡）
- 存储/SDK 版本：512 MB–16 GB LPDDR/DDR；microSD / eMMC / NVMe 启动；Debian / Ubuntu / Armbian / JetPack 6.x；libgpiod v2.x；config-pin / Jetson.GPIO
- 文档版本：BeagleBone Black System Reference Manual Rev C（P8/P9 header & pinmux）
- 表型/平台组：引脚映射（linux-sbc）
- 核验日期：2026-12-16

## 12 个核心要点

1. **BeagleBone P9_14**：复用/功能为 PWM1A / GPIO1_18（按 SRM）/ GPIO；电气与使用约束：`config-pin P9.14 pwm` 切换功能；3.3V 逻辑；与 capemgr 冲突注意。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
2. **LicheeRV Dock D1**（RISC-V D1 的 40-pin GPIO/I2C/SPI/UART（按载板））：3.3V 逻辑；Tina Linux/OpenWrt 与主线 Linux 设备树引脚命名/编号可能不同；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
3. **调试** 支持 `dmesg -w`、`journalctl -k`、`gpioinfo`、`i2cdetect`；边界条件：先确认驱动 probe 成功，再查引脚复用/电源/上拉；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
4. **SSH / 串口**：复用/功能为默认用户名/密码或串口 console 按厂商文档；电气与使用约束：首次启动可能需要串口或 HDMI 配置 Wi-Fi；修改密码与 SSH 密钥前注意安全。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
5. **摄像头/显示接口**（MIPI-CSI / DSI / HDMI（按板卡））：排线插拔需断电；设备树节点与驱动匹配；Jetson 有专用相机驱动栈；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
6. **BeagleBone P8_11** 支持 GPIO1_13 = 45 / 可选 PWM/GPIO；边界条件：BBB 复用：`config-pin P8.11 gpio|pwm`；注意 capemgr 与设备树 overlay 冲突；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
7. **BeagleBone P8_14 / P8_16**：复用/功能为 GPIO0_26/27（按 SRM）/ GPIO；电气与使用约束：P8 排针复用与 P9 不同；查 BeagleBone Black SRM 表；避免与 HDMI/eMMC 冲突。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
8. **引脚复用冲突**（一个物理引脚常复用 GPIO/I2C/SPI/UART/PWM）：设备树中同时启用冲突外设会导致 probe 失败或引脚不可用；用 `gpioinfo` 查已占用；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
9. **BeagleBone P9_21 / P9_22** 支持 UART2 TX/RX（按 SRM）；边界条件：`config-pin P9.21 uart`；3.3V TTL；调试串口为 UART0 另接；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
10. **BeagleBone ADC P9_39–P9_33**：复用/功能为 AIN0–AIN7（IIO ADC，1.8V 最大输入）；电气与使用约束：模拟输入上限 1.8V，超出会损坏 SoC；接 3.3V/5V 传感器必须分压/运放。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
11. **电源/复位/按键**（DC 12V/USB-C PD、RESET/Recovery 按键、启动介质选择）：供电不足会掉盘/重启；恢复按键进入 Maskrom/FEL/UEFI；先备份镜像；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
12. **Jetson Orin Nano 40-pin** 支持 40-pin 扩展头（3.3V 逻辑，兼容树莓派物理排列）；边界条件：载板差异导致映射不同；用 Jetson.GPIO/gpioinfo，不要直接套树莓派 overlay；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。

## 对照表

| 引脚/焊盘 | 复用与功能 | 电气/约束 | 使用建议 |
| --- | --- | --- | --- |
| BeagleBone P9_14 | PWM1A / GPIO1_18（按 SRM）/ GPIO | 'config-pin P9.14 pwm' 切换功能；3.3V 逻辑；与 capemgr 冲突注意 | 按 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 数据手册确认默认功能/上下拉后使用 |
| LicheeRV Dock D1 | RISC-V D1 的 40-pin GPIO/I2C/SPI/UART（按载板） | 3.3V 逻辑；Tina Linux/OpenWrt 与主线 Linux 设备树引脚命名/编号可能不同 | 按 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 数据手册确认默认功能/上下拉后使用 |
| 调试 | 'dmesg -w'、'journalctl -k'、'gpioinfo'、'i2cdetect' | 先确认驱动 probe 成功，再查引脚复用/电源/上拉 | 按 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 数据手册确认默认功能/上下拉后使用 |
| SSH / 串口 | 默认用户名/密码或串口 console 按厂商文档 | 首次启动可能需要串口或 HDMI 配置 Wi-Fi；修改密码与 SSH 密钥前注意安全 | 按 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 数据手册确认默认功能/上下拉后使用 |
| 摄像头/显示接口 | MIPI-CSI / DSI / HDMI（按板卡） | 排线插拔需断电；设备树节点与驱动匹配；Jetson 有专用相机驱动栈 | 按 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 数据手册确认默认功能/上下拉后使用 |
| BeagleBone P8_11 | GPIO1_13 = 45 / 可选 PWM/GPIO | BBB 复用：'config-pin P8.11 gpio\|pwm'；注意 capemgr 与设备树 overlay 冲突 | 按 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 数据手册确认默认功能/上下拉后使用 |

## 命令 / 代码片段

```bash
# BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 引脚与总线排查片段
gpiodetect
gpioinfo | head -40
i2cdetect -y 1 2>/dev/null || true
ls /dev/spidev* /dev/i2c-* 2>/dev/null || true
cat /proc/device-tree/model 2>/dev/null || true
# 备注：BeagleBone P9_14；修改 /boot/firmware/config.txt 或设备树 overlay 后需重启
```

## 使用与核验建议

本表用于 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 的「BeagleBone P9_14」核对：先确认供电/共地与 Jetson Orin Nano 的默认引脚状态，再按 12 个要点逐项打勾；每改一项只引入一个变量并记录测量结果。

## 易错点与边界条件

- 易错点：`config-pin P9.14 pwm` 切换功能；3.3V 逻辑；与 capemgr 冲突注意。
- 边界条件：3.3V 逻辑；Tina Linux/OpenWrt 与主线 Linux 设备树引脚命名/编号可能不同。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 迁到 Linux pinmux/设备树/工具时：先核对目标平台 Pin Definitions/设备树中与「BeagleBone P9_14」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「BeagleBone P9_14」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

## 来源与口径

- BeagleBone Black System Reference Manual Rev C（P8/P9 header & pinmux）
- NVIDIA Jetson Linux Developer Guide & Jetson Orin Nano Carrier Board Spec（2026-12 核验）
- LicheeRV Dock / NanoPi / Orange Pi Hardware Documentation（2026-12 核验）
- BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson Datasheet Pin Definitions / TRM GPIO 章节（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：引脚映射 / r01-other-sbc-pinout-013](./r01-other-sbc-pinout-013.md)

---

**上一篇**：[BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 引脚映射速](./r01-other-sbc-pinout-009.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 引脚映射速](./r01-other-sbc-pinout-011.md)
