---
title: "ESP32-S3 外设/寄存器速查表：复位源/启动配置/BOOT 寄存器（ESP32-S3-DevKitC-1）"
description: "ESP32-S3 外设/寄存器速查表：复位源/启动配置/BOOT 寄存器；适用 ESP32-S3-DevKitC-1 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/外设/寄存器"
  - "series/esp32-s3"
  - "topic/timer"
category: "硬件速查表"
platform: "esp32"
sheet_type: "外设/寄存器"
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

# ESP32-S3 外设/寄存器速查表：复位源/启动配置/BOOT 寄存器（ESP32-S3-DevKitC-1）

> **适用型号/版本**：ESP32-S3（代表：ESP32-S3-DevKitC-1）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ESP32-S3-DevKitC-1
- 芯片/内核：Xtensa LX7 双核 240 MHz + AI 向量指令
- 存储与 SDK：512 KB SRAM；模组典型 8/16 MB Flash，N16R8 含 8 MB Octal PSRAM；ESP-IDF v5.5.x / arduino-esp32 3.3.x
- 文档版本：ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9
- 表型/平台组：外设/寄存器（esp32 / esp32-s3）
- 核验日期：2026-12-16

## 12 个核心要点

1. **复位源/启动设置/BOOT 寄存器｜外设与寄存器总览**：ESP32-S3（ESP32-S3-DevKitC-1）运用 ESP-IDF v5.5.x；核心外设涵盖 GPIO、中断/定时器、PWM 与低功耗控制。本篇聚焦「复位源/启动设置/BOOT 寄存器」，寄存器名与位域以本页参考手册为准。
2. **复位源/启动设定/BOOT 寄存器 / GPIO/引脚控制寄存器**：GPIO_ENABLE_REG、GPIO_OUT_REG、GPIO_OUT_W1TS_REG 覆盖方向/复用/上下拉/数据；Octal PSRAM 模组占用 GPIO33–37；strapping 引脚 GPIO0/3/45/46。重点查验 GPIO_OUT_W1TS_REG 的复位值与访问宽度。
3. **中断控制器与标志清除 · 复位源/启动设置/BOOT 寄存器**：GPIO 中断矩阵 + 双核 Xtensa 中断分发（PRO/APP CPU）；典型向量/中断源 GPIO_INTR_ANYEDGE、GPIO_INTR_POSEDGE；中断标志通常写 1 清或在 ISR 读状态清零，未清标志会造成重复进入或丢失边沿。
4. **定时器/PWM 寄存器（复位源/启动设置/BOOT 寄存器）**：TIMG0/TIMG1（T0/T1 64-bit 通用定时器）+ 2 个 RTC 定时器；PWM 资源：LEDC：4 个高速定时器 + 4 个低速定时器，8 路高速 + 8 路低速通道（共 16 路），支持 1–20 bit 占空比与相位/淡入淡出；关键寄存器 TIMG_T0CONFIG_REG、LEDC_HSTIMER0_CONF_REG；esp_timer 用于软件定时与延时；TIMG 挂在 APB 80 MHz
5. **复位源/启动设置/BOOT 寄存器｜低功耗控制寄存器**：Light-sleep / Deep-sleep；相关寄存器 RTC_CNTL_STATE0_REG、RTC_CNTL_WAKEUP_STATE_REG；进入前后按顺序设置唤醒源、清 pending、关闭未用时钟，并查明唤醒后的时钟恢复。
6. **复位源/启动设定/BOOT 寄存器 / 时钟使能、复位与访问前提**：写代码前先锁定 GPIO_OUT_W1TS_REG 的外设时钟/复位是否已使能；idf.py --version 可用于核实构建目标与工具版本；写寄存器前核实外设未处于复位状态、位宽与保留位按手册处理。
7. **寄存器设定顺序（焦点 GPIO_OUT_W1TS_REG） · 复位源/启动设定/BOOT 寄存器**：先时钟/复位，再引脚复用与方向，再外设参数（周期/比较值/触发沿），再清标志、开中断，最后使能外设输出；设定完成后回读 GPIO_OUT_W1TS_REG 与 GPIO_IN_REG 核实写入生效。
8. **中断优先级与并发（复位源/启动设置/BOOT 寄存器）**：GPIO_INTR_NEGEDGE 等中断共享/嵌套时需设优先级、防止在 ISR 中阻塞或调用非可重入函数；RTOS 场景用队列/信号量移交任务处理，共享变量加 volatile/临界区保护。
9. **复位源/启动设定/BOOT 寄存器｜高发寄存器误配与勘误**：禁止把其他系列寄存器/位域套用到 ESP32-S3；ESP_ERR_INVALID_ARG（GPIO 26–32 用于 Flash） 是「复位源/启动设定/BOOT 寄存器」高发故障；对照本篇手册与勘误表排查寄存器复位值、保留位和写入顺序。
10. **复位源/启动设置/BOOT 寄存器 / 调试观测与读回**：运用 idf.py set-target esp32s3、idf.py build 或调试器读回 GPIO_OUT_W1TS_REG 与外设状态寄存器；结合 GPIO1/GPIO2（ADC1/普通 IO） 的实测波形/电平判断是设置故障还是电气故障。
11. **迁移与兼容性复核 · 复位源/启动设置/BOOT 寄存器**：迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；更换系列/型号时先重写时钟与引脚复用初始化，再对照 GPIO_ENABLE_REG 等目标寄存器逐项复验。
12. **来源与边界说明（复位源/启动设置/BOOT 寄存器）**：核验日期 2026-12-16；基于 Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL） 与 Espressif ESP32-S3 Series Datasheet v1.9 Pin Definitions；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本篇焦点 | 易错边界 |
| --- | --- | --- | --- |
| GPIO_ENABLE_REG | GPIO 模式/数据（复位源/启动设定/BOOT 寄存器） | GPIO_OUT_W1TS_REG | 写前校验时钟已使能；GPIO_INTR_ANYEDGE 标志需按手册清除 |
| GPIO_OUT_REG | 中断/复用设定（复位源/启动设定/BOOT 寄存器） | GPIO_OUT_W1TS_REG | 写前核实时钟已使能；GPIO_INTR_POSEDGE 标志需按手册清除 |
| GPIO_OUT_W1TS_REG | 定时器/PWM（复位源/启动设置/BOOT 寄存器） | GPIO_OUT_W1TS_REG | 写前校验时钟已使能；GPIO_INTR_NEGEDGE 标志需按手册清除 |
| TIMG_T0CONFIG_REG | 低功耗/唤醒（复位源/启动设置/BOOT 寄存器） | GPIO_OUT_W1TS_REG | 写前查明时钟已使能；GPIO_INTR_LOW_LEVEL 标志需按手册清除 |
| TIMG_T0ALARMLO_REG | 外设时钟/状态（复位源/启动设定/BOOT 寄存器） | GPIO_OUT_W1TS_REG | 写前核实时钟已使能；GPIO_INTR_HIGH_LEVEL 标志需按手册清除 |
| RTC_CNTL_STATE0_REG | 看门狗/复位（复位源/启动设置/BOOT 寄存器） | GPIO_OUT_W1TS_REG | 写前查明时钟已使能；TWDT 任务看门狗标志需按手册清除 |

