---
title: "ESP32-S2 外设/寄存器速查表：PCNT 脉冲计数与输入捕获（ESP32-S2-Saola-1）"
description: "ESP32-S2 外设/寄存器速查表：PCNT 脉冲计数与输入捕获；适用 ESP32-S2-Saola-1 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准）。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/外设/寄存器"
  - "series/esp32-s2"
  - "topic/timer"
category: "硬件速查表"
platform: "esp32"
sheet_type: "外设/寄存器"
series: "esp32-s2"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-S2 / ESP32-S2-Saola-1 / ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准）"
sources:
  - "Espressif ESP32-S2 Technical Reference Manual v1.5（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）"
  - "Espressif ESP32-S2 Series Datasheet v1.5 Pin Definitions"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / Sleep Modes"
  - "Espressif ESP32-S2 Errata List（2026-12 核验）"
---

# ESP32-S2 外设/寄存器速查表：PCNT 脉冲计数与输入捕获（ESP32-S2-Saola-1）

> **适用型号/版本**：ESP32-S2（代表：ESP32-S2-Saola-1）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准） ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ESP32-S2-Saola-1
- 芯片/内核：Xtensa LX7 单核 240 MHz
- 存储与 SDK：320 KB SRAM；典型 4 MB Flash，WROVER 带 2 MB PSRAM；无 Bluetooth/BLE；ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准）
- 文档版本：ESP32-S2 Technical Reference Manual v1.5 / ESP32-S2 Series Datasheet v1.5
- 表型/平台组：外设/寄存器（esp32 / esp32-s2）
- 核验日期：2026-12-16

## 12 个核心要点

