---
title: "跨平台移植指南+验证清单模块接线速查表：USB-TTL 模块（CP2102/CH340/FT232）（跨平台）（ESP32 ↔ STM32 / RP2040 ↔ STM32 / AVR ↔ 8051 / nRF ↔ STM32 / MCU ↔ Linux SBC / 同系列跨型号）"
description: "跨平台移植指南+验证清单模块接线速查表：USB-TTL 模块（CP2102/CH340/FT232）（跨平台）；适用 ESP32 ↔ STM32 / RP2040 ↔ STM32 / AVR ↔ 8051 / nRF ↔ STM32 / MCU ↔ Linux SBC / 同系列跨型号与源/目标平台官方 SDK 与工具链 2026-12 核验版。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/模块接线"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "模块接线"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "跨平台移植指南+验证清单 / ESP32 ↔ STM32 / RP2040 ↔ STM32 / AVR ↔ 8051 / nRF ↔ STM32 / MCU ↔ Linux SBC / 同系列跨型号 / 源/目标平台官方 SDK 与工具链 2026-12 核验版"
sources:
  - "源平台与目标平台官方 Datasheet / Reference Manual / SDK Docs（2026-12 核验）"
  - "各平台 Migration Guide / Porting Guide（ESP-IDF / STM32 AN / Zephyr / pico-sdk）"
  - "各平台 Errata 与官方 Hardware Design Guide"
  - "跨平台移植指南+验证清单 硬件设计指南与模块数据手册（2026-12 核验）"
---

# 跨平台移植指南+验证清单模块接线速查表：USB-TTL 模块（CP2102/CH340/FT232）（跨平台）（ESP32 ↔ STM32 / RP2040 ↔ STM32 / AVR ↔ 8051 / nRF ↔ STM32 / MCU ↔ Linux SBC / 同系列跨型号）

> **适用型号/版本**：跨平台移植指南+验证清单（代表型号：ESP32 ↔ STM32 / RP2040 ↔ STM32 / AVR ↔ 8051 / nRF ↔ STM32 / MCU ↔ Linux SBC / 同系列跨型号）｜ **SDK/工具链**：源/目标平台官方 SDK 与工具链 2026-12 核验版 ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ESP32 ↔ STM32 / RP2040 ↔ STM32 / AVR ↔ 8051 / nRF ↔ STM32 / MCU ↔ Linux SBC / 同系列跨型号（跨平台移植指南+验证清单）
- 芯片/内核：源平台→目标平台迁移步骤、差异对照与验收清单
- 存储/SDK 版本：按平台；源/目标平台官方 SDK 与工具链 2026-12 核验版
- 文档版本：源平台与目标平台官方 Datasheet / Reference Manual / SDK Docs（2026-12 核验）
- 表型/平台组：模块接线（cross-platform）
- 核验日期：2026-12-16

## 12 个核心要点

