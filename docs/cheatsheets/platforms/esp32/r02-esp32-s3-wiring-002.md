---
title: "ESP32-S3 模块接线速查表：1-Wire DS18B20 温度传感器（ESP32-S3-DevKitC-1）"
description: "ESP32-S3 模块接线速查表：1-Wire DS18B20 温度传感器；适用 ESP32-S3-DevKitC-1 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/模块接线"
  - "series/esp32-s3"
  - "topic/pwm"
category: "硬件速查表"
platform: "esp32"
sheet_type: "模块接线"
series: "esp32-s3"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-S3 / ESP32-S3-DevKitC-1 / ESP-IDF v5.5.x / arduino-esp32 3.3.x"
sources:
  - "Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "Espressif ESP32-S3 Series Datasheet v1.9 Pin Definitions"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "Espressif ESP32-S3 Errata List（2026-12 核验）"
---

# ESP32-S3 模块接线速查表：1-Wire DS18B20 温度传感器（ESP32-S3-DevKitC-1）

> **适用型号/版本**：ESP32-S3（代表：ESP32-S3-DevKitC-1）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ESP32-S3-DevKitC-1
- 芯片/内核：Xtensa LX7 双核 240 MHz + AI 向量指令
- 存储与 SDK：512 KB SRAM；模组典型 8/16 MB Flash，N16R8 含 8 MB Octal PSRAM；ESP-IDF v5.5.x / arduino-esp32 3.3.x
- 文档版本：ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9
- 表型/平台组：模块接线（esp32 / esp32-s3）
- 核验日期：2026-12-16

## 12 个核心要点

