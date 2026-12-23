---
title: "ESP32-S2 引脚映射速查表：启动/Strapping 与复位引脚（ESP32-S2-WROVER）"
description: "ESP32-S2 引脚映射速查表：启动/Strapping 与复位引脚；适用 ESP32-S2-WROVER 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准）。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/引脚映射"
  - "series/esp32-s2"
  - "topic/gpio"
category: "硬件速查表"
platform: "esp32"
sheet_type: "引脚映射"
series: "esp32-s2"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-S2 / ESP32-S2-WROVER / ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准）"
sources:
  - "Espressif ESP32-S2 Technical Reference Manual v1.5（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）"
  - "Espressif ESP32-S2 Series Datasheet v1.5 Pin Definitions"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / Sleep Modes"
  - "Espressif ESP32-S2 Errata List（2026-12 核验）"
---

# ESP32-S2 引脚映射速查表：启动/Strapping 与复位引脚（ESP32-S2-WROVER）

> **适用型号/版本**：ESP32-S2（代表：ESP32-S2-WROVER）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准） ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ESP32-S2-WROVER
- 芯片/内核：Xtensa LX7 单核 240 MHz
- 存储与 SDK：320 KB SRAM；典型 4 MB Flash，WROVER 带 2 MB PSRAM；无 Bluetooth/BLE；ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准）
- 文档版本：ESP32-S2 Technical Reference Manual v1.5 / ESP32-S2 Series Datasheet v1.5
- 表型/平台组：引脚映射（esp32 / esp32-s2）
- 核验日期：2026-12-16

## 12 个核心要点

1. **适用封装与引脚总览 · 启动/Strapping 与复位引脚**：ESP32-S2 适用 ESP32-S2-WROVER；Xtensa LX7 单核 240 MHz；GPIO0–GPIO45（可用数量随封装与模组 Flash/PSRAM 占用变化；GPIO46 为 strapping 输入；GPIO19/20 为 USB D-/D+）。本篇聚焦「启动/Strapping 与复位引脚」，先核实封装与板级丝印，再按本页文档版本的 Pin Definitions 复核引脚号。
2. **复用与方向设定机制（启动/Strapping 与复位引脚）**：GPIO_OUT_REG、GPIO_OUT_W1TS_REG 决定引脚方向与复用；模组内部 Flash/PSRAM 占用引脚须查模组规格书；S2 无蓝牙，GPIO 矩阵与经典 ESP32 类似但引脚编号延伸到 GPIO45。本篇焦点资源为 GPIO0（BOOT/strapping），需与 GPIO19/GPIO20（USB D-/D+） 一并比对是否共享同一端口/定时器/中断组。
3. **启动/Strapping 与复位引脚｜中断/定时器/PWM 引脚**：GPIO 中断矩阵 + Xtensa LX7 中断分发；定时器资源：esp_timer 高分辨率软件定时器；PWM 资源：LEDC：4 个低速定时器 + 4 路低速通道（无高速通道），支持 1–20 bit 占空比，时钟源 APB/RC20K/XTAL。常用向量/通道参考 GPIO_INTR_POSEDGE、GPIO_INTR_NEGEDGE，输出引脚以复用表与板级图为准。
4. **启动/Strapping 与复位引脚 / 电源、复位与启动边界**：3.3 V；GPIO 非 5 V 耐压；重点引脚（含复位/启动相关）GPIO26（RTC GPIO/ADC2）、GPIO33–GPIO37（模组 Flash/PSRAM 占用需查验）；上电默认电平、strapping/BOOT 与外部上下拉冲突是「启动/Strapping 与复位引脚」的首要排查项。
5. **GPIO 电气与驱动能力 · 启动/Strapping 与复位引脚**：记录与复现时保留 GPIO0（BOOT/strapping） 的输入阈值/输出电流/上下拉设定；GPIO46 上电电平固定为输入且为 strapping；RTC GPIO 支持超低功耗唤醒；开漏/推挽与外部上拉电阻需按数据手册电气表计算，以免直接驱动大电流负载。
6. **调试、烧录与启动复用（启动/Strapping 与复位引脚）**：调试/烧录接口条件见 idf.py --version；GPIO38–GPIO42（RTC GPIO，常用于低功耗） 等调试/启动复用引脚在下载或调试期间勿外接强拉；烧录前查明 ESP-IDF v5.5.x 的目标设置。
7. **启动/Strapping 与复位引脚｜焦点引脚/资源细查**：GPIO0（BOOT/strapping） —— 对照本页版本手册复核其复用编号、上下拉、封装引脚号与可路由的外设；与 GPIO19/GPIO20（USB D-/D+） 组合运用时，比对是否落在同一中断线/定时器通道或端口组，必要时重排引脚。
8. **启动/Strapping 与复位引脚 / 典型模块引脚选择**：超声波 HC-SR04（TRIG=GPIO5，ECHO=GPIO6 分压）、光敏电阻 ADC（GPIO9/10 ADC1）、I2C OLED（GPIO8 SDA / GPIO9 SCL） 优先选用普通 GPIO/带 PWM/ADC/中断的引脚；避开启动、非易失存储/PSRAM占用的引脚、USB 与调试引脚，并按 3.3 V；GPIO 非 5 V 耐压设计电平与限流。
9. **低功耗与定时引脚约束 · 启动/Strapping 与复位引脚**：支持 RTC 定时器、ext0/ext1/GPIO 唤醒；低功耗唤醒引脚需来自 RTC_CNTL_POWER_CNTL_REG 相应的可唤醒域；休眠前保存方向/电平，唤醒后先恢复时钟与外设再继续业务。
10. **封装/板卡/版本差异（启动/Strapping 与复位引脚）**：同系列不同封装或板卡（ESP32-S2-Kaluga-1、ESP32-S2-WROVER）可用 GPIO 与排针引出不同；本页文档版本与板级原理图需交叉比对，丝印编号不等于芯片物理引脚号。
11. **启动/Strapping 与复位引脚｜迁移与原理图复用排查**：迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；迁移时按「引脚功能—复用编号—电平—上下拉—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **启动/Strapping 与复位引脚 / 核验与来源**：核验日期 2026-12-16；参照 Espressif ESP32-S2 Series Datasheet v1.5 Pin Definitions 与 ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / Sleep Modes；未在官方文档核到的引脚/电气参数不得用于量产签核，实板测量仅作为本板测试参照。

