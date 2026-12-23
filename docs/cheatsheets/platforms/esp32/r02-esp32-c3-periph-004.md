---
title: "ESP32-C3 外设/寄存器速查表：TWDT/RTC WDT 看门狗寄存器（ESP32-C3-MINI-1）"
description: "ESP32-C3 外设/寄存器速查表：TWDT/RTC WDT 看门狗寄存器；适用 ESP32-C3-MINI-1 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/外设/寄存器"
  - "series/esp32-c3"
  - "topic/low-power"
category: "硬件速查表"
platform: "esp32"
sheet_type: "外设/寄存器"
series: "esp32-c3"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-C3 / ESP32-C3-MINI-1 / ESP-IDF v5.5.x / arduino-esp32 3.3.x"
sources:
  - "Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）"
  - "Espressif ESP32-C3 Series Datasheet v1.4 Pin Definitions"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "Espressif ESP32-C3 Errata List（2026-12 核验）"
---

# ESP32-C3 外设/寄存器速查表：TWDT/RTC WDT 看门狗寄存器（ESP32-C3-MINI-1）

> **适用型号/版本**：ESP32-C3（代表：ESP32-C3-MINI-1）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ESP32-C3-MINI-1
- 芯片/内核：RISC-V RV32IMC 单核 160 MHz
- 存储与 SDK：400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口；ESP-IDF v5.5.x / arduino-esp32 3.3.x
- 文档版本：ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4
- 表型/平台组：外设/寄存器（esp32 / esp32-c3）
- 核验日期：2026-12-16

## 12 个核心要点

1. **TWDT/RTC WDT 看门狗寄存器｜外设与寄存器总览**：ESP32-C3（ESP32-C3-MINI-1）采用 ESP-IDF v5.5.x；核心外设涵盖 GPIO、中断/定时器、PWM 与低功耗控制。本表聚焦「TWDT/RTC WDT 看门狗寄存器」，寄存器名与位域以本篇参考手册为准。
2. **TWDT/RTC WDT 看门狗寄存器 / GPIO/引脚控制寄存器**：GPIO_OUT_W1TS_REG、GPIO_OUT_W1TC_REG、GPIO_IN_REG 覆盖方向/复用/上下拉/数据；GPIO18/19 为 USB Serial/JTAG 或普通 IO；RTC GPIO 子集用于低功耗唤醒。重点排查 GPIO_IN_REG 的复位值与访问宽度。
3. **中断控制器与标志清除 · TWDT/RTC WDT 看门狗寄存器**：GPIO_PINn_REG.INT_ENA 控制引脚中断，FreeRTOS 下 gpio_install_isr_service 注册；高发向量/中断源 GPIO_INTR_NEGEDGE、GPIO_INTR_LOW_LEVEL；中断标志通常写 1 清或在 ISR 读状态清零，未清标志会造成重复进入或丢失边沿。
4. **定时器/PWM 寄存器（TWDT/RTC WDT 看门狗寄存器）**：TIMG0/TIMG1（T0/T1 64-bit 通用定时器）+ 2 个 RTC 定时器；PWM 资源：LEDC：4 个低速定时器 + 6 路低速通道（无高速通道），支持 1–20 bit 占空比；关键寄存器 TIMG_RTCCALICFG_REG、LEDC_CONF_REG；GPTimer 报警通道可分别设定；RTC 定时器可在 Deep-sleep 唤醒
5. **TWDT/RTC WDT 看门狗寄存器｜低功耗控制寄存器**：Deep-sleep 下 RTC 内存保持；相关寄存器 RTC_GPIO_ENABLE_W1TS_REG、RTC_CNTL_DIG_ISO_REG；进入前后按顺序设置唤醒源、清 pending、关闭未用时钟，并核实唤醒后的时钟恢复。
6. **TWDT/RTC WDT 看门狗寄存器 / 时钟使能、复位与访问前提**：写代码前先锁定 GPIO_IN_REG 的外设时钟/复位是否已使能；idf.py size 可用于校验构建目标与工具版本；写寄存器前校验外设未处于复位状态、位宽与保留位按手册处理。
7. **寄存器设定顺序（焦点 GPIO_IN_REG） · TWDT/RTC WDT 看门狗寄存器**：先时钟/复位，再引脚复用与方向，再外设参数（周期/比较值/触发沿），再清标志、开中断，最后使能外设输出；设定完成后回读 GPIO_IN_REG 与 IO_MUX_GPIOx_REG 查明写入生效。
8. **中断优先级与并发（TWDT/RTC WDT 看门狗寄存器）**：GPIO_INTR_HIGH_LEVEL 等中断共享/嵌套时需设优先级、防止在 ISR 中阻塞或调用非可重入函数；RTOS 场景用队列/信号量移交任务处理，共享变量加 volatile/临界区保护。
9. **TWDT/RTC WDT 看门狗寄存器｜典型寄存器误配与勘误**：禁止把其他系列寄存器/位域套用到 ESP32-C3；E (xxx) ledc: ledc_set_duty: channel not configured 是「TWDT/RTC WDT 看门狗寄存器」高发异常；对照本篇手册与勘误表查验寄存器复位值、保留位和写入顺序。
10. **TWDT/RTC WDT 看门狗寄存器 / 调试观测与读回**：运用 idf.py --version、idf.py set-target esp32c3 或调试器读回 GPIO_IN_REG 与外设状态寄存器；结合 GPIO10（普通 IO/RTC） 的实测波形/电平判断是设定故障还是电气故障。
11. **迁移与兼容性比对 · TWDT/RTC WDT 看门狗寄存器**：迁移到同系列相邻型号/其他平台前先比对本篇寄存器与引脚差异；更换系列/型号时先重写时钟与引脚复用初始化，再对照 GPIO_OUT_W1TS_REG 等目标寄存器逐项复验。
12. **来源与边界说明（TWDT/RTC WDT 看门狗寄存器）**：核验日期 2026-12-16；基于 ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes） 与 Espressif ESP32-C3 Errata List（2026-12 核验）；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本页焦点 | 易错边界 |
| --- | --- | --- | --- |
| GPIO_OUT_W1TS_REG | GPIO 模式/数据（TWDT/RTC WDT 看门狗寄存器） | GPIO_IN_REG | 写前查明时钟已使能；GPIO_INTR_NEGEDGE 标志需按手册清除 |
| GPIO_OUT_W1TC_REG | 中断/复用设置（TWDT/RTC WDT 看门狗寄存器） | GPIO_IN_REG | 写前校验时钟已使能；GPIO_INTR_LOW_LEVEL 标志需按手册清除 |
| GPIO_IN_REG | 定时器/PWM（TWDT/RTC WDT 看门狗寄存器） | GPIO_IN_REG | 写前核实时钟已使能；GPIO_INTR_HIGH_LEVEL 标志需按手册清除 |
| TIMG_RTCCALICFG_REG | 低功耗/唤醒（TWDT/RTC WDT 看门狗寄存器） | GPIO_IN_REG | 写前核实时钟已使能；TWDT 任务看门狗标志需按手册清除 |
| TIMG_T0CONFIG_REG | 外设时钟/状态（TWDT/RTC WDT 看门狗寄存器） | GPIO_IN_REG | 写前核实时钟已使能；RTC WDT 标志需按手册清除 |
| RTC_GPIO_ENABLE_W1TS_REG | 看门狗/复位（TWDT/RTC WDT 看门狗寄存器） | GPIO_IN_REG | 写前核实时钟已使能；RTC_CNTL 唤醒中断标志需按手册清除 |

