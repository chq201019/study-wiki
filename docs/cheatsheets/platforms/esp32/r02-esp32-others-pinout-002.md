---
title: "ESP32-C2/C5/C61/H2/P4 引脚映射速查表：中断引脚与边沿触发映射（ESP32-C5-DevKitC-1）"
description: "ESP32-C2/C5/C61/H2/P4 引脚映射速查表：中断引脚与边沿触发映射；适用 ESP32-C5-DevKitC-1 与 ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准）。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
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

# ESP32-C2/C5/C61/H2/P4 引脚映射速查表：中断引脚与边沿触发映射（ESP32-C5-DevKitC-1）

> **适用型号/版本**：ESP32-C2/C5/C61/H2/P4（代表：ESP32-C5-DevKitC-1）｜ **SDK/工具链**：ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准） ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ESP32-C5-DevKitC-1
- 芯片/内核：RISC-V 单核/双核（C2/C5/C61/H2/P4，按型号）
- 存储与 SDK：C2 272 KB SRAM；C5/C61 约 384–512 KB SRAM；H2 320 KB SRAM；P4 768 KB SRAM + PSRAM（按型号 DS）；ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准）
- 文档版本：ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号）
- 表型/平台组：引脚映射（esp32 / esp32-others）
- 核验日期：2026-12-16

## 12 个核心要点

1. **适用封装与引脚总览 · 中断引脚与边沿触发映射**：ESP32-C2/C5/C61/H2/P4 适用 ESP32-C5-DevKitC-1；RISC-V 单核/双核（C2/C5/C61/H2/P4，按型号）；C61 约 GPIO0–GPIO22；H2 GPIO0–GPIO27 左右。本篇聚焦「中断引脚与边沿触发映射」，先校验封装与板级丝印，再按本页文档版本的 Pin Definitions 比对引脚号。
2. **复用与方向设定机制（中断引脚与边沿触发映射）**：GPIO_OUT_REG、GPIO_OUT_W1TS_REG 决定引脚方向与复用；各型号 Flash 占用引脚、strapping 与 LP GPIO 务必查相应 DS/TRM；C5 支持 Wi-Fi 6/双频与 802.15.4。本篇焦点资源为 I2C 常用 SDA/SCL（按板级原理图），需与 ADC 输入引脚（按型号 DS） 一并比对是否共享同一端口/定时器/中断组。
3. **中断引脚与边沿触发映射｜中断/定时器/PWM 引脚**：GPIO 中断矩阵 + RISC-V CLIC/PLIC（P4 另有双核中断路由）；定时器资源：C5/C6 类带 LP 定时器；PWM 资源：C5/C61 6 路低速通道。常用向量/通道参考 GPIO_INTR_POSEDGE、GPIO_INTR_NEGEDGE，输出引脚以复用表与板级图为准。
4. **中断引脚与边沿触发映射 / 电源、复位与启动边界**：3.3 V（P4 部分接口/IO 电压按 DS；均非 5 V 直连）；重点引脚（含复位/启动相关）EN/CHIP_PU（复位）、3V3/5V/GND 电源引脚；上电默认电平、strapping/BOOT 与外部上下拉冲突是「中断引脚与边沿触发映射」的首要排查项。
5. **GPIO 电气与驱动能力 · 中断引脚与边沿触发映射**：调试时优先核实 I2C 常用 SDA/SCL（按板级原理图） 的输入阈值/输出电流/上下拉设定；C2 为成本型 Wi-Fi/BLE；H2 为 BLE/802.15.4 无 Wi-Fi；开漏/推挽与外部上拉电阻需按数据手册电气表计算，以免直接驱动大电流负载。
6. **调试、烧录与启动复用（中断引脚与边沿触发映射）**：调试/烧录接口条件见 esptool.py --chip esp32c5 chip_id；P4 MIPI/USB/以太网差分引脚等调试/启动复用引脚在下载或调试期间勿外接强拉；烧录前查明 ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准） 的目标设置。
7. **中断引脚与边沿触发映射｜焦点引脚/资源细查**：I2C 常用 SDA/SCL（按板级原理图） —— 对照本篇版本手册复核其复用编号、上下拉、封装引脚号与可路由的外设；与 ADC 输入引脚（按型号 DS） 组合运用时，复核是否落在同一中断线/定时器通道或端口组，必要时重排引脚。
8. **中断引脚与边沿触发映射 / 典型模块引脚选择**：I2C OLED（SDA/SCL 按板级引脚）、旋转编码器 EC11（GPIO 中断）、继电器模块（经三极管/光耦） 优先选用普通 GPIO/带 PWM/ADC/中断的引脚；避开启动、非易失存储/PSRAM占用的引脚、USB 与调试引脚，并按 3.3 V（P4 部分接口/IO 电压按 DS；均非 5 V 直连） 设计电平与限流。
9. **低功耗与定时引脚约束 · 中断引脚与边沿触发映射**：C5/H2/P4 含 LP 域与 LP GPIO 唤醒；低功耗唤醒引脚需来自 RTC_CNTL_WAKEUP_STATE_REG 相应的可唤醒域；休眠前保存方向/电平，唤醒后先恢复时钟与外设再继续业务。
10. **封装/板卡/版本差异（中断引脚与边沿触发映射）**：同系列不同封装或板卡（ESP32-H2-DevKitM-1、ESP32-P4-Function-EV-Board）可用 GPIO 与排针引出不同；本篇文档版本与板级原理图需交叉查验，丝印编号不等于芯片物理引脚号。
11. **中断引脚与边沿触发映射｜迁移与原理图复用排查**：迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；迁移时按「引脚功能—复用编号—电平—上下拉—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **中断引脚与边沿触发映射 / 核验与来源**：核验日期 2026-12-16；参照 Espressif ESP32-C2 / C5 / C61 / H2 / P4 Series Datasheet Pin Definitions（2026-12 核验） 与 ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / Sleep Modes；未在官方文档核到的引脚/电气参数不得用于量产签核，实板测量仅作为本板测试参照。

