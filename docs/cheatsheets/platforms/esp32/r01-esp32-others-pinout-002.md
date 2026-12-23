---
title: "ESP32-C2/C5/C61/H2/P4 引脚映射速查表：GPIO2（ESP32-C5）"
description: "ESP32-C2/C5/C61/H2/P4 引脚映射速查表：GPIO2；适用 ESP32-C5 与 ESP-IDF v5.5.x（按型号支持矩阵）。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/引脚映射"
category: "硬件速查表"
platform: "esp32"
sheet_type: "引脚映射"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-C2/C5/C61/H2/P4 / ESP32-C5 / ESP-IDF v5.5.x（按型号支持矩阵）"
sources:
  - "Espressif ESP32-C2 Technical Reference Manual v1.x"
  - "Espressif ESP32-C5 Technical Reference Manual v0.5+ / Datasheet"
  - "Espressif ESP32-C61 / ESP32-H2 / ESP32-P4 Technical Reference Manual（2026-12 核验）"
  - "ESP32-C2/C5/C61/H2/P4 Datasheet Pin Definitions / TRM GPIO 章节（2026-12 核验）"
---

# ESP32-C2/C5/C61/H2/P4 引脚映射速查表：GPIO2（ESP32-C5）

> **适用型号/版本**：ESP32-C2/C5/C61/H2/P4（代表型号：ESP32-C5）｜ **SDK/工具链**：ESP-IDF v5.5.x（按型号支持矩阵） ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ESP32-C5（ESP32-C2/C5/C61/H2/P4）
- 芯片/内核：RISC-V 单核/多核（C2/C5/C61/H2/P4 按型号）
- 存储/SDK 版本：Flash/PSRAM 容量按具体模组型号；P4 支持大容量 PSRAM 与 MIPI-DSI/CSI；ESP-IDF v5.5.x（按型号支持矩阵）
- 文档版本：Espressif ESP32-C2 Technical Reference Manual v1.x
- 表型/平台组：引脚映射（esp32）
- 核验日期：2026-12-16

## 12 个核心要点

1. **GPIO2**：复用/功能为 ADC / strapping（部分型号）；电气与使用约束：核对目标型号 strapping 表，勿把 strapping 当普通输出强拉。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
2. **GPIO8**（strapping（C2/C5/C6 等）/ 通用）：上电电平影响启动；外部避免强驱动；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
3. **低功耗/唤醒（ESP32-C2/C5/C61/H2/P4）** 支持 3.3V 逻辑；P4 为高性能应用处理器，GPIO 非 5V 容忍；边界条件：核对睡眠模式关闭的时钟域/内存保持/唤醒源与唤醒时间；进入前处理未用外设与引脚上下拉；断开调试器/LED 实测休眠电流；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
4. **H2 802.15.4/BLE**：复用/功能为 ESP32-H2：RISC-V，BLE 5 + 802.15.4（Thread/Zigbee），无 Wi-Fi；电气与使用约束：NFC/射频/低功耗；Matter/Thread 终端；引脚/ADC 按 datasheet。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
5. **GPIO1**（ADC1 / 通用 IO（按型号））：模拟输入范围 0–VDD33；外接 5V 需分压/电平转换；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
6. **低功耗/LP 域** 支持 C6/C5/C61/H2 有 LP 核/LP GPIO（按型号）；P4 有 LP 核；边界条件：低功耗模式/唤醒源/电流按型号实测；LP 引脚与主核共享需配置；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
7. **MIPI-DSI / CSI（P4）**：复用/功能为显示/摄像头差分接口；电气与使用约束：P4 专用；差分对 100Ω 阻抗、等长、少过孔。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
8. **ADC/模拟输入（ESP32-C2/C5/C61/H2/P4）**（12-bit SAR ADC（通道数与通道映射按型号数据手册））：核对输入量程、参考电压、采样时间与校准；高阻信号源加运放缓冲/RC 滤波；模拟电源去耦；输入不得超 VDD/VREF；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
9. **串口/总线默认引脚（ESP32-C2/C5/C61/H2/P4）** 支持 UART TX=GPIO16、RX=GPIO17；I2C SDA=GPIO4、SCL=GPIO5；SPI MOSI=GPIO6、SCK=GPIO2；边界条件：默认引脚仅作起点；实际复用/重映射需按数据手册/设备树核对；3.3V TTL 电平、I2C 4.7kΩ 上拉、SPI 片选上拉与共地；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
10. **C5 双频 Wi-Fi 6**：复用/功能为 ESP32-C5：Wi-Fi 6 2.4/5GHz + BLE，RISC-V，GPIO 按封装；电气与使用约束：5GHz 射频/天线设计；双频共存；早期文档/SDK 版本需核对官方最新版。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
11. **GPIO7**（SPI MISO / 通用）：SPI 主入从出；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
12. **封装/模组** 支持 ESP32-C2/C5/C61/H2/P4 的模组与裸片封装/引脚/Flash 配置不同；边界条件：PCB 设计与贴片前核对模组 datasheet/封装图；不要直接替换模组；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。

