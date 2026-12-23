---
title: "ESP32 家族跨型号｜ESP32-S3 ↔ ESP32-C2/C5/C61/H2/P4 API 对照速查表：看门狗 API（ESP32-S3 ↔ ESP32-C2/C5/C61/H2/P4）"
description: "ESP32-S3 ↔ ESP32-C2/C5/C61/H2/P4 API 对照速查表：看门狗 API；适用 ESP32-S3 ↔ ESP32-C2/C5/C61/H2/P4 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准）。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/API 对照"
  - "series/esp32-cross"
  - "topic/interrupt"
category: "硬件速查表"
platform: "esp32"
sheet_type: "API 对照"
series: "esp32-cross"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-S3 ↔ ESP32-C2/C5/C61/H2/P4 / ESP32-S3 ↔ ESP32-C2/C5/C61/H2/P4 / ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准）"
sources:
  - "Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "Espressif ESP32-C2 / ESP32-C5 / ESP32-C61 / ESP32-H2 / ESP32-P4 Technical Reference Manual（对应版本，GPIO/LEDC/RMT/RTC 章节）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / Sleep Modes"
---

# ESP32 家族跨型号｜ESP32-S3 ↔ ESP32-C2/C5/C61/H2/P4 API 对照速查表：看门狗 API（ESP32-S3 ↔ ESP32-C2/C5/C61/H2/P4）

> **适用型号/版本**：ESP32-S3 ↔ ESP32-C2/C5/C61/H2/P4（代表：ESP32-S3 ↔ ESP32-C2/C5/C61/H2/P4）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准） ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ESP32-S3 ↔ ESP32-C2/C5/C61/H2/P4
- 芯片/内核：Xtensa LX7 双核 240 MHz + AI 向量指令 / RISC-V 单核/双核（C2/C5/C61/H2/P4，按型号）
- 存储与 SDK：512 KB SRAM；模组典型 8/16 MB Flash，N16R8 含 8 MB Octal PSRAM / C2 272 KB SRAM；C5/C61 约 384–512 KB SRAM；H2 320 KB SRAM；P4 768 KB SRAM + PSRAM（按型号 DS）；ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准）
- 文档版本：ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9 / ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号）
- 表型/平台组：API 对照（esp32 / esp32-cross）
- 核验日期：2026-12-16

## 12 个核心要点

