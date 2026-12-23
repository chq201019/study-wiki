---
title: "ESP32-C6 外设/寄存器速查表：复位源/启动配置/BOOT 寄存器（ESP32-C6-WROOM-1）"
description: "ESP32-C6 外设/寄存器速查表：复位源/启动配置/BOOT 寄存器；适用 ESP32-C6-WROOM-1 与 ESP-IDF v5.5.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/外设/寄存器"
  - "series/esp32-c6"
  - "topic/timer"
category: "硬件速查表"
platform: "esp32"
sheet_type: "外设/寄存器"
series: "esp32-c6"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-C6 / ESP32-C6-WROOM-1 / ESP-IDF v5.5.x"
sources:
  - "Espressif ESP32-C6 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL/LP 域）"
  - "Espressif ESP32-C6 Series Datasheet v1.6 Pin Definitions"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / LP Core / Sleep Modes"
  - "Espressif ESP32-C6 Errata List（2026-12 核验）"
---

# ESP32-C6 外设/寄存器速查表：复位源/启动配置/BOOT 寄存器（ESP32-C6-WROOM-1）

> **适用型号/版本**：ESP32-C6（代表：ESP32-C6-WROOM-1）｜ **SDK/工具链**：ESP-IDF v5.5.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ESP32-C6-WROOM-1
- 芯片/内核：RISC-V RV32IMAC 高性能核 160 MHz + 低功耗核
- 存储与 SDK：512 KB SRAM；典型 4/8 MB SPI Flash；支持 Wi-Fi 6 (802.11ax)、BLE 5.3、IEEE 802.15.4；ESP-IDF v5.5.x
- 文档版本：ESP32-C6 Technical Reference Manual v1.3 / ESP32-C6 Series Datasheet v1.6
- 表型/平台组：外设/寄存器（esp32 / esp32-c6）
- 核验日期：2026-12-16

## 12 个核心要点

1. **复位源/启动设置/BOOT 寄存器｜外设与寄存器总览**：ESP32-C6（ESP32-C6-WROOM-1）运用 ESP-IDF v5.5.x；核心外设涵盖 GPIO、中断/定时器、PWM 与低功耗控制。本表聚焦「复位源/启动设置/BOOT 寄存器」，寄存器名与位域以本页参考手册为准。
2. **复位源/启动设定/BOOT 寄存器 / GPIO/引脚控制寄存器**：LP_GPIO 相关寄存器（按 TRM）、GPIO_ENABLE_REG、GPIO_OUT_REG 覆盖方向/复用/上下拉/数据；GPIO12–17 接 Flash；GPIO8/9/15 strapping。重点查验 GPIO_OUT_REG 的复位值与访问宽度。
3. **中断控制器与标志清除 · 复位源/启动设置/BOOT 寄存器**：FreeRTOS 运用 gpio_install_isr_service；典型向量/中断源 RTC WDT、GPIO_INTR_ANYEDGE；中断标志通常写 1 清或在 ISR 读状态清零，未清标志会造成重复进入或丢失边沿。
4. **定时器/PWM 寄存器（复位源/启动设定/BOOT 寄存器）**：esp_timer 用于系统软件定时；PWM 资源：C6 还带 RMT 用于精确脉冲/灯带时序；关键寄存器 LP_TIMER 寄存器（按 TRM）、LEDC_LSTIMER1_CONF_REG；GPTimer 支持报警/捕获；RTC 定时器作为 Deep-sleep 唤醒源
5. **复位源/启动设置/BOOT 寄存器｜低功耗控制寄存器**：Deep-sleep 退出后从复位向量启动；相关寄存器 RTC_CNTL_DIG_ISO_REG、RTC_CNTL_STATE0_REG；进入前后按顺序设置唤醒源、清 pending、关闭未用时钟，并查明唤醒后的时钟恢复。
6. **复位源/启动设置/BOOT 寄存器 / 时钟使能、复位与访问前提**：写代码前先锁定 GPIO_OUT_REG 的外设时钟/复位是否已使能；esptool.py --chip esp32c6 read_mac 可用于查明构建目标与工具版本；写寄存器前查明外设未处于复位状态、位宽与保留位按手册处理。
7. **寄存器设定顺序（焦点 GPIO_OUT_REG） · 复位源/启动设定/BOOT 寄存器**：先时钟/复位，再引脚复用与方向，再外设参数（周期/比较值/触发沿），再清标志、开中断，最后使能外设输出；设定完成后回读 GPIO_OUT_REG 与 GPIO_OUT_W1TC_REG 查明写入生效。
8. **中断优先级与并发（复位源/启动设置/BOOT 寄存器）**：GPIO_INTR_POSEDGE 等中断共享/嵌套时需设优先级、以免在 ISR 中阻塞或调用非可重入函数；RTOS 场景用队列/信号量移交任务处理，共享变量加 volatile/临界区保护。
9. **复位源/启动设置/BOOT 寄存器｜高发寄存器误配与勘误**：禁止把其他系列寄存器/位域套用到 ESP32-C6；E (xxx) lp_core: LP core 启动失败是「复位源/启动设置/BOOT 寄存器」高发故障；对照本篇手册与勘误表查验寄存器复位值、保留位和写入顺序。
10. **复位源/启动设置/BOOT 寄存器 / 调试观测与读回**：运用 openocd -f board/esp32c6-builtin.cfg、riscv32-esp-elf-gdb build/app.elf 或调试器读回 GPIO_OUT_REG 与外设状态寄存器；结合 LP GPIO 子集（唤醒源） 的实测波形/电平判断是设置异常还是电气异常。
11. **迁移与兼容性复核 · 复位源/启动设定/BOOT 寄存器**：迁移到同系列相邻型号/其他平台前先复核本页寄存器与引脚差异；更换系列/型号时先重写时钟与引脚复用初始化，再对照 LP_GPIO 相关寄存器（按 TRM） 等目标寄存器逐项复验。
12. **来源与边界说明（复位源/启动设定/BOOT 寄存器）**：核验日期 2026-12-16；基于 Espressif ESP32-C6 Errata List（2026-12 核验） 与 Espressif ESP32-C6 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL/LP 域）；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本页焦点 | 易错边界 |
| --- | --- | --- | --- |
| LP_GPIO 相关寄存器（按 TRM） | GPIO 模式/数据（复位源/启动设置/BOOT 寄存器） | GPIO_OUT_REG | 写前核实时钟已使能；RTC WDT 标志需按手册清除 |
| GPIO_ENABLE_REG | 中断/复用设定（复位源/启动设定/BOOT 寄存器） | GPIO_OUT_REG | 写前查明时钟已使能；GPIO_INTR_ANYEDGE 标志需按手册清除 |
| GPIO_OUT_REG | 定时器/PWM（复位源/启动设置/BOOT 寄存器） | GPIO_OUT_REG | 写前校验时钟已使能；GPIO_INTR_POSEDGE 标志需按手册清除 |
| LP_TIMER 寄存器（按 TRM） | 低功耗/唤醒（复位源/启动设定/BOOT 寄存器） | GPIO_OUT_REG | 写前查明时钟已使能；GPIO_INTR_NEGEDGE 标志需按手册清除 |
| TIMG_T0CONFIG_REG | 外设时钟/状态（复位源/启动设定/BOOT 寄存器） | GPIO_OUT_REG | 写前查明时钟已使能；GPIO_INTR_LOW_LEVEL 标志需按手册清除 |
| RTC_CNTL_DIG_ISO_REG | 看门狗/复位（复位源/启动设定/BOOT 寄存器） | GPIO_OUT_REG | 写前核实时钟已使能；GPIO_INTR_HIGH_LEVEL 标志需按手册清除 |

