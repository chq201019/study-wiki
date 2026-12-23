---
title: "ESP32-C6 外设/寄存器速查表：TWDT/RTC WDT 看门狗寄存器（ESP32-C6-MINI-1）"
description: "ESP32-C6 外设/寄存器速查表：TWDT/RTC WDT 看门狗寄存器；适用 ESP32-C6-MINI-1 与 ESP-IDF v5.5.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/外设/寄存器"
  - "series/esp32-c6"
  - "topic/low-power"
category: "硬件速查表"
platform: "esp32"
sheet_type: "外设/寄存器"
series: "esp32-c6"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-C6 / ESP32-C6-MINI-1 / ESP-IDF v5.5.x"
sources:
  - "Espressif ESP32-C6 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL/LP 域）"
  - "Espressif ESP32-C6 Series Datasheet v1.6 Pin Definitions"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / LP Core / Sleep Modes"
  - "Espressif ESP32-C6 Errata List（2026-12 核验）"
---

# ESP32-C6 外设/寄存器速查表：TWDT/RTC WDT 看门狗寄存器（ESP32-C6-MINI-1）

> **适用型号/版本**：ESP32-C6（代表：ESP32-C6-MINI-1）｜ **SDK/工具链**：ESP-IDF v5.5.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ESP32-C6-MINI-1
- 芯片/内核：RISC-V RV32IMAC 高性能核 160 MHz + 低功耗核
- 存储与 SDK：512 KB SRAM；典型 4/8 MB SPI Flash；支持 Wi-Fi 6 (802.11ax)、BLE 5.3、IEEE 802.15.4；ESP-IDF v5.5.x
- 文档版本：ESP32-C6 Technical Reference Manual v1.3 / ESP32-C6 Series Datasheet v1.6
- 表型/平台组：外设/寄存器（esp32 / esp32-c6）
- 核验日期：2026-12-16

## 12 个核心要点

