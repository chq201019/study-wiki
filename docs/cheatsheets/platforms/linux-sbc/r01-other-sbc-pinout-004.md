---
title: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 引脚映射速查表：电源/复位/按键（LicheeRV Dock (D1)）"
description: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 引脚映射速查表：电源/复位/按键；适用 LicheeRV Dock (D1) 与 Debian / Ubuntu / Armbian / JetPack 6.x；libgpiod v2.x；config-pin / Jetson.GPIO。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/引脚映射"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "引脚映射"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson / LicheeRV Dock (D1) / Debian / Ubuntu / Armbian / JetPack 6.x；libgpiod v2.x；config-pin / Jetson.GPIO"
sources:
  - "BeagleBone Black System Reference Manual Rev C（P8/P9 header & pinmux）"
  - "NVIDIA Jetson Linux Developer Guide & Jetson Orin Nano Carrier Board Spec（2026-12 核验）"
  - "LicheeRV Dock / NanoPi / Orange Pi Hardware Documentation（2026-12 核验）"
  - "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson Datasheet Pin Definitions / TRM GPIO 章节（2026-12 核验）"
---

# BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 引脚映射速查表：电源/复位/按键（LicheeRV Dock (D1)）

> **适用型号/版本**：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson（代表型号：LicheeRV Dock (D1)）｜ **SDK/工具链**：Debian / Ubuntu / Armbian / JetPack 6.x；libgpiod v2.x；config-pin / Jetson.GPIO ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：LicheeRV Dock (D1)（BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson）
- 芯片/内核：Cortex-A7/A53/A55/A76/A78 + RISC-V（按板卡）
- 存储/SDK 版本：512 MB–16 GB LPDDR/DDR；microSD / eMMC / NVMe 启动；Debian / Ubuntu / Armbian / JetPack 6.x；libgpiod v2.x；config-pin / Jetson.GPIO
- 文档版本：BeagleBone Black System Reference Manual Rev C（P8/P9 header & pinmux）
- 表型/平台组：引脚映射（linux-sbc）
- 核验日期：2026-12-16

## 12 个核心要点

1. **电源/复位/按键**：复用/功能为 DC 12V/USB-C PD、RESET/Recovery 按键、启动介质选择；电气与使用约束：供电不足会掉盘/重启；恢复按键进入 Maskrom/FEL/UEFI；先备份镜像。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
2. **PWM/定时器资源（BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson）**（Cortex-A7/A53/A55/A76/A78 + RISC-V（按板卡） 的定时器/PWM 通道）：按数据手册核对定时器通道与引脚复用；计算频率/分辨率/占空比；注意库/RTOS/系统节拍占用定时器；先 GPIO 翻转验证时基；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
3. **低功耗/唤醒（BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson）** 支持 GPIO 3.3V 逻辑（Jetson 载板按型号）；BeagleBone ADC 1.8V 最大；边界条件：核对睡眠模式关闭的时钟域/内存保持/唤醒源与唤醒时间；进入前处理未用外设与引脚上下拉；断开调试器/LED 实测休眠电流；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
4. **Jetson Orin Nano 40-pin**：复用/功能为 40-pin 扩展头（3.3V 逻辑，兼容树莓派物理排列）；电气与使用约束：载板差异导致映射不同；用 Jetson.GPIO/gpioinfo，不要直接套树莓派 overlay。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
5. **Jetson UART/I2C**（40-pin UART1/I2C2 等（按载板））：需 pinmux 选择对应功能；串口 console 在载板调试口；USB-TTL 3.3V；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
6. **LicheeRV Dock D1** 支持 RISC-V D1 的 40-pin GPIO/I2C/SPI/UART（按载板）；边界条件：3.3V 逻辑；Tina Linux/OpenWrt 与主线 Linux 设备树引脚命名/编号可能不同；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
7. **SSH / 串口**：复用/功能为默认用户名/密码或串口 console 按厂商文档；电气与使用约束：首次启动可能需要串口或 HDMI 配置 Wi-Fi；修改密码与 SSH 密钥前注意安全。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
8. **BeagleBone P9_23 / P9_24**（GPIO1_17 / UART1 TXD（按 SRM））：复用配置看 config-pin；用户组/udev 权限；排针丝印与 P9/P8 编号核对；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
9. **BeagleBone I2C/UART/SPI** 支持 P9_19/P9_20 I2C、P9_24/P9_26 UART1、P9_28–P9_31 SPI1；边界条件：复用密集；使用 `config-pin -q` 查当前功能；同一引脚不能同时给多个外设；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
10. **BeagleBone ADC P9_39–P9_33**：复用/功能为 AIN0–AIN7（IIO ADC，1.8V 最大输入）；电气与使用约束：模拟输入上限 1.8V，超出会损坏 SoC；接 3.3V/5V 传感器必须分压/运放。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
11. **BeagleBone P8_14 / P8_16**（GPIO0_26/27（按 SRM）/ GPIO）：P8 排针复用与 P9 不同；查 BeagleBone Black SRM 表；避免与 HDMI/eMMC 冲突；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
12. **GPIO 全局编号** 支持 Linux 旧 sysfs 编号 vs libgpiod chip+offset；边界条件：现代内核推荐 libgpiod；不要硬编码旧 sysfs 编号，芯片/内核版本变化会变；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。

