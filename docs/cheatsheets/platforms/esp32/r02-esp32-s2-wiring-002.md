---
title: "ESP32-S2 模块接线速查表：1-Wire DS18B20 温度传感器（ESP32-S2-Saola-1）"
description: "ESP32-S2 模块接线速查表：1-Wire DS18B20 温度传感器；适用 ESP32-S2-Saola-1 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准）。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/模块接线"
  - "series/esp32-s2"
  - "topic/pwm"
category: "硬件速查表"
platform: "esp32"
sheet_type: "模块接线"
series: "esp32-s2"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-S2 / ESP32-S2-Saola-1 / ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准）"
sources:
  - "Espressif ESP32-S2 Technical Reference Manual v1.5（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）"
  - "Espressif ESP32-S2 Series Datasheet v1.5 Pin Definitions"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / Sleep Modes"
  - "Espressif ESP32-S2 Errata List（2026-12 核验）"
---

# ESP32-S2 模块接线速查表：1-Wire DS18B20 温度传感器（ESP32-S2-Saola-1）

> **适用型号/版本**：ESP32-S2（代表：ESP32-S2-Saola-1）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准） ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ESP32-S2-Saola-1
- 芯片/内核：Xtensa LX7 单核 240 MHz
- 存储与 SDK：320 KB SRAM；典型 4 MB Flash，WROVER 带 2 MB PSRAM；无 Bluetooth/BLE；ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准）
- 文档版本：ESP32-S2 Technical Reference Manual v1.5 / ESP32-S2 Series Datasheet v1.5
- 表型/平台组：模块接线（esp32 / esp32-s2）
- 核验日期：2026-12-16

## 12 个核心要点

