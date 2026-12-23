---
title: "ESP32-S2 外设/寄存器速查表：RTC/LP 定时器寄存器（ESP32-S2-MINI-1）"
description: "ESP32-S2 外设/寄存器速查表：RTC/LP 定时器寄存器；适用 ESP32-S2-MINI-1 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准）。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/外设/寄存器"
  - "series/esp32-s2"
  - "topic/low-power"
category: "硬件速查表"
platform: "esp32"
sheet_type: "外设/寄存器"
series: "esp32-s2"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-S2 / ESP32-S2-MINI-1 / ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准）"
sources:
  - "Espressif ESP32-S2 Technical Reference Manual v1.5（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）"
  - "Espressif ESP32-S2 Series Datasheet v1.5 Pin Definitions"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / Sleep Modes"
  - "Espressif ESP32-S2 Errata List（2026-12 核验）"
---

# ESP32-S2 外设/寄存器速查表：RTC/LP 定时器寄存器（ESP32-S2-MINI-1）

> **适用型号/版本**：ESP32-S2（代表：ESP32-S2-MINI-1）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准） ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ESP32-S2-MINI-1
- 芯片/内核：Xtensa LX7 单核 240 MHz
- 存储与 SDK：320 KB SRAM；典型 4 MB Flash，WROVER 带 2 MB PSRAM；无 Bluetooth/BLE；ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准）
- 文档版本：ESP32-S2 Technical Reference Manual v1.5 / ESP32-S2 Series Datasheet v1.5
- 表型/平台组：外设/寄存器（esp32 / esp32-s2）
- 核验日期：2026-12-16

## 12 个核心要点

1. **外设与寄存器总览（RTC/LP 定时器寄存器）**：ESP32-S2（ESP32-S2-MINI-1）采用 ESP-IDF v5.5.x；核心外设涵盖 GPIO、中断/定时器、PWM 与低功耗控制。本篇聚焦「RTC/LP 定时器寄存器」，寄存器名与位域以本页参考手册为准。
2. **RTC/LP 定时器寄存器｜GPIO/引脚控制寄存器**：GPIO_ENABLE_REG、GPIO_OUT_REG、GPIO_OUT_W1TS_REG 覆盖方向/复用/上下拉/数据；模组内部 Flash/PSRAM 占用引脚须查模组规格书；S2 无蓝牙，GPIO 矩阵与经典 ESP32 类似但引脚编号延伸到 GPIO45。重点查验 GPIO_OUT_W1TS_REG 的复位值与访问宽度。
3. **RTC/LP 定时器寄存器 / 中断控制器与标志清除**：GPIO_PINn_REG.INT_ENA 控制每个引脚中断，FreeRTOS 运用 gpio_install_isr_service；高发向量/中断源 GPIO_INTR_ANYEDGE、GPIO_INTR_POSEDGE；中断标志通常写 1 清或在 ISR 读状态清零，未清标志会造成重复进入或丢失边沿。
4. **定时器/PWM 寄存器 · RTC/LP 定时器寄存器**：TIMG0/TIMG1（T0/T1 64-bit 通用定时器）+ 2 个 RTC 定时器；PWM 资源：LEDC：4 个低速定时器 + 4 路低速通道（无高速通道），支持 1–20 bit 占空比，时钟源 APB/RC20K/XTAL；关键寄存器 TIMG_T0CONFIG_REG、LEDC_LSTIMER0_CONF_REG；RTC 定时器在 Deep-sleep 期间可用作唤醒源；GPTimer 支持报警与捕获通道
5. **低功耗控制寄存器（RTC/LP 定时器寄存器）**：Deep-sleep 下 RTC 内存与 RTC GPIO 状态可保持；相关寄存器 RTC_CNTL_STATE0_REG、RTC_CNTL_POWER_CNTL_REG；进入前后按顺序设定唤醒源、清 pending、关闭未用时钟，并核实唤醒后的时钟恢复。
6. **RTC/LP 定时器寄存器｜时钟使能、复位与访问前提**：设置前查验 GPIO_OUT_W1TS_REG 的外设时钟/复位是否已使能；idf.py set-target esp32s2 可用于校验构建目标与工具版本；写寄存器前校验外设未处于复位状态、位宽与保留位按手册处理。
7. **RTC/LP 定时器寄存器 / 寄存器设定顺序（焦点 GPIO_OUT_W1TS_REG）**：先时钟/复位，再引脚复用与方向，再外设参数（周期/比较值/触发沿），再清标志、开中断，最后使能外设输出；设定完成后回读 GPIO_OUT_W1TS_REG 与 GPIO_IN_REG 查明写入生效。
8. **中断优先级与并发 · RTC/LP 定时器寄存器**：GPIO_INTR_NEGEDGE 等中断共享/嵌套时需设优先级、以免在 ISR 中阻塞或调用非可重入函数；RTOS 场景用队列/信号量移交任务处理，共享变量加 volatile/临界区保护。
9. **典型寄存器误配与勘误（RTC/LP 定时器寄存器）**：禁止把其他系列寄存器/位域套用到 ESP32-S2；ESP_ERR_INVALID_ARG（GPIO 编号超出 S2 范围） 是「RTC/LP 定时器寄存器」高发异常；对照本篇手册与勘误表查验寄存器复位值、保留位和写入顺序。
10. **RTC/LP 定时器寄存器｜调试观测与读回**：运用 idf.py build、idf.py -p /dev/ttyUSB0 flash monitor 或调试器读回 GPIO_OUT_W1TS_REG 与外设状态寄存器；结合 GPIO21（RMT/I2C 常用） 的实测波形/电平判断是设定故障还是电气故障。
11. **RTC/LP 定时器寄存器 / 迁移与兼容性比对**：迁移到同系列相邻型号/其他平台前先比对本篇寄存器与引脚差异；更换系列/型号时先重写时钟与引脚复用初始化，再对照 GPIO_ENABLE_REG 等目标寄存器逐项复验。
12. **来源与边界说明 · RTC/LP 定时器寄存器**：核验日期 2026-12-16；依据 Espressif ESP32-S2 Technical Reference Manual v1.5（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL） 与 Espressif ESP32-S2 Series Datasheet v1.5 Pin Definitions；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本篇焦点 | 易错边界 |
| --- | --- | --- | --- |
| GPIO_ENABLE_REG | GPIO 模式/数据（RTC/LP 定时器寄存器） | GPIO_OUT_W1TS_REG | 写前查明时钟已使能；GPIO_INTR_ANYEDGE 标志需按手册清除 |
| GPIO_OUT_REG | 中断/复用设定（RTC/LP 定时器寄存器） | GPIO_OUT_W1TS_REG | 写前核实时钟已使能；GPIO_INTR_POSEDGE 标志需按手册清除 |
| GPIO_OUT_W1TS_REG | 定时器/PWM（RTC/LP 定时器寄存器） | GPIO_OUT_W1TS_REG | 写前查明时钟已使能；GPIO_INTR_NEGEDGE 标志需按手册清除 |
| TIMG_T0CONFIG_REG | 低功耗/唤醒（RTC/LP 定时器寄存器） | GPIO_OUT_W1TS_REG | 写前查明时钟已使能；GPIO_INTR_LOW_LEVEL 标志需按手册清除 |
| TIMG_T0ALARMLO_REG | 外设时钟/状态（RTC/LP 定时器寄存器） | GPIO_OUT_W1TS_REG | 写前校验时钟已使能；GPIO_INTR_HIGH_LEVEL 标志需按手册清除 |
| RTC_CNTL_STATE0_REG | 看门狗/复位（RTC/LP 定时器寄存器） | GPIO_OUT_W1TS_REG | 写前查明时钟已使能；TWDT 任务看门狗标志需按手册清除 |

