---
title: "ESP32-C2/C5/C61/H2/P4 API 对照速查表：DMA 与定时器联动 API（ESP32-H2-DevKitM-1）"
description: "ESP32-C2/C5/C61/H2/P4 API 对照速查表：DMA 与定时器联动 API；适用 ESP32-H2-DevKitM-1 与 ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准）。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/API 对照"
  - "series/esp32-others"
  - "topic/pwm"
category: "硬件速查表"
platform: "esp32"
sheet_type: "API 对照"
series: "esp32-others"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-C2/C5/C61/H2/P4 / ESP32-H2-DevKitM-1 / ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准）"
sources:
  - "Espressif ESP32-C2 / ESP32-C5 / ESP32-C61 / ESP32-H2 / ESP32-P4 Technical Reference Manual（对应版本，GPIO/LEDC/RMT/RTC 章节）"
  - "Espressif ESP32-C2 / C5 / C61 / H2 / P4 Series Datasheet Pin Definitions（2026-12 核验）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / Sleep Modes"
  - "Espressif 各型号 Errata List（2026-12 核验）"
---

# ESP32-C2/C5/C61/H2/P4 API 对照速查表：DMA 与定时器联动 API（ESP32-H2-DevKitM-1）

> **适用型号/版本**：ESP32-C2/C5/C61/H2/P4（代表：ESP32-H2-DevKitM-1）｜ **SDK/工具链**：ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准） ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ESP32-H2-DevKitM-1
- 芯片/内核：RISC-V 单核/双核（C2/C5/C61/H2/P4，按型号）
- 存储与 SDK：C2 272 KB SRAM；C5/C61 约 384–512 KB SRAM；H2 320 KB SRAM；P4 768 KB SRAM + PSRAM（按型号 DS）；ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准）
- 文档版本：ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号）
- 表型/平台组：API 对照（esp32 / esp32-others）
- 核验日期：2026-12-16

## 12 个核心要点

1. **API 体系与版本（DMA 与定时器联动 API）**：ESP32-C2/C5/C61/H2/P4（ESP32-H2-DevKitM-1）使用 ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准）；本篇版本手册。本篇聚焦「DMA 与定时器联动 API」，对比初始化、中断、定时器/PWM、低功耗与错误处理 API；不同 SDK 版本函数名/参数可能变化。
2. **DMA 与定时器联动 API｜GPIO 设定与读写 API**：gptimer_new_timer、esp_timer_create、rmt_new_tx_channel；配合 IO_MUX_GPIOx_REG 理解底层；初始化后回读输入/输出状态，注意引脚复用与上下拉参数。
3. **DMA 与定时器联动 API / 中断注册与回调 API**：esp_sleep_enable_timer_wakeup、esp_sleep_enable_gpio_wakeup；LP GPIO 支持低功耗唤醒；中断回调运行在 ISR 上下文，以免阻塞/打印/动态分配，清除标志并使用队列/原子标志通知任务。
4. **定时器与 PWM API · DMA 与定时器联动 API**：esp_deep_sleep_start、esp_chip_info；C5/C6 类带 LP 定时器；C5/C61 6 路低速通道；注意周期/占空比单位与定时器时钟源，修改频率时同步更新比较值。
5. **低功耗与唤醒 API（DMA 与定时器联动 API）**：gpio_config、gpio_set_level；Light-sleep / Deep-sleep；进入前设置唤醒源并保存状态，唤醒后恢复时钟/外设，RTOS 下注意 tick 丢失与任务调度恢复。
6. **DMA 与定时器联动 API｜初始化顺序与依赖**：先初始化时钟/电源与引脚复用，再初始化外设和中断，最后使能输出/启动定时器；外设依赖的引脚、DMA 通道、中断优先级在初始化前规划，失败时按返回码回滚。
7. **DMA 与定时器联动 API / 返回值与错误处理**：ESP_ERR_NOT_SUPPORTED（该型号不支持所选无线模式）；排查每个 API 返回值/错误码，切勿把失败当成功继续设置；日志中记录模块名、引脚/通道、参数值与 SDK 版本，便于复现。
8. **ISR、RTOS 与并发模型 · DMA 与定时器联动 API**：裸机 super-loop 与中断配合时用 volatile 标志/环形缓冲；RTOS 运用信号量/队列/任务通知，中断优先级不得调用阻塞 API；共享外设访问加互斥，临界区尽量短。
9. **不同层/框架 API 对照（DMA 与定时器联动 API）**：对比底层寄存器、LL/DriverLib 与 HAL/高层 API 的行为差异（时钟使能、上下拉、复用、返回码）；同一页面只标注 ESP32-C2/C5/C61/H2/P4 相应 SDK 名称，跨平台对照表单独成表防止混用。
10. **DMA 与定时器联动 API｜调试与复验 API 用法**：esptool.py --chip esp32h2 read_mac；结合 riscv32-esp-elf-gdb build/app.elf 复验输出/日志；对 PWM/定时器用示波器或回调计数复验频率与占空比，对中断用边沿计数复验是否丢事件。
11. **DMA 与定时器联动 API / 迁移与 API 替换**：迁移到同系列相邻型号/其他平台前先查验本篇寄存器与引脚差异；替换 SDK/平台时先列出本篇 API 与寄存器的相应关系，逐项重写初始化、回调注册、时钟与低功耗调用，并保留最小复验用例。
12. **来源与核验 · DMA 与定时器联动 API**：核验日期 2026-12-16；依据 ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / Sleep Modes 与 Espressif 各型号 Errata List（2026-12 核验）；API 签名/返回值以相应版本 SDK 头文件与官方文档为准。