1. **USB-TTL 模块（CP2102/CH340/FT232）（跨平台）**：推荐接线 TXD↔目标 RX，RXD↔目标 TX，GND↔GND；VCC 按需（3.3V/5V 跳线）；电气要求：逻辑电平选择 3.3V/5V 匹配目标；不要双电源倒灌；驱动安装；施工提示：调试/烧录串口；波特率；自动复位 DTR/RTS；共地；串口被占用。
2. **I2C 多路复用器 TCA9548A（跨平台）** 接线：VCC→3.3/5V，GND→GND，SDA/SCL→主 I2C，SC0–SC7→各从机 SDA/SCL；A0–A2→地址配置；电平/上拉/供电约束：3.3V 逻辑；上拉 4.7kΩ；地址 0x70–0x77；主总线与子总线上拉注意；注意：解决多个同地址传感器；通道选择寄存器；电平匹配；线长/电容；上电前用万用表核对 VCC-GND 不短路。
3. **SX1262/LLCC68 LoRa SPI（跨平台）** — VCC→3.3V，GND→GND，SCK/MISO/MOSI/NSS→SPI；BUSY/DIO1/RST→GPIO；边界条件：3.3V 逻辑；发射电流峰值约 100mA+ 加储能电容；天线 50Ω 匹配；易错点：SPI 时序/驱动；频段法规/天线；BUSY 轮询；休眠电流；首次接线先只接电源与地，确认无发热再接入信号线。
4. **HX711 称重（跨平台）**：推荐接线 VCC→3.3/5V，GND→GND，DT/SCK→GPIO；E+/E-/A+/A-→称重传感器；电气要求：模块逻辑按供电；AVDD 噪声敏感；传感器屏蔽线；施工提示：SCK 时序/刷新率 10/80Hz；校准/去皮；温漂；共模干扰。
5. **电平转换模块（TXS0108E/BSS138）（跨平台）** 接线：低压侧 VCCA→3.3V，高压侧 VCCB→5V，GND→GND；A 侧↔B 侧对应通道；电平/上拉/供电约束：VCCA≤VCCB；开漏/推挽支持按芯片；上拉/速率限制；注意：I2C 用 BSS138 双向模块；SPI/UART 高速选 TXS0108/74LVC；方向/使能/上拉；上电前用万用表核对 VCC-GND 不短路。
6. **HC-SR04（跨平台）** — VCC→5V，GND→GND，TRIG→GPIO，ECHO→分压/电平转换到 3.3V（5V 平台可直接）；边界条件：ECHO 为 5V 输出：3.3V MCU 必须分压；ADC/GPIO 耐压核对；易错点：定时器输入捕获/时间测量精度；超时；测量间隔 ≥60ms；首次接线先只接电源与地，确认无发热再接入信号线。
7. **隔离模块（光耦/数字隔离器/隔离 DC-DC）（跨平台）**：推荐接线逻辑侧 VCC/GND 与现场侧 VISO/GNDI 分开；信号经光耦/隔离芯片；电气要求：两侧地必须隔离（不要共地）；隔离耐压/爬电距离；速率匹配；施工提示：RS485/CAN/工业 IO 隔离；共模/浪涌；隔离电源功率/纹波。
8. **MPU6050（跨平台）** 接线：VCC→3V3，GND→GND，SDA/SCL→I2C；INT→GPIO；电平/上拉/供电约束：3.3V；地址 0x68/0x69；5V 平台需电平转换；注意：软件/硬件 I2C；中断唤醒；校准与滤波；上电前用万用表核对 VCC-GND 不短路。
9. **HC-05/HC-06 蓝牙串口模块（跨平台）** — VCC→5V/3.3V（按底板），GND→GND，TXD↔RXD 交叉；KEY/EN 可选；边界条件：模块 UART 常为 3.3V TTL；5V 平台 TX 到模块 RX 需分压；VCC 按底板（裸模块 3.3V）；易错点：AT 模式/配对/波特率 9600/38400；默认密码；状态脚；共地；首次接线先只接电源与地，确认无发热再接入信号线。
10. **触摸屏/矩阵键盘（跨平台）**：推荐接线 VCC→3.3V/5V，GND→GND，CS/CLK/DIN/DOUT/IRQ→SPI 或行列 GPIO；电气要求：逻辑电平按模块；上拉 10k；触摸屏 3.3V 常见；施工提示：XPT2046/FT6236 驱动；坐标校准；消抖/扫描；中断/轮询。
11. **VL53L0X 激光测距（跨平台）** 接线：VCC→3.3V，GND→GND，SDA/SCL→I2C；XSHUT→GPIO（多颗地址修改）；电平/上拉/供电约束：3.3V 逻辑；地址默认 0x29；2.8V/3.3V 供电按模块；注意：多颗需 XSHUT 改地址；测量模式/校准；视场/反射率影响；上电前用万用表核对 VCC-GND 不短路。
12. **电源模块（Buck/Boost/LDO/USB PD）（跨平台）** — 输入/输出按模块规格；GND 共地；使能/反馈/采样电阻按模块；边界条件：电压/电流额定留余量；输入输出电容；电感/散热；纹波；易错点：数字电路与电机/灯带分开供电；上电时序/软启动；USB PD 需协议芯片；首次接线先只接电源与地，确认无发热再接入信号线。

## 对照表