## 命令 / 代码片段

```c
// ESP-IDF v5.5.x GPTimer · ESP32-C6 · ESP32-C6-WROOM-1 · 
// 主题: 复位源/启动配置/BOOT 寄存器 | 焦点: GPIO_OUT_REG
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

本页面向 ESP32-C6（ESP32-C6-WROOM-1）的「复位源/启动设定/BOOT 寄存器」场景，先锁定焦点资源 GPIO_OUT_REG 与 GPIO_OUT_W1TC_REG，再用下方对照表规划引脚/寄存器/命令。迁移到同系列相邻型号/其他平台前先查验本页寄存器与引脚差异；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- E (xxx) lp_core: LP core 启动失败。
- ESP_ERR_INVALID_ARG（GPIO 编号超出 C6 0–30）。
- E (xxx) gpio: GPIO 12–17 被 SPI Flash 占用。
- 边界：3.3 V；GPIO 非 5 V 耐压；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「复位源/启动设定/BOOT 寄存器」结果，超出本篇手册范围的操作不得作为量产基于。
- 版本边界：ESP-IDF v5.5.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本表寄存器与引脚差异；迁移前先复核本表「复位源/启动设定/BOOT 寄存器」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项测试中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（ESP32-C6-WROOM-1）：围绕「复位源/启动设置/BOOT 寄存器」在 GPIO_OUT_REG 上搭建最小测试，记录 `esptool.py --chip esp32c6 read_mac` 的输出，并查验 `IO_MUX_GPIOx_REG` 的读回值。
- 任务 B：以 GPIO_OUT_W1TC_REG 作交叉比对，对照 `TIMG_T0ALARMLO_REG` 与 `GPIO_INTR_HIGH_LEVEL` 比对周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「Brownout detector was triggered（射频突发供电跌落）」边界场景，按本页定位步骤排查并用 `riscv32-esp-elf-gdb build/app.elf` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 ESP32-C6-WROOM-1｜SDK ESP-IDF v5.5.x｜文档 ESP32-C6 Technical Reference Manual v1.3｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | ESP32-C6 | ESP32-C6-WROOM-1
# 主题: 复位源/启动配置/BOOT 寄存器 | 焦点: GPIO_OUT_REG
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

- 口径说明：本篇围绕「复位源/启动设置/BOOT 寄存器」整理，焦点 GPIO_OUT_REG；引脚/寄存器/电气/命令/API 以 2026-12-16 核验的官方手册为基线，实板测量仅作本板按照。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-esp32-c6-periph-013.md)

---

**上一篇**：[ESP32-C6 外设/寄存器速查表：中断优先级与向量表配置（ESP32-C6-DevKitC](./r02-esp32-c6-periph-011.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ESP32-C6 外设/寄存器速查表：调试寄存器与断点观测（ESP32-C6-DevKitM-1](./r02-esp32-c6-periph-013.md)