## 对照表

| 引脚/焊盘 | 复用与功能 | 电气/约束 | 使用建议 |
| --- | --- | --- | --- |
| GPIO2 | ADC / strapping（部分型号） | 核对目标型号 strapping 表，勿把 strapping 当普通输出强拉 | 按 ESP32-C2/C5/C61/H2/P4 数据手册确认默认功能/上下拉后使用 |
| GPIO8 | strapping（C2/C5/C6 等）/ 通用 | 上电电平影响启动；外部避免强驱动 | 按 ESP32-C2/C5/C61/H2/P4 数据手册确认默认功能/上下拉后使用 |
| 低功耗/唤醒（ESP32-C2/C5/C61/H2/P4） | 3.3V 逻辑；P4 为高性能应用处理器，GPIO 非 5V 容忍 | 核对睡眠模式关闭的时钟域/内存保持/唤醒源与唤醒时间；进入前处理未用外设与引脚上下拉；断开调试器/LED 实测休眠电流 | 按 ESP32-C2/C5/C61/H2/P4 数据手册确认默认功能/上下拉后使用 |
| H2 802.15.4/BLE | ESP32-H2：RISC-V，BLE 5 + 802.15.4（Thread/Zigbee），无 Wi-Fi | NFC/射频/低功耗；Matter/Thread 终端；引脚/ADC 按 datasheet | 按 ESP32-C2/C5/C61/H2/P4 数据手册确认默认功能/上下拉后使用 |
| GPIO1 | ADC1 / 通用 IO（按型号） | 模拟输入范围 0–VDD33；外接 5V 需分压/电平转换 | 按 ESP32-C2/C5/C61/H2/P4 数据手册确认默认功能/上下拉后使用 |
| 低功耗/LP 域 | C6/C5/C61/H2 有 LP 核/LP GPIO（按型号）；P4 有 LP 核 | 低功耗模式/唤醒源/电流按型号实测；LP 引脚与主核共享需配置 | 按 ESP32-C2/C5/C61/H2/P4 数据手册确认默认功能/上下拉后使用 |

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
// 备注：GPIO2
```

## 使用与核验建议

本表用于 ESP32-C2/C5/C61/H2/P4 的「GPIO2」核对：先确认供电/共地与 ESP32-C5 的默认引脚状态，再按 12 个要点逐项打勾；每改一项只引入一个变量并记录测量结果。

## 易错点与边界条件

- 易错点：核对目标型号 strapping 表，勿把 strapping 当普通输出强拉。
- 边界条件：上电电平影响启动；外部避免强驱动。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 ESP32-C2/C5/C61/H2/P4 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 ESP32-C2/C5/C61/H2/P4 迁到 ESP32-S3 时：先核对目标平台 Pin Definitions/设备树中与「GPIO2」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「GPIO2」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：引脚映射 / r01-esp32-others-pinout-015](./r01-esp32-others-pinout-015.md)

---

**上一篇**：[ESP32-C2/C5/C61/H2/P4 引脚映射速查表：GPIO18–GPIO23（ESP3](./r01-esp32-others-pinout-001.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ESP32-C2/C5/C61/H2/P4 引脚映射速查表：封装/模组（ESP32-C61](./r01-esp32-others-pinout-003.md)
