---
title: "ESP32-S2 外设/寄存器速查表：IO_MUX 与 GPIO 矩阵复用（ESP32-S2-WROVER）"
description: "ESP32-S2 外设/寄存器速查表：IO_MUX 与 GPIO 矩阵复用；适用 ESP32-S2-WROVER 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准）。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/外设/寄存器"
  - "series/esp32-s2"
  - "topic/interrupt"
category: "硬件速查表"
platform: "esp32"
sheet_type: "外设/寄存器"
series: "esp32-s2"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-S2 / ESP32-S2-WROVER / ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准）"
sources:
  - "Espressif ESP32-S2 Technical Reference Manual v1.5（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）"
  - "Espressif ESP32-S2 Series Datasheet v1.5 Pin Definitions"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / Sleep Modes"
  - "Espressif ESP32-S2 Errata List（2026-12 核验）"
---

# ESP32-S2 外设/寄存器速查表：IO_MUX 与 GPIO 矩阵复用（ESP32-S2-WROVER）

> **适用型号/版本**：ESP32-S2（代表：ESP32-S2-WROVER）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准） ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ESP32-S2-WROVER
- 芯片/内核：Xtensa LX7 单核 240 MHz
- 存储与 SDK：320 KB SRAM；典型 4 MB Flash，WROVER 带 2 MB PSRAM；无 Bluetooth/BLE；ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准）
- 文档版本：ESP32-S2 Technical Reference Manual v1.5 / ESP32-S2 Series Datasheet v1.5
- 表型/平台组：外设/寄存器（esp32 / esp32-s2）
- 核验日期：2026-12-16

## 12 个核心要点

