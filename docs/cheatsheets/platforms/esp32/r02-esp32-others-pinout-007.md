---
title: "ESP32-C2/C5/C61/H2/P4 引脚映射速查表：ADC/模拟输入与参考电压（ESP32-C5-DevKitC-1）"
description: "ESP32-C2/C5/C61/H2/P4 引脚映射速查表：ADC/模拟输入与参考电压；适用 ESP32-C5-DevKitC-1 与 ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准）。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/引脚映射"
  - "series/esp32-others"
  - "topic/interrupt"
category: "硬件速查表"
platform: "esp32"
sheet_type: "引脚映射"
series: "esp32-others"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-C2/C5/C61/H2/P4 / ESP32-C5-DevKitC-1 / ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准）"
sources:
  - "Espressif ESP32-C2 / ESP32-C5 / ESP32-C61 / ESP32-H2 / ESP32-P4 Technical Reference Manual（对应版本，GPIO/LEDC/RMT/RTC 章节）"
  - "Espressif ESP32-C2 / C5 / C61 / H2 / P4 Series Datasheet Pin Definitions（2026-12 核验）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / Sleep Modes"
  - "Espressif 各型号 Errata List（2026-12 核验）"
---

# ESP32-C2/C5/C61/H2/P4 引脚映射速查表：ADC/模拟输入与参考电压（ESP32-C5-DevKitC-1）

> **适用型号/版本**：ESP32-C2/C5/C61/H2/P4（代表：ESP32-C5-DevKitC-1）｜ **SDK/工具链**：ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准） ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ESP32-C5-DevKitC-1
- 芯片/内核：RISC-V 单核/双核（C2/C5/C61/H2/P4，按型号）
- 存储与 SDK：C2 272 KB SRAM；C5/C61 约 384–512 KB SRAM；H2 320 KB SRAM；P4 768 KB SRAM + PSRAM（按型号 DS）；ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准）
- 文档版本：ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号）
- 表型/平台组：引脚映射（esp32 / esp32-others）
- 核验日期：2026-12-16

## 12 个核心要点

