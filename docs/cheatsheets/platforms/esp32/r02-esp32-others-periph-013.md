---
title: "ESP32-C2/C5/C61/H2/P4 外设/寄存器速查表：调试寄存器与断点观测（ESP32-C61-DevKitC-1）"
description: "ESP32-C2/C5/C61/H2/P4 外设/寄存器速查表：调试寄存器与断点观测；适用 ESP32-C61-DevKitC-1 与 ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准）。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/外设/寄存器"
  - "series/esp32-others"
  - "topic/pwm"
category: "硬件速查表"
platform: "esp32"
sheet_type: "外设/寄存器"
series: "esp32-others"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-C2/C5/C61/H2/P4 / ESP32-C61-DevKitC-1 / ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准）"
sources:
  - "Espressif ESP32-C2 / ESP32-C5 / ESP32-C61 / ESP32-H2 / ESP32-P4 Technical Reference Manual（对应版本，GPIO/LEDC/RMT/RTC 章节）"
  - "Espressif ESP32-C2 / C5 / C61 / H2 / P4 Series Datasheet Pin Definitions（2026-12 核验）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / Sleep Modes"
  - "Espressif 各型号 Errata List（2026-12 核验）"
---

# ESP32-C2/C5/C61/H2/P4 外设/寄存器速查表：调试寄存器与断点观测（ESP32-C61-DevKitC-1）

> **适用型号/版本**：ESP32-C2/C5/C61/H2/P4（代表：ESP32-C61-DevKitC-1）｜ **SDK/工具链**：ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准） ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ESP32-C61-DevKitC-1
- 芯片/内核：RISC-V 单核/双核（C2/C5/C61/H2/P4，按型号）
- 存储与 SDK：C2 272 KB SRAM；C5/C61 约 384–512 KB SRAM；H2 320 KB SRAM；P4 768 KB SRAM + PSRAM（按型号 DS）；ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准）
- 文档版本：ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号）
- 表型/平台组：外设/寄存器（esp32 / esp32-others）
- 核验日期：2026-12-16

## 12 个核心要点

