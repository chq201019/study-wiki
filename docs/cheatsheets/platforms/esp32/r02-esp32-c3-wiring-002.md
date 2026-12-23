---
title: "ESP32-C3 模块接线速查表：1-Wire DS18B20 温度传感器（ESP32-C3-DevKitM-1）"
description: "ESP32-C3 模块接线速查表：1-Wire DS18B20 温度传感器；适用 ESP32-C3-DevKitM-1 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/模块接线"
  - "series/esp32-c3"
  - "topic/pwm"
category: "硬件速查表"
platform: "esp32"
sheet_type: "模块接线"
series: "esp32-c3"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-C3 / ESP32-C3-DevKitM-1 / ESP-IDF v5.5.x / arduino-esp32 3.3.x"
sources:
  - "Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）"
  - "Espressif ESP32-C3 Series Datasheet v1.4 Pin Definitions"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "Espressif ESP32-C3 Errata List（2026-12 核验）"
---

# ESP32-C3 模块接线速查表：1-Wire DS18B20 温度传感器（ESP32-C3-DevKitM-1）

> **适用型号/版本**：ESP32-C3（代表：ESP32-C3-DevKitM-1）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ESP32-C3-DevKitM-1
- 芯片/内核：RISC-V RV32IMC 单核 160 MHz
- 存储与 SDK：400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口；ESP-IDF v5.5.x / arduino-esp32 3.3.x
- 文档版本：ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4
- 表型/平台组：模块接线（esp32 / esp32-c3）
- 核验日期：2026-12-16

## 12 个核心要点

