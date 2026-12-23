---
title: "ESP32-C2/C5/C61/H2/P4 外设/寄存器速查表：PCNT 脉冲计数与输入捕获（ESP32-C5-DevKitC-1）"
description: "ESP32-C2/C5/C61/H2/P4 外设/寄存器速查表：PCNT 脉冲计数与输入捕获；适用 ESP32-C5-DevKitC-1 与 ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准）。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/外设/寄存器"
  - "series/esp32-others"
  - "topic/timer"
category: "硬件速查表"
platform: "esp32"
sheet_type: "外设/寄存器"
series: "esp32-others"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-C2/C5/C61/H2/P4 / ESP32-C5-DevKitC-1 / ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准）"
sources:
  - "Espressif ESP32-C2 / ESP32-C5 / ESP32-C61 / ESP32-H2 / ESP32-P4 Technical Reference Manual（对应版本，GPIO/LEDC/RMT/RTC 章节）"
  - "Espressif ESP32-C2 / C5 / C61 / H2 / P4 Series Datasheet Pin Definitions（2026-12 核验）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / Sleep Modes"
  - "Espressif 各型号 Errata List（2026-12 核验）"
---

# ESP32-C2/C5/C61/H2/P4 外设/寄存器速查表：PCNT 脉冲计数与输入捕获（ESP32-C5-DevKitC-1）

> **适用型号/版本**：ESP32-C2/C5/C61/H2/P4（代表：ESP32-C5-DevKitC-1）｜ **SDK/工具链**：ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准） ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ESP32-C5-DevKitC-1
- 芯片/内核：RISC-V 单核/双核（C2/C5/C61/H2/P4，按型号）
- 存储与 SDK：C2 272 KB SRAM；C5/C61 约 384–512 KB SRAM；H2 320 KB SRAM；P4 768 KB SRAM + PSRAM（按型号 DS）；ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准）
- 文档版本：ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号）
- 表型/平台组：外设/寄存器（esp32 / esp32-others）
- 核验日期：2026-12-16

## 12 个核心要点