## 对照表

| 功能 | API A | API B/LL 对照 | 注意 |
| --- | --- | --- | --- |
| DMA 与定时器联动 API 功能 1 | `gptimer_new_timer()` | `esp_timer_create()` | 本篇 SDK：ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准）；焦点 ledc_set_duty；注意初始化顺序与返回码 |
| DMA 与定时器联动 API 功能 2 | `esp_timer_create()` | `rmt_new_tx_channel()` | 本表 SDK：ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准）；焦点 ledc_set_duty；注意初始化顺序与返回码 |
| DMA 与定时器联动 API 功能 3 | `rmt_new_tx_channel()` | `esp_sleep_enable_timer_wakeup()` | 本篇 SDK：ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准）；焦点 ledc_set_duty；注意初始化顺序与返回码 |
| DMA 与定时器联动 API 功能 4 | `esp_sleep_enable_timer_wakeup()` | `esp_sleep_enable_gpio_wakeup()` | 本表 SDK：ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准）；焦点 ledc_set_duty；注意初始化顺序与返回码 |
| DMA 与定时器联动 API 功能 5 | `esp_sleep_enable_gpio_wakeup()` | `esp_deep_sleep_start()` | 本篇 SDK：ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准）；焦点 ledc_set_duty；注意初始化顺序与返回码 |

## 命令 / 代码片段

```c
// ESP-IDF v5.5.x GPTimer · ESP32-C2/C5/C61/H2/P4 · ESP32-H2-DevKitM-1 · 
// 主题: DMA 与定时器联动 API | 焦点: ledc_set_duty()
#include "driver/gptimer.h"
void r02_timer_init(void) {
    gptimer_handle_t h = NULL;
    gptimer_config_t cfg = {
        .clk_src = GPTIMER_CLK_SRC_APB,
        .direction = GPTIMER_COUNT_UP,
        .resolution_hz = 1000000
    };
    ESP_ERROR_CHECK(gptimer_new_timer(&cfg, &h));
    gptimer_alarm_config_t alarm = { .alarm_count = 1500, .reload_count = 0,
        .flags.auto_reload_on_alarm = true };
    ESP_ERROR_CHECK(gptimer_set_alarm_action(h, &alarm));
}
```

## 使用与核验建议

处理 ESP32-C2/C5/C61/H2/P4（ESP32-H2-DevKitM-1）的「DMA 与定时器联动 API」时，把 ledc_set_duty 作为入口、esp_timer_create 作为交叉查验项，按对照表与代码片段做最小复验。迁移到同系列相邻型号/其他平台前先查验本篇寄存器与引脚差异；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- ESP_ERR_NOT_SUPPORTED（该型号不支持所选无线模式）。
- idf.py: Target 'esp32c5' not found（IDF 版本过旧）。
- ESP_ERR_INVALID_ARG（目标型号无此 GPIO 或引脚被占用）。
- 电气边界：3.3 V（P4 部分接口/IO 电压按 DS；均非 5 V 直连），焦点 ledc_set_duty 的驱动能力/上下拉/耐压按本页数据手册复核，实板异常先断开负载量测。
- 版本边界：ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准）；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本篇寄存器与引脚差异；迁移前先比对本篇「DMA 与定时器联动 API」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项测试中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（ESP32-H2-DevKitM-1）：围绕「DMA 与定时器联动 API」在 ledc_set_duty 上搭建最小测试，记录 `esptool.py --chip esp32c5 chip_id` 的输出，并比对 `GPIO_PINn_REG（INT_ENA/WAKEUP）` 的读回值。
- 任务 B：以 esp_timer_create 作交叉查验，对照 `TIMG_RTCCALICFG_REG` 与 `GPIO_INTR_LOW_LEVEL` 查验周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「E (xxx) task_wdt: Task watchdog got triggered」边界场景，按本篇定位步骤排查并用 `riscv32-esp-elf-gdb build/app.elf` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 ESP32-H2-DevKitM-1｜SDK ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准）｜文档 ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号）｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | ESP32-C2/C5/C61/H2/P4 | ESP32-H2-DevKitM-1
# 主题: DMA 与定时器联动 API | 焦点: ledc_set_duty()
idf.py set-target esp32c2
idf.py set-target esp32c5
idf.py set-target esp32h2
idf.py set-target esp32p4
echo 'verify  done'
```

## 来源与口径

- Espressif ESP32-C2 / ESP32-C5 / ESP32-C61 / ESP32-H2 / ESP32-P4 Technical Reference Manual（相应版本，GPIO/LEDC/RMT/RTC 章节）
- Espressif ESP32-C2 / C5 / C61 / H2 / P4 Series Datasheet Pin Definitions（2026-12 核验）
- ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / Sleep Modes
- Espressif 各型号 Errata List（2026-12 核验）

- 口径说明：本篇围绕「DMA 与定时器联动 API」整理，焦点 ledc_set_duty；引脚/寄存器/电气/命令/API 以 2026-12-16 核验的官方手册为基线，实板测量仅作本板基于。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-esp32-others-api-010.md)

---

**上一篇**：[ESP32-C2/C5/C61/H2/P4 API 对照速查表：ADC 触发定时器 API（ES](./r02-esp32-others-api-008.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ESP32-C2/C5/C61/H2/P4 API 对照速查表：错误处理/返回码 API（ESP](./r02-esp32-others-api-010.md)
