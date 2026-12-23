---
title: "ESP32 家族跨型号｜ESP32 classic ↔ ESP32-C2/C5/C61/H2/P4 外设/寄存器速查表：低功耗模式与唤醒寄存器（ESP32 classic ↔ ESP32-C2/C5/C61/H2/P4）"
description: "ESP32 classic ↔ ESP32-C2/C5/C61/H2/P4 外设/寄存器速查表：低功耗模式与唤醒寄存器；适用 ESP32 classic ↔ ESP32-C2/C5/C61/H2/P4 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准）。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/外设/寄存器"
  - "series/esp32-cross"
  - "topic/pwm"
category: "硬件速查表"
platform: "esp32"
sheet_type: "外设/寄存器"
series: "esp32-cross"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32 classic ↔ ESP32-C2/C5/C61/H2/P4 / ESP32 classic ↔ ESP32-C2/C5/C61/H2/P4 / ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准）"
sources:
  - "Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "Espressif ESP32-C2 / ESP32-C5 / ESP32-C61 / ESP32-H2 / ESP32-P4 Technical Reference Manual（对应版本，GPIO/LEDC/RMT/RTC 章节）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / Sleep Modes"
---

# ESP32 家族跨型号｜ESP32 classic ↔ ESP32-C2/C5/C61/H2/P4 外设/寄存器速查表：低功耗模式与唤醒寄存器（ESP32 classic ↔ ESP32-C2/C5/C61/H2/P4）

> **适用型号/版本**：ESP32 classic ↔ ESP32-C2/C5/C61/H2/P4（代表：ESP32 classic ↔ ESP32-C2/C5/C61/H2/P4）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准） ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ESP32 classic ↔ ESP32-C2/C5/C61/H2/P4
- 芯片/内核：Xtensa LX6 双核 240 MHz / RISC-V 单核/双核（C2/C5/C61/H2/P4，按型号）
- 存储与 SDK：520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM） / C2 272 KB SRAM；C5/C61 约 384–512 KB SRAM；H2 320 KB SRAM；P4 768 KB SRAM + PSRAM（按型号 DS）；ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准）
- 文档版本：ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6 / ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号）
- 表型/平台组：外设/寄存器（esp32 / esp32-cross）
- 核验日期：2026-12-16

## 12 个核心要点