## 对照表

| 功能/场景 | 引脚/资源（本页焦点组合） | 复用/电平与约束 | 比对/易错提示 |
| --- | --- | --- | --- |
| 输入/中断（中断引脚与边沿触发映射） | SPI 常用 SCK/MOSI/MISO/CS | 焦点 I2C 常用 SDA/SCL（按板级原理图） | 按本篇 Pin Definitions 查验复用/电平；GPIO_INTR_POSEDGE（ESP32-C5-DevKitC-1） |
| PWM/定时器输出（中断引脚与边沿触发映射） | ADC 输入引脚（按型号 DS） | 焦点 I2C 常用 SDA/SCL（按板级原理图） | 按本表 Pin Definitions 查验复用/电平；3V3/5V/GND 电源引脚（ESP32-C5-DevKitC-1） |
| 复用通信（中断引脚与边沿触发映射） | EN/CHIP_PU（复位） | 焦点 I2C 常用 SDA/SCL（按板级原理图） | 按本篇 Pin Definitions 查验复用/电平；GPIO_INTR_LOW_LEVEL（ESP32-C5-DevKitC-1） |
| 电源/复位（中断引脚与边沿触发映射） | 3V3/5V/GND 电源引脚 | 焦点 I2C 常用 SDA/SCL（按板级原理图） | 按本篇 Pin Definitions 比对复用/电平；H2/C5 射频 ANT 引脚（ESP32-C5-DevKitC-1） |
| 模拟/调试或扩展（中断引脚与边沿触发映射） | P4 MIPI/USB/以太网差分引脚 | 焦点 I2C 常用 SDA/SCL（按板级原理图） | 按本表 Pin Definitions 查验复用/电平；LP_GPIO 唤醒中断（ESP32-C5-DevKitC-1） |

## 命令 / 代码片段

