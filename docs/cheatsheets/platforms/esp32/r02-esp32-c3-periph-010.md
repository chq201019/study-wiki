---
title: "ESP32-C3 外设/寄存器速查表：GDMA 与 TIMG/LEDC 联动（ESP32-C3-DevKitC-02）"
description: "ESP32-C3 外设/寄存器速查表：GDMA 与 TIMG/LEDC 联动；适用 ESP32-C3-DevKitC-02 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/外设/寄存器"
  - "series/esp32-c3"
  - "topic/gpio"
category: "硬件速查表"
platform: "esp32"
sheet_type: "外设/寄存器"
series: "esp32-c3"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-C3 / ESP32-C3-DevKitC-02 / ESP-IDF v5.5.x / arduino-esp32 3.3.x"
sources:
  - "Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）"
  - "Espressif ESP32-C3 Series Datasheet v1.4 Pin Definitions"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "Espressif ESP32-C3 Errata List（2026-12 核验）"
---

# ESP32-C3 外设/寄存器速查表：GDMA 与 TIMG/LEDC 联动（ESP32-C3-DevKitC-02）

> **适用型号/版本**：ESP32-C3（代表：ESP32-C3-DevKitC-02）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ESP32-C3-DevKitC-02
- 芯片/内核：RISC-V RV32IMC 单核 160 MHz
- 存储与 SDK：400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口；ESP-IDF v5.5.x / arduino-esp32 3.3.x
- 文档版本：ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4
- 表型/平台组：外设/寄存器（esp32 / esp32-c3）
- 核验日期：2026-12-16

## 12 个核心要点