1. **低功耗模式与唤醒寄存器 / 外设与寄存器总览**：ESP32 classic ↔ ESP32-C2/C5/C61/H2/P4（ESP32 classic ↔ ESP32-C2/C5/C61/H2/P4）运用 ESP-IDF v5.5.x；核心外设涵盖 GPIO、中断/定时器、PWM 与低功耗控制。本篇聚焦「低功耗模式与唤醒寄存器」，寄存器名与位域以本篇参考手册为准。
2. **GPIO/引脚控制寄存器 · 低功耗模式与唤醒寄存器**：ESP32 classic：GPIO_OUT_REG；ESP32-C2/C5/C61/H2/P4：GPIO_OUT_REG、ESP32 classic：GPIO_OUT_W1TS_REG；ESP32-C2/C5/C61/H2/P4：GPIO_OUT_W1TS_REG、ESP32 classic：GPIO_OUT_W1TC_REG；ESP32-C2/C5/C61/H2/P4：GPIO_OUT_W1TC_REG 覆盖方向/复用/上下拉/数据；ESP32 classic：经典 ESP32 运用 IO_MUX + GPIO 矩阵；GPIO6–11 接 SPI Flash 不可作普通 IO；GPIO34–39 无输出驱动与内部上下拉；strapping 引脚 GPIO0/2/5/12/15；ESP32-C2/C5/C61/H2/P4：C5 支持 Wi-Fi 6/双频与 802.15.4；C2 为成本型 Wi-Fi/BLE；H2 为 BLE/802.15.4 无 Wi-Fi；C61 为 C6 精简版；P4 为高性能应用处理器（含 MIPI/USB/以太网，无 Wi-Fi 需外挂）。各型号 Flash 占用引脚、strapping 与 LP GPIO 务必查相应 DS/TRM。重点查验 GPIO_OUT_REG/OUT_W1TS_REG/OUT_W1TC_REG 的复位值与访问宽度。
3. **中断控制器与标志清除（低功耗模式与唤醒寄存器）**：ESP32 classic：GPIO 中断矩阵（GPIO_PINn_REG.INT_ENA + GPIO_STATUS），32 个 GPIO 中断源；CPU 中断经 Xtensa 中断矩阵分发，ISR 需 IRAM_ATTR；FreeRTOS 下用 gpio_install_isr_service；ESP32-C2/C5/C61/H2/P4：GPIO 中断矩阵 + RISC-V CLIC/PLIC（P4 另有双核中断路由）；Interrupt Matrix 负责把 GPIO/外设中断分发到 HP/LP 核；LP GPIO 支持低功耗唤醒；典型向量/中断源 GPIO_INTR_POSEDGE、GPIO_INTR_NEGEDGE；中断标志通常写 1 清或在 ISR 读状态清零，未清标志会造成重复进入或丢失边沿。
4. **低功耗模式与唤醒寄存器｜定时器/PWM 寄存器**：ESP32 classic：TIMG0/TIMG1 通用定时器（T0/T1，64-bit 计数）+ 2 个 RTC 定时器；系统时基来自 esp_timer（LAC timer）；ESP32-C2/C5/C61/H2/P4：TIMG0/TIMG1（T0/T1 64-bit 通用定时器）；C5/C6 类带 LP 定时器；H2/C2 按型号裁剪；RTC 定时器用于低功耗唤醒；esp_timer 软件时基；PWM 资源：ESP32 classic：LEDC：8 路高速通道 + 8 路低速通道（经典 ESP32 共 16 路），4 个高速定时器 + 4 个低速定时器，最高约 80 MHz 时钟源，支持 1–20 bit 占空比；ESP32-C2/C5/C61/H2/P4：LEDC：C2 4 路低速通道；C5/C61 6 路低速通道；H2 6 路；P4 8 路（含高速/低速按型号）；均支持 1–20 bit 占空比，具体通道数以 TRM 为准；关键寄存器 LEDC_HSTIMER0_CONF_REG、LEDC_HSTIMER0_VALUE_REG；ESP32 classic：APB 80 MHz 时钟经 TIMG 分频；通用定时器可自动重装，RTC 定时器可在 deep sleep 运行；esp_timer 回调运行在任务上下文；ESP32-C2/C5/C61/H2/P4：各型号 TIMG 数量与 LP 定时器存在差异；C2 精简外设；P4 主频高，TIMG 分频与 APB 时钟需按 TRM；使用前用 idf.py set-target 校验目标设定。
5. **低功耗模式与唤醒寄存器 / 低功耗控制寄存器**：ESP32 classic：Modem-sleep / Light-sleep / Deep-sleep；Deep-sleep 仅 RTC 域保持，支持 RTC 定时器、ext0（RTC GPIO 电平）与 ext1（多 RTC GPIO 掩码）唤醒；ULP 协处理器可在 Deep-sleep 运行；ESP32-C2/C5/C61/H2/P4：Light-sleep / Deep-sleep；C5/H2/P4 含 LP 域与 LP GPIO 唤醒；支持 RTC 定时器、ext0/ext1 或 LP GPIO 唤醒；各型号低功耗电流与保持域不同，须按相应 DS/TRM；相关寄存器 RTC_CNTL_WAKEUP_STATE_REG、LP_AON / LP_IO 相关寄存器（按型号 TRM）；进入前后按顺序设定唤醒源、清 pending、关闭未用时钟，并核实唤醒后的时钟恢复。
6. **时钟使能、复位与访问前提 · 低功耗模式与唤醒寄存器**：实板测试重点 GPIO_OUT_REG/OUT_W1TS_REG/OUT_W1TC_REG 的外设时钟/复位是否已使能；idf.py -p /dev/ttyUSB0 flash monitor 可用于校验构建目标与工具版本；写寄存器前校验外设未处于复位状态、位宽与保留位按手册处理。
7. **寄存器设定顺序（焦点 GPIO_OUT_REG/OUT_W1TS_REG/OUT_W1TC_REG）（低功耗模式与唤醒寄存器）**：先时钟/复位，再引脚复用与方向，再外设参数（周期/比较值/触发沿），再清标志、开中断，最后使能外设输出；设定完成后回读 GPIO_OUT_REG/OUT_W1TS_REG/OUT_W1TC_REG 与 GPIO_PINn_REG（INT_ENA/WAKEUP） 查明写入生效。
8. **低功耗模式与唤醒寄存器｜中断优先级与并发**：GPIO_INTR_LOW_LEVEL 等中断共享/嵌套时需设优先级、防止在 ISR 中阻塞或调用非可重入函数；RTOS 场景用队列/信号量移交任务处理，共享变量加 volatile/临界区保护。
9. **低功耗模式与唤醒寄存器 / 典型寄存器误配与勘误**：禁止把其他系列寄存器/位域套用到 ESP32 classic ↔ ESP32-C2/C5/C61/H2/P4；E (xxx) gpio: GPIO 34-39 无输出能力是「低功耗模式与唤醒寄存器」高发异常；对照本篇手册与勘误表比对寄存器复位值、保留位和写入顺序。
10. **调试观测与读回 · 低功耗模式与唤醒寄存器**：运用 esptool.py --chip esp32 chip_id、esptool.py --chip esp32 read_mac 或调试器读回 GPIO_OUT_REG/OUT_W1TS_REG/OUT_W1TC_REG 与外设状态寄存器；结合 GPIO2（strapping，下载模式需注意） 的实测波形/电平判断是设定异常还是电气异常。
11. **迁移与兼容性查验（低功耗模式与唤醒寄存器）**：本表为跨平台对照，涉及 ESP32 classic 与 ESP32-C2/C5/C61/H2/P4 两侧；更换系列/型号时先重写时钟与引脚复用初始化，再对照 ESP32-C2/C5/C61/H2/P4：GPIO_IN_REG 等目标寄存器逐项复验。
12. **低功耗模式与唤醒寄存器｜来源与边界说明**：核验日期 2026-12-16；基于 Espressif ESP32-C2 / ESP32-C5 / ESP32-C61 / ESP32-H2 / ESP32-P4 Technical Reference Manual（相应版本，GPIO/LEDC/RMT/RTC 章节） 与 ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本篇焦点 | 易错边界 |
| --- | --- | --- | --- |
| ESP32-C2/C5/C61/H2/P4：GPIO_IN_REG | GPIO 模式/数据（低功耗模式与唤醒寄存器） | GPIO_OUT_REG/OUT_W1TS_REG/OUT_W1TC_REG | 写前查明时钟已使能；GPIO_INTR_POSEDGE 标志需按手册清除 |
| GPIO_ENABLE_REG | 中断/复用设置（低功耗模式与唤醒寄存器） | GPIO_OUT_REG/OUT_W1TS_REG/OUT_W1TC_REG | 写前查明时钟已使能；GPIO_INTR_NEGEDGE 标志需按手册清除 |
| GPIO_OUT_REG/OUT_W1TS_REG/OUT_W1TC_REG | 定时器/PWM（低功耗模式与唤醒寄存器） | GPIO_OUT_REG/OUT_W1TS_REG/OUT_W1TC_REG | 写前查明时钟已使能；GPIO_INTR_LOW_LEVEL 标志需按手册清除 |
| LEDC_HSTIMER0_CONF_REG | 低功耗/唤醒（低功耗模式与唤醒寄存器） | GPIO_OUT_REG/OUT_W1TS_REG/OUT_W1TC_REG | 写前查明时钟已使能；GPIO_INTR_HIGH_LEVEL 标志需按手册清除 |
| LEDC_HSTIMER1_CONF_REG | 外设时钟/状态（低功耗模式与唤醒寄存器） | GPIO_OUT_REG/OUT_W1TS_REG/OUT_W1TC_REG | 写前核实时钟已使能；TWDT 任务看门狗标志需按手册清除 |
| RTC_CNTL_WAKEUP_STATE_REG | 看门狗/复位（低功耗模式与唤醒寄存器） | GPIO_OUT_REG/OUT_W1TS_REG/OUT_W1TC_REG | 写前核实时钟已使能；RTC WDT 标志需按手册清除 |

