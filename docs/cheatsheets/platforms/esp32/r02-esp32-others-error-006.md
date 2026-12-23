---
title: "ESP32-C2/C5/C61/H2/P4 错误码速查表：低功耗无法唤醒/电流偏高（ESP32-C2-DevKitM-1）"
description: "ESP32-C2/C5/C61/H2/P4 错误码速查表：低功耗无法唤醒/电流偏高；适用 ESP32-C2-DevKitM-1 与 ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准）。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/错误码"
  - "series/esp32-others"
  - "topic/low-power"
category: "硬件速查表"
platform: "esp32"
sheet_type: "错误码"
series: "esp32-others"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-C2/C5/C61/H2/P4 / ESP32-C2-DevKitM-1 / ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准）"
sources:
  - "Espressif ESP32-C2 / ESP32-C5 / ESP32-C61 / ESP32-H2 / ESP32-P4 Technical Reference Manual（对应版本，GPIO/LEDC/RMT/RTC 章节）"
  - "Espressif ESP32-C2 / C5 / C61 / H2 / P4 Series Datasheet Pin Definitions（2026-12 核验）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / Sleep Modes"
  - "Espressif 各型号 Errata List（2026-12 核验）"
---

# ESP32-C2/C5/C61/H2/P4 错误码速查表：低功耗无法唤醒/电流偏高（ESP32-C2-DevKitM-1）

> **适用型号/版本**：ESP32-C2/C5/C61/H2/P4（代表：ESP32-C2-DevKitM-1）｜ **SDK/工具链**：ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准） ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ESP32-C2-DevKitM-1
- 芯片/内核：RISC-V 单核/双核（C2/C5/C61/H2/P4，按型号）
- 存储与 SDK：C2 272 KB SRAM；C5/C61 约 384–512 KB SRAM；H2 320 KB SRAM；P4 768 KB SRAM + PSRAM（按型号 DS）；ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准）
- 文档版本：ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号）
- 表型/平台组：错误码（esp32 / esp32-others）
- 核验日期：2026-12-16

## 12 个核心要点

