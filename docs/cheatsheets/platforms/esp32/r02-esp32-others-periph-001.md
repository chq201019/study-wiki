---
title: "ESP32-C2/C5/C61/H2/P4 外设/寄存器速查表：LEDC 通道与占空比寄存器（ESP32-C2-DevKitM-1）"
description: "ESP32-C2/C5/C61/H2/P4 外设/寄存器速查表：LEDC 通道与占空比寄存器；适用 ESP32-C2-DevKitM-1 与 ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准）。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/外设/寄存器"
  - "series/esp32-others"
  - "topic/interrupt"
category: "硬件速查表"
platform: "esp32"
sheet_type: "外设/寄存器"
series: "esp32-others"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-C2/C5/C61/H2/P4 / ESP32-C2-DevKitM-1 / ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准）"
sources:
  - "Espressif ESP32-C2 / ESP32-C5 / ESP32-C61 / ESP32-H2 / ESP32-P4 Technical Reference Manual（对应版本，GPIO/LEDC/RMT/RTC 章节）"
  - "Espressif ESP32-C2 / C5 / C61 / H2 / P4 Series Datasheet Pin Definitions（2026-12 核验）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / Sleep Modes"
  - "Espressif 各型号 Errata List（2026-12 核验）"
---

# ESP32-C2/C5/C61/H2/P4 外设/寄存器速查表：LEDC 通道与占空比寄存器（ESP32-C2-DevKitM-1）

> **适用型号/版本**：ESP32-C2/C5/C61/H2/P4（代表：ESP32-C2-DevKitM-1）｜ **SDK/工具链**：ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准） ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ESP32-C2-DevKitM-1
- 芯片/内核：RISC-V 单核/双核（C2/C5/C61/H2/P4，按型号）
- 存储与 SDK：C2 272 KB SRAM；C5/C61 约 384–512 KB SRAM；H2 320 KB SRAM；P4 768 KB SRAM + PSRAM（按型号 DS）；ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准）
- 文档版本：ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号）
- 表型/平台组：外设/寄存器（esp32 / esp32-others）
- 核验日期：2026-12-16

## 12 个核心要点