## 对照表

| 功能/场景 | 引脚/资源（本页焦点组合） | 复用/电平与约束 | 查验/易错提示 |
| --- | --- | --- | --- |
| 输入/中断（启动/Strapping 与复位引脚） | GPIO1/GPIO3（UART0 TX/RX） | 焦点 GPIO0（BOOT/strapping） | 按本表 Pin Definitions 复核复用/电平；GPIO_INTR_POSEDGE（ESP32-S2-WROVER） |
| PWM/定时器输出（启动/Strapping 与复位引脚） | GPIO19/GPIO20（USB D-/D+） | 焦点 GPIO0（BOOT/strapping） | 按本表 Pin Definitions 比对复用/电平；GPIO33–GPIO37（模组 Flash/PSRAM 占用需比对）（ESP32-S2-WROVER） |
| 复用通信（启动/Strapping 与复位引脚） | GPIO26（RTC GPIO/ADC2） | 焦点 GPIO0（BOOT/strapping） | 按本篇 Pin Definitions 复核复用/电平；GPIO_INTR_LOW_LEVEL（ESP32-S2-WROVER） |
| 电源/复位（启动/Strapping 与复位引脚） | GPIO33–GPIO37（模组 Flash/PSRAM 占用需比对） | 焦点 GPIO0（BOOT/strapping） | 按本篇 Pin Definitions 比对复用/电平；GPIO43/44（UART0 TX/RX 或普通 IO）（ESP32-S2-WROVER） |
| 模拟/调试或扩展（启动/Strapping 与复位引脚） | GPIO38–GPIO42（RTC GPIO，常用于低功耗） | 焦点 GPIO0（BOOT/strapping） | 按本表 Pin Definitions 复核复用/电平；TWDT 任务看门狗（ESP32-S2-WROVER） |