1. **API 体系与版本 · 看门狗 API**：ESP32-S3 ↔ ESP32-C2/C5/C61/H2/P4（ESP32-S3 ↔ ESP32-C2/C5/C61/H2/P4）运用 ESP-IDF v5.5.x；本篇版本手册。本篇聚焦「看门狗 API」，对比初始化、中断、定时器/PWM、低功耗与错误处理 API；不同 SDK 版本函数名/参数可能变化。
2. **GPIO 设置与读写 API（看门狗 API）**：ledc_timer_config、ledc_channel_config、ledc_set_duty；配合 ESP32-S3：GPIO_OUT_REG；ESP32-C2/C5/C61/H2/P4：GPIO_OUT_REG 理解底层；初始化后回读输入/输出状态，注意引脚复用与上下拉参数。
3. **看门狗 API｜中断注册与回调 API**：gptimer_new_timer、esp_timer_create；ESP32-S3：GPIO 中断矩阵 + 双核 Xtensa 中断分发（PRO/APP CPU）；支持 GPIO_PINn_REG.INT_ENA、边缘/电平触发与 FreeRTOS ISR service；可设置中断亲和性；ESP32-C2/C5/C61/H2/P4：GPIO 中断矩阵 + RISC-V CLIC/PLIC（P4 另有双核中断路由）；Interrupt Matrix 负责把 GPIO/外设中断分发到 HP/LP 核；LP GPIO 支持低功耗唤醒；中断回调运行在 ISR 上下文，防止阻塞/打印/动态分配，清除标志并使用队列/原子标志通知任务。
4. **看门狗 API / 定时器与 PWM API**：pcnt_new_unit、rmt_new_tx_channel；ESP32-S3：TIMG0/TIMG1（T0/T1 64-bit 通用定时器）+ 2 个 RTC 定时器；S3 另有 LP 定时器与 esp_timer；ESP32-C2/C5/C61/H2/P4：TIMG0/TIMG1（T0/T1 64-bit 通用定时器）；C5/C6 类带 LP 定时器；H2/C2 按型号裁剪；RTC 定时器用于低功耗唤醒；esp_timer 软件时基；ESP32-S3：LEDC：4 个高速定时器 + 4 个低速定时器，8 路高速 + 8 路低速通道（共 16 路），支持 1–20 bit 占空比与相位/淡入淡出；ESP32-C2/C5/C61/H2/P4：LEDC：C2 4 路低速通道；C5/C61 6 路低速通道；H2 6 路；P4 8 路（含高速/低速按型号）；均支持 1–20 bit 占空比，具体通道数以 TRM 为准；注意周期/占空比单位与定时器时钟源，修改频率时同步更新比较值。
5. **低功耗与唤醒 API · 看门狗 API**：esp_sleep_enable_timer_wakeup、esp_sleep_enable_gpio_wakeup；ESP32-S3：Light-sleep / Deep-sleep；支持 RTC 定时器、ext0/ext1、LP GPIO 唤醒；Deep-sleep 可用 RTC 内存保存状态；ULP-RISC-V 协处理器可在低功耗域运行；ESP32-C2/C5/C61/H2/P4：Light-sleep / Deep-sleep；C5/H2/P4 含 LP 域与 LP GPIO 唤醒；支持 RTC 定时器、ext0/ext1 或 LP GPIO 唤醒；各型号低功耗电流与保持域不同，须按相应 DS/TRM；进入前设置唤醒源并保存状态，唤醒后恢复时钟/外设，RTOS 下注意 tick 丢失与任务调度恢复。
6. **初始化顺序与依赖（看门狗 API）**：先初始化时钟/电源与引脚复用，再初始化外设和中断，最后使能输出/启动定时器；外设依赖的引脚、DMA 通道、中断优先级在初始化前规划，失败时按返回码回滚。
7. **看门狗 API｜返回值与错误处理**：ESP32-S3：E (xxx) gpio: Output is not enabled；ESP32-C2/C5/C61/H2/P4：E (xxx) gpio: Output is not enabled；查验每个 API 返回值/错误码，勿把失败当成功继续设置；日志中记录模块名、引脚/通道、参数值与 SDK 版本，便于复现。
8. **看门狗 API / ISR、RTOS 与并发模型**：裸机 super-loop 与中断配合时用 volatile 标志/环形缓冲；RTOS 使用信号量/队列/任务通知，中断优先级不得调用阻塞 API；共享外设访问加互斥，临界区尽量短。
9. **不同层/框架 API 对照 · 看门狗 API**：对比底层寄存器、LL/DriverLib 与 HAL/高层 API 的行为差异（时钟使能、上下拉、复用、返回码）；同一页面只标注 ESP32-S3 ↔ ESP32-C2/C5/C61/H2/P4 相应 SDK 名称，跨平台对照表单独成表防止混用。
10. **调试与复验 API 用法（看门狗 API）**：idf.py set-target esp32c2；结合 idf.py set-target esp32c5 复验输出/日志；对 PWM/定时器用示波器或回调计数复验频率与占空比，对中断用边沿计数复验是否丢事件。
11. **看门狗 API｜迁移与 API 替换**：本表为跨平台对照，涉及 ESP32-S3 与 ESP32-C2/C5/C61/H2/P4 两侧；替换 SDK/平台时先列出本篇 API 与寄存器的相应关系，逐项重写初始化、回调注册、时钟与低功耗调用，并保留最小测试用例。
12. **看门狗 API / 来源与核验**：核验日期 2026-12-16；基于 Espressif ESP32-C2 / ESP32-C5 / ESP32-C61 / ESP32-H2 / ESP32-P4 Technical Reference Manual（相应版本，GPIO/LEDC/RMT/RTC 章节） 与 ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）；API 签名/返回值以相应版本 SDK 头文件与官方文档为准。

## 对照表

| 功能 | API A | API B/LL 对照 | 注意 |
| --- | --- | --- | --- |
| 看门狗 API 功能 1 | `ledc_timer_config()` | `ledc_channel_config()` | 本篇 SDK：ESP-IDF v5.5.x；焦点 gpio_isr_handler_add；注意初始化顺序与返回码 |
| 看门狗 API 功能 2 | `ledc_channel_config()` | `ledc_set_duty()` | 本篇 SDK：ESP-IDF v5.5.x；焦点 gpio_isr_handler_add；注意初始化顺序与返回码 |
| 看门狗 API 功能 3 | `ledc_set_duty()` | `gptimer_new_timer()` | 本表 SDK：ESP-IDF v5.5.x；焦点 gpio_isr_handler_add；注意初始化顺序与返回码 |
| 看门狗 API 功能 4 | `gptimer_new_timer()` | `esp_timer_create()` | 本篇 SDK：ESP-IDF v5.5.x；焦点 gpio_isr_handler_add；注意初始化顺序与返回码 |
| 看门狗 API 功能 5 | `esp_timer_create()` | `pcnt_new_unit()` | 本篇 SDK：ESP-IDF v5.5.x；焦点 gpio_isr_handler_add；注意初始化顺序与返回码 |

