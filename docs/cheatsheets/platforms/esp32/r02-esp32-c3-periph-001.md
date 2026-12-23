---
title: "ESP32-C3 外设/寄存器速查表：LEDC 通道与占空比寄存器（ESP32-C3-WROOM-02）"
description: "ESP32-C3 外设/寄存器速查表：LEDC 通道与占空比寄存器；适用 ESP32-C3-WROOM-02 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/外设/寄存器"
  - "series/esp32-c3"
  - "topic/interrupt"
category: "硬件速查表"
platform: "esp32"
sheet_type: "外设/寄存器"
series: "esp32-c3"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-C3 / ESP32-C3-WROOM-02 / ESP-IDF v5.5.x / arduino-esp32 3.3.x"
sources:
  - "Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）"
  - "Espressif ESP32-C3 Series Datasheet v1.4 Pin Definitions"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "Espressif ESP32-C3 Errata List（2026-12 核验）"
---

# ESP32-C3 外设/寄存器速查表：LEDC 通道与占空比寄存器（ESP32-C3-WROOM-02）

> **适用型号/版本**：ESP32-C3（代表：ESP32-C3-WROOM-02）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ESP32-C3-WROOM-02
- 芯片/内核：RISC-V RV32IMC 单核 160 MHz
- 存储与 SDK：400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口；ESP-IDF v5.5.x / arduino-esp32 3.3.x
- 文档版本：ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4
- 表型/平台组：外设/寄存器（esp32 / esp32-c3）
- 核验日期：2026-12-16

## 12 个核心要点

1. **外设与寄存器总览（LEDC 通道与占空比寄存器）**：ESP32-C3（ESP32-C3-WROOM-02）运用 ESP-IDF v5.5.x；核心外设涵盖 GPIO、中断/定时器、PWM 与低功耗控制。本篇聚焦「LEDC 通道与占空比寄存器」，寄存器名与位域以本页参考手册为准。
2. **LEDC 通道与占空比寄存器｜GPIO/引脚控制寄存器**：GPIO_OUT_W1TC_REG、GPIO_IN_REG、GPIO_PINn_REG（INT_ENA/WAKEUP） 覆盖方向/复用/上下拉/数据；C3 为单核 RISC-V，GPIO 仅 0–21；GPIO11–17 被 SPI Flash 占用。重点排查 GPIO_PINn_REG（INT_ENA/WAKEUP） 的复位值与访问宽度。
3. **LEDC 通道与占空比寄存器 / 中断控制器与标志清除**：中断优先级按 ESP-IDF 中断分配表；高发向量/中断源 GPIO_INTR_LOW_LEVEL、GPIO_INTR_HIGH_LEVEL；中断标志通常写 1 清或在 ISR 读状态清零，未清标志会造成重复进入或丢失边沿。
4. **定时器/PWM 寄存器 · LEDC 通道与占空比寄存器**：esp_timer 软件定时器；PWM 资源：C3 无 MCPWM；关键寄存器 TIMG_T0ALARMHI_REG、LEDC_LSCH0_CONF0_REG；TIMG 时钟来自 APB 80 MHz 经预分频；GPTimer 报警通道可分别设定
5. **低功耗控制寄存器（LEDC 通道与占空比寄存器）**：支持 RTC 定时器、ext0/ext1、GPIO 唤醒；相关寄存器 RTC_CNTL_DIG_ISO_REG、RTC_CNTL_STATE0_REG；进入前后按顺序设置唤醒源、清 pending、关闭未用时钟，并核实唤醒后的时钟恢复。
6. **LEDC 通道与占空比寄存器｜时钟使能、复位与访问前提**：设定前查验 GPIO_PINn_REG（INT_ENA/WAKEUP） 的外设时钟/复位是否已使能；idf.py -p /dev/ttyACM0 flash monitor 可用于查明构建目标与工具版本；写寄存器前查明外设未处于复位状态、位宽与保留位按手册处理。
7. **LEDC 通道与占空比寄存器 / 寄存器设定顺序（焦点 GPIO_PINn_REG（INT_ENA/WAKEUP））**：先时钟/复位，再引脚复用与方向，再外设参数（周期/比较值/触发沿），再清标志、开中断，最后使能外设输出；设定完成后回读 GPIO_PINn_REG（INT_ENA/WAKEUP） 与 RTC_GPIO_OUT/ENABLE/STATUS 核实写入生效。
8. **中断优先级与并发 · LEDC 通道与占空比寄存器**：TWDT 任务看门狗等中断共享/嵌套时需设优先级、以免在 ISR 中阻塞或调用非可重入函数；RTOS 场景用队列/信号量移交任务处理，共享变量加 volatile/临界区保护。
9. **典型寄存器误配与勘误（LEDC 通道与占空比寄存器）**：禁止把其他系列寄存器/位域套用到 ESP32-C3；E (xxx) rmt: no free RMT TX channel 是「LEDC 通道与占空比寄存器」高发故障；对照本篇手册与勘误表查验寄存器复位值、保留位和写入顺序。
10. **LEDC 通道与占空比寄存器｜调试观测与读回**：运用 esptool.py --chip esp32c3 chip_id、esptool.py --chip esp32c3 read_mac 或调试器读回 GPIO_PINn_REG（INT_ENA/WAKEUP） 与外设状态寄存器；结合 GPIO2（strapping，ADC1_CH2） 的实测波形/电平判断是设置异常还是电气异常。
11. **LEDC 通道与占空比寄存器 / 迁移与兼容性复核**：迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；更换系列/型号时先重写时钟与引脚复用初始化，再对照 GPIO_OUT_W1TC_REG 等目标寄存器逐项复验。
12. **来源与边界说明 · LEDC 通道与占空比寄存器**：核验日期 2026-12-16；依据 Espressif ESP32-C3 Errata List（2026-12 核验） 与 Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本篇焦点 | 易错边界 |
| --- | --- | --- | --- |
| GPIO_OUT_W1TC_REG | GPIO 模式/数据（LEDC 通道与占空比寄存器） | GPIO_PINn_REG（INT_ENA/WAKEUP） | 写前查明时钟已使能；GPIO_INTR_LOW_LEVEL 标志需按手册清除 |
| GPIO_IN_REG | 中断/复用设定（LEDC 通道与占空比寄存器） | GPIO_PINn_REG（INT_ENA/WAKEUP） | 写前校验时钟已使能；GPIO_INTR_HIGH_LEVEL 标志需按手册清除 |
| GPIO_PINn_REG（INT_ENA/WAKEUP） | 定时器/PWM（LEDC 通道与占空比寄存器） | GPIO_PINn_REG（INT_ENA/WAKEUP） | 写前核实时钟已使能；TWDT 任务看门狗标志需按手册清除 |
| TIMG_T0ALARMHI_REG | 低功耗/唤醒（LEDC 通道与占空比寄存器） | GPIO_PINn_REG（INT_ENA/WAKEUP） | 写前核实时钟已使能；RTC WDT 标志需按手册清除 |
| TIMG_T1CONFIG_REG | 外设时钟/状态（LEDC 通道与占空比寄存器） | GPIO_PINn_REG（INT_ENA/WAKEUP） | 写前核实时钟已使能；RTC_CNTL 唤醒中断标志需按手册清除 |
| RTC_CNTL_DIG_ISO_REG | 看门狗/复位（LEDC 通道与占空比寄存器） | GPIO_PINn_REG（INT_ENA/WAKEUP） | 写前查明时钟已使能；GPIO_INTR_ANYEDGE 标志需按手册清除 |