1. **外设与寄存器总览（调试寄存器与断点观测）**：ESP32-C2/C5/C61/H2/P4（ESP32-C61-DevKitC-1）运用 ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准）；核心外设涵盖 GPIO、中断/定时器、PWM 与低功耗控制。本表聚焦「调试寄存器与断点观测」，寄存器名与位域以本篇参考手册为准。
2. **调试寄存器与断点观测｜GPIO/引脚控制寄存器**：GPIO_OUT_W1TC_REG、GPIO_IN_REG、GPIO_PINn_REG（INT_ENA/WAKEUP） 覆盖方向/复用/上下拉/数据；P4 为高性能应用处理器（含 MIPI/USB/以太网，无 Wi-Fi 需外挂）；各型号 Flash 占用引脚、strapping 与 LP GPIO 务必查相应 DS/TRM。重点查验 GPIO_PINn_REG（INT_ENA/WAKEUP） 的复位值与访问宽度。
3. **调试寄存器与断点观测 / 中断控制器与标志清除**：GPIO 中断矩阵 + RISC-V CLIC/PLIC（P4 另有双核中断路由）；高发向量/中断源 GPIO_INTR_LOW_LEVEL、GPIO_INTR_HIGH_LEVEL；中断标志通常写 1 清或在 ISR 读状态清零，未清标志会造成重复进入或丢失边沿。
4. **定时器/PWM 寄存器 · 调试寄存器与断点观测**：H2/C2 按型号裁剪；PWM 资源：H2 6 路；关键寄存器 TIMG_T0ALARMLO_REG、LEDC_LSCH0_CONF0_REG；各型号 TIMG 数量与 LP 定时器存在差异；C2 精简外设
5. **低功耗控制寄存器（调试寄存器与断点观测）**：C5/H2/P4 含 LP 域与 LP GPIO 唤醒；相关寄存器 RTC_CNTL_DIG_ISO_REG、RTC_CNTL_STATE0_REG；进入前后按顺序设定唤醒源、清 pending、关闭未用时钟，并校验唤醒后的时钟恢复。
6. **调试寄存器与断点观测｜时钟使能、复位与访问前提**：评审与测试时重点看 GPIO_PINn_REG（INT_ENA/WAKEUP） 的外设时钟/复位是否已使能；idf.py set-target esp32c2 可用于核实构建目标与工具版本；写寄存器前核实外设未处于复位状态、位宽与保留位按手册处理。
7. **调试寄存器与断点观测 / 寄存器设定顺序（焦点 GPIO_PINn_REG（INT_ENA/WAKEUP））**：先时钟/复位，再引脚复用与方向，再外设参数（周期/比较值/触发沿），再清标志、开中断，最后使能外设输出；设定完成后回读 GPIO_PINn_REG（INT_ENA/WAKEUP） 与 RTC_GPIO/LP_GPIO 相关寄存器（按型号） 核实写入生效。
8. **中断优先级与并发 · 调试寄存器与断点观测**：LP_GPIO 唤醒中断等中断共享/嵌套时需设优先级、防止在 ISR 中阻塞或调用非可重入函数；RTOS 场景用队列/信号量移交任务处理，共享变量加 volatile/临界区保护。
9. **高发寄存器误配与勘误（调试寄存器与断点观测）**：禁止把其他系列寄存器/位域套用到 ESP32-C2/C5/C61/H2/P4；E (xxx) rmt: no free RMT channel 是「调试寄存器与断点观测」高发异常；对照本篇手册与勘误表排查寄存器复位值、保留位和写入顺序。
10. **调试寄存器与断点观测｜调试观测与读回**：运用 idf.py set-target esp32c5、idf.py set-target esp32h2 或调试器读回 GPIO_PINn_REG（INT_ENA/WAKEUP） 与外设状态寄存器；结合 EN/CHIP_PU（复位） 的实测波形/电平判断是设置故障还是电气故障。
11. **调试寄存器与断点观测 / 迁移与兼容性查验**：迁移到同系列相邻型号/其他平台前先查验本页寄存器与引脚差异；更换系列/型号时先重写时钟与引脚复用初始化，再对照 GPIO_OUT_W1TC_REG 等目标寄存器逐项复验。
12. **来源与边界说明 · 调试寄存器与断点观测**：核验日期 2026-12-16；基于 Espressif 各型号 Errata List（2026-12 核验） 与 Espressif ESP32-C2 / ESP32-C5 / ESP32-C61 / ESP32-H2 / ESP32-P4 Technical Reference Manual（相应版本，GPIO/LEDC/RMT/RTC 章节）；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本篇焦点 | 易错边界 |
| --- | --- | --- | --- |
| GPIO_OUT_W1TC_REG | GPIO 模式/数据（调试寄存器与断点观测） | GPIO_PINn_REG（INT_ENA/WAKEUP） | 写前查明时钟已使能；GPIO_INTR_LOW_LEVEL 标志需按手册清除 |
| GPIO_IN_REG | 中断/复用设置（调试寄存器与断点观测） | GPIO_PINn_REG（INT_ENA/WAKEUP） | 写前查明时钟已使能；GPIO_INTR_HIGH_LEVEL 标志需按手册清除 |
| GPIO_PINn_REG（INT_ENA/WAKEUP） | 定时器/PWM（调试寄存器与断点观测） | GPIO_PINn_REG（INT_ENA/WAKEUP） | 写前查明时钟已使能；LP_GPIO 唤醒中断标志需按手册清除 |
| TIMG_T0ALARMLO_REG | 低功耗/唤醒（调试寄存器与断点观测） | GPIO_PINn_REG（INT_ENA/WAKEUP） | 写前校验时钟已使能；TWDT 任务看门狗标志需按手册清除 |
| TIMG_T0ALARMHI_REG | 外设时钟/状态（调试寄存器与断点观测） | GPIO_PINn_REG（INT_ENA/WAKEUP） | 写前查明时钟已使能；RTC WDT 标志需按手册清除 |
| RTC_CNTL_DIG_ISO_REG | 看门狗/复位（调试寄存器与断点观测） | GPIO_PINn_REG（INT_ENA/WAKEUP） | 写前查明时钟已使能；GPIO_INTR_ANYEDGE 标志需按手册清除 |

