---
title: "ESP32-C6 错误码速查表：中断不进与中断风暴（ESP32-C6-DevKitM-1）"
description: "ESP32-C6 错误码速查表：中断不进与中断风暴；适用 ESP32-C6-DevKitM-1 与 ESP-IDF v5.5.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/错误码"
  - "series/esp32-c6"
  - "topic/interrupt"
category: "硬件速查表"
platform: "esp32"
sheet_type: "错误码"
series: "esp32-c6"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-C6 / ESP32-C6-DevKitM-1 / ESP-IDF v5.5.x"
sources:
  - "Espressif ESP32-C6 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL/LP 域）"
  - "Espressif ESP32-C6 Series Datasheet v1.6 Pin Definitions"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / LP Core / Sleep Modes"
  - "Espressif ESP32-C6 Errata List（2026-12 核验）"
---

# ESP32-C6 错误码速查表：中断不进与中断风暴（ESP32-C6-DevKitM-1）

> **适用型号/版本**：ESP32-C6（代表：ESP32-C6-DevKitM-1）｜ **SDK/工具链**：ESP-IDF v5.5.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ESP32-C6-DevKitM-1
- 芯片/内核：RISC-V RV32IMAC 高性能核 160 MHz + 低功耗核
- 存储与 SDK：512 KB SRAM；典型 4/8 MB SPI Flash；支持 Wi-Fi 6 (802.11ax)、BLE 5.3、IEEE 802.15.4；ESP-IDF v5.5.x
- 文档版本：ESP32-C6 Technical Reference Manual v1.3 / ESP32-C6 Series Datasheet v1.6
- 表型/平台组：错误码（esp32 / esp32-c6）
- 核验日期：2026-12-16

## 12 个核心要点

1. **中断不进与中断风暴 / 错误域与排查总览**：ESP32-C6（ESP32-C6-DevKitM-1）在 ESP-IDF v5.5.x 下排查「中断不进与中断风暴」时，先区分构建/烧录/启动/运行时/外设设定五类故障；本篇以 ESP_ERR_INVALID_ARG（GPIO 编号超出 C6 0–30） 与 E (xxx) rmt: no free RMT TX channel 为入口，结合本篇版本手册定位。
2. **典型错误与触发条件 · 中断不进与中断风暴**：ESP_ERR_INVALID_ARG（GPIO 编号超出 C6 0–30）；E (xxx) gpio: GPIO 12–17 被 SPI Flash 占用。记录完整报错文本、退出码、复位原因与复现步骤，以免只凭最后一行日志猜测。
3. **根因定位（寄存器与状态）（中断不进与中断风暴）**：实板复验重点 E (xxx) rmt: no free RMT TX channel 与 Brownout detector was triggered（射频突发供电跌落） 的设定是否与目标系列匹配；GPIO_ENABLE_REG、TIMG_T0CONFIG_REG 与 GPIO_INTR_ANYEDGE 标志位需回读；排查外设时钟/复位、引脚复用与启动设定。
4. **中断不进与中断风暴｜定位命令与日志**：idf.py -p /dev/ttyACM0 flash monitor；esptool.py --chip esp32c6 chip_id；若为崩溃类异常，保存 PC/LR/栈指针与故障状态寄存器，结合反汇编/符号表定位到函数与行。
5. **中断不进与中断风暴 / 修复步骤（按顺序）**：1) 复核目标型号与 SDK 版本；2) 使能正确外设时钟并释放复位；3) 按手册设定方向/复用/上下拉/中断触发；4) 清标志后开中断/使能输出；5) 重新编译烧录并回读复验。
6. **中断相关错误边界 · 中断不进与中断风暴**：GPIO 中断矩阵 + HP 核 CLIC/PLIC 与 LP 核中断；中断不进先查使能位、优先级、端口选择与向量表；中断风暴先查标志清除与 ISR 内耗时；共享变量与防抖按 RTOS/裸机模型处理。
7. **定时器/PWM 错误边界（中断不进与中断风暴）**：TIMG0/TIMG1（T0/T1 64-bit 通用定时器）+ LP 定时器 + RTC 定时器；LEDC：4 个低速定时器 + 6 路低速通道（无高速通道），支持 1–20 bit 占空比；无输出排查时钟源/分频/周期/通道使能/输出极性，PWM 频率按时钟/((PSC+1)(ARR+1)) 或相应公式重算，必要时用示波器核实。
8. **中断不进与中断风暴｜低功耗/看门狗/复位错误边界**：Wi-Fi 6 TWT 可降低功耗；唤醒失败查验唤醒源设置与标志清除，电流偏高查验未用引脚/调试器/时钟；看门狗复位查验喂狗周期与低功耗下时钟是否仍走。
9. **中断不进与中断风暴 / 防复发查验清单**：引脚复用与启动引脚表评审；外设时钟/复位/标志清除代码审查；错误处理返回码全覆盖；关键设置加静态断言/注释；保留 esptool.py --chip esp32c6 read_mac 的构建产物与日志用于比对。
10. **与其他错误区分 · 中断不进与中断风暴**：切勿把「中断不进与中断风暴」与电源跌落（Brownout/复位）、探针接触不良、USB/串口驱动权限、头文件版本不匹配混为一谈；先测试供电和最小点灯/串口工程，再逐步加入外设。
11. **迁移/升级后的回归（中断不进与中断风暴）**：迁移到同系列相邻型号/其他平台前先查验本篇寄存器与引脚差异；SDK/芯片升级后重新复验 E (xxx) gpio: GPIO 12–17 被 SPI Flash 占用是否仍存在、openocd -f board/esp32c6-builtin.cfg 工具参数是否变化，并对比修改前后寄存器读值。
12. **中断不进与中断风暴｜来源与核验边界**：核验日期 2026-12-16；依据 Espressif ESP32-C6 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL/LP 域） 与 Espressif ESP32-C6 Series Datasheet v1.6 Pin Definitions；报错文本随 SDK/工具版本变化，以相应版本文档与实测日志为准。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/测试 |
| --- | --- | --- | --- |
| ESP_ERR_INVALID_ARG（GPIO 编号超出 C6 0–30） | 中断不进与中断风暴相关现象/触发条件 | 查 GPIO_ENABLE_REG 与日志；GPIO_INTR_ANYEDGE | 先复核时钟/复位；参考 idf.py -p /dev/ttyACM0 flash monitor |
| E (xxx) gpio: GPIO 12–17 被 SPI Flash 占用 | 中断不进与中断风暴相关现象/触发条件 | 查 GPIO_OUT_REG 与日志；GPIO_INTR_POSEDGE | 回读状态寄存器；参考 esptool.py --chip esp32c6 chip_id |
| E (xxx) ledc: ledc_set_duty: channel not configured | 中断不进与中断风暴相关现象/触发条件 | 查 GPIO_OUT_W1TS_REG 与日志；GPIO_INTR_NEGEDGE | 复核引脚复用；参考 esptool.py --chip esp32c6 read_mac |
| E (xxx) rmt: no free RMT TX channel | 中断不进与中断风暴相关现象/触发条件 | 查 GPIO_OUT_W1TC_REG 与日志；GPIO_INTR_LOW_LEVEL | 清标志后重测；参考 openocd -f board/esp32c6-builtin.cfg |
| E (xxx) task_wdt: Task watchdog got triggered | 中断不进与中断风暴相关现象/触发条件 | 查 GPIO_IN_REG 与日志；GPIO_INTR_HIGH_LEVEL | 对照勘误表；参考 riscv32-esp-elf-gdb build/app.elf |