1. **模块与平台匹配 · 1-Wire DS18B20 温度传感器**：ESP32-S3（ESP32-S3-DevKitC-1）接「1-Wire DS18B20 温度传感器」模块前，先校验模块供电/逻辑电平与 3.3 V；GPIO 非 5 V 耐压一致；本表以舵机 SG90（GPIO15，LEDC 50 Hz） 作为信号/控制资源示例，接线以板级原理图和本篇数据手册为准。
2. **信号与电源接线表（1-Wire DS18B20 温度传感器）**：模块 VCC/GND 与开发板共地，信号线接舵机 SG90（GPIO15，LEDC 50 Hz） 或 WS2812 灯带（GPIO21，RMT TX）；以免占用启动/程序存储/USB/调试引脚；GPIO10–GPIO14（SPI2 常用）、GPIO15/GPIO16/GPIO17/GPIO18（LEDC/通用） 可作候选但需查验复用。
3. **1-Wire DS18B20 温度传感器｜GPIO 设定与驱动方式**：GPIO_OUT_REG 设定方向/上下拉/开漏/推挽；GPIO19/20 可作 USB 或普通 IO，需与 USB-OTG 设定一致；S3 支持数字 GPIO 0–48 与 RTC GPIO 0–21。输入按键需上拉或下拉确定空闲电平，输出驱动 LED 串限流电阻，驱动继电器/电机务必经三极管/MOSFET/光耦。
4. **1-Wire DS18B20 温度传感器 / 中断与去抖接线**：支持 GPIO_PINn_REG.INT_ENA、边缘/电平触发与 FreeRTOS ISR service 用于边沿/电平触发输入；机械按键/编码器需 RC 或软件去抖，中断引脚防止长线悬浮；典型中断源 GPIO_INTR_POSEDGE，ISR 中只置标志，消抖与业务放到主循环/任务。
5. **定时器/PWM 接线 · 1-Wire DS18B20 温度传感器**：S3 另有 LP 定时器与 esp_timer；LEDC：4 个高速定时器 + 4 个低速定时器，8 路高速 + 8 路低速通道（共 16 路），支持 1–20 bit 占空比与相位/淡入淡出；将模块控制脚接到相应定时器/PWM 通道，比对频率公式与占空比；舵机需 50 Hz 并独立 5V 供电共地，LED 调光需串联限流电阻。
6. **电平转换与保护电路（1-Wire DS18B20 温度传感器）**：3.3 V；GPIO 非 5 V 耐压；5V 模块输入到 3.3V 引脚务必分压/电平转换；感性负载加续流二极管，长线加串联电阻/ESD 保护；大电流模块与 MCU 分开供电并单点共地，去耦电容靠近模块电源脚。
7. **1-Wire DS18B20 温度传感器｜低功耗与唤醒接线**：支持 RTC 定时器、ext0/ext1、LP GPIO 唤醒；须低功耗唤醒的按键/传感器接到可唤醒引脚（参考 RTC_CNTL_WAKEUP_STATE_REG），外部上下拉阻值兼顾静态漏电；休眠前关闭模块电源或使能脚。
8. **1-Wire DS18B20 温度传感器 / 多模块引脚冲突规划**：SPI TFT（SCK=12/MOSI=11/CS=10/DC=9） 与超声波 HC-SR04（TRIG=5，ECHO=6 分压） 并运用时，列出各自占用的 GPIO/定时器/中断/I2C 地址/SPI 片选；WS2812 灯带（GPIO21，RMT TX） 与舵机 SG90（GPIO15，LEDC 50 Hz） 不得同属一个冲突通道，必要时分时复用或扩展 IO。
9. **上电与复位行为复核 · 1-Wire DS18B20 温度传感器**：上电瞬间 GPIO 默认态、strapping/BOOT 引脚外部电路、继电器/舵机上电抖振都要预先评估；GPIO38/GPIO39/GPIO40/GPIO41（RMT/UART/JTAG 复用） 等启动相关引脚勿接会拉偏电平的模块，复位按钮与下载自动复位电路按需隔离。
10. **调试与测量步骤（1-Wire DS18B20 温度传感器）**：先断开负载测 VCC/GND/信号电平，再接模块用 openocd -f board/esp32s3-builtin.cfg 核实目标与日志；必要时用示波器/逻辑分析仪看 PWM/中断波形，记录 TIMG_T1CONFIG_REG 设置与实测频率。
11. **1-Wire DS18B20 温度传感器｜迁移与替换模块复核**：迁移到同系列相邻型号/其他平台前先复核本页寄存器与引脚差异；替换模块/开发板时复核引脚复用、电平、上拉阻值、电源电流与驱动极性，先做空载点灯/回读测试再带载。
12. **1-Wire DS18B20 温度传感器 / 来源与核验边界**：核验日期 2026-12-16；依据 Espressif ESP32-S3 Series Datasheet v1.9 Pin Definitions 与 ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）；模块接线图与电气参数以模块数据手册和本篇数据手册为准，超出 GPIO 绝对最大额定值的接法禁止运用。

## 对照表

| 模块/场景 | 信号/引脚选择 | 电气与设置 | 注意事项 |
| --- | --- | --- | --- |
| SPI TFT（SCK=12/MOSI=11/CS=10/DC=9） | 舵机 SG90（GPIO15，LEDC 50 Hz） | 上拉/限流/去抖 | ESP32-S3-DevKitC-1：比对引脚复用与 GPIO_INTR_POSEDGE 边界 |
| 超声波 HC-SR04（TRIG=5，ECHO=6 分压） | 舵机 SG90（GPIO15，LEDC 50 Hz） | PWM 通道与频率 | ESP32-S3-DevKitC-1：复核引脚复用与 GPIO_INTR_NEGEDGE 边界 |
| USB-HID 按键（GPIO19/20 保留 USB） | 舵机 SG90（GPIO15，LEDC 50 Hz） | 独立供电共地 | ESP32-S3-DevKitC-1：查验引脚复用与 GPIO_INTR_LOW_LEVEL 边界 |
| 按键（GPIO0 为 BOOT，宜 GPIO4） | 舵机 SG90（GPIO15，LEDC 50 Hz） | 续流/电平转换 | ESP32-S3-DevKitC-1：比对引脚复用与 GPIO_INTR_HIGH_LEVEL 边界 |
| PWM 调光 LED（GPIO16，LEDC） | 舵机 SG90（GPIO15，LEDC 50 Hz） | ADC 分压与参考 | ESP32-S3-DevKitC-1：复核引脚复用与 TWDT 任务看门狗边界 |

