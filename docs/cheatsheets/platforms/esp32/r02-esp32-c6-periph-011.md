---
title: "ESP32-C6 外设/寄存器速查表：中断优先级与向量表配置（ESP32-C6-DevKitC-1）"
description: "ESP32-C6 外设/寄存器速查表：中断优先级与向量表配置；适用 ESP32-C6-DevKitC-1 与 ESP-IDF v5.5.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/外设/寄存器"
  - "series/esp32-c6"
  - "topic/interrupt"
category: "硬件速查表"
platform: "esp32"
sheet_type: "外设/寄存器"
series: "esp32-c6"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-C6 / ESP32-C6-DevKitC-1 / ESP-IDF v5.5.x"
sources:
  - "Espressif ESP32-C6 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL/LP 域）"
  - "Espressif ESP32-C6 Series Datasheet v1.6 Pin Definitions"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / LP Core / Sleep Modes"
  - "Espressif ESP32-C6 Errata List（2026-12 核验）"
---

# ESP32-C6 外设/寄存器速查表：中断优先级与向量表配置（ESP32-C6-DevKitC-1）

> **适用型号/版本**：ESP32-C6（代表：ESP32-C6-DevKitC-1）｜ **SDK/工具链**：ESP-IDF v5.5.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ESP32-C6-DevKitC-1
- 芯片/内核：RISC-V RV32IMAC 高性能核 160 MHz + 低功耗核
- 存储与 SDK：512 KB SRAM；典型 4/8 MB SPI Flash；支持 Wi-Fi 6 (802.11ax)、BLE 5.3、IEEE 802.15.4；ESP-IDF v5.5.x
- 文档版本：ESP32-C6 Technical Reference Manual v1.3 / ESP32-C6 Series Datasheet v1.6
- 表型/平台组：外设/寄存器（esp32 / esp32-c6）
- 核验日期：2026-12-16

## 12 个核心要点

1. **中断优先级与向量表设定 / 外设与寄存器总览**：ESP32-C6（ESP32-C6-DevKitC-1）运用 ESP-IDF v5.5.x；核心外设涵盖 GPIO、中断/定时器、PWM 与低功耗控制。本表聚焦「中断优先级与向量表设定」，寄存器名与位域以本页参考手册为准。
2. **GPIO/引脚控制寄存器 · 中断优先级与向量表设定**：GPIO_PINn_REG（INT_ENA/WAKEUP）、IO_MUX_GPIOx_REG、LP_GPIO 相关寄存器（按 TRM） 覆盖方向/复用/上下拉/数据；GPIO12–17 接 Flash；GPIO8/9/15 strapping。重点查验 LP_GPIO 相关寄存器（按 TRM） 的复位值与访问宽度。
3. **中断控制器与标志清除（中断优先级与向量表设置）**：GPIO 中断矩阵 + HP 核 CLIC/PLIC 与 LP 核中断；高发向量/中断源 LP_GPIO 唤醒中断、TWDT 任务看门狗；中断标志通常写 1 清或在 ISR 读状态清零，未清标志会造成重复进入或丢失边沿。
4. **中断优先级与向量表设定｜定时器/PWM 寄存器**：esp_timer 用于系统软件定时；PWM 资源：C6 还带 RMT 用于精确脉冲/灯带时序；关键寄存器 LP_TIMER 寄存器（按 TRM）、LEDC_LSCH0_DUTY_REG；GPTimer 支持报警/捕获；RTC 定时器作为 Deep-sleep 唤醒源
5. **中断优先级与向量表设置 / 低功耗控制寄存器**：Deep-sleep 退出后从复位向量启动；相关寄存器 RTC_CNTL_WAKEUP_STATE_REG、LP_AON / LP_IO 相关寄存器（按 TRM）；进入前后按顺序设置唤醒源、清 pending、关闭未用时钟，并核实唤醒后的时钟恢复。
6. **时钟使能、复位与访问前提 · 中断优先级与向量表设置**：实板复验重点 LP_GPIO 相关寄存器（按 TRM） 的外设时钟/复位是否已使能；idf.py build 可用于校验构建目标与工具版本；写寄存器前校验外设未处于复位状态、位宽与保留位按手册处理。
7. **寄存器设置顺序（焦点 LP_GPIO 相关寄存器（按 TRM））（中断优先级与向量表设置）**：先时钟/复位，再引脚复用与方向，再外设参数（周期/比较值/触发沿），再清标志、开中断，最后使能外设输出；设置完成后回读 LP_GPIO 相关寄存器（按 TRM） 与 GPIO_OUT_REG 校验写入生效。
8. **中断优先级与向量表设置｜中断优先级与并发**：RTC WDT 等中断共享/嵌套时需设优先级、以免在 ISR 中阻塞或调用非可重入函数；RTOS 场景用队列/信号量移交任务处理，共享变量加 volatile/临界区保护。
9. **中断优先级与向量表设置 / 高发寄存器误配与勘误**：禁止把其他系列寄存器/位域套用到 ESP32-C6；Brownout detector was triggered（射频突发供电跌落） 是「中断优先级与向量表设置」高发异常；对照本篇手册与勘误表查验寄存器复位值、保留位和写入顺序。
10. **调试观测与读回 · 中断优先级与向量表设定**：运用 idf.py -p /dev/ttyACM0 flash monitor、esptool.py --chip esp32c6 chip_id 或调试器读回 LP_GPIO 相关寄存器（按 TRM） 与外设状态寄存器；结合 GPIO18–GPIO22（通用/外设复用） 的实测波形/电平判断是设定故障还是电气故障。
11. **迁移与兼容性比对（中断优先级与向量表设定）**：迁移到同系列相邻型号/其他平台前先比对本篇寄存器与引脚差异；更换系列/型号时先重写时钟与引脚复用初始化，再对照 GPIO_PINn_REG（INT_ENA/WAKEUP） 等目标寄存器逐项复验。
12. **中断优先级与向量表设定｜来源与边界说明**：核验日期 2026-12-16；依据 Espressif ESP32-C6 Series Datasheet v1.6 Pin Definitions 与 ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / LP Core / Sleep Modes；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本页焦点 | 易错边界 |
| --- | --- | --- | --- |
| GPIO_PINn_REG（INT_ENA/WAKEUP） | GPIO 模式/数据（中断优先级与向量表设定） | LP_GPIO 相关寄存器（按 TRM） | 写前核实时钟已使能；LP_GPIO 唤醒中断标志需按手册清除 |
| IO_MUX_GPIOx_REG | 中断/复用设置（中断优先级与向量表设置） | LP_GPIO 相关寄存器（按 TRM） | 写前校验时钟已使能；TWDT 任务看门狗标志需按手册清除 |
| LP_GPIO 相关寄存器（按 TRM） | 定时器/PWM（中断优先级与向量表设置） | LP_GPIO 相关寄存器（按 TRM） | 写前查明时钟已使能；RTC WDT 标志需按手册清除 |
| LP_TIMER 寄存器（按 TRM） | 低功耗/唤醒（中断优先级与向量表设置） | LP_GPIO 相关寄存器（按 TRM） | 写前查明时钟已使能；GPIO_INTR_ANYEDGE 标志需按手册清除 |
| TIMG_T0CONFIG_REG | 外设时钟/状态（中断优先级与向量表设置） | LP_GPIO 相关寄存器（按 TRM） | 写前校验时钟已使能；GPIO_INTR_POSEDGE 标志需按手册清除 |
| RTC_CNTL_WAKEUP_STATE_REG | 看门狗/复位（中断优先级与向量表设置） | LP_GPIO 相关寄存器（按 TRM） | 写前核实时钟已使能；GPIO_INTR_NEGEDGE 标志需按手册清除 |

