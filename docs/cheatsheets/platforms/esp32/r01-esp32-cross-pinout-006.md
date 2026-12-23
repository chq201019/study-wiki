---
title: "ESP32 家族跨型号引脚映射速查表：串口/总线默认引脚（ESP32 家族跨型号）（ESP32 classic / S2 / S3 / C3 / C6 / C2 / C5 / C61 / H2 / P4）"
description: "ESP32 家族跨型号引脚映射速查表：串口/总线默认引脚（ESP32 家族跨型号）；适用 ESP32 classic / S2 / S3 / C3 / C6 / C2 / C5 / C61 / H2 / P4 与 ESP-IDF v5.5.x 多目标构建 / arduino-esp32 3.3.x。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/引脚映射"
category: "硬件速查表"
platform: "esp32"
sheet_type: "引脚映射"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32 家族跨型号 / ESP32 classic / S2 / S3 / C3 / C6 / C2 / C5 / C61 / H2 / P4 / ESP-IDF v5.5.x 多目标构建 / arduino-esp32 3.3.x"
sources:
  - "Espressif ESP-IDF v5.5 Programming Guide, Supported Targets & Migration Guides"
  - "Espressif ESP32 / S2 / S3 / C3 / C6 Datasheet & TRM（2026-12 核验版）"
  - "ESP-IDF Migration Guides: ESP32 to ESP32-S2/S3/C3/C6"
  - "ESP32 家族跨型号 Datasheet Pin Definitions / TRM GPIO 章节（2026-12 核验）"
---

# ESP32 家族跨型号引脚映射速查表：串口/总线默认引脚（ESP32 家族跨型号）（ESP32 classic / S2 / S3 / C3 / C6 / C2 / C5 / C61 / H2 / P4）

> **适用型号/版本**：ESP32 家族跨型号（代表型号：ESP32 classic / S2 / S3 / C3 / C6 / C2 / C5 / C61 / H2 / P4）｜ **SDK/工具链**：ESP-IDF v5.5.x 多目标构建 / arduino-esp32 3.3.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ESP32 classic / S2 / S3 / C3 / C6 / C2 / C5 / C61 / H2 / P4（ESP32 家族跨型号）
- 芯片/内核：Xtensa LX6/LX7 与 RISC-V 32-bit 混合
- 存储/SDK 版本：Flash 2–16 MB、PSRAM 0–16 MB、SRAM 400–768 KB（按型号）；ESP-IDF v5.5.x 多目标构建 / arduino-esp32 3.3.x
- 文档版本：Espressif ESP-IDF v5.5 Programming Guide, Supported Targets & Migration Guides
- 表型/平台组：引脚映射（esp32）
- 核验日期：2026-12-16

## 12 个核心要点

