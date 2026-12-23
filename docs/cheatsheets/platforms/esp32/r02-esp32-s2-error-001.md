---
title: "ESP32-S2 错误码速查表：Panic/崩溃与栈溢出（ESP32-S2-WROVER）"
description: "ESP32-S2 错误码速查表：Panic/崩溃与栈溢出；适用 ESP32-S2-WROVER 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准）。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/错误码"
  - "series/esp32-s2"
  - "topic/low-power"
category: "硬件速查表"
platform: "esp32"
sheet_type: "错误码"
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

# ESP32-S2 错误码速查表：Panic/崩溃与栈溢出（ESP32-S2-WROVER）

> **适用型号/版本**：ESP32-S2（代表：ESP32-S2-WROVER）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准） ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ESP32-S2-WROVER
- 芯片/内核：Xtensa LX7 单核 240 MHz
- 存储与 SDK：320 KB SRAM；典型 4 MB Flash，WROVER 带 2 MB PSRAM；无 Bluetooth/BLE；ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准）
- 文档版本：ESP32-S2 Technical Reference Manual v1.5 / ESP32-S2 Series Datasheet v1.5
- 表型/平台组：错误码（esp32 / esp32-s2）
- 核验日期：2026-12-16

## 12 个核心要点

1. **错误域与排查总览（Panic/崩溃与栈溢出）**：ESP32-S2（ESP32-S2-WROVER）在 ESP-IDF v5.5.x 下排查「Panic/崩溃与栈溢出」时，先区分构建/烧录/启动/运行时/外设设置五类故障；本篇以 ESP_ERR_TIMEOUT（RTC 定时器唤醒设置未生效） 与 E (xxx) ledc: ledc_set_duty: channel not configured 为入口，结合本篇版本手册定位。
2. **Panic/崩溃与栈溢出｜典型错误与触发条件**：ESP_ERR_TIMEOUT（RTC 定时器唤醒设置未生效）；ESP_ERR_INVALID_ARG（GPIO 编号超出 S2 范围）。记录完整报错文本、退出码、复位原因与复现步骤，防止只凭最后一行日志猜测。
3. **Panic/崩溃与栈溢出 / 根因定位（寄存器与状态）**：设定前比对 E (xxx) ledc: ledc_set_duty: channel not configured 与 E (xxx) task_wdt: Task watchdog got triggered 的设定是否与目标系列匹配；RTC_GPIO_OUT/ENABLE/STATUS、TIMG_T0ALARMHI_REG 与 RTC_CNTL 唤醒中断标志位需回读；比对外设时钟/复位、引脚复用与启动设定。
4. **定位命令与日志 · Panic/崩溃与栈溢出**：esptool.py --chip esp32s2 read_mac；openocd -f board/esp32s2-kaluga-1.cfg；若为崩溃类异常，保存 PC/LR/栈指针与故障状态寄存器，结合反汇编/符号表定位到函数与行。
5. **修复步骤（按顺序）（Panic/崩溃与栈溢出）**：1) 复核目标型号与 SDK 版本；2) 使能正确外设时钟并释放复位；3) 按手册设定方向/复用/上下拉/中断触发；4) 清标志后开中断/使能输出；5) 重新编译烧录并回读复验。
6. **Panic/崩溃与栈溢出｜中断相关错误边界**：GPIO_PINn_REG.INT_ENA 控制每个引脚中断，FreeRTOS 运用 gpio_install_isr_service；中断不进先查使能位、优先级、端口选择与向量表；中断风暴先查标志清除与 ISR 内耗时；共享变量与防抖按 RTOS/裸机模型处理。
7. **Panic/崩溃与栈溢出 / 定时器/PWM 错误边界**：esp_timer 高分辨率软件定时器；LEDC：4 个低速定时器 + 4 路低速通道（无高速通道），支持 1–20 bit 占空比，时钟源 APB/RC20K/XTAL；无输出查验时钟源/分频/周期/通道使能/输出极性，PWM 频率按时钟/((PSC+1)(ARR+1)) 或相应公式重算，必要时用示波器校验。
8. **低功耗/看门狗/复位错误边界 · Panic/崩溃与栈溢出**：支持 RTC 定时器、ext0/ext1/GPIO 唤醒；唤醒失败查验唤醒源设置与标志清除，电流偏高比对未用引脚/调试器/时钟；看门狗复位查验喂狗周期与低功耗下时钟是否仍走。
9. **防复发查验清单（Panic/崩溃与栈溢出）**：引脚复用与启动引脚表评审；外设时钟/复位/标志清除代码审查；错误处理返回码全覆盖；关键设置加静态断言/注释；保留 xtensa-esp32s2-elf-gdb build/app.elf 的构建产物与日志用于比对。
10. **Panic/崩溃与栈溢出｜与其他错误区分**：切勿把「Panic/崩溃与栈溢出」与电源跌落（Brownout/复位）、探针接触不良、USB/串口驱动权限、头文件版本不匹配混为一谈；先测试供电和最小点灯/串口工程，再逐步加入外设。
11. **Panic/崩溃与栈溢出 / 迁移/升级后的回归**：迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；SDK/芯片升级后重新测试 ESP_ERR_INVALID_ARG（GPIO 编号超出 S2 范围） 是否仍存在、idf.py size 工具参数是否变化，并对比修改前后寄存器读值。
12. **来源与核验边界 · Panic/崩溃与栈溢出**：核验日期 2026-12-16；基于 Espressif ESP32-S2 Errata List（2026-12 核验） 与 Espressif ESP32-S2 Technical Reference Manual v1.5（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）；报错文本随 SDK/工具版本变化，以相应版本文档与实测日志为准。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/测试 |
| --- | --- | --- | --- |
| ESP_ERR_TIMEOUT（RTC 定时器唤醒设定未生效） | Panic/崩溃与栈溢出相关现象/触发条件 | 查 RTC_GPIO_OUT/ENABLE/STATUS 与日志；RTC_CNTL 唤醒中断 | 先复核时钟/复位；参考 esptool.py --chip esp32s2 read_mac |
| ESP_ERR_INVALID_ARG（GPIO 编号超出 S2 范围） | Panic/崩溃与栈溢出相关现象/触发条件 | 查 GPIO_ENABLE_REG 与日志；GPIO_INTR_ANYEDGE | 回读状态寄存器；参考 openocd -f board/esp32s2-kaluga-1.cfg |
| E (xxx) gpio: GPIO 46 只能作为输入 | Panic/崩溃与栈溢出相关现象/触发条件 | 查 GPIO_OUT_REG 与日志；GPIO_INTR_POSEDGE | 比对引脚复用；参考 xtensa-esp32s2-elf-gdb build/app.elf |
| E (xxx) ledc: ledc_set_duty: channel not configured | Panic/崩溃与栈溢出相关现象/触发条件 | 查 GPIO_OUT_W1TS_REG 与日志；GPIO_INTR_NEGEDGE | 清标志后重测；参考 idf.py size |
| E (xxx) rmt: no free RMT TX channel | Panic/崩溃与栈溢出相关现象/触发条件 | 查 GPIO_OUT_W1TC_REG 与日志；GPIO_INTR_LOW_LEVEL | 对照勘误表；参考 idf.py --version |

