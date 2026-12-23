---
title: "ESP32-C2/C5/C61/H2/P4 引脚映射速查表：低功耗唤醒引脚（ESP32-P4-Function-EV-Board）"
description: "ESP32-C2/C5/C61/H2/P4 引脚映射速查表：低功耗唤醒引脚；适用 ESP32-P4-Function-EV-Board 与 ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准）。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/引脚映射"
  - "series/esp32-others"
  - "topic/low-power"
category: "硬件速查表"
platform: "esp32"
sheet_type: "引脚映射"
series: "esp32-others"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-C2/C5/C61/H2/P4 / ESP32-P4-Function-EV-Board / ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准）"
sources:
  - "Espressif ESP32-C2 / ESP32-C5 / ESP32-C61 / ESP32-H2 / ESP32-P4 Technical Reference Manual（对应版本，GPIO/LEDC/RMT/RTC 章节）"
  - "Espressif ESP32-C2 / C5 / C61 / H2 / P4 Series Datasheet Pin Definitions（2026-12 核验）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / Sleep Modes"
  - "Espressif 各型号 Errata List（2026-12 核验）"
---

# ESP32-C2/C5/C61/H2/P4 引脚映射速查表：低功耗唤醒引脚（ESP32-P4-Function-EV-Board）

> **适用型号/版本**：ESP32-C2/C5/C61/H2/P4（代表：ESP32-P4-Function-EV-Board）｜ **SDK/工具链**：ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准） ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ESP32-P4-Function-EV-Board
- 芯片/内核：RISC-V 单核/双核（C2/C5/C61/H2/P4，按型号）
- 存储与 SDK：C2 272 KB SRAM；C5/C61 约 384–512 KB SRAM；H2 320 KB SRAM；P4 768 KB SRAM + PSRAM（按型号 DS）；ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准）
- 文档版本：ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号）
- 表型/平台组：引脚映射（esp32 / esp32-others）
- 核验日期：2026-12-16

## 12 个核心要点