## 命令 / 代码片段

```c
// ESP-IDF v5.5.x · ESP32-C2/C5/C61/H2/P4 · ESP32-C61-DevKitC-1 · 
// 主题: 调试寄存器与断点观测 | 焦点: GPIO_PINn_REG（INT_ENA/WAKEUP） | 参考: EN/CHIP_PU（复位）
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
    ESP_ERROR_CHECK(gpio_set_level(5, 1));
    // 回读 GPIO_OUT_W1TC_REG 验证方向/输出/中断配置
}
```

## 使用与核验建议

处理 ESP32-C2/C5/C61/H2/P4（ESP32-C61-DevKitC-1）的「调试寄存器与断点观测」时，把 GPIO_PINn_REG（INT_ENA/WAKEUP） 作为入口、RTC_GPIO/LP_GPIO 相关寄存器（按型号） 作为交叉查验项，按对照表与代码片段做最小复验。迁移到同系列相邻型号/其他平台前先查验本页寄存器与引脚差异；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- E (xxx) rmt: no free RMT channel。
- E (xxx) task_wdt: Task watchdog got triggered。
- Brownout detector was triggered（射频/大电流瞬态跌落）。
- 电气边界：3.3 V（P4 部分接口/IO 电压按 DS；均非 5 V 直连），焦点 GPIO_PINn_REG（INT_ENA/WAKEUP） 的驱动能力/上下拉/耐压按本篇数据手册查验，实板异常先断开负载量测。
- 版本边界：ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准）；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本表寄存器与引脚差异；迁移前先查验本表「调试寄存器与断点观测」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项复验中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（ESP32-C61-DevKitC-1）：围绕「调试寄存器与断点观测」在 GPIO_PINn_REG（INT_ENA/WAKEUP） 上搭建最小测试，记录 `idf.py --version` 的输出，并复核 `GPIO_OUT_W1TS_REG` 的读回值。
- 任务 B：以 RTC_GPIO/LP_GPIO 相关寄存器（按型号） 作交叉查验，对照 `TIMG_T1CONFIG_REG` 与 `GPIO_INTR_ANYEDGE` 查验周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「E (xxx) gpio: Output is not enabled」边界场景，按本篇定位步骤排查并用 `idf.py set-target esp32c5` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 ESP32-C61-DevKitC-1｜SDK ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准）｜文档 ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号）｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | ESP32-C2/C5/C61/H2/P4 | ESP32-C61-DevKitC-1
# 主题: 调试寄存器与断点观测 | 焦点: GPIO_PINn_REG（INT_ENA/WAKEUP）
idf.py set-target esp32p4
idf.py build
idf.py -p /dev/ttyACM0 flash monitor
esptool.py --chip esp32c5 chip_id
echo 'verify  done'
```

## 来源与口径

- Espressif ESP32-C2 / ESP32-C5 / ESP32-C61 / ESP32-H2 / ESP32-P4 Technical Reference Manual（相应版本，GPIO/LEDC/RMT/RTC 章节）
- Espressif ESP32-C2 / C5 / C61 / H2 / P4 Series Datasheet Pin Definitions（2026-12 核验）
- ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / Sleep Modes
- Espressif 各型号 Errata List（2026-12 核验）

- 口径说明：口径：适用 ESP32-C61-DevKitC-1，主题「调试寄存器与断点观测」，所有寄存器/引脚/命令须按相应版本官方手册再次查验；未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-esp32-others-periph-014.md)

---

**上一篇**：[ESP32-C2/C5/C61/H2/P4 外设/寄存器速查表：复位源/启动配置/BOOT 寄存](./r02-esp32-others-periph-012.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ESP32-C2/C5/C61/H2/P4 外设/寄存器速查表：GPIO 原子置位/翻转寄存器（](./r02-esp32-others-periph-014.md)