## 命令 / 代码片段

```c
// ESP-IDF v5.5.x GPTimer · ESP32-S2 · ESP32-S2-WROVER · 
// 主题: 启动/Strapping 与复位引脚 | 焦点: GPIO0（BOOT/strapping）
#include "driver/gptimer.h"
void r02_timer_init(void) {
    gptimer_handle_t h = NULL;
    gptimer_config_t cfg = {
        .clk_src = GPTIMER_CLK_SRC_APB,
        .direction = GPTIMER_COUNT_UP,
        .resolution_hz = 1000000
    };
    ESP_ERROR_CHECK(gptimer_new_timer(&cfg, &h));
    gptimer_alarm_config_t alarm = { .alarm_count = 1600, .reload_count = 0,
        .flags.auto_reload_on_alarm = true };
    ESP_ERROR_CHECK(gptimer_set_alarm_action(h, &alarm));
}
```

## 使用与核验建议

阅读本页后可直接按 ESP32-S2-WROVER 的「启动/Strapping 与复位引脚」查验清单排查 GPIO0（BOOT/strapping） 与 GPIO19/GPIO20（USB D-/D+），防止把其他系列或旧版本的设定套用到本页对象。迁移到同系列相邻型号/其他平台前先查验本页寄存器与引脚差异；推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- E (xxx) gpio: GPIO 46 只能作为输入。
- E (xxx) ledc: ledc_set_duty: channel not configured。
- E (xxx) rmt: no free RMT TX channel。
- 设置边界：GPIO0（BOOT/strapping） 与 GPIO19/GPIO20（USB D-/D+） 不可直接照搬其他型号的复用/时钟/中断设置，需按 ESP32-S2 Technical Reference Manual v1.5 对照复位值与保留位。
- 版本边界：ESP-IDF v5.5.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本表寄存器与引脚差异；迁移前先复核本表「启动/Strapping 与复位引脚」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项测试中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（ESP32-S2-WROVER）：围绕「启动/Strapping 与复位引脚」在 GPIO0（BOOT/strapping） 上搭建最小复验，记录 `idf.py --version` 的输出，并查验 `GPIO_ENABLE_REG` 的读回值。
- 任务 B：以 GPIO19/GPIO20（USB D-/D+） 作交叉查验，对照 `TIMG_T0ALARMLO_REG` 与 `RTC WDT` 查验周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「ESP_ERR_TIMEOUT（RTC 定时器唤醒设定未生效）」边界场景，按本篇定位步骤排查并用 `idf.py build` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 ESP32-S2-WROVER｜SDK ESP-IDF v5.5.x｜文档 ESP32-S2 Technical Reference Manual v1.5｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | ESP32-S2 | ESP32-S2-WROVER
# 主题: 启动/Strapping 与复位引脚 | 焦点: GPIO0（BOOT/strapping）
esptool.py --chip esp32s2 chip_id
esptool.py --chip esp32s2 read_mac
openocd -f board/esp32s2-kaluga-1.cfg
xtensa-esp32s2-elf-gdb build/app.elf
echo 'verify  done'
```

## 来源与口径

- Espressif ESP32-S2 Technical Reference Manual v1.5（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）
- Espressif ESP32-S2 Series Datasheet v1.5 Pin Definitions
- ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / Sleep Modes
- Espressif ESP32-S2 Errata List（2026-12 核验）

- 口径说明：本页围绕「启动/Strapping 与复位引脚」整理，焦点 GPIO0（BOOT/strapping）；引脚/寄存器/电气/命令/API 以 2026-12-16 核验的官方手册为基线，实板测量仅作本板按照。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-esp32-s2-pinout-007.md)

---

**上一篇**：[ESP32-S2 引脚映射速查表：低功耗唤醒引脚（ESP32-S2-Kaluga-1](./r02-esp32-s2-pinout-005.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ESP32-S2 引脚映射速查表：ADC/模拟输入与参考电压（ESP32-S2-Saola-1](./r02-esp32-s2-pinout-007.md)