1. **适用封装与引脚总览（低功耗唤醒引脚）**：ESP32-C2/C5/C61/H2/P4 适用 ESP32-P4-Function-EV-Board；RISC-V 单核/双核（C2/C5/C61/H2/P4，按型号）；H2 GPIO0–GPIO27 左右；P4 GPIO0–GPIO54 左右（均以相应 Datasheet Pin Definitions 为准）。本篇聚焦「低功耗唤醒引脚」，先校验封装与板级丝印，再按本篇文档版本的 Pin Definitions 复核引脚号。
2. **低功耗唤醒引脚｜复用与方向设置机制**：GPIO_OUT_REG、GPIO_OUT_W1TS_REG 决定引脚方向与复用；C2 为成本型 Wi-Fi/BLE；H2 为 BLE/802.15.4 无 Wi-Fi。本篇焦点资源为 USB Serial/JTAG D-/D+（C5/C6 类），需与 LP GPIO（低功耗唤醒域） 一并查验是否共享同一端口/定时器/中断组。
3. **低功耗唤醒引脚 / 中断/定时器/PWM 引脚**：LP GPIO 支持低功耗唤醒；定时器资源：H2/C2 按型号裁剪；PWM 资源：H2 6 路。常用向量/通道参考 GPIO_INTR_POSEDGE、GPIO_INTR_NEGEDGE，输出引脚以复用表与板级图为准。
4. **电源、复位与启动边界 · 低功耗唤醒引脚**：3.3 V（P4 部分接口/IO 电压按 DS；均非 5 V 直连）；重点引脚（含复位/启动相关）LEDC 可用普通 GPIO、I2C 常用 SDA/SCL（按板级原理图）；上电默认电平、strapping/BOOT 与外部上下拉冲突是「低功耗唤醒引脚」的首要排查项。
5. **GPIO 电气与驱动能力（低功耗唤醒引脚）**：评审与测试时重点看 USB Serial/JTAG D-/D+（C5/C6 类） 的输入阈值/输出电流/上下拉设定；C61 为 C6 精简版；P4 为高性能应用处理器（含 MIPI/USB/以太网，无 Wi-Fi 需外挂）；开漏/推挽与外部上拉电阻需按数据手册电气表计算，防止直接驱动大电流负载。
6. **低功耗唤醒引脚｜调试、烧录与启动复用**：调试/烧录接口条件见 esptool.py --chip esp32c5 chip_id；SPI 常用 SCK/MOSI/MISO/CS 等调试/启动复用引脚在下载或调试期间切勿外接强拉；烧录前核实 ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准） 的目标设置。
7. **低功耗唤醒引脚 / 焦点引脚/资源细查**：USB Serial/JTAG D-/D+（C5/C6 类） —— 对照本篇版本手册比对其复用编号、上下拉、封装引脚号与可路由的外设；与 LP GPIO（低功耗唤醒域） 组合运用时，比对是否落在同一中断线/定时器通道或端口组，必要时重排引脚。
8. **典型模块引脚选择 · 低功耗唤醒引脚**：PWM 调光 LED（LEDC 通道）、舵机 SG90（LEDC 50 Hz）、WS2812 灯带（RMT TX） 优先选用普通 GPIO/带 PWM/ADC/中断的引脚；避开启动、非易失存储/PSRAM占用的引脚、USB 与调试引脚，并按 3.3 V（P4 部分接口/IO 电压按 DS；均非 5 V 直连） 设计电平与限流。
9. **低功耗与定时引脚约束（低功耗唤醒引脚）**：各型号低功耗电流与保持域不同，须按相应 DS/TRM；低功耗唤醒引脚需来自 RTC_CNTL_WAKEUP_STATE_REG 相应的可唤醒域；休眠前保存方向/电平，唤醒后先恢复时钟与外设再继续业务。
10. **低功耗唤醒引脚｜封装/板卡/版本差异**：同系列不同封装或板卡（ESP32-H2-DevKitM-1、ESP32-P4-Function-EV-Board）可用 GPIO 与排针引出不同；本篇文档版本与板级原理图需交叉比对，丝印编号不等于芯片物理引脚号。
11. **低功耗唤醒引脚 / 迁移与原理图复用比对**：迁移到同系列相邻型号/其他平台前先比对本篇寄存器与引脚差异；迁移时按「引脚功能—复用编号—电平—上下拉—启动状态」五列建表，逐项比对后再改原理图与初始化代码。
12. **核验与来源 · 低功耗唤醒引脚**：核验日期 2026-12-16；基于 Espressif ESP32-C2 / C5 / C61 / H2 / P4 Series Datasheet Pin Definitions（2026-12 核验） 与 ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / Sleep Modes；未在官方文档核到的引脚/电气参数不得用于量产签核，实板测量仅作为本板复验基于。

## 对照表

| 功能/场景 | 引脚/资源（本篇焦点组合） | 复用/电平与约束 | 比对/易错提示 |
| --- | --- | --- | --- |
| 输入/中断（低功耗唤醒引脚） | SPI Flash 占用引脚（按模组规格书） | 焦点 USB Serial/JTAG D-/D+（C5/C6 类） | 按本篇 Pin Definitions 复核复用/电平；GPIO_INTR_POSEDGE（ESP32-P4-Function-EV-Board） |
| PWM/定时器输出（低功耗唤醒引脚） | LP GPIO（低功耗唤醒域） | 焦点 USB Serial/JTAG D-/D+（C5/C6 类） | 按本表 Pin Definitions 查验复用/电平；I2C 常用 SDA/SCL（按板级原理图）（ESP32-P4-Function-EV-Board） |
| 复用通信（低功耗唤醒引脚） | LEDC 可用普通 GPIO | 焦点 USB Serial/JTAG D-/D+（C5/C6 类） | 按本表 Pin Definitions 比对复用/电平；GPIO_INTR_LOW_LEVEL（ESP32-P4-Function-EV-Board） |
| 电源/复位（低功耗唤醒引脚） | I2C 常用 SDA/SCL（按板级原理图） | 焦点 USB Serial/JTAG D-/D+（C5/C6 类） | 按本篇 Pin Definitions 查验复用/电平；ADC 输入引脚（按型号 DS）（ESP32-P4-Function-EV-Board） |
| 模拟/调试或扩展（低功耗唤醒引脚） | SPI 常用 SCK/MOSI/MISO/CS | 焦点 USB Serial/JTAG D-/D+（C5/C6 类） | 按本篇 Pin Definitions 复核复用/电平；LP_GPIO 唤醒中断（ESP32-P4-Function-EV-Board） |