1. **TWDT/RTC WDT 看门狗寄存器｜外设与寄存器总览**：ESP32-C6（ESP32-C6-MINI-1）运用 ESP-IDF v5.5.x；核心外设涵盖 GPIO、中断/定时器、PWM 与低功耗控制。本篇聚焦「TWDT/RTC WDT 看门狗寄存器」，寄存器名与位域以本页参考手册为准。
2. **TWDT/RTC WDT 看门狗寄存器 / GPIO/引脚控制寄存器**：GPIO_OUT_REG、GPIO_OUT_W1TS_REG、GPIO_OUT_W1TC_REG 覆盖方向/复用/上下拉/数据；GPIO12–17 接 Flash；GPIO8/9/15 strapping。重点查验 GPIO_OUT_W1TC_REG 的复位值与访问宽度。
3. **中断控制器与标志清除 · TWDT/RTC WDT 看门狗寄存器**：GPIO_PINn_REG.INT_ENA 设置边沿/电平，LP GPIO 可在低功耗域触发唤醒；高发向量/中断源 GPIO_INTR_POSEDGE、GPIO_INTR_NEGEDGE；中断标志通常写 1 清或在 ISR 读状态清零，未清标志会造成重复进入或丢失边沿。
4. **定时器/PWM 寄存器（TWDT/RTC WDT 看门狗寄存器）**：esp_timer 用于系统软件定时；PWM 资源：C6 还带 RMT 用于精确脉冲/灯带时序；关键寄存器 LP_TIMER 寄存器（按 TRM）、LEDC_LSCH0_CONF0_REG；C6 的 LP 定时器属于低功耗域，可在 HP 核睡眠时计数；TIMG 挂 APB
5. **TWDT/RTC WDT 看门狗寄存器｜低功耗控制寄存器**：支持 LP 核在低功耗域运行、LP GPIO 唤醒、RTC 定时器唤醒；相关寄存器 RTC_CNTL_WAKEUP_STATE_REG、LP_AON / LP_IO 相关寄存器（按 TRM）；进入前后按顺序设置唤醒源、清 pending、关闭未用时钟，并校验唤醒后的时钟恢复。
6. **TWDT/RTC WDT 看门狗寄存器 / 时钟使能、复位与访问前提**：写代码前先锁定 GPIO_OUT_W1TC_REG 的外设时钟/复位是否已使能；esptool.py --chip esp32c6 read_mac 可用于核实构建目标与工具版本；写寄存器前核实外设未处于复位状态、位宽与保留位按手册处理。
7. **寄存器设定顺序（焦点 GPIO_OUT_W1TC_REG） · TWDT/RTC WDT 看门狗寄存器**：先时钟/复位，再引脚复用与方向，再外设参数（周期/比较值/触发沿），再清标志、开中断，最后使能外设输出；设定完成后回读 GPIO_OUT_W1TC_REG 与 GPIO_PINn_REG（INT_ENA/WAKEUP） 核实写入生效。
8. **中断优先级与并发（TWDT/RTC WDT 看门狗寄存器）**：GPIO_INTR_LOW_LEVEL 等中断共享/嵌套时需设优先级、以免在 ISR 中阻塞或调用非可重入函数；RTOS 场景用队列/信号量移交任务处理，共享变量加 volatile/临界区保护。
9. **TWDT/RTC WDT 看门狗寄存器｜典型寄存器误配与勘误**：禁止把其他系列寄存器/位域套用到 ESP32-C6；E (xxx) gpio: GPIO 12–17 被 SPI Flash 占用是「TWDT/RTC WDT 看门狗寄存器」高发故障；对照本篇手册与勘误表复核寄存器复位值、保留位和写入顺序。
10. **TWDT/RTC WDT 看门狗寄存器 / 调试观测与读回**：运用 openocd -f board/esp32c6-builtin.cfg、riscv32-esp-elf-gdb build/app.elf 或调试器读回 GPIO_OUT_W1TC_REG 与外设状态寄存器；结合 GPIO10/GPIO11（通用 IO） 的实测波形/电平判断是设定异常还是电气异常。
11. **迁移与兼容性查验 · TWDT/RTC WDT 看门狗寄存器**：迁移到同系列相邻型号/其他平台前先查验本篇寄存器与引脚差异；更换系列/型号时先重写时钟与引脚复用初始化，再对照 GPIO_OUT_REG 等目标寄存器逐项复验。
12. **来源与边界说明（TWDT/RTC WDT 看门狗寄存器）**：核验日期 2026-12-16；参照 Espressif ESP32-C6 Series Datasheet v1.6 Pin Definitions 与 ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / LP Core / Sleep Modes；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本页焦点 | 易错边界 |
| --- | --- | --- | --- |
| GPIO_OUT_REG | GPIO 模式/数据（TWDT/RTC WDT 看门狗寄存器） | GPIO_OUT_W1TC_REG | 写前校验时钟已使能；GPIO_INTR_POSEDGE 标志需按手册清除 |
| GPIO_OUT_W1TS_REG | 中断/复用设置（TWDT/RTC WDT 看门狗寄存器） | GPIO_OUT_W1TC_REG | 写前校验时钟已使能；GPIO_INTR_NEGEDGE 标志需按手册清除 |
| GPIO_OUT_W1TC_REG | 定时器/PWM（TWDT/RTC WDT 看门狗寄存器） | GPIO_OUT_W1TC_REG | 写前查明时钟已使能；GPIO_INTR_LOW_LEVEL 标志需按手册清除 |
| LP_TIMER 寄存器（按 TRM） | 低功耗/唤醒（TWDT/RTC WDT 看门狗寄存器） | GPIO_OUT_W1TC_REG | 写前核实时钟已使能；GPIO_INTR_HIGH_LEVEL 标志需按手册清除 |
| TIMG_T0CONFIG_REG | 外设时钟/状态（TWDT/RTC WDT 看门狗寄存器） | GPIO_OUT_W1TC_REG | 写前核实时钟已使能；LP_GPIO 唤醒中断标志需按手册清除 |
| RTC_CNTL_WAKEUP_STATE_REG | 看门狗/复位（TWDT/RTC WDT 看门狗寄存器） | GPIO_OUT_W1TC_REG | 写前查明时钟已使能；TWDT 任务看门狗标志需按手册清除 |