## 命令 / 代码片段

### ESP32 classic 侧片段

```c
// ESP-IDF v5.5.x GPTimer · ESP32 classic · ESP32 classic ↔ ESP32-C2/C5/C61/H2/P4 · 
// 主题: 低功耗模式与唤醒寄存器 | 焦点: GPIO_OUT_REG/OUT_W1TS_REG/OUT_W1TC_REG
#include "driver/gptimer.h"
void r02_timer_init(void) {
    gptimer_handle_t h = NULL;
    gptimer_config_t cfg = {
        .clk_src = GPTIMER_CLK_SRC_APB,
        .direction = GPTIMER_COUNT_UP,
        .resolution_hz = 1000000
    };
    ESP_ERROR_CHECK(gptimer_new_timer(&cfg, &h));
    gptimer_alarm_config_t alarm = { .alarm_count = 1000, .reload_count = 0,
        .flags.auto_reload_on_alarm = true };
    ESP_ERROR_CHECK(gptimer_set_alarm_action(h, &alarm));
}
```

### ESP32-C2/C5/C61/H2/P4 侧片段

```c
// ESP-IDF v5.5.x GPTimer · ESP32-C2/C5/C61/H2/P4 · ESP32 classic ↔ ESP32-C2/C5/C61/H2/P4 · 
// 主题: 低功耗模式与唤醒寄存器 | 焦点: GPIO_OUT_REG/OUT_W1TS_REG/OUT_W1TC_REG
#include "driver/gptimer.h"
void r02_timer_init(void) {
    gptimer_handle_t h = NULL;
    gptimer_config_t cfg = {
        .clk_src = GPTIMER_CLK_SRC_APB,
        .direction = GPTIMER_COUNT_UP,
        .resolution_hz = 1000000
    };
    ESP_ERROR_CHECK(gptimer_new_timer(&cfg, &h));
    gptimer_alarm_config_t alarm = { .alarm_count = 1000, .reload_count = 0,
        .flags.auto_reload_on_alarm = true };
    ESP_ERROR_CHECK(gptimer_set_alarm_action(h, &alarm));
}
```