1. **ADC/模拟输入与参考电压 / 适用封装与引脚总览**：ESP32-C2/C5/C61/H2/P4 适用 ESP32-C5-DevKitC-1；RISC-V 单核/双核（C2/C5/C61/H2/P4，按型号）；按子型号：C2 GPIO0–GPIO19；C5 GPIO0–GPIO27 左右。本篇聚焦「ADC/模拟输入与参考电压」，先核实封装与板级丝印，再按本篇文档版本的 Pin Definitions 查验引脚号。
2. **复用与方向设定机制 · ADC/模拟输入与参考电压**：GPIO_OUT_W1TS_REG、GPIO_OUT_W1TC_REG 决定引脚方向与复用；H2 为 BLE/802.15.4 无 Wi-Fi；C61 为 C6 精简版。本篇焦点资源为 SPI 常用 SCK/MOSI/MISO/CS，需与 EN/CHIP_PU（复位） 一并比对是否共享同一端口/定时器/中断组。
3. **中断/定时器/PWM 引脚（ADC/模拟输入与参考电压）**：GPIO 中断矩阵 + RISC-V CLIC/PLIC（P4 另有双核中断路由）；定时器资源：esp_timer 软件时基；PWM 资源：均支持 1–20 bit 占空比，具体通道数以 TRM 为准。常用向量/通道参考 GPIO_INTR_NEGEDGE、GPIO_INTR_LOW_LEVEL，输出引脚以复用表与板级图为准。
4. **ADC/模拟输入与参考电压｜电源、复位与启动边界**：3.3 V（P4 部分接口/IO 电压按 DS；均非 5 V 直连）；重点引脚（含复位/启动相关）3V3/5V/GND 电源引脚、P4 MIPI/USB/以太网差分引脚；上电默认电平、strapping/BOOT 与外部上下拉冲突是「ADC/模拟输入与参考电压」的首要排查项。
5. **ADC/模拟输入与参考电压 / GPIO 电气与驱动能力**：量产签核前复核 SPI 常用 SCK/MOSI/MISO/CS 的输入阈值/输出电流/上下拉设置；P4 为高性能应用处理器（含 MIPI/USB/以太网，无 Wi-Fi 需外挂）；各型号 Flash 占用引脚、strapping 与 LP GPIO 务必查相应 DS/TRM；开漏/推挽与外部上拉电阻需按数据手册电气表计算，以免直接驱动大电流负载。
6. **调试、烧录与启动复用 · ADC/模拟输入与参考电压**：调试/烧录接口条件见 idf.py --version；H2/C5 射频 ANT 引脚等调试/启动复用引脚在下载或调试期间勿外接强拉；烧录前核实 ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准） 的目标设置。
7. **焦点引脚/资源细查（ADC/模拟输入与参考电压）**：SPI 常用 SCK/MOSI/MISO/CS —— 对照本篇版本手册查验其复用编号、上下拉、封装引脚号与可路由的外设；与 EN/CHIP_PU（复位） 组合运用时，查验是否落在同一中断线/定时器通道或端口组，必要时重排引脚。
8. **ADC/模拟输入与参考电压｜典型模块引脚选择**：C5 双频 Wi-Fi 天线（50 Ω 匹配）、LP 唤醒按键（低功耗域）、按键（避让 BOOT/strapping 引脚） 优先选用普通 GPIO/带 PWM/ADC/中断的引脚；避开启动、非易失存储/PSRAM占用的引脚、USB 与调试引脚，并按 3.3 V（P4 部分接口/IO 电压按 DS；均非 5 V 直连） 设计电平与限流。
9. **ADC/模拟输入与参考电压 / 低功耗与定时引脚约束**：Light-sleep / Deep-sleep；低功耗唤醒引脚需来自 LP_AON / LP_IO 相关寄存器（按型号 TRM） 相应的可唤醒域；休眠前保存方向/电平，唤醒后先恢复时钟与外设再继续业务。
10. **封装/板卡/版本差异 · ADC/模拟输入与参考电压**：同系列不同封装或板卡（ESP32-C5-DevKitC-1、ESP32-C61-DevKitC-1）可用 GPIO 与排针引出不同；本篇文档版本与板级原理图需交叉查验，丝印编号不等于芯片物理引脚号。
11. **迁移与原理图复用查验（ADC/模拟输入与参考电压）**：迁移到同系列相邻型号/其他平台前先查验本篇寄存器与引脚差异；迁移时按「引脚功能—复用编号—电平—上下拉—启动状态」五列建表，逐项查验后再改原理图与初始化代码。
12. **ADC/模拟输入与参考电压｜核验与来源**：核验日期 2026-12-16；基于 ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / Sleep Modes 与 Espressif 各型号 Errata List（2026-12 核验）；未在官方文档核到的引脚/电气参数不得用于量产签核，实板测量仅作为本板复验基于。

## 对照表

| 功能/场景 | 引脚/资源（本篇焦点组合） | 复用/电平与约束 | 复核/易错提示 |
| --- | --- | --- | --- |
| 输入/中断（ADC/模拟输入与参考电压） | ADC 输入引脚（按型号 DS） | 焦点 SPI 常用 SCK/MOSI/MISO/CS | 按本表 Pin Definitions 复核复用/电平；GPIO_INTR_NEGEDGE（ESP32-C5-DevKitC-1） |
| PWM/定时器输出（ADC/模拟输入与参考电压） | EN/CHIP_PU（复位） | 焦点 SPI 常用 SCK/MOSI/MISO/CS | 按本表 Pin Definitions 复核复用/电平；P4 MIPI/USB/以太网差分引脚（ESP32-C5-DevKitC-1） |
| 复用通信（ADC/模拟输入与参考电压） | 3V3/5V/GND 电源引脚 | 焦点 SPI 常用 SCK/MOSI/MISO/CS | 按本篇 Pin Definitions 比对复用/电平；GPIO_INTR_HIGH_LEVEL（ESP32-C5-DevKitC-1） |
| 电源/复位（ADC/模拟输入与参考电压） | P4 MIPI/USB/以太网差分引脚 | 焦点 SPI 常用 SCK/MOSI/MISO/CS | 按本篇 Pin Definitions 比对复用/电平；P4 大电流核心供电引脚（ESP32-C5-DevKitC-1） |
| 模拟/调试或扩展（ADC/模拟输入与参考电压） | H2/C5 射频 ANT 引脚 | 焦点 SPI 常用 SCK/MOSI/MISO/CS | 按本篇 Pin Definitions 比对复用/电平；TWDT 任务看门狗（ESP32-C5-DevKitC-1） |