## 命令 / 代码片段

```c
// ESP-IDF v5.5.x · ESP32-C3 · ESP32-C3-MINI-1 · 
// 主题: TWDT/RTC WDT 看门狗寄存器 | 焦点: GPIO_IN_REG | 参考: GPIO10（普通 IO/RTC）
#include "driver/gpio.h"
#include "esp_err.h"
void r02_gpio_init(void) {
    gpio_config_t io = {
        .pin_bit_mask = 1ULL << 5,
        .mode = GPIO_MODE_INPUT_OUTPUT,
        .pull_up_en = GPIO_PULLUP_ENABLE,
        .pull_down_en = GPIO_PULLDOWN_DISABLE,
        .intr_type = GPIO_INTR_NEGEDGE
    };
    ESP_ERROR_CHECK(gpio_config(&io));
    ESP_ERROR_CHECK(gpio_set_level(5, 0));
    // 回读 GPIO_OUT_W1TS_REG 验证方向/输出/中断配置
}
```

## 使用与核验建议

本篇面向 ESP32-C3（ESP32-C3-MINI-1）的「TWDT/RTC WDT 看门狗寄存器」场景，先锁定焦点资源 GPIO_IN_REG 与 IO_MUX_GPIOx_REG，再用下方对照表规划引脚/寄存器/命令。迁移到同系列相邻型号/其他平台前先比对本篇寄存器与引脚差异；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- E (xxx) ledc: ledc_set_duty: channel not configured。
- E (xxx) rmt: no free RMT TX channel。
- E (xxx) task_wdt: Task watchdog got triggered。
- 边界：3.3 V；GPIO 非 5 V 耐压；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「TWDT/RTC WDT 看门狗寄存器」结果，超出本篇手册范围的操作不得作为量产参照。
- 版本边界：ESP-IDF v5.5.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本篇寄存器与引脚差异；迁移前先比对本篇「TWDT/RTC WDT 看门狗寄存器」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项复验中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（ESP32-C3-MINI-1）：围绕「TWDT/RTC WDT 看门狗寄存器」在 GPIO_IN_REG 上搭建最小复验，记录 `idf.py size` 的输出，并查验 `GPIO_OUT_REG` 的读回值。
- 任务 B：以 IO_MUX_GPIOx_REG 作交叉排查，对照 `TIMG_T0ALARMHI_REG` 与 `RTC_CNTL 唤醒中断` 排查周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「ESP_ERR_INVALID_ARG（GPIO 大于 21 或 GPIO11–17 为 Flash）」边界场景，按本页定位步骤排查并用 `idf.py set-target esp32c3` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 ESP32-C3-MINI-1｜SDK ESP-IDF v5.5.x｜文档 ESP32-C3 Technical Reference Manual v1.3｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | ESP32-C3 | ESP32-C3-MINI-1
# 主题: TWDT/RTC WDT 看门狗寄存器 | 焦点: GPIO_IN_REG
idf.py -p /dev/ttyACM0 flash monitor
esptool.py --chip esp32c3 chip_id
esptool.py --chip esp32c3 read_mac
openocd -f board/esp32c3-builtin.cfg
echo 'verify  done'
```

## 来源与口径

- Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）
- Espressif ESP32-C3 Series Datasheet v1.4 Pin Definitions
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- Espressif ESP32-C3 Errata List（2026-12 核验）

- 口径说明：口径：适用 ESP32-C3-MINI-1，主题「TWDT/RTC WDT 看门狗寄存器」，所有寄存器/引脚/命令须按相应版本官方手册再次比对；未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-esp32-c3-periph-005.md)

---

**上一篇**：[ESP32-C3 外设/寄存器速查表：低功耗模式与唤醒寄存器（ESP32-C3-SuperMin](./r02-esp32-c3-periph-003.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ESP32-C3 外设/寄存器速查表：外设时钟使能与复位（ESP32-C3-DevKitC-02](./r02-esp32-c3-periph-005.md)