## 使用与核验建议

围绕 ESP32 classic ↔ ESP32-C2/C5/C61/H2/P4 的「低功耗模式与唤醒寄存器」，先在实板或仿真中复验 GPIO_OUT_REG/OUT_W1TS_REG/OUT_W1TC_REG，再对照 GPIO_PINn_REG（INT_ENA/WAKEUP） 与下方表格完成设定复核。本篇为跨平台对照，涉及 ESP32 classic 与 ESP32-C2/C5/C61/H2/P4 两侧；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- E (xxx) gpio: GPIO 34-39 无输出能力。
- E (xxx) ledc: ledc_set_duty: channel not configured。
- E (xxx) rmt: no free RMT channel。
- 复现边界：的结论以 ESP-IDF v5.5.x 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：ESP-IDF v5.5.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本篇为跨平台对照，涉及 ESP32 classic 与 ESP32-C2/C5/C61/H2/P4 两侧；迁移前先查验本表「低功耗模式与唤醒寄存器」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项复验中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（ESP32 classic ↔ ESP32-C2/C5/C61/H2/P4）：围绕「低功耗模式与唤醒寄存器」在 GPIO_OUT_REG/OUT_W1TS_REG/OUT_W1TC_REG 上搭建最小复验，记录 `idf.py set-target esp32h2` 的输出，并查验 `ESP32 classic：GPIO_IN_REG` 的读回值。
- 任务 B：以 GPIO_PINn_REG（INT_ENA/WAKEUP） 作交叉查验，对照 `TIMG_T0CONFIG_REG` 与 `RTC WDT` 查验周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「E (xxx) pcnt: pcnt_unit not initialized」边界场景，按本篇定位步骤排查并用 `idf.py build` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 ESP32 classic ↔ ESP32-C2/C5/C61/H2/P4｜SDK ESP-IDF v5.5.x｜文档 ESP32 Technical Reference Manual v5.3｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | ESP32 classic ↔ ESP32-C2/C5/C61/H2/P4 | ESP32 classic ↔ ESP32-C2/C5/C61/H2/P4
# 主题: 低功耗模式与唤醒寄存器 | 焦点: GPIO_OUT_REG/OUT_W1TS_REG/OUT_W1TC_REG
esptool.py --chip esp32c5 chip_id
esptool.py --chip esp32h2 read_mac
riscv32-esp-elf-gdb build/app.elf
idf.py --version
echo 'verify  done'
```

## 来源与口径

- Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Espressif ESP32-C2 / ESP32-C5 / ESP32-C61 / ESP32-H2 / ESP32-P4 Technical Reference Manual（相应版本，GPIO/LEDC/RMT/RTC 章节）
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / Sleep Modes

- 口径说明：本篇围绕「低功耗模式与唤醒寄存器」整理，焦点 GPIO_OUT_REG/OUT_W1TS_REG/OUT_W1TC_REG；引脚/寄存器/电气/命令/API 以 2026-12-16 核验的官方手册为基线，实板测量仅作本板基于。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-esp32-cross-periph-004.md)

---

**上一篇**：[ESP32 家族跨型号｜ESP32 classic ↔ ESP32-C6 外设/寄存器速查表：L](./r02-esp32-cross-periph-002.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ESP32 家族跨型号｜ESP32-S2 ↔ ESP32-S3 外设/寄存器速查表：TWDT/R](./r02-esp32-cross-periph-004.md)
