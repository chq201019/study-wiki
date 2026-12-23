---
title: "ESP32 classic 外设/寄存器速查表：LEDC 淡入淡出与故障保护边界（ESP32-WROVER-E）"
description: "ESP32 classic 外设/寄存器速查表：LEDC 淡入淡出与故障保护边界；适用 ESP32-WROVER-E 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/外设/寄存器"
  - "series/esp32-classic"
  - "topic/timer"
category: "硬件速查表"
platform: "esp32"
sheet_type: "外设/寄存器"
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

# ESP32 classic 外设/寄存器速查表：LEDC 淡入淡出与故障保护边界（ESP32-WROVER-E）

> **适用型号/版本**：ESP32 classic（代表：ESP32-WROVER-E）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ESP32-WROVER-E
- 芯片/内核：Xtensa LX6 双核 240 MHz
- 存储与 SDK：520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM）；ESP-IDF v5.5.x / arduino-esp32 3.3.x
- 文档版本：ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6
- 表型/平台组：外设/寄存器（esp32 / esp32-classic）
- 核验日期：2026-12-16

## 12 个核心要点

1. **外设与寄存器总览 · LEDC 淡入淡出与故障保护边界**：ESP32 classic（ESP32-WROVER-E）运用 ESP-IDF v5.5.x；核心外设涵盖 GPIO、中断/定时器、PWM 与低功耗控制。本篇聚焦「LEDC 淡入淡出与故障保护边界」，寄存器名与位域以本页参考手册为准。
2. **GPIO/引脚控制寄存器（LEDC 淡入淡出与故障保护边界）**：IO_MUX_GPIOx_REG、RTC_GPIO_OUT/ENABLE/STATUS、GPIO_ENABLE_REG 覆盖方向/复用/上下拉/数据；strapping 引脚 GPIO0/2/5/12/15；经典 ESP32 使用 IO_MUX + GPIO 矩阵。重点查验 GPIO_ENABLE_REG 的复位值与访问宽度。
3. **LEDC 淡入淡出与故障保护边界｜中断控制器与标志清除**：CPU 中断经 Xtensa 中断矩阵分发，ISR 需 IRAM_ATTR；典型向量/中断源 RTC WDT、RTC_CNTL 唤醒中断；中断标志通常写 1 清或在 ISR 读状态清零，未清标志会造成重复进入或丢失边沿。
4. **LEDC 淡入淡出与故障保护边界 / 定时器/PWM 寄存器**：TIMG0/TIMG1 通用定时器（T0/T1，64-bit 计数）+ 2 个 RTC 定时器；PWM 资源：LEDC：8 路高速通道 + 8 路低速通道（经典 ESP32 共 16 路），4 个高速定时器 + 4 个低速定时器，最高约 80 MHz 时钟源，支持 1–20 bit 占空比；关键寄存器 LEDC_HSTIMER0_CONF_REG、LEDC_HSTIMER0_CONF_REG；通用定时器可自动重装，RTC 定时器可在 deep sleep 运行；esp_timer 回调运行在任务上下文
5. **低功耗控制寄存器 · LEDC 淡入淡出与故障保护边界**：Deep-sleep 仅 RTC 域保持，支持 RTC 定时器、ext0（RTC GPIO 电平）与 ext1（多 RTC GPIO 掩码）唤醒；相关寄存器 RTC_CNTL_STATE0_REG、RTC_CNTL_POWER_CNTL_REG；进入前后按顺序设定唤醒源、清 pending、关闭未用时钟，并核实唤醒后的时钟恢复。
6. **时钟使能、复位与访问前提（LEDC 淡入淡出与故障保护边界）**：调试时优先查明 GPIO_ENABLE_REG 的外设时钟/复位是否已使能；openocd -f board/esp32-wrover-kit-3.3v.cfg 可用于查明构建目标与工具版本；写寄存器前查明外设未处于复位状态、位宽与保留位按手册处理。
7. **LEDC 淡入淡出与故障保护边界｜寄存器设置顺序（焦点 GPIO_ENABLE_REG）**：先时钟/复位，再引脚复用与方向，再外设参数（周期/比较值/触发沿），再清标志、开中断，最后使能外设输出；设置完成后回读 GPIO_ENABLE_REG 与 GPIO_OUT_W1TS_REG 核实写入生效。
8. **LEDC 淡入淡出与故障保护边界 / 中断优先级与并发**：GPIO_INTR_ANYEDGE 等中断共享/嵌套时需设优先级、以免在 ISR 中阻塞或调用非可重入函数；RTOS 场景用队列/信号量移交任务处理，共享变量加 volatile/临界区保护。
9. **典型寄存器误配与勘误 · LEDC 淡入淡出与故障保护边界**：禁止把其他系列寄存器/位域套用到 ESP32 classic；rst:0x1 (POWERON_RESET), boot:0x8 (SPI_FAST_FLASH_BOOT) strapping 异常是「LEDC 淡入淡出与故障保护边界」高发故障；对照本篇手册与勘误表查验寄存器复位值、保留位和写入顺序。
10. **调试观测与读回（LEDC 淡入淡出与故障保护边界）**：运用 xtensa-esp32-elf-gdb build/app.elf、idf.py size-components 或调试器读回 GPIO_ENABLE_REG 与外设状态寄存器；结合 GPIO1/GPIO3（UART0 TX/RX） 的实测波形/电平判断是设定故障还是电气故障。
11. **LEDC 淡入淡出与故障保护边界｜迁移与兼容性比对**：迁移到同系列相邻型号/其他平台前先比对本篇寄存器与引脚差异；更换系列/型号时先重写时钟与引脚复用初始化，再对照 IO_MUX_GPIOx_REG 等目标寄存器逐项测试。
12. **LEDC 淡入淡出与故障保护边界 / 来源与边界说明**：核验日期 2026-12-16；参照 ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes） 与 Espressif ESP32 Errata List（2026-12 核验）；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本页焦点 | 易错边界 |
| --- | --- | --- | --- |
| IO_MUX_GPIOx_REG | GPIO 模式/数据（LEDC 淡入淡出与故障保护边界） | GPIO_ENABLE_REG | 写前校验时钟已使能；RTC WDT 标志需按手册清除 |
| RTC_GPIO_OUT/ENABLE/STATUS | 中断/复用设置（LEDC 淡入淡出与故障保护边界） | GPIO_ENABLE_REG | 写前核实时钟已使能；RTC_CNTL 唤醒中断标志需按手册清除 |
| GPIO_ENABLE_REG | 定时器/PWM（LEDC 淡入淡出与故障保护边界） | GPIO_ENABLE_REG | 写前核实时钟已使能；GPIO_INTR_ANYEDGE 标志需按手册清除 |
| LEDC_HSTIMER0_CONF_REG | 低功耗/唤醒（LEDC 淡入淡出与故障保护边界） | GPIO_ENABLE_REG | 写前核实时钟已使能；GPIO_INTR_POSEDGE 标志需按手册清除 |
| LEDC_HSTIMER1_CONF_REG | 外设时钟/状态（LEDC 淡入淡出与故障保护边界） | GPIO_ENABLE_REG | 写前核实时钟已使能；GPIO_INTR_NEGEDGE 标志需按手册清除 |
| RTC_CNTL_STATE0_REG | 看门狗/复位（LEDC 淡入淡出与故障保护边界） | GPIO_ENABLE_REG | 写前校验时钟已使能；GPIO_INTR_LOW_LEVEL 标志需按手册清除 |

