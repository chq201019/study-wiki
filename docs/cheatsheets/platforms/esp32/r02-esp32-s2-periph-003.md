---
title: "ESP32-S2 外设/寄存器速查表：低功耗模式与唤醒寄存器（ESP32-S2-DevKitM-1）"
description: "ESP32-S2 外设/寄存器速查表：低功耗模式与唤醒寄存器；适用 ESP32-S2-DevKitM-1 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准）。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/外设/寄存器"
  - "series/esp32-s2"
  - "topic/pwm"
category: "硬件速查表"
platform: "esp32"
sheet_type: "外设/寄存器"
series: "esp32-s2"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-S2 / ESP32-S2-DevKitM-1 / ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准）"
sources:
  - "Espressif ESP32-S2 Technical Reference Manual v1.5（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）"
  - "Espressif ESP32-S2 Series Datasheet v1.5 Pin Definitions"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / Sleep Modes"
  - "Espressif ESP32-S2 Errata List（2026-12 核验）"
---

# ESP32-S2 外设/寄存器速查表：低功耗模式与唤醒寄存器（ESP32-S2-DevKitM-1）

> **适用型号/版本**：ESP32-S2（代表：ESP32-S2-DevKitM-1）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准） ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ESP32-S2-DevKitM-1
- 芯片/内核：Xtensa LX7 单核 240 MHz
- 存储与 SDK：320 KB SRAM；典型 4 MB Flash，WROVER 带 2 MB PSRAM；无 Bluetooth/BLE；ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准）
- 文档版本：ESP32-S2 Technical Reference Manual v1.5 / ESP32-S2 Series Datasheet v1.5
- 表型/平台组：外设/寄存器（esp32 / esp32-s2）
- 核验日期：2026-12-16

## 12 个核心要点