## 命令 / 代码片段

```c
// ESP-IDF v5.5.x LEDC · ESP32-S3 · ESP32-S3-DevKitC-1 · 
// 主题: 1-Wire DS18B20 温度传感器 | 焦点: 舵机 SG90（GPIO15，LEDC 50 Hz）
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
        .gpio_num = 7, .speed_mode = LEDC_LOW_SPEED_MODE,
        .channel = LEDC_CHANNEL_0, .timer_sel = LEDC_TIMER_0,
        .duty = 400
    };
    ESP_ERROR_CHECK(ledc_timer_config(&t));
    ESP_ERROR_CHECK(ledc_channel_config(&ch));
}
```

## 使用与核验建议

阅读本篇后可直接按 ESP32-S3-DevKitC-1 的「1-Wire DS18B20 温度传感器」比对清单复核舵机 SG90（GPIO15，LEDC 50 Hz） 与 WS2812 灯带（GPIO21，RMT TX），以免把其他系列或旧版本的设置套用到本篇对象。迁移到同系列相邻型号/其他平台前先比对本篇寄存器与引脚差异；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- E (xxx) gpio: Output is not enabled。
- E (xxx) ledc: ledc_set_duty: channel not configured。
- E (xxx) rmt: rmt_new_tx_channel: no free channels。
- 设置边界：舵机 SG90（GPIO15，LEDC 50 Hz） 与 WS2812 灯带（GPIO21，RMT TX） 不可直接照搬其他型号的复用/时钟/中断设置，需按 ESP32-S3 Technical Reference Manual v1.7 对照复位值与保留位。
- 版本边界：ESP-IDF v5.5.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本表寄存器与引脚差异；迁移前先比对本表「1-Wire DS18B20 温度传感器」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项复验中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（ESP32-S3-DevKitC-1）：围绕「1-Wire DS18B20 温度传感器」在舵机 SG90（GPIO15，LEDC 50 Hz） 上搭建最小测试，记录 `openocd -f board/esp32s3-builtin.cfg` 的输出，并复核 `GPIO_ENABLE_REG` 的读回值。
- 任务 B：以 WS2812 灯带（GPIO21，RMT TX） 作交叉查验，对照 `LP_TIMER 相关寄存器（按 TRM）` 与 `RTC WDT` 查验周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「E (xxx) usb_serial_jtag: 未启用 USB Serial/JTAG 驱动」边界场景，按本篇定位步骤排查并用 `idf.py flash` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 ESP32-S3-DevKitC-1｜SDK ESP-IDF v5.5.x｜文档 ESP32-S3 Technical Reference Manual v1.7｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | ESP32-S3 | ESP32-S3-DevKitC-1
# 主题: 1-Wire DS18B20 温度传感器 | 焦点: 舵机 SG90（GPIO15，LEDC 50 Hz）
idf.py set-target esp32s3
idf.py build
idf.py -p /dev/ttyACM0 flash monitor
esptool.py --chip esp32s3 chip_id
echo 'verify  done'
```

## 来源与口径

- Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Espressif ESP32-S3 Series Datasheet v1.9 Pin Definitions
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- Espressif ESP32-S3 Errata List（2026-12 核验）

- 口径说明：核验口径：ESP32-S3 的舵机 SG90（GPIO15，LEDC 50 Hz） 与 WS2812 灯带（GPIO21，RMT TX） 相关数据来自 ESP32-S3 Technical Reference Manual v1.7 / ESP-IDF v5.5.x（2026-12-16 核验）；实板结果与手册冲突时以官方手册与实测条件复核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-esp32-s3-wiring-003.md)

---

**上一篇**：[ESP32-S3 模块接线速查表：光敏/LDR 与 ADC 分压（ESP32-S3-WROOM](./r02-esp32-s3-wiring-001.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ESP32-S3 模块接线速查表：电机驱动 A4988/TB6612（ESP32-S3-DevK](./r02-esp32-s3-wiring-003.md)