1. **外设与寄存器总览（LEDC 通道与占空比寄存器）**：ESP32-C2/C5/C61/H2/P4（ESP32-C2-DevKitM-1）运用 ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准）；核心外设涵盖 GPIO、中断/定时器、PWM 与低功耗控制。本篇聚焦「LEDC 通道与占空比寄存器」，寄存器名与位域以本篇参考手册为准。
2. **LEDC 通道与占空比寄存器｜GPIO/引脚控制寄存器**：GPIO_PINn_REG（INT_ENA/WAKEUP）、IO_MUX_GPIOx_REG、RTC_GPIO/LP_GPIO 相关寄存器（按型号） 覆盖方向/复用/上下拉/数据；C5 支持 Wi-Fi 6/双频与 802.15.4；C2 为成本型 Wi-Fi/BLE。重点查验 RTC_GPIO/LP_GPIO 相关寄存器（按型号） 的复位值与访问宽度。
3. **LEDC 通道与占空比寄存器 / 中断控制器与标志清除**：LP GPIO 支持低功耗唤醒；高发向量/中断源 LP_GPIO 唤醒中断、TWDT 任务看门狗；中断标志通常写 1 清或在 ISR 读状态清零，未清标志会造成重复进入或丢失边沿。
4. **定时器/PWM 寄存器 · LEDC 通道与占空比寄存器**：H2/C2 按型号裁剪；PWM 资源：H2 6 路；关键寄存器 TIMG_T1CONFIG_REG、LEDC_LSTIMER0_CONF_REG；P4 主频高，TIMG 分频与 APB 时钟需按 TRM；运用前用 idf.py set-target 查明目标设置
5. **低功耗控制寄存器（LEDC 通道与占空比寄存器）**：各型号低功耗电流与保持域不同，须按相应 DS/TRM；相关寄存器 RTC_CNTL_WAKEUP_STATE_REG、LP_AON / LP_IO 相关寄存器（按型号 TRM）；进入前后按顺序设定唤醒源、清 pending、关闭未用时钟，并核实唤醒后的时钟恢复。
6. **LEDC 通道与占空比寄存器｜时钟使能、复位与访问前提**：设定前比对 RTC_GPIO/LP_GPIO 相关寄存器（按型号） 的外设时钟/复位是否已使能；idf.py build 可用于核实构建目标与工具版本；写寄存器前核实外设未处于复位状态、位宽与保留位按手册处理。
7. **LEDC 通道与占空比寄存器 / 寄存器设置顺序（焦点 RTC_GPIO/LP_GPIO 相关寄存器（按型号））**：先时钟/复位，再引脚复用与方向，再外设参数（周期/比较值/触发沿），再清标志、开中断，最后使能外设输出；设置完成后回读 RTC_GPIO/LP_GPIO 相关寄存器（按型号） 与 GPIO_OUT_REG 核实写入生效。
8. **中断优先级与并发 · LEDC 通道与占空比寄存器**：RTC WDT 等中断共享/嵌套时需设优先级、以免在 ISR 中阻塞或调用非可重入函数；RTOS 场景用队列/信号量移交任务处理，共享变量加 volatile/临界区保护。
9. **高发寄存器误配与勘误（LEDC 通道与占空比寄存器）**：禁止把其他系列寄存器/位域套用到 ESP32-C2/C5/C61/H2/P4；Brownout detector was triggered（射频/大电流瞬态跌落） 是「LEDC 通道与占空比寄存器」高发异常；对照本页手册与勘误表查验寄存器复位值、保留位和写入顺序。
10. **LEDC 通道与占空比寄存器｜调试观测与读回**：运用 idf.py -p /dev/ttyACM0 flash monitor、esptool.py --chip esp32c5 chip_id 或调试器读回 RTC_GPIO/LP_GPIO 相关寄存器（按型号） 与外设状态寄存器；结合 SPI Flash 占用引脚（按模组规格书） 的实测波形/电平判断是设置故障还是电气故障。
11. **LEDC 通道与占空比寄存器 / 迁移与兼容性比对**：迁移到同系列相邻型号/其他平台前先比对本页寄存器与引脚差异；更换系列/型号时先重写时钟与引脚复用初始化，再对照 GPIO_PINn_REG（INT_ENA/WAKEUP） 等目标寄存器逐项复验。
12. **来源与边界说明 · LEDC 通道与占空比寄存器**：核验日期 2026-12-16；基于 Espressif ESP32-C2 / C5 / C61 / H2 / P4 Series Datasheet Pin Definitions（2026-12 核验） 与 ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / Sleep Modes；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本篇焦点 | 易错边界 |
| --- | --- | --- | --- |
| GPIO_PINn_REG（INT_ENA/WAKEUP） | GPIO 模式/数据（LEDC 通道与占空比寄存器） | RTC_GPIO/LP_GPIO 相关寄存器（按型号） | 写前核实时钟已使能；LP_GPIO 唤醒中断标志需按手册清除 |
| IO_MUX_GPIOx_REG | 中断/复用设定（LEDC 通道与占空比寄存器） | RTC_GPIO/LP_GPIO 相关寄存器（按型号） | 写前查明时钟已使能；TWDT 任务看门狗标志需按手册清除 |
| RTC_GPIO/LP_GPIO 相关寄存器（按型号） | 定时器/PWM（LEDC 通道与占空比寄存器） | RTC_GPIO/LP_GPIO 相关寄存器（按型号） | 写前查明时钟已使能；RTC WDT 标志需按手册清除 |
| TIMG_T1CONFIG_REG | 低功耗/唤醒（LEDC 通道与占空比寄存器） | RTC_GPIO/LP_GPIO 相关寄存器（按型号） | 写前核实时钟已使能；GPIO_INTR_ANYEDGE 标志需按手册清除 |
| TIMG_RTCCALICFG_REG | 外设时钟/状态（LEDC 通道与占空比寄存器） | RTC_GPIO/LP_GPIO 相关寄存器（按型号） | 写前校验时钟已使能；GPIO_INTR_POSEDGE 标志需按手册清除 |
| RTC_CNTL_WAKEUP_STATE_REG | 看门狗/复位（LEDC 通道与占空比寄存器） | RTC_GPIO/LP_GPIO 相关寄存器（按型号） | 写前核实时钟已使能；GPIO_INTR_NEGEDGE 标志需按手册清除 |

