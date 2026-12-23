---
title: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 引脚映射速查表：Flash/PSRAM/存储占用（BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson）（Orange Pi 5）"
description: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 引脚映射速查表：Flash/PSRAM/存储占用（BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson）；适用 Orange Pi 5 与 Debian / Ubuntu / Armbian / JetPack 6.x；libgpiod v2.x；config-pin / Jetson.GPIO。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/引脚映射"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "引脚映射"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson / Orange Pi 5 / Debian / Ubuntu / Armbian / JetPack 6.x；libgpiod v2.x；config-pin / Jetson.GPIO"
sources:
  - "BeagleBone Black System Reference Manual Rev C（P8/P9 header & pinmux）"
  - "NVIDIA Jetson Linux Developer Guide & Jetson Orin Nano Carrier Board Spec（2026-12 核验）"
  - "LicheeRV Dock / NanoPi / Orange Pi Hardware Documentation（2026-12 核验）"
  - "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson Datasheet Pin Definitions / TRM GPIO 章节（2026-12 核验）"
---

# BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 引脚映射速查表：Flash/PSRAM/存储占用（BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson）（Orange Pi 5）

> **适用型号/版本**：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson（代表型号：Orange Pi 5）｜ **SDK/工具链**：Debian / Ubuntu / Armbian / JetPack 6.x；libgpiod v2.x；config-pin / Jetson.GPIO ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：Orange Pi 5（BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson）
- 芯片/内核：Cortex-A7/A53/A55/A76/A78 + RISC-V（按板卡）
- 存储/SDK 版本：512 MB–16 GB LPDDR/DDR；microSD / eMMC / NVMe 启动；Debian / Ubuntu / Armbian / JetPack 6.x；libgpiod v2.x；config-pin / Jetson.GPIO
- 文档版本：BeagleBone Black System Reference Manual Rev C（P8/P9 header & pinmux）
- 表型/平台组：引脚映射（linux-sbc）
- 核验日期：2026-12-16

## 12 个核心要点

1. **Flash/PSRAM/存储占用（BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson）**：复用/功能为 512 MB–16 GB LPDDR/DDR；microSD / eMMC / NVMe 启动；电气与使用约束：模组内部 Flash/PSRAM 占用引脚禁止外接；核对分区表/链接脚本/擦写保护与启动偏移；Flash 写期间注意取指停顿/断电保护。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
2. **电气与驱动能力（BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson）**（GPIO 电平/驱动电流/上下拉/开漏/耐压）：GPIO 不可直接驱动电机/继电器/大电流 LED；用 MOSFET/三极管/驱动芯片，感性负载并续流二极管；5V 与 3.3V 模块间做电平转换并共地；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
3. **下载与调试接口（BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson）** 支持 microSD / eMMC / UART / UART console / SSH；边界条件：记录 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 下载/调试引脚、电平与工具链（Debian / Ubuntu / Armbian / JetPack 6.x；libgpiod v2.x；config-pin / Jet）；保留测试点/排针与恢复路径；避免外围电路把 BOOT/复位脚拉错；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
4. **BeagleBone ADC P9_39–P9_33**：复用/功能为 AIN0–AIN7（IIO ADC，1.8V 最大输入）；电气与使用约束：模拟输入上限 1.8V，超出会损坏 SoC；接 3.3V/5V 传感器必须分压/运放。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
5. **Jetson pinmux**（`jetson-io.py` / device tree overlay 配置）：载板引脚功能由 pinmux 决定；修改后需重启；JetPack 6.x 与旧版差异；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
6. **摄像头/显示接口** 支持 MIPI-CSI / DSI / HDMI（按板卡）；边界条件：排线插拔需断电；设备树节点与驱动匹配；Jetson 有专用相机驱动栈；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
7. **PWM / CAN**：复用/功能为 PWM sysfs/cdev；CAN 需 MCP2515/SPI 或板载 CAN 控制器；电气与使用约束：启用 overlay 与 120Ω 终端；`ip link set can0 up type can bitrate 500000`。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
8. **BeagleBone P9_12**（GPIO1_28 = 60（Linux 全局编号）/ GPIO）：BBB 3.3V 逻辑；默认功能由 pinmux 决定，`config-pin P9.12 gpio` 切换；需先安装 universal-io；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
9. **电源/复位/按键** 支持 DC 12V/USB-C PD、RESET/Recovery 按键、启动介质选择；边界条件：供电不足会掉盘/重启；恢复按键进入 Maskrom/FEL/UEFI；先备份镜像；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
10. **GPIO 全局编号**：复用/功能为 Linux 旧 sysfs 编号 vs libgpiod chip+offset；电气与使用约束：现代内核推荐 libgpiod；不要硬编码旧 sysfs 编号，芯片/内核版本变化会变。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
11. **BeagleBone P8_11**（GPIO1_13 = 45 / 可选 PWM/GPIO）：BBB 复用：`config-pin P8.11 gpio|pwm`；注意 capemgr 与设备树 overlay 冲突；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
12. **LicheeRV Dock D1** 支持 RISC-V D1 的 40-pin GPIO/I2C/SPI/UART（按载板）；边界条件：3.3V 逻辑；Tina Linux/OpenWrt 与主线 Linux 设备树引脚命名/编号可能不同；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。