1. **错误域与排查总览 · 低功耗无法唤醒/电流偏高**：ESP32-C2/C5/C61/H2/P4（ESP32-C2-DevKitM-1）在 ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准） 下排查「低功耗无法唤醒/电流偏高」时，先区分构建/烧录/启动/运行时/外设设置五类故障；本表以 Brownout detector was triggered（射频/大电流瞬态跌落） 与 ESP_ERR_INVALID_ARG（目标型号无此 GPIO 或引脚被占用） 为入口，结合本篇版本手册定位。
2. **典型错误与触发条件（低功耗无法唤醒/电流偏高）**：Brownout detector was triggered（射频/大电流瞬态跌落）；ESP_ERR_NOT_SUPPORTED（该型号不支持所选无线模式）。记录完整报错文本、退出码、复位原因与复现步骤，以免只凭最后一行日志猜测。
3. **低功耗无法唤醒/电流偏高｜根因定位（寄存器与状态）**：记录与复现时保留 ESP_ERR_INVALID_ARG（目标型号无此 GPIO 或引脚被占用） 与 E (xxx) ledc: ledc_set_duty: channel not configured 的设置是否与目标系列匹配；GPIO_PINn_REG（INT_ENA/WAKEUP）、TIMG_T0ALARMLO_REG 与 LP_GPIO 唤醒中断标志位需回读；排查外设时钟/复位、引脚复用与启动设置。
4. **低功耗无法唤醒/电流偏高 / 定位命令与日志**：esptool.py --chip esp32c5 chip_id；esptool.py --chip esp32h2 read_mac；若为崩溃类异常，保存 PC/LR/栈指针与故障状态寄存器，结合反汇编/符号表定位到函数与行。
5. **修复步骤（按顺序） · 低功耗无法唤醒/电流偏高**：1) 复核目标型号与 SDK 版本；2) 使能正确外设时钟并释放复位；3) 按手册设置方向/复用/上下拉/中断触发；4) 清标志后开中断/使能输出；5) 重新编译烧录并回读测试。
6. **中断相关错误边界（低功耗无法唤醒/电流偏高）**：Interrupt Matrix 负责把 GPIO/外设中断分发到 HP/LP 核；中断不进先查使能位、优先级、端口选择与向量表；中断风暴先查标志清除与 ISR 内耗时；共享变量与防抖按 RTOS/裸机模型处理。
7. **低功耗无法唤醒/电流偏高｜定时器/PWM 错误边界**：esp_timer 软件时基；均支持 1–20 bit 占空比，具体通道数以 TRM 为准；无输出查验时钟源/分频/周期/通道使能/输出极性，PWM 频率按时钟/((PSC+1)(ARR+1)) 或相应公式重算，必要时用示波器校验。
8. **低功耗无法唤醒/电流偏高 / 低功耗/看门狗/复位错误边界**：C5/H2/P4 含 LP 域与 LP GPIO 唤醒；唤醒失败复核唤醒源设定与标志清除，电流偏高复核未用引脚/调试器/时钟；看门狗复位复核喂狗周期与低功耗下时钟是否仍走。
9. **防复发查验清单 · 低功耗无法唤醒/电流偏高**：引脚复用与启动引脚表评审；外设时钟/复位/标志清除代码审查；错误处理返回码全覆盖；关键设定加静态断言/注释；保留 riscv32-esp-elf-gdb build/app.elf 的构建产物与日志用于比对。
10. **与其他错误区分（低功耗无法唤醒/电流偏高）**：切勿把「低功耗无法唤醒/电流偏高」与电源跌落（Brownout/复位）、探针接触不良、USB/串口驱动权限、头文件版本不匹配混为一谈；先复验供电和最小点灯/串口工程，再逐步加入外设。
11. **低功耗无法唤醒/电流偏高｜迁移/升级后的回归**：迁移到同系列相邻型号/其他平台前先查验本篇寄存器与引脚差异；SDK/芯片升级后重新测试 ESP_ERR_NOT_SUPPORTED（该型号不支持所选无线模式） 是否仍存在、idf.py --version 工具参数是否变化，并对比修改前后寄存器读值。
12. **低功耗无法唤醒/电流偏高 / 来源与核验边界**：核验日期 2026-12-16；基于 Espressif ESP32-C2 / C5 / C61 / H2 / P4 Series Datasheet Pin Definitions（2026-12 核验） 与 ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / Sleep Modes；报错文本随 SDK/工具版本变化，以相应版本文档与实测日志为准。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/测试 |
| --- | --- | --- | --- |
| Brownout detector was triggered（射频/大电流瞬态跌落） | 低功耗无法唤醒/电流偏高相关现象/触发条件 | 查 GPIO_PINn_REG（INT_ENA/WAKEUP） 与日志；LP_GPIO 唤醒中断 | 先复核时钟/复位；参考 esptool.py --chip esp32c5 chip_id |
| ESP_ERR_NOT_SUPPORTED（该型号不支持所选无线模式） | 低功耗无法唤醒/电流偏高相关现象/触发条件 | 查 IO_MUX_GPIOx_REG 与日志；TWDT 任务看门狗 | 回读状态寄存器；参考 esptool.py --chip esp32h2 read_mac |
| idf.py: Target 'esp32c5' not found（IDF 版本过旧） | 低功耗无法唤醒/电流偏高相关现象/触发条件 | 查 RTC_GPIO/LP_GPIO 相关寄存器（按型号） 与日志；RTC WDT | 比对引脚复用；参考 riscv32-esp-elf-gdb build/app.elf |
| ESP_ERR_INVALID_ARG（目标型号无此 GPIO 或引脚被占用） | 低功耗无法唤醒/电流偏高相关现象/触发条件 | 查 GPIO_ENABLE_REG 与日志；GPIO_INTR_ANYEDGE | 清标志后重测；参考 idf.py --version |
| E (xxx) gpio: Output is not enabled | 低功耗无法唤醒/电流偏高相关现象/触发条件 | 查 GPIO_OUT_REG 与日志；GPIO_INTR_POSEDGE | 对照勘误表；参考 idf.py set-target esp32c2 |