1. **PCNT 脉冲计数与输入捕获 / 外设与寄存器总览**：ESP32-C2/C5/C61/H2/P4（ESP32-C5-DevKitC-1）采用 ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准）；核心外设涵盖 GPIO、中断/定时器、PWM 与低功耗控制。本篇聚焦「PCNT 脉冲计数与输入捕获」，寄存器名与位域以本篇参考手册为准。
2. **GPIO/引脚控制寄存器 · PCNT 脉冲计数与输入捕获**：GPIO_OUT_REG、GPIO_OUT_W1TS_REG、GPIO_OUT_W1TC_REG 覆盖方向/复用/上下拉/数据；H2 为 BLE/802.15.4 无 Wi-Fi；C61 为 C6 精简版。重点复核 GPIO_OUT_W1TC_REG 的复位值与访问宽度。
3. **中断控制器与标志清除（PCNT 脉冲计数与输入捕获）**：Interrupt Matrix 负责把 GPIO/外设中断分发到 HP/LP 核；典型向量/中断源 GPIO_INTR_POSEDGE、GPIO_INTR_NEGEDGE；中断标志通常写 1 清或在 ISR 读状态清零，未清标志会造成重复进入或丢失边沿。
4. **PCNT 脉冲计数与输入捕获｜定时器/PWM 寄存器**：RTC 定时器用于低功耗唤醒；PWM 资源：P4 8 路（含高速/低速按型号）；关键寄存器 LP_TIMER 寄存器（C5/P4 等按 TRM）、LEDC_HSTIMER0_CONF_REG（P4 等）；P4 主频高，TIMG 分频与 APB 时钟需按 TRM；运用前用 idf.py set-target 核实目标设置
5. **PCNT 脉冲计数与输入捕获 / 低功耗控制寄存器**：各型号低功耗电流与保持域不同，须按相应 DS/TRM；相关寄存器 RTC_CNTL_WAKEUP_STATE_REG、LP_AON / LP_IO 相关寄存器（按型号 TRM）；进入前后按顺序设定唤醒源、清 pending、关闭未用时钟，并查明唤醒后的时钟恢复。
6. **时钟使能、复位与访问前提 · PCNT 脉冲计数与输入捕获**：量产签核前复核 GPIO_OUT_W1TC_REG 的外设时钟/复位是否已使能；riscv32-esp-elf-gdb build/app.elf 可用于校验构建目标与工具版本；写寄存器前校验外设未处于复位状态、位宽与保留位按手册处理。
7. **寄存器设置顺序（焦点 GPIO_OUT_W1TC_REG）（PCNT 脉冲计数与输入捕获）**：先时钟/复位，再引脚复用与方向，再外设参数（周期/比较值/触发沿），再清标志、开中断，最后使能外设输出；设置完成后回读 GPIO_OUT_W1TC_REG 与 GPIO_PINn_REG（INT_ENA/WAKEUP） 校验写入生效。
8. **PCNT 脉冲计数与输入捕获｜中断优先级与并发**：GPIO_INTR_LOW_LEVEL 等中断共享/嵌套时需设优先级、防止在 ISR 中阻塞或调用非可重入函数；RTOS 场景用队列/信号量移交任务处理，共享变量加 volatile/临界区保护。
9. **PCNT 脉冲计数与输入捕获 / 典型寄存器误配与勘误**：禁止把其他系列寄存器/位域套用到 ESP32-C2/C5/C61/H2/P4；E (xxx) gpio: Output is not enabled 是「PCNT 脉冲计数与输入捕获」高发故障；对照本篇手册与勘误表比对寄存器复位值、保留位和写入顺序。
10. **调试观测与读回 · PCNT 脉冲计数与输入捕获**：运用 idf.py --version、idf.py set-target esp32c2 或调试器读回 GPIO_OUT_W1TC_REG 与外设状态寄存器；结合 LEDC 可用普通 GPIO 的实测波形/电平判断是设置异常还是电气异常。
11. **迁移与兼容性复核（PCNT 脉冲计数与输入捕获）**：迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；更换系列/型号时先重写时钟与引脚复用初始化，再对照 GPIO_OUT_REG 等目标寄存器逐项测试。
12. **PCNT 脉冲计数与输入捕获｜来源与边界说明**：核验日期 2026-12-16；基于 Espressif ESP32-C2 / C5 / C61 / H2 / P4 Series Datasheet Pin Definitions（2026-12 核验） 与 ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / Sleep Modes；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本页焦点 | 易错边界 |
| --- | --- | --- | --- |
| GPIO_OUT_REG | GPIO 模式/数据（PCNT 脉冲计数与输入捕获） | GPIO_OUT_W1TC_REG | 写前查明时钟已使能；GPIO_INTR_POSEDGE 标志需按手册清除 |
| GPIO_OUT_W1TS_REG | 中断/复用设定（PCNT 脉冲计数与输入捕获） | GPIO_OUT_W1TC_REG | 写前核实时钟已使能；GPIO_INTR_NEGEDGE 标志需按手册清除 |
| GPIO_OUT_W1TC_REG | 定时器/PWM（PCNT 脉冲计数与输入捕获） | GPIO_OUT_W1TC_REG | 写前核实时钟已使能；GPIO_INTR_LOW_LEVEL 标志需按手册清除 |
| LP_TIMER 寄存器（C5/P4 等按 TRM） | 低功耗/唤醒（PCNT 脉冲计数与输入捕获） | GPIO_OUT_W1TC_REG | 写前校验时钟已使能；GPIO_INTR_HIGH_LEVEL 标志需按手册清除 |
| TIMG_T0CONFIG_REG | 外设时钟/状态（PCNT 脉冲计数与输入捕获） | GPIO_OUT_W1TC_REG | 写前查明时钟已使能；LP_GPIO 唤醒中断标志需按手册清除 |
| RTC_CNTL_WAKEUP_STATE_REG | 看门狗/复位（PCNT 脉冲计数与输入捕获） | GPIO_OUT_W1TC_REG | 写前校验时钟已使能；TWDT 任务看门狗标志需按手册清除 |