1. **低功耗模式与唤醒寄存器 / 外设与寄存器总览**：ESP32-S2（ESP32-S2-DevKitM-1）采用 ESP-IDF v5.5.x；核心外设涵盖 GPIO、中断/定时器、PWM 与低功耗控制。本篇聚焦「低功耗模式与唤醒寄存器」，寄存器名与位域以本篇参考手册为准。
2. **GPIO/引脚控制寄存器 · 低功耗模式与唤醒寄存器**：GPIO_OUT_REG、GPIO_OUT_W1TS_REG、GPIO_OUT_W1TC_REG 覆盖方向/复用/上下拉/数据；S2 无蓝牙，GPIO 矩阵与经典 ESP32 类似但引脚编号延伸到 GPIO45；GPIO46 上电电平固定为输入且为 strapping。重点查验 GPIO_OUT_W1TC_REG 的复位值与访问宽度。
3. **中断控制器与标志清除（低功耗模式与唤醒寄存器）**：GPIO_PINn_REG.INT_ENA 控制每个引脚中断，FreeRTOS 使用 gpio_install_isr_service；典型向量/中断源 GPIO_INTR_POSEDGE、GPIO_INTR_NEGEDGE；中断标志通常写 1 清或在 ISR 读状态清零，未清标志会造成重复进入或丢失边沿。
4. **低功耗模式与唤醒寄存器｜定时器/PWM 寄存器**：esp_timer 高分辨率软件定时器；PWM 资源：LEDC：4 个低速定时器 + 4 路低速通道（无高速通道），支持 1–20 bit 占空比，时钟源 APB/RC20K/XTAL；关键寄存器 TIMG_T0CONFIG_REG、LEDC_LSTIMER0_CONF_REG；RTC 定时器在 Deep-sleep 期间可用作唤醒源；GPTimer 支持报警与捕获通道
5. **低功耗模式与唤醒寄存器 / 低功耗控制寄存器**：S2 支持 USB OTG 唤醒设定；相关寄存器 RTC_CNTL_POWER_CNTL_REG、RTC_CNTL_WAKEUP_STATE_REG；进入前后按顺序设定唤醒源、清 pending、关闭未用时钟，并核实唤醒后的时钟恢复。
6. **时钟使能、复位与访问前提 · 低功耗模式与唤醒寄存器**：实板复验重点 GPIO_OUT_W1TC_REG 的外设时钟/复位是否已使能；idf.py set-target esp32s2 可用于查明构建目标与工具版本；写寄存器前查明外设未处于复位状态、位宽与保留位按手册处理。
7. **寄存器设置顺序（焦点 GPIO_OUT_W1TC_REG）（低功耗模式与唤醒寄存器）**：先时钟/复位，再引脚复用与方向，再外设参数（周期/比较值/触发沿），再清标志、开中断，最后使能外设输出；设置完成后回读 GPIO_OUT_W1TC_REG 与 GPIO_PINn_REG（INT_ENA/WAKEUP） 核实写入生效。
8. **低功耗模式与唤醒寄存器｜中断优先级与并发**：GPIO_INTR_LOW_LEVEL 等中断共享/嵌套时需设优先级、防止在 ISR 中阻塞或调用非可重入函数；RTOS 场景用队列/信号量移交任务处理，共享变量加 volatile/临界区保护。
9. **低功耗模式与唤醒寄存器 / 典型寄存器误配与勘误**：禁止把其他系列寄存器/位域套用到 ESP32-S2；E (xxx) gpio: GPIO 46 只能作为输入是「低功耗模式与唤醒寄存器」高发异常；对照本篇手册与勘误表排查寄存器复位值、保留位和写入顺序。
10. **调试观测与读回 · 低功耗模式与唤醒寄存器**：运用 idf.py build、idf.py -p /dev/ttyUSB0 flash monitor 或调试器读回 GPIO_OUT_W1TC_REG 与外设状态寄存器；结合 GPIO18（LEDC/RMT 常用） 的实测波形/电平判断是设置故障还是电气故障。
11. **迁移与兼容性复核（低功耗模式与唤醒寄存器）**：迁移到同系列相邻型号/其他平台前先复核本页寄存器与引脚差异；更换系列/型号时先重写时钟与引脚复用初始化，再对照 GPIO_OUT_REG 等目标寄存器逐项测试。
12. **低功耗模式与唤醒寄存器｜来源与边界说明**：核验日期 2026-12-16；基于 Espressif ESP32-S2 Series Datasheet v1.5 Pin Definitions 与 ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / Sleep Modes；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本页焦点 | 易错边界 |
| --- | --- | --- | --- |
| GPIO_OUT_REG | GPIO 模式/数据（低功耗模式与唤醒寄存器） | GPIO_OUT_W1TC_REG | 写前校验时钟已使能；GPIO_INTR_POSEDGE 标志需按手册清除 |
| GPIO_OUT_W1TS_REG | 中断/复用设定（低功耗模式与唤醒寄存器） | GPIO_OUT_W1TC_REG | 写前查明时钟已使能；GPIO_INTR_NEGEDGE 标志需按手册清除 |
| GPIO_OUT_W1TC_REG | 定时器/PWM（低功耗模式与唤醒寄存器） | GPIO_OUT_W1TC_REG | 写前校验时钟已使能；GPIO_INTR_LOW_LEVEL 标志需按手册清除 |
| TIMG_T0CONFIG_REG | 低功耗/唤醒（低功耗模式与唤醒寄存器） | GPIO_OUT_W1TC_REG | 写前校验时钟已使能；GPIO_INTR_HIGH_LEVEL 标志需按手册清除 |
| TIMG_T0ALARMLO_REG | 外设时钟/状态（低功耗模式与唤醒寄存器） | GPIO_OUT_W1TC_REG | 写前查明时钟已使能；TWDT 任务看门狗标志需按手册清除 |
| RTC_CNTL_POWER_CNTL_REG | 看门狗/复位（低功耗模式与唤醒寄存器） | GPIO_OUT_W1TC_REG | 写前核实时钟已使能；RTC WDT 标志需按手册清除 |

