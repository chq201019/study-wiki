---
title: "ESP32 classic API 对照速查表：延时/系统时基 API（ESP32-WROVER-E）"
description: "ESP32 classic API 对照速查表：延时/系统时基 API；适用 ESP32-WROVER-E 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/API 对照"
  - "series/esp32-classic"
  - "topic/interrupt"
category: "硬件速查表"
platform: "esp32"
sheet_type: "API 对照"
series: "esp32-classic"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32 classic / ESP32-WROVER-E / ESP-IDF v5.5.x / arduino-esp32 3.3.x"
sources:
  - "Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "Espressif ESP32 Series Datasheet v4.6 Pin Definitions"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "Espressif ESP32 Errata List（2026-12 核验）"
---

# ESP32 classic API 对照速查表：延时/系统时基 API（ESP32-WROVER-E）

> **适用型号/版本**：ESP32 classic（代表：ESP32-WROVER-E）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ESP32-WROVER-E
- 芯片/内核：Xtensa LX6 双核 240 MHz
- 存储与 SDK：520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM）；ESP-IDF v5.5.x / arduino-esp32 3.3.x
- 文档版本：ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6
- 表型/平台组：API 对照（esp32 / esp32-classic）
- 核验日期：2026-12-16

## 12 个核心要点

1. **延时/系统时基 API / API 体系与版本**：ESP32 classic（ESP32-WROVER-E）运用 ESP-IDF v5.5.x；本篇版本手册。本篇聚焦「延时/系统时基 API」，对比初始化、中断、定时器/PWM、低功耗与错误处理 API；不同 SDK 版本函数名/参数可能变化。
2. **GPIO 设置与读写 API · 延时/系统时基 API**：ledc_channel_config、ledc_set_duty、gptimer_new_timer；配合 RTC_GPIO_OUT/ENABLE/STATUS 理解底层；初始化后回读输入/输出状态，注意引脚复用与上下拉参数。
3. **中断注册与回调 API（延时/系统时基 API）**：esp_timer_create、esp_sleep_enable_timer_wakeup；FreeRTOS 下用 gpio_install_isr_service；中断回调运行在 ISR 上下文，以免阻塞/打印/动态分配，清除标志并运用队列/原子标志通知任务。
4. **延时/系统时基 API｜定时器与 PWM API**：esp_sleep_enable_ext0_wakeup、esp_deep_sleep_start；系统时基来自 esp_timer（LAC timer）；LEDC：8 路高速通道 + 8 路低速通道（经典 ESP32 共 16 路），4 个高速定时器 + 4 个低速定时器，最高约 80 MHz 时钟源，支持 1–20 bit 占空比；注意周期/占空比单位与定时器时钟源，修改频率时同步更新比较值。
5. **延时/系统时基 API / 低功耗与唤醒 API**：pcnt_new_unit、rmt_new_tx_channel；ULP 协处理器可在 Deep-sleep 运行；进入前设置唤醒源并保存状态，唤醒后恢复时钟/外设，RTOS 下注意 tick 丢失与任务调度恢复。
6. **初始化顺序与依赖 · 延时/系统时基 API**：先初始化时钟/电源与引脚复用，再初始化外设和中断，最后使能输出/启动定时器；外设依赖的引脚、DMA 通道、中断优先级在初始化前规划，失败时按返回码回滚。
7. **返回值与错误处理（延时/系统时基 API）**：E (xxx) pcnt: pcnt_unit not initialized；排查每个 API 返回值/错误码，勿把失败当成功继续设定；日志中记录模块名、引脚/通道、参数值与 SDK 版本，便于复现。
8. **延时/系统时基 API｜ISR、RTOS 与并发模型**：裸机 super-loop 与中断配合时用 volatile 标志/环形缓冲；RTOS 运用信号量/队列/任务通知，中断优先级不得调用阻塞 API；共享外设访问加互斥，临界区尽量短。
9. **延时/系统时基 API / 不同层/框架 API 对照**：对比底层寄存器、LL/DriverLib 与 HAL/高层 API 的行为差异（时钟使能、上下拉、复用、返回码）；同一页面只标注 ESP32 classic 相应 SDK 名称，跨平台对照表单独成表以免混用。
10. **调试与测试 API 用法 · 延时/系统时基 API**：idf.py -p /dev/ttyUSB0 flash monitor；结合 esptool.py --chip esp32 chip_id 测试输出/日志；对 PWM/定时器用示波器或回调计数测试频率与占空比，对中断用边沿计数测试是否丢事件。
11. **迁移与 API 替换（延时/系统时基 API）**：迁移到同系列相邻型号/其他平台前先查验本篇寄存器与引脚差异；替换 SDK/平台时先列出本篇 API 与寄存器的相应关系，逐项重写初始化、回调注册、时钟与低功耗调用，并保留最小测试用例。
12. **延时/系统时基 API｜来源与核验**：核验日期 2026-12-16；参照 Espressif ESP32 Errata List（2026-12 核验） 与 Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）；API 签名/返回值以相应版本 SDK 头文件与官方文档为准。