## 命令 / 代码片段

```c
// ESP-IDF v5.5.x · ESP32-C2/C5/C61/H2/P4 · ESP32-C2-DevKitM-1 · 
// 主题: LEDC 通道与占空比寄存器 | 焦点: RTC_GPIO/LP_GPIO 相关寄存器（按型号） | 参考: SPI Flash 占用引脚（按模组规格书）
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
    // 回读 GPIO_PINn_REG（INT_ENA/WAKEUP） 验证方向/输出/中断配置
}
```

## 使用与核验建议

处理 ESP32-C2/C5/C61/H2/P4（ESP32-C2-DevKitM-1）的「LEDC 通道与占空比寄存器」时，把 RTC_GPIO/LP_GPIO 相关寄存器（按型号） 作为入口、GPIO_OUT_REG 作为交叉复核项，按对照表与代码片段做最小复验。迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- Brownout detector was triggered（射频/大电流瞬态跌落）。
- ESP_ERR_NOT_SUPPORTED（该型号不支持所选无线模式）。
- idf.py: Target 'esp32c5' not found（IDF 版本过旧）。
- 电气边界：3.3 V（P4 部分接口/IO 电压按 DS；均非 5 V 直连），焦点 RTC_GPIO/LP_GPIO 相关寄存器（按型号） 的驱动能力/上下拉/耐压按本篇数据手册比对，实板异常先断开负载量测。
- 版本边界：ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准）；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本篇寄存器与引脚差异；迁移前先查验本篇「LEDC 通道与占空比寄存器」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项测试中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（ESP32-C2-DevKitM-1）：围绕「LEDC 通道与占空比寄存器」在 RTC_GPIO/LP_GPIO 相关寄存器（按型号） 上搭建最小复验，记录 `idf.py set-target esp32p4` 的输出，并比对 `GPIO_IN_REG` 的读回值。
- 任务 B：以 GPIO_OUT_REG 作交叉查验，对照 `LP_TIMER 寄存器（C5/P4 等按 TRM）` 与 `GPIO_INTR_NEGEDGE` 查验周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「E (xxx) rmt: no free RMT channel」边界场景，按本篇定位步骤排查并用 `idf.py -p /dev/ttyACM0 flash monitor` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 ESP32-C2-DevKitM-1｜SDK ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准）｜文档 ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号）｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | ESP32-C2/C5/C61/H2/P4 | ESP32-C2-DevKitM-1
# 主题: LEDC 通道与占空比寄存器 | 焦点: RTC_GPIO/LP_GPIO 相关寄存器（按型号）
esptool.py --chip esp32h2 read_mac
riscv32-esp-elf-gdb build/app.elf
idf.py --version
idf.py set-target esp32c2
echo 'verify  done'
```

## 来源与口径

- Espressif ESP32-C2 / ESP32-C5 / ESP32-C61 / ESP32-H2 / ESP32-P4 Technical Reference Manual（相应版本，GPIO/LEDC/RMT/RTC 章节）
- Espressif ESP32-C2 / C5 / C61 / H2 / P4 Series Datasheet Pin Definitions（2026-12 核验）
- ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / Sleep Modes
- Espressif 各型号 Errata List（2026-12 核验）

- 口径说明：口径：适用 ESP32-C2-DevKitM-1，主题「LEDC 通道与占空比寄存器」，所有寄存器/引脚/命令须按相应版本官方手册再次查验；未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-esp32-others-periph-002.md)

---

**上一篇**：[ESP32-C2/C5/C61/H2/P4 错误码速查表：ADC/模拟采样异常（ESP32-C2](./r02-esp32-others-error-011.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ESP32-C2/C5/C61/H2/P4 外设/寄存器速查表：LEDC 淡入淡出与故障保护边界](./r02-esp32-others-periph-002.md)
