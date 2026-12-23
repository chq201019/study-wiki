---
title: "ESP32-C2/C5/C61/H2/P4 引脚映射速查表：引脚分配与 strapping 检查（ESP32-C2/C5/C61/H2/P4）（ESP32-C2）"
description: "ESP32-C2/C5/C61/H2/P4 引脚映射速查表：引脚分配与 strapping 检查（ESP32-C2/C5/C61/H2/P4）；适用 ESP32-C2 与 ESP-IDF v5.5.x（按型号支持矩阵）。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/引脚映射"
category: "硬件速查表"
platform: "esp32"
sheet_type: "引脚映射"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-C2/C5/C61/H2/P4 / ESP32-C2 / ESP-IDF v5.5.x（按型号支持矩阵）"
sources:
  - "Espressif ESP32-C2 Technical Reference Manual v1.x"
  - "Espressif ESP32-C5 Technical Reference Manual v0.5+ / Datasheet"
  - "Espressif ESP32-C61 / ESP32-H2 / ESP32-P4 Technical Reference Manual（2026-12 核验）"
  - "ESP32-C2/C5/C61/H2/P4 Datasheet Pin Definitions / TRM GPIO 章节（2026-12 核验）"
---

# ESP32-C2/C5/C61/H2/P4 引脚映射速查表：引脚分配与 strapping 检查（ESP32-C2/C5/C61/H2/P4）（ESP32-C2）

> **适用型号/版本**：ESP32-C2/C5/C61/H2/P4（代表型号：ESP32-C2）｜ **SDK/工具链**：ESP-IDF v5.5.x（按型号支持矩阵） ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ESP32-C2（ESP32-C2/C5/C61/H2/P4）
- 芯片/内核：RISC-V 单核/多核（C2/C5/C61/H2/P4 按型号）
- 存储/SDK 版本：Flash/PSRAM 容量按具体模组型号；P4 支持大容量 PSRAM 与 MIPI-DSI/CSI；ESP-IDF v5.5.x（按型号支持矩阵）
- 文档版本：Espressif ESP32-C2 Technical Reference Manual v1.x
- 表型/平台组：引脚映射（esp32）
- 核验日期：2026-12-16

## 12 个核心要点

1. **引脚分配与 strapping 检查（ESP32-C2/C5/C61/H2/P4）**：复用/功能为上电默认电平/BOOT/strapping/Flash 占用/调试脚总则；电气与使用约束：适用 ESP32-C2；3.3V 逻辑；P4 为高性能应用处理器，GPIO 非 5V 容忍；按 Espressif ESP32-C2 Technical Reference Manual v1.x 与板卡原理图逐脚核对，先锁定电源/地/复位/BOOT/调试，再分配通用 IO。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
2. **P4 高性能应用处理器**（ESP32-P4：RISC-V 双核 + LP 核，MIPI-DSI/CSI、USB 2.0 HS、以太网，无 Wi-Fi/BLE）：需外接无线模组（如 C6）；多路电源/上电时序；DDR/PSRAM 与高速接口 PCB 设计复杂；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
3. **Strapping/BOOT 按型号** 支持 C2/C5/C61/H2/P4 的 strapping/下载引脚各不相同；边界条件：硬件设计前从对应型号 Datasheet 建立 strapping 检查表；不要套用 S3/C3 表；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
4. **C2 精简 GPIO/ADC**：复用/功能为 ESP32-C2：RISC-V 单核，GPIO/ADC/SPI/I2C 数量少，无 USB OTG；电气与使用约束：外部 Flash/PSRAM 占用按模组；低引脚数封装需规划；确认 IDF 版本支持。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
5. **下载与调试接口（ESP32-C2/C5/C61/H2/P4）**（GPIO9 / USB Serial/JTAG（按型号））：记录 ESP32-C2/C5/C61/H2/P4 下载/调试引脚、电平与工具链（ESP-IDF v5.5.x（按型号支持矩阵））；保留测试点/排针与恢复路径；避免外围电路把 BOOT/复位脚拉错；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
6. **GPIO2** 支持 ADC / strapping（部分型号）；边界条件：核对目标型号 strapping 表，勿把 strapping 当普通输出强拉；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
7. **串口/总线默认引脚（ESP32-C2/C5/C61/H2/P4）**：复用/功能为 UART TX=GPIO16、RX=GPIO17；I2C SDA=GPIO4、SCL=GPIO5；SPI MOSI=GPIO6、SCK=GPIO2；电气与使用约束：默认引脚仅作起点；实际复用/重映射需按数据手册/设备树核对；3.3V TTL 电平、I2C 4.7kΩ 上拉、SPI 片选上拉与共地。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
8. **MIPI-DSI / CSI（P4）**（显示/摄像头差分接口）：P4 专用；差分对 100Ω 阻抗、等长、少过孔；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
9. **C61 Wi-Fi 6 精简** 支持 ESP32-C61：Wi-Fi 6 + BLE，RISC-V，GPIO/外设按 datasheet；边界条件：与 C6/C5 差异：外设/引脚/内存按型号；查 IDF Supported Targets；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
10. **H2 802.15.4/BLE**：复用/功能为 ESP32-H2：RISC-V，BLE 5 + 802.15.4（Thread/Zigbee），无 Wi-Fi；电气与使用约束：NFC/射频/低功耗；Matter/Thread 终端；引脚/ADC 按 datasheet。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
11. **GPIO5**（I2C SCL（常用））：与 SDA 成对；长线降低速率或减小上拉；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
12. **低功耗/唤醒（ESP32-C2/C5/C61/H2/P4）** 支持 3.3V 逻辑；P4 为高性能应用处理器，GPIO 非 5V 容忍；边界条件：核对睡眠模式关闭的时钟域/内存保持/唤醒源与唤醒时间；进入前处理未用外设与引脚上下拉；断开调试器/LED 实测休眠电流；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。

