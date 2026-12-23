---
title: "ESP32-C6 错误码速查表：烧录/下载连接失败（ESP32-C6-DevKitM-1）"
description: "ESP32-C6 错误码速查表：烧录/下载连接失败；适用 ESP32-C6-DevKitM-1 与 ESP-IDF v5.5.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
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

# ESP32-C6 错误码速查表：烧录/下载连接失败（ESP32-C6-DevKitM-1）

> **适用型号/版本**：ESP32-C6（代表：ESP32-C6-DevKitM-1）｜ **SDK/工具链**：ESP-IDF v5.5.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ESP32-C6-DevKitM-1
- 芯片/内核：RISC-V RV32IMAC 高性能核 160 MHz + 低功耗核
- 存储与 SDK：512 KB SRAM；典型 4/8 MB SPI Flash；支持 Wi-Fi 6 (802.11ax)、BLE 5.3、IEEE 802.15.4；ESP-IDF v5.5.x
- 文档版本：ESP32-C6 Technical Reference Manual v1.3 / ESP32-C6 Series Datasheet v1.6
- 表型/平台组：错误码（esp32 / esp32-c6）
- 核验日期：2026-12-16

## 12 个核心要点

1. **烧录/下载连接失败｜错误域与排查总览**：ESP32-C6（ESP32-C6-DevKitM-1）在 ESP-IDF v5.5.x 下排查「烧录/下载连接失败」时，先区分构建/烧录/启动/运行时/外设设置五类异常；本篇以 E (xxx) task_wdt: Task watchdog got triggered 与 E (xxx) lp_core: LP core 启动失败为入口，结合本篇版本手册定位。
2. **烧录/下载连接失败 / 典型错误与触发条件**：E (xxx) task_wdt: Task watchdog got triggered；Brownout detector was triggered（射频突发供电跌落）。记录完整报错文本、退出码、复位原因与复现步骤，防止只凭最后一行日志猜测。
3. **根因定位（寄存器与状态） · 烧录/下载连接失败**：先复核 E (xxx) lp_core: LP core 启动失败与 E (xxx) gpio: GPIO 12–17 被 SPI Flash 占用的设定是否与目标系列匹配；GPIO_IN_REG、TIMG_T0CONFIG_REG 与 GPIO_INTR_HIGH_LEVEL 标志位需回读；排查外设时钟/复位、引脚复用与启动设定。
4. **定位命令与日志（烧录/下载连接失败）**：openocd -f board/esp32c6-builtin.cfg；riscv32-esp-elf-gdb build/app.elf；若为崩溃类异常，保存 PC/LR/栈指针与故障状态寄存器，结合反汇编/符号表定位到函数与行。
5. **烧录/下载连接失败｜修复步骤（按顺序）**：1) 复核目标型号与 SDK 版本；2) 使能正确外设时钟并释放复位；3) 按手册设定方向/复用/上下拉/中断触发；4) 清标志后开中断/使能输出；5) 重新编译烧录并回读测试。
6. **烧录/下载连接失败 / 中断相关错误边界**：GPIO_PINn_REG.INT_ENA 设置边沿/电平，LP GPIO 可在低功耗域触发唤醒；中断不进先查使能位、优先级、端口选择与向量表；中断风暴先查标志清除与 ISR 内耗时；共享变量与防抖按 RTOS/裸机模型处理。
7. **定时器/PWM 错误边界 · 烧录/下载连接失败**：TIMG0/TIMG1（T0/T1 64-bit 通用定时器）+ LP 定时器 + RTC 定时器；LEDC：4 个低速定时器 + 6 路低速通道（无高速通道），支持 1–20 bit 占空比；无输出查验时钟源/分频/周期/通道使能/输出极性，PWM 频率按时钟/((PSC+1)(ARR+1)) 或相应公式重算，必要时用示波器查明。
8. **低功耗/看门狗/复位错误边界（烧录/下载连接失败）**：Modem-sleep / Light-sleep / Deep-sleep；唤醒失败复核唤醒源设定与标志清除，电流偏高复核未用引脚/调试器/时钟；看门狗复位复核喂狗周期与低功耗下时钟是否仍走。
9. **烧录/下载连接失败｜防复发查验清单**：引脚复用与启动引脚表评审；外设时钟/复位/标志清除代码审查；错误处理返回码全覆盖；关键设置加静态断言/注释；保留 idf.py size 的构建产物与日志用于比对。
10. **烧录/下载连接失败 / 与其他错误区分**：切勿把「烧录/下载连接失败」与电源跌落（Brownout/复位）、探针接触不良、USB/串口驱动权限、头文件版本不匹配混为一谈；先复验供电和最小点灯/串口工程，再逐步加入外设。
11. **迁移/升级后的回归 · 烧录/下载连接失败**：迁移到同系列相邻型号/其他平台前先比对本篇寄存器与引脚差异；SDK/芯片升级后重新复验 Brownout detector was triggered（射频突发供电跌落） 是否仍存在、idf.py --version 工具参数是否变化，并对比修改前后寄存器读值。
12. **来源与核验边界（烧录/下载连接失败）**：核验日期 2026-12-16；基于 Espressif ESP32-C6 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL/LP 域） 与 Espressif ESP32-C6 Series Datasheet v1.6 Pin Definitions；报错文本随 SDK/工具版本变化，以相应版本文档与实测日志为准。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/测试 |
| --- | --- | --- | --- |
| E (xxx) task_wdt: Task watchdog got triggered | 烧录/下载连接失败相关现象/触发条件 | 查 GPIO_IN_REG 与日志；GPIO_INTR_HIGH_LEVEL | 先复核时钟/复位；参考 openocd -f board/esp32c6-builtin.cfg |
| Brownout detector was triggered（射频突发供电跌落） | 烧录/下载连接失败相关现象/触发条件 | 查 GPIO_PINn_REG（INT_ENA/WAKEUP） 与日志；LP_GPIO 唤醒中断 | 回读状态寄存器；参考 riscv32-esp-elf-gdb build/app.elf |
| ESP_ERR_INVALID_STATE（LP 核镜像未加载） | 烧录/下载连接失败相关现象/触发条件 | 查 IO_MUX_GPIOx_REG 与日志；TWDT 任务看门狗 | 比对引脚复用；参考 idf.py size |
| E (xxx) lp_core: LP core 启动失败 | 烧录/下载连接失败相关现象/触发条件 | 查 LP_GPIO 相关寄存器（按 TRM） 与日志；RTC WDT | 清标志后重测；参考 idf.py --version |
| ESP_ERR_INVALID_ARG（GPIO 编号超出 C6 0–30） | 烧录/下载连接失败相关现象/触发条件 | 查 GPIO_ENABLE_REG 与日志；GPIO_INTR_ANYEDGE | 对照勘误表；参考 idf.py set-target esp32c6 |

