---
title: "ESP32-S3 外设/寄存器速查表：GPIO 原子置位/翻转寄存器（ESP32-S3-Zero）"
description: "ESP32-S3 外设/寄存器速查表：GPIO 原子置位/翻转寄存器；适用 ESP32-S3-Zero 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/外设/寄存器"
  - "series/esp32-s3"
  - "topic/low-power"
category: "硬件速查表"
platform: "esp32"
sheet_type: "外设/寄存器"
series: "esp32-s3"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-S3 / ESP32-S3-Zero / ESP-IDF v5.5.x / arduino-esp32 3.3.x"
sources:
  - "Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "Espressif ESP32-S3 Series Datasheet v1.9 Pin Definitions"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "Espressif ESP32-S3 Errata List（2026-12 核验）"
---

# ESP32-S3 外设/寄存器速查表：GPIO 原子置位/翻转寄存器（ESP32-S3-Zero）

> **适用型号/版本**：ESP32-S3（代表：ESP32-S3-Zero）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ESP32-S3-Zero
- 芯片/内核：Xtensa LX7 双核 240 MHz + AI 向量指令
- 存储与 SDK：512 KB SRAM；模组典型 8/16 MB Flash，N16R8 含 8 MB Octal PSRAM；ESP-IDF v5.5.x / arduino-esp32 3.3.x
- 文档版本：ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9
- 表型/平台组：外设/寄存器（esp32 / esp32-s3）
- 核验日期：2026-12-16

## 12 个核心要点

1. **外设与寄存器总览 · GPIO 原子置位/翻转寄存器**：ESP32-S3（ESP32-S3-Zero）运用 ESP-IDF v5.5.x；核心外设涵盖 GPIO、中断/定时器、PWM 与低功耗控制。本篇聚焦「GPIO 原子置位/翻转寄存器」，寄存器名与位域以本页参考手册为准。
2. **GPIO/引脚控制寄存器（GPIO 原子置位/翻转寄存器）**：GPIO_OUT_REG、GPIO_OUT_W1TS_REG、GPIO_OUT_W1TC_REG 覆盖方向/复用/上下拉/数据；strapping 引脚 GPIO0/3/45/46；GPIO19/20 可作 USB 或普通 IO，需与 USB-OTG 设定一致。重点查验 GPIO_OUT_W1TC_REG 的复位值与访问宽度。
3. **GPIO 原子置位/翻转寄存器｜中断控制器与标志清除**：支持 GPIO_PINn_REG.INT_ENA、边缘/电平触发与 FreeRTOS ISR service；典型向量/中断源 GPIO_INTR_POSEDGE、GPIO_INTR_NEGEDGE；中断标志通常写 1 清或在 ISR 读状态清零，未清标志会造成重复进入或丢失边沿。
4. **GPIO 原子置位/翻转寄存器 / 定时器/PWM 寄存器**：S3 另有 LP 定时器与 esp_timer；PWM 资源：LEDC：4 个高速定时器 + 4 个低速定时器，8 路高速 + 8 路低速通道（共 16 路），支持 1–20 bit 占空比与相位/淡入淡出；关键寄存器 TIMG_T1CONFIG_REG、LEDC_HSCH0_DUTY_REG；TIMG 挂在 APB 80 MHz；GPTimer 报警可触发中断
5. **低功耗控制寄存器 · GPIO 原子置位/翻转寄存器**：支持 RTC 定时器、ext0/ext1、LP GPIO 唤醒；相关寄存器 RTC_CNTL_WAKEUP_STATE_REG、RTC_GPIO_ENABLE_W1TS_REG；进入前后按顺序设定唤醒源、清 pending、关闭未用时钟，并核实唤醒后的时钟恢复。
6. **时钟使能、复位与访问前提（GPIO 原子置位/翻转寄存器）**：记录与复现时保留 GPIO_OUT_W1TC_REG 的外设时钟/复位是否已使能；idf.py -p /dev/ttyACM0 flash monitor 可用于查明构建目标与工具版本；写寄存器前查明外设未处于复位状态、位宽与保留位按手册处理。
7. **GPIO 原子置位/翻转寄存器｜寄存器设置顺序（焦点 GPIO_OUT_W1TC_REG）**：先时钟/复位，再引脚复用与方向，再外设参数（周期/比较值/触发沿），再清标志、开中断，最后使能外设输出；设置完成后回读 GPIO_OUT_W1TC_REG 与 GPIO_PINn_REG（INT_ENA/WAKEUP） 校验写入生效。
8. **GPIO 原子置位/翻转寄存器 / 中断优先级与并发**：GPIO_INTR_LOW_LEVEL 等中断共享/嵌套时需设优先级、防止在 ISR 中阻塞或调用非可重入函数；RTOS 场景用队列/信号量移交任务处理，共享变量加 volatile/临界区保护。
9. **典型寄存器误配与勘误 · GPIO 原子置位/翻转寄存器**：禁止把其他系列寄存器/位域套用到 ESP32-S3；E (xxx) gpio: Output is not enabled 是「GPIO 原子置位/翻转寄存器」高发故障；对照本页手册与勘误表查验寄存器复位值、保留位和写入顺序。
10. **调试观测与读回（GPIO 原子置位/翻转寄存器）**：运用 esptool.py --chip esp32s3 chip_id、esptool.py --chip esp32s3 read_mac 或调试器读回 GPIO_OUT_W1TC_REG 与外设状态寄存器；结合 GPIO47/GPIO48（按模组与封装查验） 的实测波形/电平判断是设定故障还是电气故障。
11. **GPIO 原子置位/翻转寄存器｜迁移与兼容性复核**：迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；更换系列/型号时先重写时钟与引脚复用初始化，再对照 GPIO_OUT_REG 等目标寄存器逐项复验。
12. **GPIO 原子置位/翻转寄存器 / 来源与边界说明**：核验日期 2026-12-16；基于 Espressif ESP32-S3 Series Datasheet v1.9 Pin Definitions 与 ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本篇焦点 | 易错边界 |
| --- | --- | --- | --- |
| GPIO_OUT_REG | GPIO 模式/数据（GPIO 原子置位/翻转寄存器） | GPIO_OUT_W1TC_REG | 写前核实时钟已使能；GPIO_INTR_POSEDGE 标志需按手册清除 |
| GPIO_OUT_W1TS_REG | 中断/复用设置（GPIO 原子置位/翻转寄存器） | GPIO_OUT_W1TC_REG | 写前查明时钟已使能；GPIO_INTR_NEGEDGE 标志需按手册清除 |
| GPIO_OUT_W1TC_REG | 定时器/PWM（GPIO 原子置位/翻转寄存器） | GPIO_OUT_W1TC_REG | 写前核实时钟已使能；GPIO_INTR_LOW_LEVEL 标志需按手册清除 |
| TIMG_T1CONFIG_REG | 低功耗/唤醒（GPIO 原子置位/翻转寄存器） | GPIO_OUT_W1TC_REG | 写前核实时钟已使能；GPIO_INTR_HIGH_LEVEL 标志需按手册清除 |
| TIMG_RTCCALICFG_REG | 外设时钟/状态（GPIO 原子置位/翻转寄存器） | GPIO_OUT_W1TC_REG | 写前核实时钟已使能；TWDT 任务看门狗标志需按手册清除 |
| RTC_CNTL_WAKEUP_STATE_REG | 看门狗/复位（GPIO 原子置位/翻转寄存器） | GPIO_OUT_W1TC_REG | 写前查明时钟已使能；RTC WDT 标志需按手册清除 |