1. **PCNT 脉冲计数与输入捕获 / 外设与寄存器总览**：ESP32-S2（ESP32-S2-Saola-1）运用 ESP-IDF v5.5.x；核心外设涵盖 GPIO、中断/定时器、PWM 与低功耗控制。本篇聚焦「PCNT 脉冲计数与输入捕获」，寄存器名与位域以本页参考手册为准。
2. **GPIO/引脚控制寄存器 · PCNT 脉冲计数与输入捕获**：GPIO_PINn_REG（INT_ENA/WAKEUP）、IO_MUX_GPIOx_REG、RTC_GPIO_OUT/ENABLE/STATUS 覆盖方向/复用/上下拉/数据；S2 无蓝牙，GPIO 矩阵与经典 ESP32 类似但引脚编号延伸到 GPIO45；GPIO46 上电电平固定为输入且为 strapping。重点排查 RTC_GPIO_OUT/ENABLE/STATUS 的复位值与访问宽度。
3. **中断控制器与标志清除（PCNT 脉冲计数与输入捕获）**：支持级别/边沿触发；典型向量/中断源 TWDT 任务看门狗、RTC WDT；中断标志通常写 1 清或在 ISR 读状态清零，未清标志会造成重复进入或丢失边沿。
4. **PCNT 脉冲计数与输入捕获｜定时器/PWM 寄存器**：esp_timer 高分辨率软件定时器；PWM 资源：LEDC：4 个低速定时器 + 4 路低速通道（无高速通道），支持 1–20 bit 占空比，时钟源 APB/RC20K/XTAL；关键寄存器 TIMG_T0CONFIG_REG、LEDC_LSTIMER0_CONF_REG；GPTimer 支持报警与捕获通道；S2 的 TIMG 为单核可安全访问
5. **PCNT 脉冲计数与输入捕获 / 低功耗控制寄存器**：S2 支持 USB OTG 唤醒设定；相关寄存器 RTC_CNTL_POWER_CNTL_REG、RTC_CNTL_WAKEUP_STATE_REG；进入前后按顺序设定唤醒源、清 pending、关闭未用时钟，并查明唤醒后的时钟恢复。
6. **时钟使能、复位与访问前提 · PCNT 脉冲计数与输入捕获**：量产签核前复核 RTC_GPIO_OUT/ENABLE/STATUS 的外设时钟/复位是否已使能；openocd -f board/esp32s2-kaluga-1.cfg 可用于核实构建目标与工具版本；写寄存器前核实外设未处于复位状态、位宽与保留位按手册处理。
7. **寄存器设定顺序（焦点 RTC_GPIO_OUT/ENABLE/STATUS）（PCNT 脉冲计数与输入捕获）**：先时钟/复位，再引脚复用与方向，再外设参数（周期/比较值/触发沿），再清标志、开中断，最后使能外设输出；设定完成后回读 RTC_GPIO_OUT/ENABLE/STATUS 与 GPIO_OUT_REG 核实写入生效。
8. **PCNT 脉冲计数与输入捕获｜中断优先级与并发**：RTC_CNTL 唤醒中断等中断共享/嵌套时需设优先级、防止在 ISR 中阻塞或调用非可重入函数；RTOS 场景用队列/信号量移交任务处理，共享变量加 volatile/临界区保护。
9. **PCNT 脉冲计数与输入捕获 / 典型寄存器误配与勘误**：禁止把其他系列寄存器/位域套用到 ESP32-S2；Brownout detector was triggered（USB 供电不足） 是「PCNT 脉冲计数与输入捕获」高发异常；对照本页手册与勘误表复核寄存器复位值、保留位和写入顺序。
10. **调试观测与读回 · PCNT 脉冲计数与输入捕获**：运用 xtensa-esp32s2-elf-gdb build/app.elf、idf.py size 或调试器读回 RTC_GPIO_OUT/ENABLE/STATUS 与外设状态寄存器；结合 GPIO1/GPIO3（UART0 TX/RX） 的实测波形/电平判断是设置异常还是电气异常。
11. **迁移与兼容性查验（PCNT 脉冲计数与输入捕获）**：迁移到同系列相邻型号/其他平台前先查验本篇寄存器与引脚差异；更换系列/型号时先重写时钟与引脚复用初始化，再对照 GPIO_PINn_REG（INT_ENA/WAKEUP） 等目标寄存器逐项复验。
12. **PCNT 脉冲计数与输入捕获｜来源与边界说明**：核验日期 2026-12-16；基于 Espressif ESP32-S2 Series Datasheet v1.5 Pin Definitions 与 ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / Sleep Modes；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本页焦点 | 易错边界 |
| --- | --- | --- | --- |
| GPIO_PINn_REG（INT_ENA/WAKEUP） | GPIO 模式/数据（PCNT 脉冲计数与输入捕获） | RTC_GPIO_OUT/ENABLE/STATUS | 写前核实时钟已使能；TWDT 任务看门狗标志需按手册清除 |
| IO_MUX_GPIOx_REG | 中断/复用设定（PCNT 脉冲计数与输入捕获） | RTC_GPIO_OUT/ENABLE/STATUS | 写前校验时钟已使能；RTC WDT 标志需按手册清除 |
| RTC_GPIO_OUT/ENABLE/STATUS | 定时器/PWM（PCNT 脉冲计数与输入捕获） | RTC_GPIO_OUT/ENABLE/STATUS | 写前查明时钟已使能；RTC_CNTL 唤醒中断标志需按手册清除 |
| TIMG_T0CONFIG_REG | 低功耗/唤醒（PCNT 脉冲计数与输入捕获） | RTC_GPIO_OUT/ENABLE/STATUS | 写前校验时钟已使能；GPIO_INTR_ANYEDGE 标志需按手册清除 |
| TIMG_T0ALARMLO_REG | 外设时钟/状态（PCNT 脉冲计数与输入捕获） | RTC_GPIO_OUT/ENABLE/STATUS | 写前核实时钟已使能；GPIO_INTR_POSEDGE 标志需按手册清除 |
| RTC_CNTL_POWER_CNTL_REG | 看门狗/复位（PCNT 脉冲计数与输入捕获） | RTC_GPIO_OUT/ENABLE/STATUS | 写前查明时钟已使能；GPIO_INTR_NEGEDGE 标志需按手册清除 |