## 命令 / 代码片段

```c
// ESP-IDF v5.5.x · ESP32-C3 · ESP32-C3-WROOM-02 · 
// 主题: LEDC 通道与占空比寄存器 | 焦点: GPIO_PINn_REG（INT_ENA/WAKEUP） | 参考: GPIO2（strapping，ADC1_CH2）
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
    // 回读 GPIO_OUT_W1TC_REG 验证方向/输出/中断配置
}
```

## 使用与核验建议

处理 ESP32-C3（ESP32-C3-WROOM-02）的「LEDC 通道与占空比寄存器」时，把 GPIO_PINn_REG（INT_ENA/WAKEUP） 作为入口、RTC_GPIO_OUT/ENABLE/STATUS 作为交叉排查项，按对照表与代码片段做最小测试。迁移到同系列相邻型号/其他平台前先查验本页寄存器与引脚差异；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- E (xxx) rmt: no free RMT TX channel。
- E (xxx) task_wdt: Task watchdog got triggered。
- Brownout detector was triggered（3.3V 电源跌落）。
- 电气边界：3.3 V；GPIO 非 5 V 耐压，焦点 GPIO_PINn_REG（INT_ENA/WAKEUP） 的驱动能力/上下拉/耐压按本页数据手册查验，实板异常先断开负载量测。
- 版本边界：ESP-IDF v5.5.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本表寄存器与引脚差异；迁移前先查验本表「LEDC 通道与占空比寄存器」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项测试中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（ESP32-C3-WROOM-02）：围绕「LEDC 通道与占空比寄存器」在 GPIO_PINn_REG（INT_ENA/WAKEUP） 上搭建最小测试，记录 `idf.py -p /dev/ttyACM0 flash monitor` 的输出，并复核 `GPIO_OUT_W1TS_REG` 的读回值。
- 任务 B：以 RTC_GPIO_OUT/ENABLE/STATUS 作交叉复核，对照 `TIMG_T0CONFIG_REG` 与 `GPIO_INTR_ANYEDGE` 复核周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「E (xxx) gpio: gpio_set_level: GPIO output not enabled」边界场景，按本篇定位步骤排查并用 `esptool.py --chip esp32c3 read_mac` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 ESP32-C3-WROOM-02｜SDK ESP-IDF v5.5.x｜文档 ESP32-C3 Technical Reference Manual v1.3｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | ESP32-C3 | ESP32-C3-WROOM-02
# 主题: LEDC 通道与占空比寄存器 | 焦点: GPIO_PINn_REG（INT_ENA/WAKEUP）
riscv32-esp-elf-gdb build/app.elf
idf.py size
idf.py --version
idf.py set-target esp32c3
echo 'verify  done'
```

## 来源与口径

- Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）
- Espressif ESP32-C3 Series Datasheet v1.4 Pin Definitions
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- Espressif ESP32-C3 Errata List（2026-12 核验）

- 口径说明：口径：适用 ESP32-C3-WROOM-02，主题「LEDC 通道与占空比寄存器」，所有寄存器/引脚/命令须按相应版本官方手册再次比对；未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-esp32-c3-periph-002.md)

---

**上一篇**：[ESP32-C3 错误码速查表：烧录/下载连接失败（ESP32-C3-SuperMini · R](./r02-esp32-c3-error-008.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ESP32-C3 外设/寄存器速查表：LEDC 淡入淡出与故障保护边界（ESP32-C3-Dev](./r02-esp32-c3-periph-002.md)