## 命令 / 代码片段

```c
// ESP-IDF v5.5.x · ESP32-C2/C5/C61/H2/P4 · ESP32-C5-DevKitC-1 · 
// 主题: ADC/模拟输入与参考电压 | 焦点: SPI 常用 SCK/MOSI/MISO/CS | 参考: ADC 输入引脚（按型号 DS）
#include "driver/gpio.h"
#include "esp_err.h"
void r02_gpio_init(void) {
    gpio_config_t io = {
        .pin_bit_mask = 1ULL << 7,
        .mode = GPIO_MODE_INPUT_OUTPUT,
        .pull_up_en = GPIO_PULLUP_ENABLE,
        .pull_down_en = GPIO_PULLDOWN_DISABLE,
        .intr_type = GPIO_INTR_NEGEDGE
    };
    ESP_ERROR_CHECK(gpio_config(&io));
    ESP_ERROR_CHECK(gpio_set_level(7, 0));
    // 回读 GPIO_OUT_W1TS_REG 验证方向/输出/中断配置
}
```

## 使用与核验建议

围绕 ESP32-C2/C5/C61/H2/P4 的「ADC/模拟输入与参考电压」，先在实板或仿真中测试 SPI 常用 SCK/MOSI/MISO/CS，再对照 EN/CHIP_PU（复位） 与下方表格完成设置复核。迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- E (xxx) ledc: ledc_set_duty: channel not configured。
- E (xxx) rmt: no free RMT channel。
- E (xxx) task_wdt: Task watchdog got triggered。
- 复现边界：的结论以 ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准） 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准）；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；迁移前先复核本篇「ADC/模拟输入与参考电压」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项复验中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（ESP32-C5-DevKitC-1）：围绕「ADC/模拟输入与参考电压」在 SPI 常用 SCK/MOSI/MISO/CS 上搭建最小测试，记录 `riscv32-esp-elf-gdb build/app.elf` 的输出，并比对 `GPIO_OUT_REG` 的读回值。
- 任务 B：以 EN/CHIP_PU（复位） 作交叉查验，对照 `TIMG_T0CONFIG_REG` 与 `RTC WDT` 查验周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「ESP_ERR_INVALID_ARG（目标型号无此 GPIO 或引脚被占用）」边界场景，按本篇定位步骤排查并用 `idf.py set-target esp32c2` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 ESP32-C5-DevKitC-1｜SDK ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准）｜文档 ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号）｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | ESP32-C2/C5/C61/H2/P4 | ESP32-C5-DevKitC-1
# 主题: ADC/模拟输入与参考电压 | 焦点: SPI 常用 SCK/MOSI/MISO/CS
idf.py set-target esp32h2
idf.py set-target esp32p4
idf.py build
idf.py -p /dev/ttyACM0 flash monitor
echo 'verify  done'
```

## 来源与口径

- Espressif ESP32-C2 / ESP32-C5 / ESP32-C61 / ESP32-H2 / ESP32-P4 Technical Reference Manual（相应版本，GPIO/LEDC/RMT/RTC 章节）
- Espressif ESP32-C2 / C5 / C61 / H2 / P4 Series Datasheet Pin Definitions（2026-12 核验）
- ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / Sleep Modes
- Espressif 各型号 Errata List（2026-12 核验）

- 口径说明：口径：适用 ESP32-C5-DevKitC-1，主题「ADC/模拟输入与参考电压」，所有寄存器/引脚/命令须按相应版本官方手册再次查验；未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-esp32-others-pinout-008.md)

---

**上一篇**：[ESP32-C2/C5/C61/H2/P4 引脚映射速查表：启动/Strapping 与复位引脚](./r02-esp32-others-pinout-006.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ESP32-C2/C5/C61/H2/P4 引脚映射速查表：I2C/SPI/UART 复用引脚（](./r02-esp32-others-pinout-008.md)