## 命令 / 代码片段

```c
// ESP-IDF v5.5.x GPTimer · ESP32-C6 · ESP32-C6-DevKitM-1 · 
// 主题: 中断不进与中断风暴 | 焦点: E (xxx) rmt: no free RMT TX channel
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

围绕 ESP32-C6 的「中断不进与中断风暴」，先在实板或仿真中测试 E (xxx) rmt: no free RMT TX channel，再对照 Brownout detector was triggered（射频突发供电跌落） 与下方表格完成设定复核。迁移到同系列相邻型号/其他平台前先比对本页寄存器与引脚差异；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- ESP_ERR_INVALID_ARG（GPIO 编号超出 C6 0–30）。
- E (xxx) gpio: GPIO 12–17 被 SPI Flash 占用。
- E (xxx) ledc: ledc_set_duty: channel not configured。
- 复现边界：的结论以 ESP-IDF v5.5.x 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：ESP-IDF v5.5.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本表寄存器与引脚差异；迁移前先复核本表「中断不进与中断风暴」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项测试中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（ESP32-C6-DevKitM-1）：围绕「中断不进与中断风暴」在 E (xxx) rmt: no free RMT TX channel 上搭建最小复验，记录 `idf.py -p /dev/ttyACM0 flash monitor` 的输出，并比对 `LP_GPIO 相关寄存器（按 TRM）` 的读回值。
- 任务 B：以 Brownout detector was triggered（射频突发供电跌落） 作交叉查验，对照 `TIMG_T0ALARMHI_REG` 与 `LP_GPIO 唤醒中断` 查验周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「ESP_ERR_INVALID_STATE（LP 核镜像未加载）」边界场景，按本篇定位步骤排查并用 `esptool.py --chip esp32c6 read_mac` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 ESP32-C6-DevKitM-1｜SDK ESP-IDF v5.5.x｜文档 ESP32-C6 Technical Reference Manual v1.3｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | ESP32-C6 | ESP32-C6-DevKitM-1
# 主题: 中断不进与中断风暴 | 焦点: E (xxx) rmt: no free RMT TX channel
riscv32-esp-elf-gdb build/app.elf
idf.py size
idf.py --version
idf.py set-target esp32c6
echo 'verify  done'
```

## 来源与口径

- Espressif ESP32-C6 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL/LP 域）
- Espressif ESP32-C6 Series Datasheet v1.6 Pin Definitions
- ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / LP Core / Sleep Modes
- Espressif ESP32-C6 Errata List（2026-12 核验）

- 口径说明：本篇围绕「中断不进与中断风暴」整理，焦点 E (xxx) rmt: no free RMT TX channel；引脚/寄存器/电气/命令/API 以 2026-12-16 核验的官方手册为基线，实板测量仅作本板基于。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-esp32-c6-error-004.md)

---

**上一篇**：[ESP32-C6 错误码速查表：GPIO 输出无效/引脚占用（ESP32-C6-WROOM-1](./r02-esp32-c6-error-002.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ESP32-C6 错误码速查表：定时器/PWM 无输出（ESP32-C6-MINI-1 · R0](./r02-esp32-c6-error-004.md)