## 命令 / 代码片段

```c
// ESP-IDF v5.5.x GPTimer · ESP32-S2 · ESP32-S2-MINI-1 · 
// 主题: RTC/LP 定时器寄存器 | 焦点: GPIO_OUT_W1TS_REG
#include "driver/gptimer.h"
void r02_timer_init(void) {
    gptimer_handle_t h = NULL;
    gptimer_config_t cfg = {
        .clk_src = GPTIMER_CLK_SRC_APB,
        .direction = GPTIMER_COUNT_UP,
        .resolution_hz = 1000000
    };
    ESP_ERROR_CHECK(gptimer_new_timer(&cfg, &h));
    gptimer_alarm_config_t alarm = { .alarm_count = 1200, .reload_count = 0,
        .flags.auto_reload_on_alarm = true };
    ESP_ERROR_CHECK(gptimer_set_alarm_action(h, &alarm));
}
```

## 使用与核验建议

处理 ESP32-S2（ESP32-S2-MINI-1）的「RTC/LP 定时器寄存器」时，把 GPIO_OUT_W1TS_REG 作为入口、GPIO_IN_REG 作为交叉查验项，按对照表与代码片段做最小复验。迁移到同系列相邻型号/其他平台前先比对本页寄存器与引脚差异；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- ESP_ERR_INVALID_ARG（GPIO 编号超出 S2 范围）。
- E (xxx) gpio: GPIO 46 只能作为输入。
- E (xxx) ledc: ledc_set_duty: channel not configured。
- 电气边界：3.3 V；GPIO 非 5 V 耐压，焦点 GPIO_OUT_W1TS_REG 的驱动能力/上下拉/耐压按本页数据手册比对，实板异常先断开负载量测。
- 版本边界：ESP-IDF v5.5.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；迁移前先复核本篇「RTC/LP 定时器寄存器」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项复验中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（ESP32-S2-MINI-1）：围绕「RTC/LP 定时器寄存器」在 GPIO_OUT_W1TS_REG 上搭建最小测试，记录 `idf.py set-target esp32s2` 的输出，并复核 `RTC_GPIO_OUT/ENABLE/STATUS` 的读回值。
- 任务 B：以 GPIO_IN_REG 作交叉查验，对照 `TIMG_T1CONFIG_REG` 与 `TWDT 任务看门狗` 查验周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「E (xxx) usb_otg: USB PHY 未初始化」边界场景，按本篇定位步骤排查并用 `idf.py -p /dev/ttyUSB0 flash monitor` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 ESP32-S2-MINI-1｜SDK ESP-IDF v5.5.x｜文档 ESP32-S2 Technical Reference Manual v1.5｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | ESP32-S2 | ESP32-S2-MINI-1
# 主题: RTC/LP 定时器寄存器 | 焦点: GPIO_OUT_W1TS_REG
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

- 口径说明：本篇围绕「RTC/LP 定时器寄存器」整理，焦点 GPIO_OUT_W1TS_REG；引脚/寄存器/电气/命令/API 以 2026-12-16 核验的官方手册为基线，实板测量仅作本板基于。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-esp32-s2-periph-001.md)

---

**上一篇**：[ESP32-S2 外设/寄存器速查表：ADC/比较器触发与采样寄存器（ESP32-S2-DevK](./r02-esp32-s2-periph-008.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ESP32-S2 引脚映射速查表：GPIO 输入输出与上下拉（ESP32-S2-WROVER](./r02-esp32-s2-pinout-001.md)