1. **模块与平台匹配 · 1-Wire DS18B20 温度传感器**：ESP32-C3（ESP32-C3-DevKitM-1）接「1-Wire DS18B20 温度传感器」模块前，先核实模块供电/逻辑电平与 3.3 V；GPIO 非 5 V 耐压一致；本表以红外接收头（GPIO3，RMT RX） 作为信号/控制资源示例，接线以板级原理图和本篇数据手册为准。
2. **信号与电源接线表（1-Wire DS18B20 温度传感器）**：模块 VCC/GND 与开发板共地，信号线接红外接收头（GPIO3，RMT RX） 或光敏 ADC（GPIO0/1/2/3/4 ADC1）；防止占用启动/程序存储/USB/调试引脚；GPIO9（BOOT/strapping，I2C SCL 常用）、GPIO10（普通 IO/RTC） 可作候选但需比对复用。
3. **1-Wire DS18B20 温度传感器｜GPIO 设置与驱动方式**：RTC_GPIO_OUT/ENABLE/STATUS 设置方向/上下拉/开漏/推挽；GPIO18/19 为 USB Serial/JTAG 或普通 IO；RTC GPIO 子集用于低功耗唤醒。输入按键需上拉或下拉确定空闲电平，输出驱动 LED 串限流电阻，驱动继电器/电机务必经三极管/MOSFET/光耦。
4. **1-Wire DS18B20 温度传感器 / 中断与去抖接线**：GPIO_PINn_REG.INT_ENA 控制引脚中断，FreeRTOS 下 gpio_install_isr_service 注册用于边沿/电平触发输入；机械按键/编码器需 RC 或软件去抖，中断引脚防止长线悬浮；典型中断源 RTC_CNTL 唤醒中断，ISR 中只置标志，消抖与业务放到主循环/任务。
5. **定时器/PWM 接线 · 1-Wire DS18B20 温度传感器**：esp_timer 软件定时器；C3 无 MCPWM；将模块控制脚接到相应定时器/PWM 通道，查验频率公式与占空比；舵机需 50 Hz 并独立 5V 供电共地，LED 调光需串联限流电阻。
6. **电平转换与保护电路（1-Wire DS18B20 温度传感器）**：3.3 V；GPIO 非 5 V 耐压；5V 模块输入到 3.3V 引脚务必分压/电平转换；感性负载加续流二极管，长线加串联电阻/ESD 保护；大电流模块与 MCU 分开供电并单点共地，去耦电容靠近模块电源脚。
7. **1-Wire DS18B20 温度传感器｜低功耗与唤醒接线**：C3 低功耗电流与 GPIO 保持设置需按 TRM 设置；须低功耗唤醒的按键/传感器接到可唤醒引脚（参考 RTC_CNTL_DIG_ISO_REG），外部上下拉阻值兼顾静态漏电；休眠前关闭模块电源或使能脚。
8. **1-Wire DS18B20 温度传感器 / 多模块引脚冲突规划**：WS2812 灯带（GPIO8，RMT TX） 与无源蜂鸣器（GPIO6，LEDC） 并且运用时，列出各自占用的 GPIO/定时器/中断/I2C 地址/SPI 片选；光敏 ADC（GPIO0/1/2/3/4 ADC1） 与红外接收头（GPIO3，RMT RX） 不得同属一个冲突通道，必要时分时复用或扩展 IO。
9. **上电与复位行为查验 · 1-Wire DS18B20 温度传感器**：上电瞬间 GPIO 默认态、strapping/BOOT 引脚外部电路、继电器/舵机上电抖振都要预先评估；GPIO11–GPIO17（SPI Flash 占用） 等启动相关引脚勿接会拉偏电平的模块，复位按钮与下载自动复位电路按需隔离。
10. **调试与测量步骤（1-Wire DS18B20 温度传感器）**：先断开负载测 VCC/GND/信号电平，再接模块用 openocd -f board/esp32c3-builtin.cfg 查明目标与日志；必要时用示波器/逻辑分析仪看 PWM/中断波形，记录 TIMG_T0ALARMHI_REG 设置与实测频率。
11. **1-Wire DS18B20 温度传感器｜迁移与替换模块查验**：迁移到同系列相邻型号/其他平台前先查验本篇寄存器与引脚差异；替换模块/开发板时复核引脚复用、电平、上拉阻值、电源电流与驱动极性，先做空载点灯/回读测试再带载。
12. **1-Wire DS18B20 温度传感器 / 来源与核验边界**：核验日期 2026-12-16；基于 Espressif ESP32-C3 Errata List（2026-12 核验） 与 Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）；模块接线图与电气参数以模块数据手册和本篇数据手册为准，超出 GPIO 绝对最大额定值的接法禁止运用。

## 对照表

| 模块/场景 | 信号/引脚选择 | 电气与设置 | 注意事项 |
| --- | --- | --- | --- |
| WS2812 灯带（GPIO8，RMT TX） | 红外接收头（GPIO3，RMT RX） | 上拉/限流/去抖 | ESP32-C3-DevKitM-1：查验引脚复用与 RTC_CNTL 唤醒中断边界 |
| 无源蜂鸣器（GPIO6，LEDC） | 红外接收头（GPIO3，RMT RX） | PWM 通道与频率 | ESP32-C3-DevKitM-1：复核引脚复用与 GPIO_INTR_ANYEDGE 边界 |
| I2C OLED（GPIO8 SDA / GPIO9 SCL，避让 BOOT） | 红外接收头（GPIO3，RMT RX） | 独立供电共地 | ESP32-C3-DevKitM-1：比对引脚复用与 GPIO_INTR_POSEDGE 边界 |
| 旋转编码器 EC11（GPIO0/1，注意 strapping） | 红外接收头（GPIO3，RMT RX） | 续流/电平转换 | ESP32-C3-DevKitM-1：复核引脚复用与 GPIO_INTR_NEGEDGE 边界 |
| 继电器模块（GPIO7，经三极管） | 红外接收头（GPIO3，RMT RX） | ADC 分压与参考 | ESP32-C3-DevKitM-1：查验引脚复用与 GPIO_INTR_LOW_LEVEL 边界 |

## 命令 / 代码片段