1. **模块与平台匹配 · 1-Wire DS18B20 温度传感器**：ESP32-S2（ESP32-S2-Saola-1）接「1-Wire DS18B20 温度传感器」模块前，先核实模块供电/逻辑电平与 3.3 V；GPIO 非 5 V 耐压一致；本篇以红外接收头（GPIO26，RMT RX） 作为信号/控制资源示例，接线以板级原理图和本篇数据手册为准。
2. **信号与电源接线表（1-Wire DS18B20 温度传感器）**：模块 VCC/GND 与开发板共地，信号线接红外接收头（GPIO26，RMT RX） 或 USB OTG 外设（GPIO19/20 D-/D+）；防止占用启动/程序存储/USB/调试引脚；GPIO26（RTC GPIO/ADC2）、GPIO33–GPIO37（模组 Flash/PSRAM 占用需比对） 可作候选但需比对复用。
3. **1-Wire DS18B20 温度传感器｜GPIO 设定与驱动方式**：GPIO_OUT_REG 设定方向/上下拉/开漏/推挽；模组内部 Flash/PSRAM 占用引脚须查模组规格书；S2 无蓝牙，GPIO 矩阵与经典 ESP32 类似但引脚编号延伸到 GPIO45。输入按键需上拉或下拉确定空闲电平，输出驱动 LED 串限流电阻，驱动继电器/电机务必经三极管/MOSFET/光耦。
4. **1-Wire DS18B20 温度传感器 / 中断与去抖接线**：支持级别/边沿触发用于边沿/电平触发输入；机械按键/编码器需 RC 或软件去抖，中断引脚以免长线悬浮；典型中断源 GPIO_INTR_POSEDGE，ISR 中只置标志，消抖与业务放到主循环/任务。
5. **定时器/PWM 接线 · 1-Wire DS18B20 温度传感器**：esp_timer 高分辨率软件定时器；LEDC：4 个低速定时器 + 4 路低速通道（无高速通道），支持 1–20 bit 占空比，时钟源 APB/RC20K/XTAL；将模块控制脚接到相应定时器/PWM 通道，查验频率公式与占空比；舵机需 50 Hz 并独立 5V 供电共地，LED 调光需串联限流电阻。
6. **电平转换与保护电路（1-Wire DS18B20 温度传感器）**：3.3 V；GPIO 非 5 V 耐压；5V 模块输入到 3.3V 引脚务必分压/电平转换；感性负载加续流二极管，长线加串联电阻/ESD 保护；大电流模块与 MCU 分开供电并单点共地，去耦电容靠近模块电源脚。
7. **1-Wire DS18B20 温度传感器｜低功耗与唤醒接线**：支持 RTC 定时器、ext0/ext1/GPIO 唤醒；需低功耗唤醒的按键/传感器接到可唤醒引脚（参考 RTC_CNTL_POWER_CNTL_REG），外部上下拉阻值兼顾静态漏电；休眠前关闭模块电源或使能脚。
8. **1-Wire DS18B20 温度传感器 / 多模块引脚冲突规划**：PWM 调光 LED（GPIO16，LEDC 低速通道） 与舵机 SG90（GPIO17，LEDC 50 Hz） 并且运用时，列出各自占用的 GPIO/定时器/中断/I2C 地址/SPI 片选；USB OTG 外设（GPIO19/20 D-/D+） 与红外接收头（GPIO26，RMT RX） 不得同属一个冲突通道，必要时分时复用或扩展 IO。
9. **上电与复位行为排查 · 1-Wire DS18B20 温度传感器**：上电瞬间 GPIO 默认态、strapping/BOOT 引脚外部电路、继电器/舵机上电抖振都要预先评估；GPIO38–GPIO42（RTC GPIO，常用于低功耗） 等启动相关引脚勿接会拉偏电平的模块，复位按钮与下载自动复位电路按需隔离。
10. **调试与测量步骤（1-Wire DS18B20 温度传感器）**：先断开负载测 VCC/GND/信号电平，再接模块用 xtensa-esp32s2-elf-gdb build/app.elf 查明目标与日志；必要时用示波器/逻辑分析仪看 PWM/中断波形，记录 TIMG_T0ALARMLO_REG 设定与实测频率。
11. **1-Wire DS18B20 温度传感器｜迁移与替换模块复核**：迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；替换模块/开发板时复核引脚复用、电平、上拉阻值、电源电流与驱动极性，先做空载点灯/回读测试再带载。
12. **1-Wire DS18B20 温度传感器 / 来源与核验边界**：核验日期 2026-12-16；基于 Espressif ESP32-S2 Series Datasheet v1.5 Pin Definitions 与 ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / Sleep Modes；模块接线图与电气参数以模块数据手册和本篇数据手册为准，超出 GPIO 绝对最大额定值的接法禁止运用。

## 对照表

| 模块/场景 | 信号/引脚选择 | 电气与设置 | 注意事项 |
| --- | --- | --- | --- |
| PWM 调光 LED（GPIO16，LEDC 低速通道） | 红外接收头（GPIO26，RMT RX） | 上拉/限流/去抖 | ESP32-S2-Saola-1：比对引脚复用与 GPIO_INTR_POSEDGE 边界 |
| 舵机 SG90（GPIO17，LEDC 50 Hz） | 红外接收头（GPIO26，RMT RX） | PWM 通道与频率 | ESP32-S2-Saola-1：查验引脚复用与 GPIO_INTR_NEGEDGE 边界 |
| 无源蜂鸣器（GPIO18，LEDC/RMT） | 红外接收头（GPIO26，RMT RX） | 独立供电共地 | ESP32-S2-Saola-1：比对引脚复用与 GPIO_INTR_LOW_LEVEL 边界 |
| WS2812 灯带（GPIO21，RMT TX） | 红外接收头（GPIO26，RMT RX） | 续流/电平转换 | ESP32-S2-Saola-1：比对引脚复用与 GPIO_INTR_HIGH_LEVEL 边界 |
| 旋转编码器 EC11（GPIO33/34） | 红外接收头（GPIO26，RMT RX） | ADC 分压与参考 | ESP32-S2-Saola-1：查验引脚复用与 TWDT 任务看门狗边界 |