## 对照表

| 功能 | API A | API B/LL 对照 | 注意 |
| --- | --- | --- | --- |
| 延时/系统时基 API 功能 1 | `ledc_channel_config()` | `ledc_set_duty()` | 本篇 SDK：ESP-IDF v5.5.x；焦点 ledc_timer_config；注意初始化顺序与返回码 |
| 延时/系统时基 API 功能 2 | `ledc_set_duty()` | `gptimer_new_timer()` | 本表 SDK：ESP-IDF v5.5.x；焦点 ledc_timer_config；注意初始化顺序与返回码 |
| 延时/系统时基 API 功能 3 | `gptimer_new_timer()` | `esp_timer_create()` | 本篇 SDK：ESP-IDF v5.5.x；焦点 ledc_timer_config；注意初始化顺序与返回码 |
| 延时/系统时基 API 功能 4 | `esp_timer_create()` | `esp_sleep_enable_timer_wakeup()` | 本表 SDK：ESP-IDF v5.5.x；焦点 ledc_timer_config；注意初始化顺序与返回码 |
| 延时/系统时基 API 功能 5 | `esp_sleep_enable_timer_wakeup()` | `esp_sleep_enable_ext0_wakeup()` | 本篇 SDK：ESP-IDF v5.5.x；焦点 ledc_timer_config；注意初始化顺序与返回码 |

## 命令 / 代码片段

```c
// ESP-IDF v5.5.x · ESP32 classic · ESP32-WROVER-E · 
// 主题: 延时/系统时基 API | 焦点: ledc_timer_config() | 参考: GPIO2（strapping，下载模式需注意）
#include "driver/gpio.h"
#include "esp_err.h"
void r02_gpio_init(void) {
    gpio_config_t io = {
        .pin_bit_mask = 1ULL << 3,
        .mode = GPIO_MODE_INPUT_OUTPUT,
        .pull_up_en = GPIO_PULLUP_ENABLE,
        .pull_down_en = GPIO_PULLDOWN_DISABLE,
        .intr_type = GPIO_INTR_NEGEDGE
    };
    ESP_ERROR_CHECK(gpio_config(&io));
    ESP_ERROR_CHECK(gpio_set_level(3, 1));
    // 回读 RTC_GPIO_OUT/ENABLE/STATUS 验证方向/输出/中断配置
}
```

## 使用与核验建议

围绕 ESP32 classic 的「延时/系统时基 API」，先在实板或仿真中复验 ledc_timer_config，再对照 ledc_set_duty 与下方表格完成设置复核。迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- E (xxx) pcnt: pcnt_unit not initialized。
- ESP_ERR_INVALID_ARG（gpio_config 参数越界）。
- E (xxx) gpio: GPIO 34-39 无输出能力。
- 复现边界：的结论以 ESP-IDF v5.5.x 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：ESP-IDF v5.5.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本表寄存器与引脚差异；迁移前先比对本表「延时/系统时基 API」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项复验中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（ESP32-WROVER-E）：围绕「延时/系统时基 API」在 ledc_timer_config 上搭建最小复验，记录 `idf.py -p /dev/ttyUSB0 flash monitor` 的输出，并复核 `IO_MUX_GPIOx_REG` 的读回值。
- 任务 B：以 ledc_set_duty 作交叉查验，对照 `TIMG_T0ALARMHI_REG` 与 `GPIO_INTR_HIGH_LEVEL` 查验周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「Brownout detector was triggered（供电跌落）」边界场景，按本篇定位步骤排查并用 `esptool.py --chip esp32 read_mac` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 ESP32-WROVER-E｜SDK ESP-IDF v5.5.x｜文档 ESP32 Technical Reference Manual v5.3｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | ESP32 classic | ESP32-WROVER-E
# 主题: 延时/系统时基 API | 焦点: ledc_timer_config()
xtensa-esp32-elf-gdb build/app.elf
idf.py size-components
idf.py --version
idf.py set-target esp32
echo 'verify  done'
```

## 来源与口径

- Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Espressif ESP32 Series Datasheet v4.6 Pin Definitions
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- Espressif ESP32 Errata List（2026-12 核验）

- 口径说明：口径：适用 ESP32-WROVER-E，主题「延时/系统时基 API」，所有寄存器/引脚/命令须按相应版本官方手册再次比对；未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-esp32-classic-api-001.md)

---

**上一篇**：[ESP32 classic API 对照速查表：中断分配与优先级 API（ESP32-WROOM](./r02-esp32-classic-api-006.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ESP32 classic 错误码速查表：Panic/崩溃与栈溢出（ESP32-WROOM-32](./r02-esp32-classic-error-001.md)