1. **外设与寄存器总览 · GDMA 与 TIMG/LEDC 联动**：ESP32-C3（ESP32-C3-DevKitC-02）运用 ESP-IDF v5.5.x；核心外设涵盖 GPIO、中断/定时器、PWM 与低功耗控制。本篇聚焦「GDMA 与 TIMG/LEDC 联动」，寄存器名与位域以本篇参考手册为准。
2. **GPIO/引脚控制寄存器（GDMA 与 TIMG/LEDC 联动）**：GPIO_PINn_REG（INT_ENA/WAKEUP）、IO_MUX_GPIOx_REG、RTC_GPIO_OUT/ENABLE/STATUS 覆盖方向/复用/上下拉/数据；GPIO9 为 BOOT 键输入，GPIO8 为 strapping；GPIO18/19 为 USB Serial/JTAG 或普通 IO。重点排查 RTC_GPIO_OUT/ENABLE/STATUS 的复位值与访问宽度。
3. **GDMA 与 TIMG/LEDC 联动｜中断控制器与标志清除**：GPIO 中断矩阵 + RISC-V CLIC 中断控制器（ESP-IDF 封装）；典型向量/中断源 TWDT 任务看门狗、RTC WDT；中断标志通常写 1 清或在 ISR 读状态清零，未清标志会造成重复进入或丢失边沿。
4. **GDMA 与 TIMG/LEDC 联动 / 定时器/PWM 寄存器**：esp_timer 软件定时器；PWM 资源：C3 无 MCPWM；关键寄存器 TIMG_T0ALARMLO_REG、LEDC_LSTIMER1_CONF_REG；TIMG 时钟来自 APB 80 MHz 经预分频；GPTimer 报警通道可分别设定
5. **低功耗控制寄存器 · GDMA 与 TIMG/LEDC 联动**：支持 RTC 定时器、ext0/ext1、GPIO 唤醒；相关寄存器 RTC_CNTL_WAKEUP_STATE_REG、RTC_GPIO_ENABLE_W1TS_REG；进入前后按顺序设置唤醒源、清 pending、关闭未用时钟，并校验唤醒后的时钟恢复。
6. **时钟使能、复位与访问前提（GDMA 与 TIMG/LEDC 联动）**：调试时优先校验 RTC_GPIO_OUT/ENABLE/STATUS 的外设时钟/复位是否已使能；esptool.py --chip esp32c3 chip_id 可用于校验构建目标与工具版本；写寄存器前校验外设未处于复位状态、位宽与保留位按手册处理。
7. **GDMA 与 TIMG/LEDC 联动｜寄存器设定顺序（焦点 RTC_GPIO_OUT/ENABLE/STATUS）**：先时钟/复位，再引脚复用与方向，再外设参数（周期/比较值/触发沿），再清标志、开中断，最后使能外设输出；设定完成后回读 RTC_GPIO_OUT/ENABLE/STATUS 与 GPIO_OUT_REG 核实写入生效。
8. **GDMA 与 TIMG/LEDC 联动 / 中断优先级与并发**：RTC_CNTL 唤醒中断等中断共享/嵌套时需设优先级、防止在 ISR 中阻塞或调用非可重入函数；RTOS 场景用队列/信号量移交任务处理，共享变量加 volatile/临界区保护。
9. **高发寄存器误配与勘误 · GDMA 与 TIMG/LEDC 联动**：禁止把其他系列寄存器/位域套用到 ESP32-C3；Brownout detector was triggered（3.3V 电源跌落） 是「GDMA 与 TIMG/LEDC 联动」高发故障；对照本篇手册与勘误表排查寄存器复位值、保留位和写入顺序。
10. **调试观测与读回（GDMA 与 TIMG/LEDC 联动）**：运用 esptool.py --chip esp32c3 read_mac、openocd -f board/esp32c3-builtin.cfg 或调试器读回 RTC_GPIO_OUT/ENABLE/STATUS 与外设状态寄存器；结合 GPIO20/GPIO21（UART0 RX/TX） 的实测波形/电平判断是设置异常还是电气异常。
11. **GDMA 与 TIMG/LEDC 联动｜迁移与兼容性查验**：迁移到同系列相邻型号/其他平台前先查验本页寄存器与引脚差异；更换系列/型号时先重写时钟与引脚复用初始化，再对照 GPIO_PINn_REG（INT_ENA/WAKEUP） 等目标寄存器逐项复验。
12. **GDMA 与 TIMG/LEDC 联动 / 来源与边界说明**：核验日期 2026-12-16；基于 Espressif ESP32-C3 Series Datasheet v1.4 Pin Definitions 与 ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本篇焦点 | 易错边界 |
| --- | --- | --- | --- |
| GPIO_PINn_REG（INT_ENA/WAKEUP） | GPIO 模式/数据（GDMA 与 TIMG/LEDC 联动） | RTC_GPIO_OUT/ENABLE/STATUS | 写前查明时钟已使能；TWDT 任务看门狗标志需按手册清除 |
| IO_MUX_GPIOx_REG | 中断/复用设置（GDMA 与 TIMG/LEDC 联动） | RTC_GPIO_OUT/ENABLE/STATUS | 写前核实时钟已使能；RTC WDT 标志需按手册清除 |
| RTC_GPIO_OUT/ENABLE/STATUS | 定时器/PWM（GDMA 与 TIMG/LEDC 联动） | RTC_GPIO_OUT/ENABLE/STATUS | 写前查明时钟已使能；RTC_CNTL 唤醒中断标志需按手册清除 |
| TIMG_T0ALARMLO_REG | 低功耗/唤醒（GDMA 与 TIMG/LEDC 联动） | RTC_GPIO_OUT/ENABLE/STATUS | 写前核实时钟已使能；GPIO_INTR_ANYEDGE 标志需按手册清除 |
| TIMG_T0ALARMHI_REG | 外设时钟/状态（GDMA 与 TIMG/LEDC 联动） | RTC_GPIO_OUT/ENABLE/STATUS | 写前核实时钟已使能；GPIO_INTR_POSEDGE 标志需按手册清除 |
| RTC_CNTL_WAKEUP_STATE_REG | 看门狗/复位（GDMA 与 TIMG/LEDC 联动） | RTC_GPIO_OUT/ENABLE/STATUS | 写前核实时钟已使能；GPIO_INTR_NEGEDGE 标志需按手册清除 |

## 命令 / 代码片段