1. **串口/总线默认引脚（ESP32 家族跨型号）**：复用/功能为 UART TX=GPIO43（S3）/ GPIO21（C3）、RX=GPIO44（S3）/ GPIO20（C3）；I2C SDA=GPIO8（S3）/ GPIO4（C3）、SCL=GPIO9（S3）/ GPIO5（C3）；SPI MOSI=GPIO11、SCK=GPIO12；电气与使用约束：默认引脚仅作起点；实际复用/重映射需按数据手册/设备树核对；3.3V TTL 电平、I2C 4.7kΩ 上拉、SPI 片选上拉与共地。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
2. **下载与调试接口（ESP32 家族跨型号）**（GPIO0/GPIO9 / JTAG/USB Serial-JTAG）：记录 ESP32 家族跨型号下载/调试引脚、电平与工具链（ESP-IDF v5.5.x 多目标构建 / arduino-esp32 3.3.x）；保留测试点/排针与恢复路径；避免外围电路把 BOOT/复位脚拉错；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
3. **PWM/定时器资源（ESP32 家族跨型号）** 支持 Xtensa LX6/LX7 与 RISC-V 32-bit 混合的定时器/PWM 通道；边界条件：按数据手册核对定时器通道与引脚复用；计算频率/分辨率/占空比；注意库/RTOS/系统节拍占用定时器；先 GPIO 翻转验证时基；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
4. **电源与去耦（ESP32 家族跨型号）**：复用/功能为 VDD/GND/VDDA/IO 电压域与去耦；电气与使用约束：全家族 3.3V 逻辑，GPIO 非 5V 容忍；strapping 与 Flash/PSRAM 占用引脚各不相同；每路电源就近 100nF + 1uF/10uF；模拟/射频电源滤波；大电流外设独立供电并与主控共地。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
5. **IDF target 与分区**（idf.py set-target esp32/esp32s2/esp32s3/esp32c3/esp32c6；分区表/bootloader 偏移不同）：切换 target 需 fullclean；Flash/PSRAM 配置、分区表与镜像偏移按目标生成；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
6. **封装/模组** 支持 WROOM/WROVER/MINI/裸片；边界条件：天线净空、Flash/PSRAM 引脚与模组尺寸不同；PCB 不可直接换封装；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
7. **GPIO26–GPIO37**：复用/功能为 S3 Flash/PSRAM 占用；classic Flash 为 GPIO6–11；电气与使用约束：N16R8 等 Octal PSRAM 模组占用更多引脚，迁移前核对模组型号。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
8. **USB**（S2/S3 USB OTG；C3/C6 USB Serial/JTAG；classic 无原生 USB）：USB 烧录/日志方案随型号变化；驱动与 udev 规则不同；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
9. **GPIO9** 支持 S3 I2C SCL 常用；C3/C6 BOOT；边界条件：S3→C3/C6 迁移时 GPIO9 是 BOOT 下载脚，不能直接沿用 I2C SCL；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
10. **低功耗/唤醒（ESP32 家族跨型号）**：复用/功能为全家族 3.3V 逻辑，GPIO 非 5V 容忍；strapping 与 Flash/PSRAM 占用引脚各不相同；电气与使用约束：核对睡眠模式关闭的时钟域/内存保持/唤醒源与唤醒时间；进入前处理未用外设与引脚上下拉；断开调试器/LED 实测休眠电流。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
11. **无线协议对照**（classic Wi-Fi+BTC/BLE；S2 Wi-Fi only；S3 Wi-Fi+BLE；C3 Wi-Fi+BLE；C6 Wi-Fi6+BLE+802.15.4；H2 BLE+802.15.4；P4 无无线）：按协议选型；Classic 蓝牙仅 classic；Matter/Thread 选 C6/H2；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
12. **GPIO43 / GPIO44** 支持 S3 UART0 TX/RX；ESP32 classic 为 GPIO1/GPIO3；边界条件：UART0 默认引脚不同；改板时同步更新串口丝印与测试点；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。

## 对照表