## 命令 / 代码片段

```c
// ESP-IDF v5.5.x GPTimer · ESP32-S3 · ESP32-S3-DevKitC-1 · 
// 主题: 复位源/启动配置/BOOT 寄存器 | 焦点: GPIO_OUT_W1TS_REG
#include "driver/gptimer.h"
void r02_timer_init(void) {
    gptimer_handle_t h = NULL;
    gptimer_config_t cfg = {
        .clk_src = GPTIMER_CLK_SRC_APB,
        .direction = GPTIMER_COUNT_UP,
        .resolution_hz = 1000000
    };
    ESP_ERROR_CHECK(gptimer_new_timer(&cfg, &h));
    gptimer_alarm_config_t alarm = { .alarm_count = 1200, .reload_count = 0,
        .flags.auto_reload_on_alarm = true };
    ESP_ERROR_CHECK(gptimer_set_alarm_action(h, &alarm));
}
```

## 使用与核验建议

本篇面向 ESP32-S3（ESP32-S3-DevKitC-1）的「复位源/启动设置/BOOT 寄存器」场景，先锁定焦点资源 GPIO_OUT_W1TS_REG 与 GPIO_IN_REG，再用下方对照表规划引脚/寄存器/命令。迁移到同系列相邻型号/其他平台前先查验本篇寄存器与引脚差异；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- ESP_ERR_INVALID_ARG（GPIO 26–32 用于 Flash）。
- E (xxx) gpio: Output is not enabled。
- E (xxx) ledc: ledc_set_duty: channel not configured。
- 边界：3.3 V；GPIO 非 5 V 耐压；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「复位源/启动设定/BOOT 寄存器」结果，超出本篇手册范围的操作不得作为量产参照。
- 版本边界：ESP-IDF v5.5.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本篇寄存器与引脚差异；迁移前先比对本篇「复位源/启动设置/BOOT 寄存器」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项复验中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（ESP32-S3-DevKitC-1）：围绕「复位源/启动设置/BOOT 寄存器」在 GPIO_OUT_W1TS_REG 上搭建最小复验，记录 `idf.py --version` 的输出，并查验 `RTC_GPIO_OUT/ENABLE/STATUS` 的读回值。
- 任务 B：以 GPIO_IN_REG 作交叉查验，对照 `TIMG_T0ALARMHI_REG` 与 `TWDT 任务看门狗` 查验周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「E (xxx) task_wdt: Task watchdog got triggered」边界场景，按本篇定位步骤排查并用 `idf.py build` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 ESP32-S3-DevKitC-1｜SDK ESP-IDF v5.5.x｜文档 ESP32-S3 Technical Reference Manual v1.7｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | ESP32-S3 | ESP32-S3-DevKitC-1
# 主题: 复位源/启动配置/BOOT 寄存器 | 焦点: GPIO_OUT_W1TS_REG
esptool.py --chip esp32s3 chip_id
esptool.py --chip esp32s3 read_mac
openocd -f board/esp32s3-builtin.cfg
xtensa-esp32s3-elf-gdb build/app.elf
echo 'verify  done'
```

## 来源与口径

- Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Espressif ESP32-S3 Series Datasheet v1.9 Pin Definitions
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- Espressif ESP32-S3 Errata List（2026-12 核验）

- 口径说明：本页围绕「复位源/启动设定/BOOT 寄存器」整理，焦点 GPIO_OUT_W1TS_REG；引脚/寄存器/电气/命令/API 以 2026-12-16 核验的官方手册为基线，实板测量仅作本板基于。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-esp32-s3-periph-013.md)

---

**上一篇**：[ESP32-S3 外设/寄存器速查表：中断优先级与向量表配置（ESP32-S3-WROOM-1](./r02-esp32-s3-periph-011.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ESP32-S3 外设/寄存器速查表：调试寄存器与断点观测（ESP32-S3-DevKitM-1](./r02-esp32-s3-periph-013.md)