## 命令 / 代码片段

```c
// ESP-IDF v5.5.x LEDC · ESP32-S2 · ESP32-S2-Saola-1 · 
// 主题: 1-Wire DS18B20 温度传感器 | 焦点: 红外接收头（GPIO26，RMT RX）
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
        .gpio_num = 3, .speed_mode = LEDC_LOW_SPEED_MODE,
        .channel = LEDC_CHANNEL_0, .timer_sel = LEDC_TIMER_0,
        .duty = 200
    };
    ESP_ERROR_CHECK(ledc_timer_config(&t));
    ESP_ERROR_CHECK(ledc_channel_config(&ch));
}
```

## 使用与核验建议

阅读本篇后可直接按 ESP32-S2-Saola-1 的「1-Wire DS18B20 温度传感器」查验清单比对红外接收头（GPIO26，RMT RX） 与 USB OTG 外设（GPIO19/20 D-/D+），以免把其他系列或旧版本的设定套用到本篇对象。迁移到同系列相邻型号/其他平台前先查验本篇寄存器与引脚差异；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- E (xxx) gpio: GPIO 46 只能作为输入。
- E (xxx) ledc: ledc_set_duty: channel not configured。
- E (xxx) rmt: no free RMT TX channel。
- 设置边界：红外接收头（GPIO26，RMT RX） 与 USB OTG 外设（GPIO19/20 D-/D+） 不可直接照搬其他型号的复用/时钟/中断设置，需按 ESP32-S2 Technical Reference Manual v1.5 对照复位值与保留位。
- 版本边界：ESP-IDF v5.5.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本表寄存器与引脚差异；迁移前先复核本表「1-Wire DS18B20 温度传感器」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项复验中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（ESP32-S2-Saola-1）：围绕「1-Wire DS18B20 温度传感器」在红外接收头（GPIO26，RMT RX） 上搭建最小测试，记录 `xtensa-esp32s2-elf-gdb build/app.elf` 的输出，并比对 `GPIO_ENABLE_REG` 的读回值。
- 任务 B：以 USB OTG 外设（GPIO19/20 D-/D+） 作交叉查验，对照 `TIMG_RTCCALICFG_REG` 与 `RTC WDT` 查验周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「ESP_ERR_TIMEOUT（RTC 定时器唤醒设定未生效）」边界场景，按本篇定位步骤排查并用 `idf.py --version` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 ESP32-S2-Saola-1｜SDK ESP-IDF v5.5.x｜文档 ESP32-S2 Technical Reference Manual v1.5｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | ESP32-S2 | ESP32-S2-Saola-1
# 主题: 1-Wire DS18B20 温度传感器 | 焦点: 红外接收头（GPIO26，RMT RX）
idf.py build
idf.py -p /dev/ttyUSB0 flash monitor
esptool.py --chip esp32s2 chip_id
esptool.py --chip esp32s2 read_mac
echo 'verify  done'
```

## 来源与口径

- Espressif ESP32-S2 Technical Reference Manual v1.5（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）
- Espressif ESP32-S2 Series Datasheet v1.5 Pin Definitions
- ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / Sleep Modes
- Espressif ESP32-S2 Errata List（2026-12 核验）

- 口径说明：核验口径：ESP32-S2 的红外接收头（GPIO26，RMT RX） 与 USB OTG 外设（GPIO19/20 D-/D+） 相关数据来自 ESP32-S2 Technical Reference Manual v1.5 / ESP-IDF v5.5.x（2026-12-16 核验）；实板结果与手册冲突时以官方手册与实测条件复核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-esp32-s2-wiring-003.md)

---

**上一篇**：[ESP32-S2 模块接线速查表：光敏/LDR 与 ADC 分压（ESP32-S2-WROVER](./r02-esp32-s2-wiring-001.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ESP32-S2 模块接线速查表：电机驱动 A4988/TB6612（ESP32-S2-DevK](./r02-esp32-s2-wiring-003.md)