| 引脚/焊盘 | 复用与功能 | 电气/约束 | 使用建议 |
| --- | --- | --- | --- |
| 串口/总线默认引脚（ESP32 家族跨型号） | UART TX=GPIO43（S3）/ GPIO21（C3）、RX=GPIO44（S3）/ GPIO20（C3）；I2C SDA=GPIO8（S3）/ GPIO4（C3）、SCL=GPIO9（S3）/ GPIO5（C3）；SPI MOSI=GPIO11、SCK=GPIO12 | 默认引脚仅作起点；实际复用/重映射需按数据手册/设备树核对；3.3V TTL 电平、I2C 4.7kΩ 上拉、SPI 片选上拉与共地 | 按 ESP32 家族跨型号数据手册确认默认功能/上下拉后使用 |
| 下载与调试接口（ESP32 家族跨型号） | GPIO0/GPIO9 / JTAG/USB Serial-JTAG | 记录 ESP32 家族跨型号下载/调试引脚、电平与工具链（ESP-IDF v5.5.x 多目标构建 / arduino-esp32 3.3.x）；保留测试点/排针与恢复路径；避免外围电路把 BOOT/复位脚拉错 | 按 ESP32 家族跨型号数据手册确认默认功能/上下拉后使用 |
| PWM/定时器资源（ESP32 家族跨型号） | Xtensa LX6/LX7 与 RISC-V 32-bit 混合的定时器/PWM 通道 | 按数据手册核对定时器通道与引脚复用；计算频率/分辨率/占空比；注意库/RTOS/系统节拍占用定时器；先 GPIO 翻转验证时基 | 按 ESP32 家族跨型号数据手册确认默认功能/上下拉后使用 |
| 电源与去耦（ESP32 家族跨型号） | VDD/GND/VDDA/IO 电压域与去耦 | 全家族 3.3V 逻辑，GPIO 非 5V 容忍；strapping 与 Flash/PSRAM 占用引脚各不相同；每路电源就近 100nF + 1uF/10uF；模拟/射频电源滤波；大电流外设独立供电并与主控共地 | 按 ESP32 家族跨型号数据手册确认默认功能/上下拉后使用 |
| IDF target 与分区 | idf.py set-target esp32/esp32s2/esp32s3/esp32c3/esp32c6；分区表/bootloader 偏移不同 | 切换 target 需 fullclean；Flash/PSRAM 配置、分区表与镜像偏移按目标生成 | 按 ESP32 家族跨型号数据手册确认默认功能/上下拉后使用 |
| 封装/模组 | WROOM/WROVER/MINI/裸片 | 天线净空、Flash/PSRAM 引脚与模组尺寸不同；PCB 不可直接换封装 | 按 ESP32 家族跨型号数据手册确认默认功能/上下拉后使用 |

## 命令 / 代码片段

```c
// ESP32 家族跨型号 GPIO / 外设初始化片段（ESP-IDF v5.5，）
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
// 备注：串口/总线默认引脚（ESP32 家族跨型号）
```

## 使用与核验建议

把本表当作 ESP32 家族跨型号的「串口/总线默认引脚（ESP32 家族跨型号）」检查单：硬件上先查 ESP32 classic / S2 / S3 / C3 / C6 / C2 / C5 / C61 / H2 / P4 的引脚复用/电平与去耦，软件上再核对时钟、初始化顺序与错误处理，最后用逻辑分析仪或示波器复测。

## 易错点与边界条件

- 易错点：默认引脚仅作起点；实际复用/重映射需按数据手册/设备树核对；3.3V TTL 电平、I2C 4.7kΩ 上拉、SPI 片选上拉与共地。
- 边界条件：记录 ESP32 家族跨型号下载/调试引脚、电平与工具链（ESP-IDF v5.5.x 多目标构建 / arduino-esp32 3.3.x）；保留测试点/排针与恢复路径；避免外围电路把 BOOT/复位脚拉错。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 ESP32 家族跨型号对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 ESP32 classic 迁到 ESP32-S3 时：先核对目标平台 Pin Definitions/设备树中与「串口/总线默认引脚（ESP32 家族跨型号）」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「串口/总线默认引脚（ESP32 家族跨型号）」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

## 来源与口径

- Espressif ESP-IDF v5.5 Programming Guide, Supported Targets & Migration Guides
- Espressif ESP32 / S2 / S3 / C3 / C6 Datasheet & TRM（2026-12 核验版）
- ESP-IDF Migration Guides: ESP32 to ESP32-S2/S3/C3/C6
- ESP32 家族跨型号 Datasheet Pin Definitions / TRM GPIO 章节（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：引脚映射 / r01-esp32-cross-pinout-001](./r01-esp32-cross-pinout-001.md)

---

**上一篇**：[ESP32 家族跨型号引脚映射速查表：RF 天线/模组对照（ESP32 classic / S](./r01-esp32-cross-pinout-005.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ESP32 家族跨型号移植/验证速查表：从 ESP32-S3 迁到 ESP32-C6：GPIO](./r01-esp32-cross-porting-001.md)