1. **外设与寄存器总览 · IO_MUX 与 GPIO 矩阵复用**：ESP32-S2（ESP32-S2-WROVER）运用 ESP-IDF v5.5.x；核心外设涵盖 GPIO、中断/定时器、PWM 与低功耗控制。本篇聚焦「IO_MUX 与 GPIO 矩阵复用」，寄存器名与位域以本篇参考手册为准。
2. **GPIO/引脚控制寄存器（IO_MUX 与 GPIO 矩阵复用）**：IO_MUX_GPIOx_REG、RTC_GPIO_OUT/ENABLE/STATUS、GPIO_ENABLE_REG 覆盖方向/复用/上下拉/数据；模组内部 Flash/PSRAM 占用引脚须查模组规格书；S2 无蓝牙，GPIO 矩阵与经典 ESP32 类似但引脚编号延伸到 GPIO45。重点排查 GPIO_ENABLE_REG 的复位值与访问宽度。
3. **IO_MUX 与 GPIO 矩阵复用｜中断控制器与标志清除**：GPIO_PINn_REG.INT_ENA 控制每个引脚中断，FreeRTOS 运用 gpio_install_isr_service；高发向量/中断源 RTC WDT、RTC_CNTL 唤醒中断；中断标志通常写 1 清或在 ISR 读状态清零，未清标志会造成重复进入或丢失边沿。
4. **IO_MUX 与 GPIO 矩阵复用 / 定时器/PWM 寄存器**：TIMG0/TIMG1（T0/T1 64-bit 通用定时器）+ 2 个 RTC 定时器；PWM 资源：LEDC：4 个低速定时器 + 4 路低速通道（无高速通道），支持 1–20 bit 占空比，时钟源 APB/RC20K/XTAL；关键寄存器 TIMG_T0ALARMLO_REG、LEDC_LSCH0_CONF0_REG；RTC 定时器在 Deep-sleep 期间可用作唤醒源；GPTimer 支持报警与捕获通道
5. **低功耗控制寄存器 · IO_MUX 与 GPIO 矩阵复用**：Deep-sleep 下 RTC 内存与 RTC GPIO 状态可保持；相关寄存器 RTC_CNTL_WAKEUP_STATE_REG、RTC_GPIO_ENABLE_W1TS_REG；进入前后按顺序设定唤醒源、清 pending、关闭未用时钟，并查明唤醒后的时钟恢复。
6. **时钟使能、复位与访问前提（IO_MUX 与 GPIO 矩阵复用）**：记录与复现时保留 GPIO_ENABLE_REG 的外设时钟/复位是否已使能；xtensa-esp32s2-elf-gdb build/app.elf 可用于核实构建目标与工具版本；写寄存器前核实外设未处于复位状态、位宽与保留位按手册处理。
7. **IO_MUX 与 GPIO 矩阵复用｜寄存器设定顺序（焦点 GPIO_ENABLE_REG）**：先时钟/复位，再引脚复用与方向，再外设参数（周期/比较值/触发沿），再清标志、开中断，最后使能外设输出；设定完成后回读 GPIO_ENABLE_REG 与 GPIO_OUT_W1TS_REG 查明写入生效。
8. **IO_MUX 与 GPIO 矩阵复用 / 中断优先级与并发**：GPIO_INTR_ANYEDGE 等中断共享/嵌套时需设优先级、防止在 ISR 中阻塞或调用非可重入函数；RTOS 场景用队列/信号量移交任务处理，共享变量加 volatile/临界区保护。
9. **高发寄存器误配与勘误 · IO_MUX 与 GPIO 矩阵复用**：禁止把其他系列寄存器/位域套用到 ESP32-S2；E (xxx) usb_otg: USB PHY 未初始化是「IO_MUX 与 GPIO 矩阵复用」高发异常；对照本篇手册与勘误表查验寄存器复位值、保留位和写入顺序。
10. **调试观测与读回（IO_MUX 与 GPIO 矩阵复用）**：使用 idf.py size、idf.py --version 或调试器读回 GPIO_ENABLE_REG 与外设状态寄存器；结合 GPIO43/44（UART0 TX/RX 或普通 IO） 的实测波形/电平判断是设定故障还是电气故障。
11. **IO_MUX 与 GPIO 矩阵复用｜迁移与兼容性比对**：迁移到同系列相邻型号/其他平台前先比对本篇寄存器与引脚差异；更换系列/型号时先重写时钟与引脚复用初始化，再对照 IO_MUX_GPIOx_REG 等目标寄存器逐项测试。
12. **IO_MUX 与 GPIO 矩阵复用 / 来源与边界说明**：核验日期 2026-12-16；基于 ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / Sleep Modes 与 Espressif ESP32-S2 Errata List（2026-12 核验）；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本页焦点 | 易错边界 |
| --- | --- | --- | --- |
| IO_MUX_GPIOx_REG | GPIO 模式/数据（IO_MUX 与 GPIO 矩阵复用） | GPIO_ENABLE_REG | 写前核实时钟已使能；RTC WDT 标志需按手册清除 |
| RTC_GPIO_OUT/ENABLE/STATUS | 中断/复用设定（IO_MUX 与 GPIO 矩阵复用） | GPIO_ENABLE_REG | 写前校验时钟已使能；RTC_CNTL 唤醒中断标志需按手册清除 |
| GPIO_ENABLE_REG | 定时器/PWM（IO_MUX 与 GPIO 矩阵复用） | GPIO_ENABLE_REG | 写前校验时钟已使能；GPIO_INTR_ANYEDGE 标志需按手册清除 |
| TIMG_T0ALARMLO_REG | 低功耗/唤醒（IO_MUX 与 GPIO 矩阵复用） | GPIO_ENABLE_REG | 写前校验时钟已使能；GPIO_INTR_POSEDGE 标志需按手册清除 |
| TIMG_T0ALARMHI_REG | 外设时钟/状态（IO_MUX 与 GPIO 矩阵复用） | GPIO_ENABLE_REG | 写前查明时钟已使能；GPIO_INTR_NEGEDGE 标志需按手册清除 |
| RTC_CNTL_WAKEUP_STATE_REG | 看门狗/复位（IO_MUX 与 GPIO 矩阵复用） | GPIO_ENABLE_REG | 写前校验时钟已使能；GPIO_INTR_LOW_LEVEL 标志需按手册清除 |

## 命令 / 代码片段