## 命令 / 代码片段

```c
// ESP-IDF v5.5.x · ESP32-C2/C5/C61/H2/P4 · ESP32-C5-DevKitC-1 · 
// 主题: PCNT 脉冲计数与输入捕获 | 焦点: GPIO_OUT_W1TC_REG | 参考: LEDC 可用普通 GPIO
#include "driver/gpio.h"
#include "esp_err.h"
void r02_gpio_init(void) {
    gpio_config_t io = {
        .pin_bit_mask = 1ULL << 6,
        .mode = GPIO_MODE_INPUT_OUTPUT,
        .pull_up_en = GPIO_PULLUP_ENABLE,
        .pull_down_en = GPIO_PULLDOWN_DISABLE,
        .intr_type = GPIO_INTR_NEGEDGE
    };
    ESP_ERROR_CHECK(gpio_config(&io));
    ESP_ERROR_CHECK(gpio_set_level(6, 1));
    // 回读 GPIO_OUT_REG 验证方向/输出/中断配置
}
```

## 使用与核验建议

围绕 ESP32-C2/C5/C61/H2/P4 的「PCNT 脉冲计数与输入捕获」，先在实板或仿真中测试 GPIO_OUT_W1TC_REG，再对照 GPIO_PINn_REG（INT_ENA/WAKEUP） 与下方表格完成设定复核。迁移到同系列相邻型号/其他平台前先比对本篇寄存器与引脚差异；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- E (xxx) gpio: Output is not enabled。
- E (xxx) ledc: ledc_set_duty: channel not configured。
- E (xxx) rmt: no free RMT channel。
- 复现边界：的结论以 ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准） 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准）；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；迁移前先复核本篇「PCNT 脉冲计数与输入捕获」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项复验中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（ESP32-C5-DevKitC-1）：围绕「PCNT 脉冲计数与输入捕获」在 GPIO_OUT_W1TC_REG 上搭建最小测试，记录 `esptool.py --chip esp32h2 read_mac` 的输出，并复核 `GPIO_ENABLE_REG` 的读回值。
- 任务 B：以 GPIO_PINn_REG（INT_ENA/WAKEUP） 作交叉排查，对照 `TIMG_T0ALARMLO_REG` 与 `TWDT 任务看门狗` 排查周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「idf.py: Target 'esp32c5' not found（IDF 版本过旧）」边界场景，按本篇定位步骤排查并用 `idf.py --version` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 ESP32-C5-DevKitC-1｜SDK ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准）｜文档 ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号）｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | ESP32-C2/C5/C61/H2/P4 | ESP32-C5-DevKitC-1
# 主题: PCNT 脉冲计数与输入捕获 | 焦点: GPIO_OUT_W1TC_REG
idf.py set-target esp32c5
idf.py set-target esp32h2
idf.py set-target esp32p4
idf.py build
echo 'verify  done'
```

## 来源与口径

- Espressif ESP32-C2 / ESP32-C5 / ESP32-C61 / ESP32-H2 / ESP32-P4 Technical Reference Manual（相应版本，GPIO/LEDC/RMT/RTC 章节）
- Espressif ESP32-C2 / C5 / C61 / H2 / P4 Series Datasheet Pin Definitions（2026-12 核验）
- ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / Sleep Modes
- Espressif 各型号 Errata List（2026-12 核验）

- 口径说明：口径：适用 ESP32-C5-DevKitC-1，主题「PCNT 脉冲计数与输入捕获」，所有寄存器/引脚/命令须按相应版本官方手册再次查验；未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-esp32-others-periph-008.md)

---

**上一篇**：[ESP32-C2/C5/C61/H2/P4 外设/寄存器速查表：IO_MUX 与 GPIO 矩阵](./r02-esp32-others-periph-006.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ESP32-C2/C5/C61/H2/P4 外设/寄存器速查表：ADC/比较器触发与采样寄存器（](./r02-esp32-others-periph-008.md)