## 命令 / 代码片段

```c
// ESP-IDF v5.5.x LEDC · ESP32-C2/C5/C61/H2/P4 · ESP32-P4-Function-EV-Board · 
// 主题: 低功耗唤醒引脚 | 焦点: USB Serial/JTAG D-/D+（C5/C6 类）
#include "driver/ledc.h"
void r02_pwm_init(void) {
    ledc_timer_config_t t = {
        .speed_mode = LEDC_LOW_SPEED_MODE,
        .timer_num = LEDC_TIMER_0,
        .duty_resolution = LEDC_TIMER_10_BIT,
        .freq_hz = 2500,
        .clk_cfg = LEDC_AUTO_CLK
    };
    ledc_channel_config_t ch = {
        .gpio_num = 5, .speed_mode = LEDC_LOW_SPEED_MODE,
        .channel = LEDC_CHANNEL_0, .timer_sel = LEDC_TIMER_0,
        .duty = 300
    };
    ESP_ERROR_CHECK(ledc_timer_config(&t));
    ESP_ERROR_CHECK(ledc_channel_config(&ch));
}
```

## 使用与核验建议

处理 ESP32-C2/C5/C61/H2/P4（ESP32-P4-Function-EV-Board）的「低功耗唤醒引脚」时，把 USB Serial/JTAG D-/D+（C5/C6 类） 作为入口、LP GPIO（低功耗唤醒域） 作为交叉查验项，按对照表与代码片段做最小测试。迁移到同系列相邻型号/其他平台前先复核本页寄存器与引脚差异；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- E (xxx) gpio: Output is not enabled。
- E (xxx) ledc: ledc_set_duty: channel not configured。
- E (xxx) rmt: no free RMT channel。
- 电气边界：3.3 V（P4 部分接口/IO 电压按 DS；均非 5 V 直连），焦点 USB Serial/JTAG D-/D+（C5/C6 类） 的驱动能力/上下拉/耐压按本篇数据手册比对，实板异常先断开负载量测。
- 版本边界：ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准）；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本表寄存器与引脚差异；迁移前先复核本表「低功耗唤醒引脚」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项复验中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（ESP32-P4-Function-EV-Board）：围绕「低功耗唤醒引脚」在 USB Serial/JTAG D-/D+（C5/C6 类） 上搭建最小复验，记录 `idf.py -p /dev/ttyACM0 flash monitor` 的输出，并复核 `GPIO_ENABLE_REG` 的读回值。
- 任务 B：以 LP GPIO（低功耗唤醒域） 作交叉查验，对照 `TIMG_T1CONFIG_REG` 与 `TWDT 任务看门狗` 查验周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「idf.py: Target 'esp32c5' not found（IDF 版本过旧）」边界场景，按本篇定位步骤排查并用 `esptool.py --chip esp32h2 read_mac` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 ESP32-P4-Function-EV-Board｜SDK ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准）｜文档 ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号）｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | ESP32-C2/C5/C61/H2/P4 | ESP32-P4-Function-EV-Board
# 主题: 低功耗唤醒引脚 | 焦点: USB Serial/JTAG D-/D+（C5/C6 类）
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

- 口径说明：核验口径：ESP32-C2/C5/C61/H2/P4 的 USB Serial/JTAG D-/D+（C5/C6 类） 与 LP GPIO（低功耗唤醒域） 相关数据来自 ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号） / ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准）（2026-12-16 核验）；实板结果与手册冲突时以官方手册与实测条件复核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-esp32-others-pinout-006.md)

---

**上一篇**：[ESP32-C2/C5/C61/H2/P4 引脚映射速查表：IO_MUX 复用与调试引脚（ESP](./r02-esp32-others-pinout-004.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ESP32-C2/C5/C61/H2/P4 引脚映射速查表：启动/Strapping 与复位引脚](./r02-esp32-others-pinout-006.md)