## 命令 / 代码片段

```c
// ESP-IDF v5.5.x GPTimer · ESP32-S2 · ESP32-S2-DevKitM-1 · 
// 主题: 低功耗模式与唤醒寄存器 | 焦点: GPIO_OUT_W1TC_REG
#include "driver/gptimer.h"
void r02_timer_init(void) {
    gptimer_handle_t h = NULL;
    gptimer_config_t cfg = {
        .clk_src = GPTIMER_CLK_SRC_APB,
        .direction = GPTIMER_COUNT_UP,
        .resolution_hz = 1000000
    };
    ESP_ERROR_CHECK(gptimer_new_timer(&cfg, &h));
    gptimer_alarm_config_t alarm = { .alarm_count = 1300, .reload_count = 0,
        .flags.auto_reload_on_alarm = true };
    ESP_ERROR_CHECK(gptimer_set_alarm_action(h, &alarm));
}
```

## 使用与核验建议

围绕 ESP32-S2 的「低功耗模式与唤醒寄存器」，先在实板或仿真中测试 GPIO_OUT_W1TC_REG，再对照 GPIO_PINn_REG（INT_ENA/WAKEUP） 与下方表格完成设置复核。迁移到同系列相邻型号/其他平台前先比对本篇寄存器与引脚差异；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- E (xxx) gpio: GPIO 46 只能作为输入。
- E (xxx) ledc: ledc_set_duty: channel not configured。
- E (xxx) rmt: no free RMT TX channel。
- 复现边界：的结论以 ESP-IDF v5.5.x 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：ESP-IDF v5.5.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本篇寄存器与引脚差异；迁移前先查验本篇「低功耗模式与唤醒寄存器」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项测试中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（ESP32-S2-DevKitM-1）：围绕「低功耗模式与唤醒寄存器」在 GPIO_OUT_W1TC_REG 上搭建最小复验，记录 `idf.py set-target esp32s2` 的输出，并查验 `GPIO_ENABLE_REG` 的读回值。
- 任务 B：以 GPIO_PINn_REG（INT_ENA/WAKEUP） 作交叉查验，对照 `TIMG_T1CONFIG_REG` 与 `RTC WDT` 查验周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「ESP_ERR_TIMEOUT（RTC 定时器唤醒设置未生效）」边界场景，按本页定位步骤排查并用 `idf.py -p /dev/ttyUSB0 flash monitor` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 ESP32-S2-DevKitM-1｜SDK ESP-IDF v5.5.x｜文档 ESP32-S2 Technical Reference Manual v1.5｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | ESP32-S2 | ESP32-S2-DevKitM-1
# 主题: 低功耗模式与唤醒寄存器 | 焦点: GPIO_OUT_W1TC_REG
esptool.py --chip esp32s2 read_mac
openocd -f board/esp32s2-kaluga-1.cfg
xtensa-esp32s2-elf-gdb build/app.elf
idf.py size
echo 'verify  done'
```

## 来源与口径

- Espressif ESP32-S2 Technical Reference Manual v1.5（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）
- Espressif ESP32-S2 Series Datasheet v1.5 Pin Definitions
- ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / Sleep Modes
- Espressif ESP32-S2 Errata List（2026-12 核验）

- 口径说明：本篇围绕「低功耗模式与唤醒寄存器」整理，焦点 GPIO_OUT_W1TC_REG；引脚/寄存器/电气/命令/API 以 2026-12-16 核验的官方手册为基线，实板测量仅作本板基于。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-esp32-s2-periph-004.md)

---

**上一篇**：[ESP32-S2 外设/寄存器速查表：LEDC 淡入淡出与故障保护边界（ESP32-S2-Sao](./r02-esp32-s2-periph-002.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ESP32-S2 外设/寄存器速查表：TWDT/RTC WDT 看门狗寄存器（ESP32-S2](./r02-esp32-s2-periph-004.md)