## 对照表

| 引脚/焊盘 | 复用与功能 | 电气/约束 | 使用建议 |
| --- | --- | --- | --- |
| 引脚分配与 strapping 检查（ESP32-C2/C5/C61/H2/P4） | 上电默认电平/BOOT/strapping/Flash 占用/调试脚总则 | 适用 ESP32-C2；3.3V 逻辑；P4 为高性能应用处理器，GPIO 非 5V 容忍；按 Espressif ESP32-C2 Technical Reference Manual v1.x 与板卡原理图逐脚核对，先锁定电源/地/复位/BOOT/调试，再分配通用 IO | 按 ESP32-C2/C5/C61/H2/P4 数据手册确认默认功能/上下拉后使用 |
| P4 高性能应用处理器 | ESP32-P4：RISC-V 双核 + LP 核，MIPI-DSI/CSI、USB 2.0 HS、以太网，无 Wi-Fi/BLE | 需外接无线模组（如 C6）；多路电源/上电时序；DDR/PSRAM 与高速接口 PCB 设计复杂 | 按 ESP32-C2/C5/C61/H2/P4 数据手册确认默认功能/上下拉后使用 |
| Strapping/BOOT 按型号 | C2/C5/C61/H2/P4 的 strapping/下载引脚各不相同 | 硬件设计前从对应型号 Datasheet 建立 strapping 检查表；不要套用 S3/C3 表 | 按 ESP32-C2/C5/C61/H2/P4 数据手册确认默认功能/上下拉后使用 |
| C2 精简 GPIO/ADC | ESP32-C2：RISC-V 单核，GPIO/ADC/SPI/I2C 数量少，无 USB OTG | 外部 Flash/PSRAM 占用按模组；低引脚数封装需规划；确认 IDF 版本支持 | 按 ESP32-C2/C5/C61/H2/P4 数据手册确认默认功能/上下拉后使用 |
| 下载与调试接口（ESP32-C2/C5/C61/H2/P4） | GPIO9 / USB Serial/JTAG（按型号） | 记录 ESP32-C2/C5/C61/H2/P4 下载/调试引脚、电平与工具链（ESP-IDF v5.5.x（按型号支持矩阵））；保留测试点/排针与恢复路径；避免外围电路把 BOOT/复位脚拉错 | 按 ESP32-C2/C5/C61/H2/P4 数据手册确认默认功能/上下拉后使用 |
| GPIO2 | ADC / strapping（部分型号） | 核对目标型号 strapping 表，勿把 strapping 当普通输出强拉 | 按 ESP32-C2/C5/C61/H2/P4 数据手册确认默认功能/上下拉后使用 |

## 命令 / 代码片段

```c
// ESP32-C2/C5/C61/H2/P4 GPIO / 外设初始化片段（ESP-IDF v5.5，）
#include "driver/gpio.h"
void board_pin_init(void) {
    gpio_config_t io = {
        .pin_bit_mask = 1ULL << 4,          // 以 GPIO4 为例，按表替换
        .mode = GPIO_MODE_INPUT_OUTPUT,
        .pull_up_en = GPIO_PULLUP_ENABLE,
        .pull_down_en = GPIO_PULLDOWN_DISABLE,
        .intr_type = GPIO_INTR_DISABLE
    };
    gpio_config(&io);
    gpio_set_level(GPIO_NUM_4, 1);
    // 外设时钟/驱动按目标外设单独初始化；strapping 引脚先核对启动电平
}
// 备注：引脚分配与 strapping 检查（ESP32-C2/C5/C61/H2/P4）
```

## 使用与核验建议

用于 ESP32-C2/C5/C61/H2/P4 项目评审时，可按「引脚分配与 strapping 检查（ESP32-C2/C5/C61/H2/P4）」逐条对照本表：每条给出设计依据/测试记录/责任人，并确认 ESP32-C2 的引脚占用、电平与 SDK 版本一致后再冻结方案。

## 易错点与边界条件

- 易错点：适用 ESP32-C2；3.3V 逻辑；P4 为高性能应用处理器，GPIO 非 5V 容忍；按 Espressif ESP32-C2 Technical Reference Manual v1.x 与板卡原理图逐脚核对，先锁定电源/地/复位/BOOT/调试，再分配通用 IO。
- 边界条件：需外接无线模组（如 C6）；多路电源/上电时序；DDR/PSRAM 与高速接口 PCB 设计复杂。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 ESP32-C2/C5/C61/H2/P4 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 ESP32-C2/C5/C61/H2/P4 迁到 ESP32-S3 时：先核对目标平台 Pin Definitions/设备树中与「引脚分配与 strapping 检查（ESP32-C2/C5/C61/H2/P4）」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「引脚分配与 strapping 检查（ESP32-C2/C5/C61/H2/P4）」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

## 来源与口径

- Espressif ESP32-C2 Technical Reference Manual v1.x
- Espressif ESP32-C5 Technical Reference Manual v0.5+ / Datasheet
- Espressif ESP32-C61 / ESP32-H2 / ESP32-P4 Technical Reference Manual（2026-12 核验）
- ESP32-C2/C5/C61/H2/P4 Datasheet Pin Definitions / TRM GPIO 章节（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：引脚映射 / r01-esp32-others-pinout-005](./r01-esp32-others-pinout-005.md)

---

**上一篇**：[ESP32-C2/C5/C61/H2/P4 引脚映射速查表：GPIO12 / GPIO13（ES](./r01-esp32-others-pinout-005.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ESP32-C2/C5/C61/H2/P4 引脚映射速查表：GPIO2（ESP32-C5 · R](./r01-esp32-others-pinout-007.md)