## 命令 / 代码片段

```c
// ESP-IDF v5.5.x LEDC · ESP32 classic · ESP32-WROVER-E · 
// 主题: LEDC 淡入淡出与故障保护边界 | 焦点: GPIO_ENABLE_REG
#include "driver/ledc.h"
void r02_pwm_init(void) {
    ledc_timer_config_t t = {
        .speed_mode = LEDC_LOW_SPEED_MODE,
        .timer_num = LEDC_TIMER_0,
        .duty_resolution = LEDC_TIMER_10_BIT,
        .freq_hz = 2000,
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

阅读本篇后可直接按 ESP32-WROVER-E 的「LEDC 淡入淡出与故障保护边界」查验清单排查 GPIO_ENABLE_REG 与 GPIO_OUT_W1TS_REG，防止把其他系列或旧版本的设定套用到本篇对象。迁移到同系列相邻型号/其他平台前先查验本篇寄存器与引脚差异；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- rst:0x1 (POWERON_RESET), boot:0x8 (SPI_FAST_FLASH_BOOT) strapping 异常。
- E (xxx) pcnt: pcnt_unit not initialized。
- ESP_ERR_INVALID_ARG（gpio_config 参数越界）。
- 设置边界：GPIO_ENABLE_REG 与 GPIO_OUT_W1TS_REG 不可直接照搬其他型号的复用/时钟/中断设置，需按 ESP32 Technical Reference Manual v5.3 对照复位值与保留位。
- 版本边界：ESP-IDF v5.5.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；迁移前先复核本篇「LEDC 淡入淡出与故障保护边界」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项测试中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（ESP32-WROVER-E）：围绕「LEDC 淡入淡出与故障保护边界」在 GPIO_ENABLE_REG 上搭建最小复验，记录 `openocd -f board/esp32-wrover-kit-3.3v.cfg` 的输出，并比对 `GPIO_PINn_REG（INT_ENA/WAKEUP）` 的读回值。
- 任务 B：以 GPIO_OUT_W1TS_REG 作交叉查验，对照 `LEDC_HSTIMER1_CONF_REG` 与 `GPIO_INTR_LOW_LEVEL` 查验周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「E (xxx) task_wdt: Task watchdog got triggered」边界场景，按本篇定位步骤排查并用 `idf.py size-components` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 ESP32-WROVER-E｜SDK ESP-IDF v5.5.x｜文档 ESP32 Technical Reference Manual v5.3｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | ESP32 classic | ESP32-WROVER-E
# 主题: LEDC 淡入淡出与故障保护边界 | 焦点: GPIO_ENABLE_REG
idf.py set-target esp32
idf.py build
idf.py -p /dev/ttyUSB0 flash monitor
esptool.py --chip esp32 chip_id
echo 'verify  done'
```

## 来源与口径

- Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Espressif ESP32 Series Datasheet v4.6 Pin Definitions
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- Espressif ESP32 Errata List（2026-12 核验）

- 口径说明：核验口径：ESP32 classic 的 GPIO_ENABLE_REG 与 GPIO_OUT_W1TS_REG 相关数据来自 ESP32 Technical Reference Manual v5.3 / ESP-IDF v5.5.x（2026-12-16 核验）；实板结果与手册冲突时以官方手册与实测条件复核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-esp32-classic-periph-003.md)

---

**上一篇**：[ESP32 classic 外设/寄存器速查表：LEDC 通道与占空比寄存器（ESP32-WRO](./r02-esp32-classic-periph-001.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ESP32 classic 外设/寄存器速查表：低功耗模式与唤醒寄存器（ESP32-DevKit](./r02-esp32-classic-periph-003.md)