| 模块/外设 | 接线/引脚 | 电平/上拉/供电 | 注意事项 |
| --- | --- | --- | --- |
| USB-TTL 模块（CP2102/CH340/FT232）（跨平台） | TXD↔目标 RX，RXD↔目标 TX，GND↔GND；VCC 按需（3.3V/5V 跳线） | 逻辑电平选择 3.3V/5V 匹配目标；不要双电源倒灌；驱动安装 | 调试/烧录串口；波特率；自动复位 DTR/RTS；共地；串口被占用 |
| I2C 多路复用器 TCA9548A（跨平台） | VCC→3.3/5V，GND→GND，SDA/SCL→主 I2C，SC0–SC7→各从机 SDA/SCL；A0–A2→地址配置 | 3.3V 逻辑；上拉 4.7kΩ；地址 0x70–0x77；主总线与子总线上拉注意 | 解决多个同地址传感器；通道选择寄存器；电平匹配；线长/电容 |
| SX1262/LLCC68 LoRa SPI（跨平台） | VCC→3.3V，GND→GND，SCK/MISO/MOSI/NSS→SPI；BUSY/DIO1/RST→GPIO | 3.3V 逻辑；发射电流峰值约 100mA+ 加储能电容；天线 50Ω 匹配 | SPI 时序/驱动；频段法规/天线；BUSY 轮询；休眠电流 |
| HX711 称重（跨平台） | VCC→3.3/5V，GND→GND，DT/SCK→GPIO；E+/E-/A+/A-→称重传感器 | 模块逻辑按供电；AVDD 噪声敏感；传感器屏蔽线 | SCK 时序/刷新率 10/80Hz；校准/去皮；温漂；共模干扰 |
| 电平转换模块（TXS0108E/BSS138）（跨平台） | 低压侧 VCCA→3.3V，高压侧 VCCB→5V，GND→GND；A 侧↔B 侧对应通道 | VCCA≤VCCB；开漏/推挽支持按芯片；上拉/速率限制 | I2C 用 BSS138 双向模块；SPI/UART 高速选 TXS0108/74LVC；方向/使能/上拉 |
| HC-SR04（跨平台） | VCC→5V，GND→GND，TRIG→GPIO，ECHO→分压/电平转换到 3.3V（5V 平台可直接） | ECHO 为 5V 输出：3.3V MCU 必须分压；ADC/GPIO 耐压核对 | 定时器输入捕获/时间测量精度；超时；测量间隔 ≥60ms |

## 命令 / 代码片段

```bash
# 跨平台检查片段：跨平台移植指南+验证清单
# 先确认平台 A 与平台 B 的引脚/电平/工具链版本，再按本表对照
# 备注：USB-TTL 模块（CP2102/CH340/FT232）（跨平台）
printf '%s\n' "对照本表逐项验证：引脚复用 -> 电平/上拉 -> 时钟 -> 外设寄存器 -> 工具链命令" 
```

## 使用与核验建议

本表用于跨平台移植指南+验证清单的「USB-TTL 模块（CP2102/CH340/FT232）（跨平台）」核对：先确认供电/共地与 ESP32 ↔ STM32 / RP2040 ↔ STM32 / AVR ↔ 8051 / nRF ↔ STM32 / MCU ↔ Linux SBC / 同系列跨型号的默认引脚状态，再按 12 个要点逐项打勾；每改一项只引入一个变量并记录测量结果。

## 易错点与边界条件

- 易错点：调试/烧录串口；波特率；自动复位 DTR/RTS；共地；串口被占用。
- 边界条件：3.3V 逻辑；上拉 4.7kΩ；地址 0x70–0x77；主总线与子总线上拉注意。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以跨平台移植指南+验证清单对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 ATmega328P 迁到 STC8 时：先核对目标平台 Pin Definitions/设备树中与「USB-TTL 模块（CP2102/CH340/FT232）（跨平台）」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「USB-TTL 模块（CP2102/CH340/FT232）（跨平台）」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

## 来源与口径

- 源平台与目标平台官方 Datasheet / Reference Manual / SDK Docs（2026-12 核验）
- 各平台 Migration Guide / Porting Guide（ESP-IDF / STM32 AN / Zephyr / pico-sdk）
- 各平台 Errata 与官方 Hardware Design Guide
- 跨平台移植指南+验证清单硬件设计指南与模块数据手册（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：模块接线 / r01-cross-porting-wiring-002](./r01-cross-porting-wiring-002.md)

---

**上一篇**：[跨平台移植指南+验证清单模块接线速查表：EEPROM 24C02/AT24C256（跨平台）（](./r01-cross-porting-wiring-005.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[跨平台工具链命令 API 对照速查表：文件系统/存储卡（ESP-IDF / STM32CubeI](./r01-cross-toolchain-api-001.md)