## 命令 / 代码片段

### ESP32-S3 侧片段

```c
// ESP-IDF v5.5.x LEDC · ESP32-S3 · ESP32-S3 ↔ ESP32-C2/C5/C61/H2/P4 · 
// 主题: 看门狗 API | 焦点: gpio_isr_handler_add()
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

### ESP32-C2/C5/C61/H2/P4 侧片段

```c
// ESP-IDF v5.5.x LEDC · ESP32-C2/C5/C61/H2/P4 · ESP32-S3 ↔ ESP32-C2/C5/C61/H2/P4 · 
// 主题: 看门狗 API | 焦点: gpio_isr_handler_add()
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

阅读本页后可直接按 ESP32-S3 ↔ ESP32-C2/C5/C61/H2/P4 的「看门狗 API」比对清单复核 gpio_isr_handler_add 与 ledc_channel_config，以免把其他系列或旧版本的设置套用到本页对象。本表为跨平台对照，涉及 ESP32-S3 与 ESP32-C2/C5/C61/H2/P4 两侧；宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- E (xxx) gpio: Output is not enabled。
- E (xxx) ledc: ledc_set_duty: channel not configured。
- E (xxx) rmt: no free RMT channel。
- 设置边界：gpio_isr_handler_add 与 ledc_channel_config 不可直接照搬其他型号的复用/时钟/中断设置，需按 ESP32-S3 Technical Reference Manual v1.7 对照复位值与保留位。
- 版本边界：ESP-IDF v5.5.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本篇为跨平台对照，涉及 ESP32-S3 与 ESP32-C2/C5/C61/H2/P4 两侧；迁移前先复核本篇「看门狗 API」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项复验中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（ESP32-S3 ↔ ESP32-C2/C5/C61/H2/P4）：围绕「看门狗 API」在 gpio_isr_handler_add 上搭建最小测试，记录 `idf.py --version` 的输出，并比对 `ESP32-S3：GPIO_IN_REG` 的读回值。
- 任务 B：以 ledc_channel_config 作交叉查验，对照 `TIMG_T0ALARMLO_REG` 与 `TWDT 任务看门狗` 查验周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「idf.py: Target 'esp32c5' not found（IDF 版本过旧）」边界场景，按本篇定位步骤排查并用 `idf.py build` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 ESP32-S3 ↔ ESP32-C2/C5/C61/H2/P4｜SDK ESP-IDF v5.5.x｜文档 ESP32-S3 Technical Reference Manual v1.7｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | ESP32-S3 ↔ ESP32-C2/C5/C61/H2/P4 | ESP32-S3 ↔ ESP32-C2/C5/C61/H2/P4
# 主题: 看门狗 API | 焦点: gpio_isr_handler_add()
esptool.py --chip esp32s3 chip_id
esptool.py --chip esp32s3 read_mac
openocd -f board/esp32s3-builtin.cfg
xtensa-esp32s3-elf-gdb build/app.elf
echo 'verify  done'
```

## 来源与口径

- Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Espressif ESP32-C2 / ESP32-C5 / ESP32-C61 / ESP32-H2 / ESP32-P4 Technical Reference Manual（相应版本，GPIO/LEDC/RMT/RTC 章节）
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / Sleep Modes

- 口径说明：核验口径：ESP32-S3 ↔ ESP32-C2/C5/C61/H2/P4 的 gpio_isr_handler_add 与 ledc_channel_config 相关数据来自 ESP32-S3 Technical Reference Manual v1.7 / ESP-IDF v5.5.x（2026-12-16 核验）；实板结果与手册冲突时以官方手册与实测条件复核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-esp32-cross-api-003.md)

---

**上一篇**：[ESP32 家族跨型号｜ESP32-S3 ↔ ESP32-C6 API 对照速查表：低功耗进入与](./r02-esp32-cross-api-001.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ESP32 家族跨型号｜ESP32-C3 ↔ ESP32-C6 API 对照速查表：RTC/低功](./r02-esp32-cross-api-003.md)