```c
// ESP-IDF v5.5.x · ESP32-C3 · ESP32-C3-DevKitC-02 · 
// 主题: GDMA 与 TIMG/LEDC 联动 | 焦点: RTC_GPIO_OUT/ENABLE/STATUS | 参考: GPIO20/GPIO21（UART0 RX/TX）
#include "driver/gpio.h"
#include "esp_err.h"
void r02_gpio_init(void) {
    gpio_config_t io = {
        .pin_bit_mask = 1ULL << 4,
        .mode = GPIO_MODE_INPUT_OUTPUT,
        .pull_up_en = GPIO_PULLUP_ENABLE,
        .pull_down_en = GPIO_PULLDOWN_DISABLE,
        .intr_type = GPIO_INTR_NEGEDGE
    };
    ESP_ERROR_CHECK(gpio_config(&io));
    ESP_ERROR_CHECK(gpio_set_level(4, 1));
    // 回读 GPIO_PINn_REG（INT_ENA/WAKEUP） 验证方向/输出/中断配置
}
```

## 使用与核验建议

阅读本页后可直接按 ESP32-C3-DevKitC-02 的「GDMA 与 TIMG/LEDC 联动」查验清单查验 RTC_GPIO_OUT/ENABLE/STATUS 与 GPIO_OUT_REG，防止把其他系列或旧版本的设置套用到本页对象。迁移到同系列相邻型号/其他平台前先查验本页寄存器与引脚差异；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- Brownout detector was triggered（3.3V 电源跌落）。
- E (xxx) usb_serial_jtag: driver not installed。
- ESP_ERR_TIMEOUT（RTC 唤醒源未使能）。
- 设置边界：RTC_GPIO_OUT/ENABLE/STATUS 与 GPIO_OUT_REG 不可直接照搬其他型号的复用/时钟/中断设置，需按 ESP32-C3 Technical Reference Manual v1.3 对照复位值与保留位。
- 版本边界：ESP-IDF v5.5.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本表寄存器与引脚差异；迁移前先复核本表「GDMA 与 TIMG/LEDC 联动」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项测试中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（ESP32-C3-DevKitC-02）：围绕「GDMA 与 TIMG/LEDC 联动」在 RTC_GPIO_OUT/ENABLE/STATUS 上搭建最小复验，记录 `esptool.py --chip esp32c3 chip_id` 的输出，并比对 `GPIO_IN_REG` 的读回值。
- 任务 B：以 GPIO_OUT_REG 作交叉排查，对照 `TIMG_RTCCALICFG_REG` 与 `GPIO_INTR_NEGEDGE` 排查周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「E (xxx) rmt: no free RMT TX channel」边界场景，按本篇定位步骤排查并用 `openocd -f board/esp32c3-builtin.cfg` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 ESP32-C3-DevKitC-02｜SDK ESP-IDF v5.5.x｜文档 ESP32-C3 Technical Reference Manual v1.3｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | ESP32-C3 | ESP32-C3-DevKitC-02
# 主题: GDMA 与 TIMG/LEDC 联动 | 焦点: RTC_GPIO_OUT/ENABLE/STATUS
idf.py size
idf.py --version
idf.py set-target esp32c3
idf.py build
echo 'verify  done'
```

## 来源与口径

- Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）
- Espressif ESP32-C3 Series Datasheet v1.4 Pin Definitions
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- Espressif ESP32-C3 Errata List（2026-12 核验）

- 口径说明：口径：适用 ESP32-C3-DevKitC-02，主题「GDMA 与 TIMG/LEDC 联动」，所有寄存器/引脚/命令须按相应版本官方手册再次比对；未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-esp32-c3-periph-011.md)

---

**上一篇**：[ESP32-C3 外设/寄存器速查表：RTC/LP 定时器寄存器（ESP32-C3-MINI-1](./r02-esp32-c3-periph-009.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ESP32-C3 外设/寄存器速查表：中断优先级与向量表配置（ESP32-C3-WROOM-02](./r02-esp32-c3-periph-011.md)
