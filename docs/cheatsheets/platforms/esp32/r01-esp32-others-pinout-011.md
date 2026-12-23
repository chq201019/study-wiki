---
title: "ESP32-C2/C5/C61/H2/P4 引脚映射速查表：C61 Wi-Fi 6 精简（ESP32-C2）"
description: "ESP32-C2/C5/C61/H2/P4 引脚映射速查表：C61 Wi-Fi 6 精简；适用 ESP32-C2 与 ESP-IDF v5.5.x（按型号支持矩阵）。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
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

# ESP32-C2/C5/C61/H2/P4 引脚映射速查表：C61 Wi-Fi 6 精简（ESP32-C2）

> **适用型号/版本**：ESP32-C2/C5/C61/H2/P4（代表型号：ESP32-C2）｜ **SDK/工具链**：ESP-IDF v5.5.x（按型号支持矩阵） ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ESP32-C2（ESP32-C2/C5/C61/H2/P4）
- 芯片/内核：RISC-V 单核/多核（C2/C5/C61/H2/P4 按型号）
- 存储/SDK 版本：Flash/PSRAM 容量按具体模组型号；P4 支持大容量 PSRAM 与 MIPI-DSI/CSI；ESP-IDF v5.5.x（按型号支持矩阵）
- 文档版本：Espressif ESP32-C2 Technical Reference Manual v1.x
- 表型/平台组：引脚映射（esp32）
- 核验日期：2026-12-16

## 12 个核心要点

1. **C61 Wi-Fi 6 精简**：复用/功能为 ESP32-C61：Wi-Fi 6 + BLE，RISC-V，GPIO/外设按 datasheet；电气与使用约束：与 C6/C5 差异：外设/引脚/内存按型号；查 IDF Supported Targets。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
2. **H2 802.15.4/BLE**（ESP32-H2：RISC-V，BLE 5 + 802.15.4（Thread/Zigbee），无 Wi-Fi）：NFC/射频/低功耗；Matter/Thread 终端；引脚/ADC 按 datasheet；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
3. **无线/射频差异** 支持 C2/C5/C61 Wi-Fi；C6 Wi-Fi6+802.15.4；H2 BLE+802.15.4；P4 无无线；边界条件：按协议选型；射频认证/天线净空/共存；P4 外挂无线需 UART/SPI/SDIO；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
4. **GPIO18–GPIO23**：复用/功能为 SPI/通用 GPIO（按封装）；电气与使用约束：不同封装引出不同，画板前核对模组 pinout。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
5. **Flash/PSRAM/存储占用（ESP32-C2/C5/C61/H2/P4）**（Flash/PSRAM 容量按具体模组型号；P4 支持大容量 PSRAM 与 MIPI-DSI/CSI）：模组内部 Flash/PSRAM 占用引脚禁止外接；核对分区表/链接脚本/擦写保护与启动偏移；Flash 写期间注意取指停顿/断电保护；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
6. **低功耗/LP 域** 支持 C6/C5/C61/H2 有 LP 核/LP GPIO（按型号）；P4 有 LP 核；边界条件：低功耗模式/唤醒源/电流按型号实测；LP 引脚与主核共享需配置；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
7. **EN / 3V3 / GND**：复用/功能为复位与电源；电气与使用约束：3.3V 逻辑；C5/P4 等高性能型号注意峰值电流与多路电源上电时序。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
8. **GPIO3**（通用 GPIO / PWM）：LEDC/PWM 输出；驱动感性负载需 MOSFET/续流；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
9. **低功耗/唤醒（ESP32-C2/C5/C61/H2/P4）** 支持 3.3V 逻辑；P4 为高性能应用处理器，GPIO 非 5V 容忍；边界条件：核对睡眠模式关闭的时钟域/内存保持/唤醒源与唤醒时间；进入前处理未用外设与引脚上下拉；断开调试器/LED 实测休眠电流；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
10. **GPIO4**：复用/功能为 I2C SDA（常用）；电气与使用约束：4.7kΩ 上拉至 3.3V；多从机地址避免冲突。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
11. **GPIO9**（BOOT / strapping（C2/C5 等））：拉低进入下载模式；具体按型号文档；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
12. **C2 精简 GPIO/ADC** 支持 ESP32-C2：RISC-V 单核，GPIO/ADC/SPI/I2C 数量少，无 USB OTG；边界条件：外部 Flash/PSRAM 占用按模组；低引脚数封装需规划；确认 IDF 版本支持；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。