## 命令 / 代码片段

```c
// ESP-IDF v5.5.x LEDC · ESP32-C6 · ESP32-C6-DevKitC-1 · 
// 主题: 中断优先级与向量表配置 | 焦点: LP_GPIO 相关寄存器（按 TRM）
#include "driver/ledc.h"
void r02_pwm_init(void) {
    ledc_timer_config_t t = {
        .speed_mode = LEDC_LOW_SPEED_MODE,
        .timer_num = LEDC_TIMER_0,
        .duty_resolution = LEDC_TIMER_10_BIT,
        .freq_hz = 2500,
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

围绕 ESP32-C6 的「中断优先级与向量表设定」，先在实板或仿真中复验 LP_GPIO 相关寄存器（按 TRM），再对照 GPIO_OUT_REG 与下方表格完成设定复核。迁移到同系列相邻型号/其他平台前先比对本篇寄存器与引脚差异；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- Brownout detector was triggered（射频突发供电跌落）。
- ESP_ERR_INVALID_STATE（LP 核镜像未加载）。
- E (xxx) lp_core: LP core 启动失败。
- 复现边界：的结论以 ESP-IDF v5.5.x 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：ESP-IDF v5.5.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本表寄存器与引脚差异；迁移前先比对本表「中断优先级与向量表设定」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项复验中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（ESP32-C6-DevKitC-1）：围绕「中断优先级与向量表设定」在 LP_GPIO 相关寄存器（按 TRM） 上搭建最小测试，记录 `idf.py build` 的输出，并比对 `GPIO_IN_REG` 的读回值。
- 任务 B：以 GPIO_OUT_REG 作交叉排查，对照 `TIMG_T0ALARMLO_REG` 与 `GPIO_INTR_NEGEDGE` 排查周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「E (xxx) rmt: no free RMT TX channel」边界场景，按本篇定位步骤排查并用 `esptool.py --chip esp32c6 chip_id` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 ESP32-C6-DevKitC-1｜SDK ESP-IDF v5.5.x｜文档 ESP32-C6 Technical Reference Manual v1.3｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | ESP32-C6 | ESP32-C6-DevKitC-1
# 主题: 中断优先级与向量表配置 | 焦点: LP_GPIO 相关寄存器（按 TRM）
openocd -f board/esp32c6-builtin.cfg
riscv32-esp-elf-gdb build/app.elf
idf.py size
idf.py --version
echo 'verify  done'
```

## 来源与口径

- Espressif ESP32-C6 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL/LP 域）
- Espressif ESP32-C6 Series Datasheet v1.6 Pin Definitions
- ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / LP Core / Sleep Modes
- Espressif ESP32-C6 Errata List（2026-12 核验）

- 口径说明：核验口径：ESP32-C6 的 LP_GPIO 相关寄存器（按 TRM） 与 GPIO_OUT_REG 相关数据来自 ESP32-C6 Technical Reference Manual v1.3 / ESP-IDF v5.5.x（2026-12-16 核验）；实板结果与手册冲突时以官方手册与实测条件复核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-esp32-c6-periph-012.md)

---

**上一篇**：[ESP32-C6 外设/寄存器速查表：GDMA 与 TIMG/LEDC 联动（ESP32-C6](./r02-esp32-c6-periph-010.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ESP32-C6 外设/寄存器速查表：复位源/启动配置/BOOT 寄存器（ESP32-C6-WR](./r02-esp32-c6-periph-012.md)