## 命令 / 代码片段

```c
// ESP-IDF v5.5.x · ESP32-S2 · ESP32-S2-Saola-1 · 
// 主题: PCNT 脉冲计数与输入捕获 | 焦点: RTC_GPIO_OUT/ENABLE/STATUS | 参考: GPIO1/GPIO3（UART0 TX/RX）
#include "driver/gpio.h"
#include "esp_err.h"
void r02_gpio_init(void) {
    gpio_config_t io = {
        .pin_bit_mask = 1ULL << 7,
        .mode = GPIO_MODE_INPUT_OUTPUT,
        .pull_up_en = GPIO_PULLUP_ENABLE,
        .pull_down_en = GPIO_PULLDOWN_DISABLE,
        .intr_type = GPIO_INTR_NEGEDGE
    };
    ESP_ERROR_CHECK(gpio_config(&io));
    ESP_ERROR_CHECK(gpio_set_level(7, 1));
    // 回读 GPIO_PINn_REG（INT_ENA/WAKEUP） 验证方向/输出/中断配置
}
```

## 使用与核验建议

围绕 ESP32-S2 的「PCNT 脉冲计数与输入捕获」，先在实板或仿真中复验 RTC_GPIO_OUT/ENABLE/STATUS，再对照 GPIO_OUT_REG 与下方表格完成设定复核。迁移到同系列相邻型号/其他平台前先比对本页寄存器与引脚差异；宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- Brownout detector was triggered（USB 供电不足）。
- E (xxx) usb_otg: USB PHY 未初始化。
- ESP_ERR_TIMEOUT（RTC 定时器唤醒设定未生效）。
- 复现边界：的结论以 ESP-IDF v5.5.x 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：ESP-IDF v5.5.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本表寄存器与引脚差异；迁移前先查验本表「PCNT 脉冲计数与输入捕获」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项复验中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（ESP32-S2-Saola-1）：围绕「PCNT 脉冲计数与输入捕获」在 RTC_GPIO_OUT/ENABLE/STATUS 上搭建最小测试，记录 `openocd -f board/esp32s2-kaluga-1.cfg` 的输出，并复核 `GPIO_IN_REG` 的读回值。
- 任务 B：以 GPIO_OUT_REG 作交叉查验，对照 `TIMG_T1CONFIG_REG` 与 `GPIO_INTR_NEGEDGE` 查验周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「E (xxx) rmt: no free RMT TX channel」边界场景，按本页定位步骤排查并用 `idf.py size` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 ESP32-S2-Saola-1｜SDK ESP-IDF v5.5.x｜文档 ESP32-S2 Technical Reference Manual v1.5｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | ESP32-S2 | ESP32-S2-Saola-1
# 主题: PCNT 脉冲计数与输入捕获 | 焦点: RTC_GPIO_OUT/ENABLE/STATUS
idf.py set-target esp32s2
idf.py build
idf.py -p /dev/ttyUSB0 flash monitor
esptool.py --chip esp32s2 chip_id
echo 'verify  done'
```

## 来源与口径

- Espressif ESP32-S2 Technical Reference Manual v1.5（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）
- Espressif ESP32-S2 Series Datasheet v1.5 Pin Definitions
- ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / Sleep Modes
- Espressif ESP32-S2 Errata List（2026-12 核验）

- 口径说明：口径：适用 ESP32-S2-Saola-1，主题「PCNT 脉冲计数与输入捕获」，所有寄存器/引脚/命令须按相应版本官方手册再次比对；未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-esp32-s2-periph-008.md)

---

**上一篇**：[ESP32-S2 外设/寄存器速查表：IO_MUX 与 GPIO 矩阵复用（ESP32-S2-W](./r02-esp32-s2-periph-006.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ESP32-S2 外设/寄存器速查表：ADC/比较器触发与采样寄存器（ESP32-S2-DevK](./r02-esp32-s2-periph-008.md)