## 对照表

| 引脚/焊盘 | 复用与功能 | 电气/约束 | 使用建议 |
| --- | --- | --- | --- |
| Flash/PSRAM/存储占用（BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson） | 512 MB–16 GB LPDDR/DDR；microSD / eMMC / NVMe 启动 | 模组内部 Flash/PSRAM 占用引脚禁止外接；核对分区表/链接脚本/擦写保护与启动偏移；Flash 写期间注意取指停顿/断电保护 | 按 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 数据手册确认默认功能/上下拉后使用 |
| 电气与驱动能力（BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson） | GPIO 电平/驱动电流/上下拉/开漏/耐压 | GPIO 不可直接驱动电机/继电器/大电流 LED；用 MOSFET/三极管/驱动芯片，感性负载并续流二极管；5V 与 3.3V 模块间做电平转换并共地 | 按 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 数据手册确认默认功能/上下拉后使用 |
| 下载与调试接口（BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson） | microSD / eMMC / UART / UART console / SSH | 记录 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 下载/调试引脚、电平与工具链（Debian / Ubuntu / Armbian / JetPack 6.x；libgpiod v2.x；config-pin / Jet）；保留测试点/排针与恢复路径；避免外围电路把 BOOT/复位脚拉错 | 按 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 数据手册确认默认功能/上下拉后使用 |
| BeagleBone ADC P9_39–P9_33 | AIN0–AIN7（IIO ADC，1.8V 最大输入） | 模拟输入上限 1.8V，超出会损坏 SoC；接 3.3V/5V 传感器必须分压/运放 | 按 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 数据手册确认默认功能/上下拉后使用 |
| Jetson pinmux | 'jetson-io.py' / device tree overlay 配置 | 载板引脚功能由 pinmux 决定；修改后需重启；JetPack 6.x 与旧版差异 | 按 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 数据手册确认默认功能/上下拉后使用 |
| 摄像头/显示接口 | MIPI-CSI / DSI / HDMI（按板卡） | 排线插拔需断电；设备树节点与驱动匹配；Jetson 有专用相机驱动栈 | 按 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 数据手册确认默认功能/上下拉后使用 |

## 命令 / 代码片段

```bash
# BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 引脚与总线排查片段
gpiodetect
gpioinfo | head -40
i2cdetect -y 1 2>/dev/null || true
ls /dev/spidev* /dev/i2c-* 2>/dev/null || true
cat /proc/device-tree/model 2>/dev/null || true
# 备注：Flash/PSRAM/存储占用（BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson）；修改 /boot/firmware/config.txt 或设备树 overlay 后需重启
```

## 使用与核验建议

把本表与相邻的引脚映射/外设/错误码表配合使用：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 的「Flash/PSRAM/存储占用（BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson）」往往牵涉时钟、复用与电平三处约束，Orange Pi 5 上板前请逐项核对并保存测量截图/日志摘要。

## 易错点与边界条件

- 易错点：模组内部 Flash/PSRAM 占用引脚禁止外接；核对分区表/链接脚本/擦写保护与启动偏移；Flash 写期间注意取指停顿/断电保护。
- 边界条件：GPIO 不可直接驱动电机/继电器/大电流 LED；用 MOSFET/三极管/驱动芯片，感性负载并续流二极管；5V 与 3.3V 模块间做电平转换并共地。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 迁到 Linux pinmux/设备树/工具时：先核对目标平台 Pin Definitions/设备树中与「Flash/PSRAM/存储占用（BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson）」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「Flash/PSRAM/存储占用（BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson）」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：引脚映射 / r01-other-sbc-pinout-005](./r01-other-sbc-pinout-005.md)

---

**上一篇**：[BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 引脚映射速](./r01-other-sbc-pinout-016.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 引脚映射速](./r01-other-sbc-pinout-018.md)