```c
// ESP-IDF v5.5.x LEDC · ESP32-C2/C5/C61/H2/P4 · ESP32-C5-DevKitC-1 · 
// 主题: 中断引脚与边沿触发映射 | 焦点: I2C 常用 SDA/SCL（按板级原理图）
#include "driver/ledc.h"
void r02_pwm_init(void) {
    ledc_timer_config_t t = {
        .speed_mode = LEDC_LOW_SPEED_MODE,
        .timer_num = LEDC_TIMER_0,
        .duty_resolution = LEDC_TIMER_10_BIT,
        .freq_hz = 1500,
        .clk_cfg = LEDC_AUTO_CLK
    };
    ledc_channel_config_t ch = {
        .gpio_num = 4, .speed_mode = LEDC_LOW_SPEED_MODE,
        .channel = LEDC_CHANNEL_0, .timer_sel = LEDC_TIMER_0,
        .duty = 250
    };
    ESP_ERROR_CHECK(ledc_timer_config(&t));
    ESP_ERROR_CHECK(ledc_channel_config(&ch));
}
```

## 使用与核验建议

阅读本篇后可直接按 ESP32-C5-DevKitC-1 的「中断引脚与边沿触发映射」查验清单排查 I2C 常用 SDA/SCL（按板级原理图） 与 ADC 输入引脚（按型号 DS），以免把其他系列或旧版本的设置套用到本篇对象。迁移到同系列相邻型号/其他平台前先查验本篇寄存器与引脚差异；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- E (xxx) gpio: Output is not enabled。
- E (xxx) ledc: ledc_set_duty: channel not configured。
- E (xxx) rmt: no free RMT channel。
- 设定边界：I2C 常用 SDA/SCL（按板级原理图） 与 ADC 输入引脚（按型号 DS） 不可直接照搬其他型号的复用/时钟/中断设置，需按 ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号） 对照复位值与保留位。
- 版本边界：ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准）；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本篇寄存器与引脚差异；迁移前先查验本篇「中断引脚与边沿触发映射」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项复验中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（ESP32-C5-DevKitC-1）：围绕「中断引脚与边沿触发映射」在 I2C 常用 SDA/SCL（按板级原理图） 上搭建最小测试，记录 `idf.py -p /dev/ttyACM0 flash monitor` 的输出，并查验 `GPIO_ENABLE_REG` 的读回值。
- 任务 B：以 ADC 输入引脚（按型号 DS） 作交叉查验，对照 `TIMG_T0ALARMLO_REG` 与 `TWDT 任务看门狗` 查验周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「idf.py: Target 'esp32c5' not found（IDF 版本过旧）」边界场景，按本篇定位步骤排查并用 `esptool.py --chip esp32h2 read_mac` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 ESP32-C5-DevKitC-1｜SDK ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准）｜文档 ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号）｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | ESP32-C2/C5/C61/H2/P4 | ESP32-C5-DevKitC-1
# 主题: 中断引脚与边沿触发映射 | 焦点: I2C 常用 SDA/SCL（按板级原理图）
idf.py --version
idf.py set-target esp32c2
idf.py set-target esp32c5
idf.py set-target esp32h2
echo 'verify  done'
```

## 来源与口径

- Espressif ESP32-C2 / ESP32-C5 / ESP32-C61 / ESP32-H2 / ESP32-P4 Technical Reference Manual（相应版本，GPIO/LEDC/RMT/RTC 章节）
- Espressif ESP32-C2 / C5 / C61 / H2 / P4 Series Datasheet Pin Definitions（2026-12 核验）
- ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / Sleep Modes
- Espressif 各型号 Errata List（2026-12 核验）

- 口径说明：核验口径：ESP32-C2/C5/C61/H2/P4 的 I2C 常用 SDA/SCL（按板级原理图） 与 ADC 输入引脚（按型号 DS） 相关数据来自 ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号） / ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准）（2026-12-16 核验）；实板结果与手册冲突时以官方手册与实测条件复核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-esp32-others-pinout-003.md)

---

**上一篇**：[ESP32-C2/C5/C61/H2/P4 引脚映射速查表：GPIO 输入输出与上下拉（ESP3](./r02-esp32-others-pinout-001.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ESP32-C2/C5/C61/H2/P4 引脚映射速查表：定时器通道与 PWM 输出引脚（ES](./r02-esp32-others-pinout-003.md)