## 对照表

| 引脚/焊盘 | 复用与功能 | 电气/约束 | 使用建议 |
| --- | --- | --- | --- |
| 电源/复位/按键 | DC 12V/USB-C PD、RESET/Recovery 按键、启动介质选择 | 供电不足会掉盘/重启；恢复按键进入 Maskrom/FEL/UEFI；先备份镜像 | 按 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 数据手册确认默认功能/上下拉后使用 |
| PWM/定时器资源（BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson） | Cortex-A7/A53/A55/A76/A78 + RISC-V（按板卡） 的定时器/PWM 通道 | 按数据手册核对定时器通道与引脚复用；计算频率/分辨率/占空比；注意库/RTOS/系统节拍占用定时器；先 GPIO 翻转验证时基 | 按 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 数据手册确认默认功能/上下拉后使用 |
| 低功耗/唤醒（BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson） | GPIO 3.3V 逻辑（Jetson 载板按型号）；BeagleBone ADC 1.8V 最大 | 核对睡眠模式关闭的时钟域/内存保持/唤醒源与唤醒时间；进入前处理未用外设与引脚上下拉；断开调试器/LED 实测休眠电流 | 按 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 数据手册确认默认功能/上下拉后使用 |
| Jetson Orin Nano 40-pin | 40-pin 扩展头（3.3V 逻辑，兼容树莓派物理排列） | 载板差异导致映射不同；用 Jetson.GPIO/gpioinfo，不要直接套树莓派 overlay | 按 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 数据手册确认默认功能/上下拉后使用 |
| Jetson UART/I2C | 40-pin UART1/I2C2 等（按载板） | 需 pinmux 选择对应功能；串口 console 在载板调试口；USB-TTL 3.3V | 按 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 数据手册确认默认功能/上下拉后使用 |
| LicheeRV Dock D1 | RISC-V D1 的 40-pin GPIO/I2C/SPI/UART（按载板） | 3.3V 逻辑；Tina Linux/OpenWrt 与主线 Linux 设备树引脚命名/编号可能不同 | 按 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 数据手册确认默认功能/上下拉后使用 |

## 命令 / 代码片段

```bash
# BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 引脚与总线排查片段
gpiodetect
gpioinfo | head -40
i2cdetect -y 1 2>/dev/null || true
ls /dev/spidev* /dev/i2c-* 2>/dev/null || true
cat /proc/device-tree/model 2>/dev/null || true
# 备注：电源/复位/按键；修改 /boot/firmware/config.txt 或设备树 overlay 后需重启
```

## 使用与核验建议

在 LicheeRV Dock (D1) 上落实「电源/复位/按键」时，建议先跑最小例程验证时钟与串口，再接入本表列出的外设/命令；遇到异常按「供电→时钟→复位/BOOT→引脚复用→电平→协议」顺序排除。

## 易错点与边界条件

- 易错点：供电不足会掉盘/重启；恢复按键进入 Maskrom/FEL/UEFI；先备份镜像。
- 边界条件：按数据手册核对定时器通道与引脚复用；计算频率/分辨率/占空比；注意库/RTOS/系统节拍占用定时器；先 GPIO 翻转验证时基。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 迁到 Linux pinmux/设备树/工具时：先核对目标平台 Pin Definitions/设备树中与「电源/复位/按键」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「电源/复位/按键」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：引脚映射 / r01-other-sbc-pinout-022](./r01-other-sbc-pinout-022.md)

---

**上一篇**：[BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 引脚映射速](./r01-other-sbc-pinout-003.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 引脚映射速](./r01-other-sbc-pinout-005.md)