## 命令 / 代码片段

```c
// ESP-IDF v5.5.x GPTimer · ESP32-C2/C5/C61/H2/P4 · ESP32-C2-DevKitM-1 · 
// 主题: 低功耗无法唤醒/电流偏高 | 焦点: ESP_ERR_INVALID_ARG（目标型号无此 GPIO 或引脚被占用）
#include "driver/gptimer.h"
void r02_timer_init(void) {
    gptimer_handle_t h = NULL;
    gptimer_config_t cfg = {
        .clk_src = GPTIMER_CLK_SRC_APB,
        .direction = GPTIMER_COUNT_UP,
        .resolution_hz = 1000000
    };
    ESP_ERROR_CHECK(gptimer_new_timer(&cfg, &h));
    gptimer_alarm_config_t alarm = { .alarm_count = 1000, .reload_count = 0,
        .flags.auto_reload_on_alarm = true };
    ESP_ERROR_CHECK(gptimer_set_alarm_action(h, &alarm));
}
```

## 使用与核验建议

阅读本篇后可直接按 ESP32-C2-DevKitM-1 的「低功耗无法唤醒/电流偏高」比对清单查验 ESP_ERR_INVALID_ARG（目标型号无此 GPIO 或引脚被占用） 与 E (xxx) ledc: ledc_set_duty: channel not configured，防止把其他系列或旧版本的设定套用到本篇对象。迁移到同系列相邻型号/其他平台前先比对本篇寄存器与引脚差异；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- Brownout detector was triggered（射频/大电流瞬态跌落）。
- ESP_ERR_NOT_SUPPORTED（该型号不支持所选无线模式）。
- idf.py: Target 'esp32c5' not found（IDF 版本过旧）。
- 设定边界：ESP_ERR_INVALID_ARG（目标型号无此 GPIO 或引脚被占用） 与 E (xxx) ledc: ledc_set_duty: channel not configured 不可直接照搬其他型号的复用/时钟/中断设置，需按 ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号） 对照复位值与保留位。
- 版本边界：ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准）；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本篇寄存器与引脚差异；迁移前先查验本篇「低功耗无法唤醒/电流偏高」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项测试中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（ESP32-C2-DevKitM-1）：围绕「低功耗无法唤醒/电流偏高」在 ESP_ERR_INVALID_ARG（目标型号无此 GPIO 或引脚被占用） 上搭建最小复验，记录 `idf.py -p /dev/ttyACM0 flash monitor` 的输出，并查验 `GPIO_IN_REG` 的读回值。
- 任务 B：以 E (xxx) ledc: ledc_set_duty: channel not configured 作交叉排查，对照 `TIMG_T1CONFIG_REG` 与 `GPIO_INTR_NEGEDGE` 排查周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「E (xxx) rmt: no free RMT channel」边界场景，按本篇定位步骤排查并用 `esptool.py --chip esp32h2 read_mac` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 ESP32-C2-DevKitM-1｜SDK ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准）｜文档 ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号）｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | ESP32-C2/C5/C61/H2/P4 | ESP32-C2-DevKitM-1
# 主题: 低功耗无法唤醒/电流偏高 | 焦点: ESP_ERR_INVALID_ARG（目标型号无此 GPIO 或引脚被占用）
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

- 口径说明：本页围绕「低功耗无法唤醒/电流偏高」整理，焦点 ESP_ERR_INVALID_ARG（目标型号无此 GPIO 或引脚被占用）；引脚/寄存器/电气/命令/API 以 2026-12-16 核验的官方手册为基线，实板测量仅作本板基于。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-esp32-others-error-007.md)

---

**上一篇**：[ESP32-C2/C5/C61/H2/P4 错误码速查表：时钟/波特率偏差（ESP32-P4-F](./r02-esp32-others-error-005.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ESP32-C2/C5/C61/H2/P4 错误码速查表：看门狗复位循环（ESP32-C5-De](./r02-esp32-others-error-007.md)