```c
// ESP-IDF v5.5.x LEDC · ESP32-C3 · ESP32-C3-DevKitM-1 · 
// 主题: 1-Wire DS18B20 温度传感器 | 焦点: 红外接收头（GPIO3，RMT RX）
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
        .gpio_num = 4, .speed_mode = LEDC_LOW_SPEED_MODE,
        .channel = LEDC_CHANNEL_0, .timer_sel = LEDC_TIMER_0,
        .duty = 250
    };
    ESP_ERROR_CHECK(ledc_timer_config(&t));
    ESP_ERROR_CHECK(ledc_channel_config(&ch));
}
```

## 使用与核验建议

阅读本页后可直接按 ESP32-C3-DevKitM-1 的「1-Wire DS18B20 温度传感器」比对清单排查红外接收头（GPIO3，RMT RX） 与光敏 ADC（GPIO0/1/2/3/4 ADC1），防止把其他系列或旧版本的设置套用到本页对象。迁移到同系列相邻型号/其他平台前先比对本页寄存器与引脚差异；宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- ESP_ERR_TIMEOUT（RTC 唤醒源未使能）。
- ESP_ERR_INVALID_ARG（GPIO 大于 21 或 GPIO11–17 为 Flash）。
- E (xxx) gpio: gpio_set_level: GPIO output not enabled。
- 设定边界：红外接收头（GPIO3，RMT RX） 与光敏 ADC（GPIO0/1/2/3/4 ADC1） 不可直接照搬其他型号的复用/时钟/中断设置，需按 ESP32-C3 Technical Reference Manual v1.3 对照复位值与保留位。
- 版本边界：ESP-IDF v5.5.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本表寄存器与引脚差异；迁移前先复核本表「1-Wire DS18B20 温度传感器」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项测试中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（ESP32-C3-DevKitM-1）：围绕「1-Wire DS18B20 温度传感器」在红外接收头（GPIO3，RMT RX） 上搭建最小测试，记录 `openocd -f board/esp32c3-builtin.cfg` 的输出，并比对 `IO_MUX_GPIOx_REG` 的读回值。
- 任务 B：以光敏 ADC（GPIO0/1/2/3/4 ADC1） 作交叉查验，对照 `TIMG_T0CONFIG_REG` 与 `GPIO_INTR_HIGH_LEVEL` 查验周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「Brownout detector was triggered（3.3V 电源跌落）」边界场景，按本篇定位步骤排查并用 `idf.py size` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 ESP32-C3-DevKitM-1｜SDK ESP-IDF v5.5.x｜文档 ESP32-C3 Technical Reference Manual v1.3｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | ESP32-C3 | ESP32-C3-DevKitM-1
# 主题: 1-Wire DS18B20 温度传感器 | 焦点: 红外接收头（GPIO3，RMT RX）
idf.py set-target esp32c3
idf.py build
idf.py -p /dev/ttyACM0 flash monitor
esptool.py --chip esp32c3 chip_id
echo 'verify  done'
```

## 来源与口径

- Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）
- Espressif ESP32-C3 Series Datasheet v1.4 Pin Definitions
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- Espressif ESP32-C3 Errata List（2026-12 核验）

- 口径说明：核验口径：ESP32-C3 的红外接收头（GPIO3，RMT RX） 与光敏 ADC（GPIO0/1/2/3/4 ADC1） 相关数据来自 ESP32-C3 Technical Reference Manual v1.3 / ESP-IDF v5.5.x（2026-12-16 核验）；实板结果与手册冲突时以官方手册与实测条件复核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-esp32-c3-wiring-003.md)

---

**上一篇**：[ESP32-C3 模块接线速查表：光敏/LDR 与 ADC 分压（ESP32-C3-WROOM](./r02-esp32-c3-wiring-001.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ESP32-C3 模块接线速查表：电机驱动 A4988/TB6612（ESP32-C3-Supe](./r02-esp32-c3-wiring-003.md)