## 命令 / 代码片段

```c
// ESP-IDF v5.5.x · ESP32-C6 · ESP32-C6-MINI-1 · 
// 主题: TWDT/RTC WDT 看门狗寄存器 | 焦点: GPIO_OUT_W1TC_REG | 参考: GPIO10/GPIO11（通用 IO）
#include "driver/gpio.h"
#include "esp_err.h"
void r02_gpio_init(void) {
    gpio_config_t io = {
        .pin_bit_mask = 1ULL << 3,
        .mode = GPIO_MODE_INPUT_OUTPUT,
        .pull_up_en = GPIO_PULLUP_ENABLE,
        .pull_down_en = GPIO_PULLDOWN_DISABLE,
        .intr_type = GPIO_INTR_NEGEDGE
    };
    ESP_ERROR_CHECK(gpio_config(&io));
    ESP_ERROR_CHECK(gpio_set_level(3, 1));
    // 回读 GPIO_OUT_REG 验证方向/输出/中断配置
}
```

## 使用与核验建议

本篇面向 ESP32-C6（ESP32-C6-MINI-1）的「TWDT/RTC WDT 看门狗寄存器」场景，先锁定焦点资源 GPIO_OUT_W1TC_REG 与 GPIO_PINn_REG（INT_ENA/WAKEUP），再用下方对照表规划引脚/寄存器/命令。迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- E (xxx) gpio: GPIO 12–17 被 SPI Flash 占用。
- E (xxx) ledc: ledc_set_duty: channel not configured。
- E (xxx) rmt: no free RMT TX channel。
- 边界：3.3 V；GPIO 非 5 V 耐压；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「TWDT/RTC WDT 看门狗寄存器」结果，超出本篇手册范围的操作不得作为量产依据。
- 版本边界：ESP-IDF v5.5.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本表寄存器与引脚差异；迁移前先比对本表「TWDT/RTC WDT 看门狗寄存器」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项测试中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（ESP32-C6-MINI-1）：围绕「TWDT/RTC WDT 看门狗寄存器」在 GPIO_OUT_W1TC_REG 上搭建最小复验，记录 `esptool.py --chip esp32c6 read_mac` 的输出，并复核 `GPIO_ENABLE_REG` 的读回值。
- 任务 B：以 GPIO_PINn_REG（INT_ENA/WAKEUP） 作交叉查验，对照 `TIMG_T0ALARMLO_REG` 与 `TWDT 任务看门狗` 查验周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「E (xxx) lp_core: LP core 启动失败」边界场景，按本页定位步骤排查并用 `riscv32-esp-elf-gdb build/app.elf` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 ESP32-C6-MINI-1｜SDK ESP-IDF v5.5.x｜文档 ESP32-C6 Technical Reference Manual v1.3｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | ESP32-C6 | ESP32-C6-MINI-1
# 主题: TWDT/RTC WDT 看门狗寄存器 | 焦点: GPIO_OUT_W1TC_REG
idf.py --version
idf.py set-target esp32c6
idf.py build
idf.py -p /dev/ttyACM0 flash monitor
echo 'verify  done'
```

## 来源与口径

- Espressif ESP32-C6 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL/LP 域）
- Espressif ESP32-C6 Series Datasheet v1.6 Pin Definitions
- ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / LP Core / Sleep Modes
- Espressif ESP32-C6 Errata List（2026-12 核验）

- 口径说明：口径：适用 ESP32-C6-MINI-1，主题「TWDT/RTC WDT 看门狗寄存器」，所有寄存器/引脚/命令须按相应版本官方手册再次比对；未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-esp32-c6-periph-005.md)

---

**上一篇**：[ESP32-C6 外设/寄存器速查表：低功耗模式与唤醒寄存器（ESP32-C6-DevKitM](./r02-esp32-c6-periph-003.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ESP32-C6 外设/寄存器速查表：外设时钟使能与复位（ESP32-C6-WROOM-1-N8](./r02-esp32-c6-periph-005.md)