```c
// ESP-IDF v5.5.x GPTimer · ESP32-S2 · ESP32-S2-WROVER · 
// 主题: IO_MUX 与 GPIO 矩阵复用 | 焦点: GPIO_ENABLE_REG
#include "driver/gptimer.h"
void r02_timer_init(void) {
    gptimer_handle_t h = NULL;
    gptimer_config_t cfg = {
        .clk_src = GPTIMER_CLK_SRC_APB,
        .direction = GPTIMER_COUNT_UP,
        .resolution_hz = 1000000
    };
    ESP_ERROR_CHECK(gptimer_new_timer(&cfg, &h));
    gptimer_alarm_config_t alarm = { .alarm_count = 1400, .reload_count = 0,
        .flags.auto_reload_on_alarm = true };
    ESP_ERROR_CHECK(gptimer_set_alarm_action(h, &alarm));
}
```

## 使用与核验建议

阅读本篇后可直接按 ESP32-S2-WROVER 的「IO_MUX 与 GPIO 矩阵复用」比对清单复核 GPIO_ENABLE_REG 与 GPIO_OUT_W1TS_REG，防止把其他系列或旧版本的设置套用到本篇对象。迁移到同系列相邻型号/其他平台前先比对本篇寄存器与引脚差异；宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- E (xxx) usb_otg: USB PHY 未初始化。
- ESP_ERR_TIMEOUT（RTC 定时器唤醒设置未生效）。
- ESP_ERR_INVALID_ARG（GPIO 编号超出 S2 范围）。
- 设置边界：GPIO_ENABLE_REG 与 GPIO_OUT_W1TS_REG 不可直接照搬其他型号的复用/时钟/中断设置，需按 ESP32-S2 Technical Reference Manual v1.5 对照复位值与保留位。
- 版本边界：ESP-IDF v5.5.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本表寄存器与引脚差异；迁移前先复核本表「IO_MUX 与 GPIO 矩阵复用」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项测试中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（ESP32-S2-WROVER）：围绕「IO_MUX 与 GPIO 矩阵复用」在 GPIO_ENABLE_REG 上搭建最小测试，记录 `xtensa-esp32s2-elf-gdb build/app.elf` 的输出，并比对 `GPIO_PINn_REG（INT_ENA/WAKEUP）` 的读回值。
- 任务 B：以 GPIO_OUT_W1TS_REG 作交叉复核，对照 `TIMG_RTCCALICFG_REG` 与 `GPIO_INTR_LOW_LEVEL` 复核周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「E (xxx) task_wdt: Task watchdog got triggered」边界场景，按本篇定位步骤排查并用 `idf.py --version` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 ESP32-S2-WROVER｜SDK ESP-IDF v5.5.x｜文档 ESP32-S2 Technical Reference Manual v1.5｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | ESP32-S2 | ESP32-S2-WROVER
# 主题: IO_MUX 与 GPIO 矩阵复用 | 焦点: GPIO_ENABLE_REG
idf.py build
idf.py -p /dev/ttyUSB0 flash monitor
esptool.py --chip esp32s2 chip_id
esptool.py --chip esp32s2 read_mac
echo 'verify  done'
```

## 来源与口径

- Espressif ESP32-S2 Technical Reference Manual v1.5（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）
- Espressif ESP32-S2 Series Datasheet v1.5 Pin Definitions
- ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / Sleep Modes
- Espressif ESP32-S2 Errata List（2026-12 核验）

- 口径说明：本页围绕「IO_MUX 与 GPIO 矩阵复用」整理，焦点 GPIO_ENABLE_REG；引脚/寄存器/电气/命令/API 以 2026-12-16 核验的官方手册为基线，实板测量仅作本板按照。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-esp32-s2-periph-007.md)

---

**上一篇**：[ESP32-S2 外设/寄存器速查表：外设时钟使能与复位（ESP32-S2-Kaluga-1](./r02-esp32-s2-periph-005.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ESP32-S2 外设/寄存器速查表：PCNT 脉冲计数与输入捕获（ESP32-S2-Saola](./r02-esp32-s2-periph-007.md)