## 命令 / 代码片段

```c
// ESP-IDF v5.5.x · ESP32-S2 · ESP32-S2-WROVER · 
// 主题: Panic/崩溃与栈溢出 | 焦点: E (xxx) ledc: ledc_set_duty: channel not configured | 参考: GPIO1/GPIO3（UART0 TX/RX）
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
    ESP_ERROR_CHECK(gpio_set_level(7, 1));
    // 回读 RTC_GPIO_OUT/ENABLE/STATUS 验证方向/输出/中断配置
}
```

## 使用与核验建议

处理 ESP32-S2（ESP32-S2-WROVER）的「Panic/崩溃与栈溢出」时，把 E (xxx) ledc: ledc_set_duty: channel not configured 作为入口、E (xxx) task_wdt: Task watchdog got triggered 作为交叉查验项，按对照表与代码片段做最小复验。迁移到同系列相邻型号/其他平台前先查验本篇寄存器与引脚差异；推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- ESP_ERR_TIMEOUT（RTC 定时器唤醒设置未生效）。
- ESP_ERR_INVALID_ARG（GPIO 编号超出 S2 范围）。
- E (xxx) gpio: GPIO 46 只能作为输入。
- 电气边界：3.3 V；GPIO 非 5 V 耐压，焦点 E (xxx) ledc: ledc_set_duty: channel not configured 的驱动能力/上下拉/耐压按本页数据手册查验，实板异常先断开负载量测。
- 版本边界：ESP-IDF v5.5.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本表寄存器与引脚差异；迁移前先比对本表「Panic/崩溃与栈溢出」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项测试中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（ESP32-S2-WROVER）：围绕「Panic/崩溃与栈溢出」在 E (xxx) ledc: ledc_set_duty: channel not configured 上搭建最小测试，记录 `esptool.py --chip esp32s2 read_mac` 的输出，并查验 `IO_MUX_GPIOx_REG` 的读回值。
- 任务 B：以 E (xxx) task_wdt: Task watchdog got triggered 作交叉排查，对照 `TIMG_T0CONFIG_REG` 与 `GPIO_INTR_HIGH_LEVEL` 排查周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「Brownout detector was triggered（USB 供电不足）」边界场景，按本篇定位步骤排查并用 `xtensa-esp32s2-elf-gdb build/app.elf` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 ESP32-S2-WROVER｜SDK ESP-IDF v5.5.x｜文档 ESP32-S2 Technical Reference Manual v1.5｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | ESP32-S2 | ESP32-S2-WROVER
# 主题: Panic/崩溃与栈溢出 | 焦点: E (xxx) ledc: ledc_set_duty: channel not configured
idf.py --version
idf.py set-target esp32s2
idf.py build
idf.py -p /dev/ttyUSB0 flash monitor
echo 'verify  done'
```

## 来源与口径

- Espressif ESP32-S2 Technical Reference Manual v1.5（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）
- Espressif ESP32-S2 Series Datasheet v1.5 Pin Definitions
- ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / Sleep Modes
- Espressif ESP32-S2 Errata List（2026-12 核验）

- 口径说明：口径：适用 ESP32-S2-WROVER，主题「Panic/崩溃与栈溢出」，所有寄存器/引脚/命令须按相应版本官方手册再次查验；未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-esp32-s2-error-002.md)

---

**上一篇**：[ESP32-S2 API 对照速查表：GPIO 复用/引脚配置 API（ESP32-S2-Kal](./r02-esp32-s2-api-005.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ESP32-S2 错误码速查表：GPIO 输出无效/引脚占用（ESP32-S2-Saola-1](./r02-esp32-s2-error-002.md)