## 对照表

| 引脚/焊盘 | 复用与功能 | 电气/约束 | 使用建议 |
| --- | --- | --- | --- |
| C61 Wi-Fi 6 精简 | ESP32-C61：Wi-Fi 6 + BLE，RISC-V，GPIO/外设按 datasheet | 与 C6/C5 差异：外设/引脚/内存按型号；查 IDF Supported Targets | 按 ESP32-C2/C5/C61/H2/P4 数据手册确认默认功能/上下拉后使用 |
| H2 802.15.4/BLE | ESP32-H2：RISC-V，BLE 5 + 802.15.4（Thread/Zigbee），无 Wi-Fi | NFC/射频/低功耗；Matter/Thread 终端；引脚/ADC 按 datasheet | 按 ESP32-C2/C5/C61/H2/P4 数据手册确认默认功能/上下拉后使用 |
| 无线/射频差异 | C2/C5/C61 Wi-Fi；C6 Wi-Fi6+802.15.4；H2 BLE+802.15.4；P4 无无线 | 按协议选型；射频认证/天线净空/共存；P4 外挂无线需 UART/SPI/SDIO | 按 ESP32-C2/C5/C61/H2/P4 数据手册确认默认功能/上下拉后使用 |
| GPIO18–GPIO23 | SPI/通用 GPIO（按封装） | 不同封装引出不同，画板前核对模组 pinout | 按 ESP32-C2/C5/C61/H2/P4 数据手册确认默认功能/上下拉后使用 |
| Flash/PSRAM/存储占用（ESP32-C2/C5/C61/H2/P4） | Flash/PSRAM 容量按具体模组型号；P4 支持大容量 PSRAM 与 MIPI-DSI/CSI | 模组内部 Flash/PSRAM 占用引脚禁止外接；核对分区表/链接脚本/擦写保护与启动偏移；Flash 写期间注意取指停顿/断电保护 | 按 ESP32-C2/C5/C61/H2/P4 数据手册确认默认功能/上下拉后使用 |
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
// 备注：C61 Wi-Fi 6 精简
```

## 使用与核验建议

把本表当作 ESP32-C2/C5/C61/H2/P4 的「C61 Wi-Fi 6 精简」检查单：硬件上先查 ESP32-C2 的引脚复用/电平与去耦，软件上再核对时钟、初始化顺序与错误处理，最后用逻辑分析仪或示波器复测。

## 易错点与边界条件

- 易错点：与 C6/C5 差异：外设/引脚/内存按型号；查 IDF Supported Targets。
- 边界条件：NFC/射频/低功耗；Matter/Thread 终端；引脚/ADC 按 datasheet。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 ESP32-C2/C5/C61/H2/P4 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 ESP32-C2/C5/C61/H2/P4 迁到 ESP32-S3 时：先核对目标平台 Pin Definitions/设备树中与「C61 Wi-Fi 6 精简」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「C61 Wi-Fi 6 精简」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：引脚映射 / r01-esp32-others-pinout-016](./r01-esp32-others-pinout-016.md)

---

**上一篇**：[ESP32-C2/C5/C61/H2/P4 引脚映射速查表：ADC/模拟输入（ESP32-C2/](./r01-esp32-others-pinout-010.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ESP32-C2/C5/C61/H2/P4 引脚映射速查表：C2 精简 GPIO/ADC（ESP](./r01-esp32-others-pinout-012.md)