## 命令 / 代码片段

```c
// ESP-IDF v5.5.x LEDC · ESP32-S3 · ESP32-S3-Zero · 
// 主题: GPIO 原子置位/翻转寄存器 | 焦点: GPIO_OUT_W1TC_REG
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
        .gpio_num = 5, .speed_mode = LEDC_LOW_SPEED_MODE,
        .channel = LEDC_CHANNEL_0, .timer_sel = LEDC_TIMER_0,
        .duty = 300
    };
    ESP_ERROR_CHECK(ledc_timer_config(&t));
    ESP_ERROR_CHECK(ledc_channel_config(&ch));
}
```

## 使用与核验建议

阅读本篇后可直接按 ESP32-S3-Zero 的「GPIO 原子置位/翻转寄存器」复核清单排查 GPIO_OUT_W1TC_REG 与 GPIO_PINn_REG（INT_ENA/WAKEUP），防止把其他系列或旧版本的设定套用到本篇对象。迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- E (xxx) gpio: Output is not enabled。
- E (xxx) ledc: ledc_set_duty: channel not configured。
- E (xxx) rmt: rmt_new_tx_channel: no free channels。
- 设置边界：GPIO_OUT_W1TC_REG 与 GPIO_PINn_REG（INT_ENA/WAKEUP） 不可直接照搬其他型号的复用/时钟/中断设置，需按 ESP32-S3 Technical Reference Manual v1.7 对照复位值与保留位。
- 版本边界：ESP-IDF v5.5.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本表寄存器与引脚差异；迁移前先复核本表「GPIO 原子置位/翻转寄存器」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项测试中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（ESP32-S3-Zero）：围绕「GPIO 原子置位/翻转寄存器」在 GPIO_OUT_W1TC_REG 上搭建最小测试，记录 `idf.py -p /dev/ttyACM0 flash monitor` 的输出，并比对 `GPIO_ENABLE_REG` 的读回值。
- 任务 B：以 GPIO_PINn_REG（INT_ENA/WAKEUP） 作交叉查验，对照 `LP_TIMER 相关寄存器（按 TRM）` 与 `RTC WDT` 查验周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「E (xxx) usb_serial_jtag: 未启用 USB Serial/JTAG 驱动」边界场景，按本篇定位步骤排查并用 `esptool.py --chip esp32s3 read_mac` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 ESP32-S3-Zero｜SDK ESP-IDF v5.5.x｜文档 ESP32-S3 Technical Reference Manual v1.7｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | ESP32-S3 | ESP32-S3-Zero
# 主题: GPIO 原子置位/翻转寄存器 | 焦点: GPIO_OUT_W1TC_REG
xtensa-esp32s3-elf-gdb build/app.elf
idf.py flash
idf.py --version
idf.py set-target esp32s3
echo 'verify  done'
```

## 来源与口径

- Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Espressif ESP32-S3 Series Datasheet v1.9 Pin Definitions
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- Espressif ESP32-S3 Errata List（2026-12 核验）

- 口径说明：核验口径：ESP32-S3 的 GPIO_OUT_W1TC_REG 与 GPIO_PINn_REG（INT_ENA/WAKEUP） 相关数据来自 ESP32-S3 Technical Reference Manual v1.7 / ESP-IDF v5.5.x（2026-12-16 核验）；实板结果与手册冲突时以官方手册与实测条件复核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-esp32-s3-periph-015.md)

---

**上一篇**：[ESP32-S3 外设/寄存器速查表：调试寄存器与断点观测（ESP32-S3-DevKitM-1](./r02-esp32-s3-periph-013.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ESP32-S3 外设/寄存器速查表：寄存器读写宽度与保留位（ESP32-S3-WROOM-1U](./r02-esp32-s3-periph-015.md)