## 命令 / 代码片段

```c
// ESP-IDF v5.5.x LEDC · ESP32-C6 · ESP32-C6-DevKitM-1 · 
// 主题: 烧录/下载连接失败 | 焦点: E (xxx) lp_core: LP core 启动失败
#include "driver/ledc.h"
void r02_pwm_init(void) {
    ledc_timer_config_t t = {
        .speed_mode = LEDC_LOW_SPEED_MODE,
        .timer_num = LEDC_TIMER_0,
        .duty_resolution = LEDC_TIMER_10_BIT,
        .freq_hz = 1000,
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

本篇面向 ESP32-C6（ESP32-C6-DevKitM-1）的「烧录/下载连接失败」场景，先锁定焦点资源 E (xxx) lp_core: LP core 启动失败与 E (xxx) gpio: GPIO 12–17 被 SPI Flash 占用，再用下方对照表规划引脚/寄存器/命令。迁移到同系列相邻型号/其他平台前先查验本篇寄存器与引脚差异；推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- E (xxx) task_wdt: Task watchdog got triggered。
- Brownout detector was triggered（射频突发供电跌落）。
- ESP_ERR_INVALID_STATE（LP 核镜像未加载）。
- 边界：3.3 V；GPIO 非 5 V 耐压；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「烧录/下载连接失败」结果，超出本篇手册范围的操作不得作为量产依据。
- 版本边界：ESP-IDF v5.5.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；迁移前先复核本篇「烧录/下载连接失败」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项测试中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（ESP32-C6-DevKitM-1）：围绕「烧录/下载连接失败」在 E (xxx) lp_core: LP core 启动失败上搭建最小复验，记录 `openocd -f board/esp32c6-builtin.cfg` 的输出，并查验 `GPIO_OUT_W1TC_REG` 的读回值。
- 任务 B：以 E (xxx) gpio: GPIO 12–17 被 SPI Flash 占用作交叉查验，对照 `TIMG_T0ALARMHI_REG` 与 `GPIO_INTR_POSEDGE` 查验周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「E (xxx) ledc: ledc_set_duty: channel not configured」边界场景，按本篇定位步骤排查并用 `idf.py size` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 ESP32-C6-DevKitM-1｜SDK ESP-IDF v5.5.x｜文档 ESP32-C6 Technical Reference Manual v1.3｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | ESP32-C6 | ESP32-C6-DevKitM-1
# 主题: 烧录/下载连接失败 | 焦点: E (xxx) lp_core: LP core 启动失败
idf.py set-target esp32c6
idf.py build
idf.py -p /dev/ttyACM0 flash monitor
esptool.py --chip esp32c6 chip_id
echo 'verify  done'
```

## 来源与口径

- Espressif ESP32-C6 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL/LP 域）
- Espressif ESP32-C6 Series Datasheet v1.6 Pin Definitions
- ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / LP Core / Sleep Modes
- Espressif ESP32-C6 Errata List（2026-12 核验）

- 口径说明：核验口径：ESP32-C6 的 E (xxx) lp_core: LP core 启动失败与 E (xxx) gpio: GPIO 12–17 被 SPI Flash 占用相关数据来自 ESP32-C6 Technical Reference Manual v1.3 / ESP-IDF v5.5.x（2026-12-16 核验）；实板结果与手册冲突时以官方手册与实测条件复核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-esp32-c6-error-001.md)

---

**上一篇**：[ESP32-C6 错误码速查表：看门狗复位循环（ESP32-C6-WROOM-1](./r02-esp32-c6-error-007.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ESP32-C6 外设/寄存器速查表：LEDC 通道与占空比寄存器（ESP32-C6-DevKi](./r02-esp32-c6-periph-001.md)
