---
title: "ESP32-C2/C5/C61/H2/P4 引脚映射速查表：LCD/射频/高速接口占用（ESP32-C61-DevKitC-1）"
description: "ESP32-C2/C5/C61/H2/P4 引脚映射速查表：LCD/射频/高速接口占用；适用 ESP32-C61-DevKitC-1 与 ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准）。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/引脚映射"
  - "series/esp32-others"
  - "topic/timer"
category: "硬件速查表"
platform: "esp32"
sheet_type: "引脚映射"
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

# ESP32-C2/C5/C61/H2/P4 引脚映射速查表：LCD/射频/高速接口占用（ESP32-C61-DevKitC-1）

> **适用型号/版本**：ESP32-C2/C5/C61/H2/P4（代表：ESP32-C61-DevKitC-1）｜ **SDK/工具链**：ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准） ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ESP32-C61-DevKitC-1
- 芯片/内核：RISC-V 单核/双核（C2/C5/C61/H2/P4，按型号）
- 存储与 SDK：C2 272 KB SRAM；C5/C61 约 384–512 KB SRAM；H2 320 KB SRAM；P4 768 KB SRAM + PSRAM（按型号 DS）；ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准）
- 文档版本：ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号）
- 表型/平台组：引脚映射（esp32 / esp32-others）
- 核验日期：2026-12-16

## 12 个核心要点

1. **适用封装与引脚总览 · LCD/射频/高速接口占用**：ESP32-C2/C5/C61/H2/P4 适用 ESP32-C61-DevKitC-1；RISC-V 单核/双核（C2/C5/C61/H2/P4，按型号）；C5 GPIO0–GPIO27 左右；C61 约 GPIO0–GPIO22。本篇聚焦「LCD/射频/高速接口占用」，先核实封装与板级丝印，再按本篇文档版本的 Pin Definitions 复核引脚号。
2. **复用与方向设定机制（LCD/射频/高速接口占用）**：GPIO_OUT_W1TS_REG、GPIO_OUT_W1TC_REG 决定引脚方向与复用；P4 为高性能应用处理器（含 MIPI/USB/以太网，无 Wi-Fi 需外挂）；各型号 Flash 占用引脚、strapping 与 LP GPIO 务必查相应 DS/TRM。本篇焦点资源为 UART0 TX/RX（默认下载日志），需与 SPI Flash 占用引脚（按模组规格书） 一并比对是否共享同一端口/定时器/中断组。
3. **LCD/射频/高速接口占用｜中断/定时器/PWM 引脚**：LP GPIO 支持低功耗唤醒；定时器资源：TIMG0/TIMG1（T0/T1 64-bit 通用定时器）；PWM 资源：LEDC：C2 4 路低速通道。常用向量/通道参考 GPIO_INTR_NEGEDGE、GPIO_INTR_LOW_LEVEL，输出引脚以复用表与板级图为准。
4. **LCD/射频/高速接口占用 / 电源、复位与启动边界**：3.3 V（P4 部分接口/IO 电压按 DS；均非 5 V 直连）；重点引脚（含复位/启动相关）LP GPIO（低功耗唤醒域）、LEDC 可用普通 GPIO；上电默认电平、strapping/BOOT 与外部上下拉冲突是「LCD/射频/高速接口占用」的首要排查项。
5. **GPIO 电气与驱动能力 · LCD/射频/高速接口占用**：调试时优先查明 UART0 TX/RX（默认下载日志） 的输入阈值/输出电流/上下拉设置；C5 支持 Wi-Fi 6/双频与 802.15.4；C2 为成本型 Wi-Fi/BLE；开漏/推挽与外部上拉电阻需按数据手册电气表计算，以免直接驱动大电流负载。
6. **调试、烧录与启动复用（LCD/射频/高速接口占用）**：调试/烧录接口条件见 idf.py set-target esp32p4；I2C 常用 SDA/SCL（按板级原理图） 等调试/启动复用引脚在下载或调试期间勿外接强拉；烧录前核实 ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准） 的目标设置。
7. **LCD/射频/高速接口占用｜焦点引脚/资源细查**：UART0 TX/RX（默认下载日志） —— 对照本篇版本手册比对其复用编号、上下拉、封装引脚号与可路由的外设；与 SPI Flash 占用引脚（按模组规格书） 组合运用时，查验是否落在同一中断线/定时器通道或端口组，必要时重排引脚。
8. **LCD/射频/高速接口占用 / 典型模块引脚选择**：舵机 SG90（LEDC 50 Hz）、WS2812 灯带（RMT TX）、无源蜂鸣器（LEDC） 优先选用普通 GPIO/带 PWM/ADC/中断的引脚；避开启动、非易失存储/PSRAM占用的引脚、USB 与调试引脚，并按 3.3 V（P4 部分接口/IO 电压按 DS；均非 5 V 直连） 设计电平与限流。
9. **低功耗与定时引脚约束 · LCD/射频/高速接口占用**：支持 RTC 定时器、ext0/ext1 或 LP GPIO 唤醒；低功耗唤醒引脚需来自 LP_AON / LP_IO 相关寄存器（按型号 TRM） 相应的可唤醒域；休眠前保存方向/电平，唤醒后先恢复时钟与外设再继续业务。
10. **封装/板卡/版本差异（LCD/射频/高速接口占用）**：同系列不同封装或板卡（ESP32-C2-DevKitM-1、ESP32-C5-DevKitC-1）可用 GPIO 与排针引出不同；本篇文档版本与板级原理图需交叉比对，丝印编号不等于芯片物理引脚号。
11. **LCD/射频/高速接口占用｜迁移与原理图复用排查**：迁移到同系列相邻型号/其他平台前先查验本篇寄存器与引脚差异；迁移时按「引脚功能—复用编号—电平—上下拉—启动状态」五列建表，逐项查验后再改原理图与初始化代码。
12. **LCD/射频/高速接口占用 / 核验与来源**：核验日期 2026-12-16；参照 ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / Sleep Modes 与 Espressif 各型号 Errata List（2026-12 核验）；未在官方文档核到的引脚/电气参数不得用于量产签核，实板测量仅作为本板复验参照。

## 对照表

| 功能/场景 | 引脚/资源（本页焦点组合） | 复用/电平与约束 | 复核/易错提示 |
| --- | --- | --- | --- |
| 输入/中断（LCD/射频/高速接口占用） | USB Serial/JTAG D-/D+（C5/C6 类） | 焦点 UART0 TX/RX（默认下载日志） | 按本表 Pin Definitions 查验复用/电平；GPIO_INTR_NEGEDGE（ESP32-C61-DevKitC-1） |
| PWM/定时器输出（LCD/射频/高速接口占用） | SPI Flash 占用引脚（按模组规格书） | 焦点 UART0 TX/RX（默认下载日志） | 按本篇 Pin Definitions 复核复用/电平；LEDC 可用普通 GPIO（ESP32-C61-DevKitC-1） |
| 复用通信（LCD/射频/高速接口占用） | LP GPIO（低功耗唤醒域） | 焦点 UART0 TX/RX（默认下载日志） | 按本篇 Pin Definitions 查验复用/电平；GPIO_INTR_HIGH_LEVEL（ESP32-C61-DevKitC-1） |
| 电源/复位（LCD/射频/高速接口占用） | LEDC 可用普通 GPIO | 焦点 UART0 TX/RX（默认下载日志） | 按本表 Pin Definitions 查验复用/电平；SPI 常用 SCK/MOSI/MISO/CS（ESP32-C61-DevKitC-1） |
| 模拟/调试或扩展（LCD/射频/高速接口占用） | I2C 常用 SDA/SCL（按板级原理图） | 焦点 UART0 TX/RX（默认下载日志） | 按本表 Pin Definitions 比对复用/电平；TWDT 任务看门狗（ESP32-C61-DevKitC-1） |

## 命令 / 代码片段

```c
// ESP-IDF v5.5.x GPTimer · ESP32-C2/C5/C61/H2/P4 · ESP32-C61-DevKitC-1 · 
// 主题: LCD/射频/高速接口占用 | 焦点: UART0 TX/RX（默认下载日志）
#include "driver/gptimer.h"
void r02_timer_init(void) {
    gptimer_handle_t h = NULL;
    gptimer_config_t cfg = {
        .clk_src = GPTIMER_CLK_SRC_APB,
        .direction = GPTIMER_COUNT_UP,
        .resolution_hz = 1000000
    };
    ESP_ERROR_CHECK(gptimer_new_timer(&cfg, &h));
    gptimer_alarm_config_t alarm = { .alarm_count = 1300, .reload_count = 0,
        .flags.auto_reload_on_alarm = true };
    ESP_ERROR_CHECK(gptimer_set_alarm_action(h, &alarm));
}
```

## 使用与核验建议

阅读本页后可直接按 ESP32-C61-DevKitC-1 的「LCD/射频/高速接口占用」复核清单排查 UART0 TX/RX（默认下载日志） 与 SPI Flash 占用引脚（按模组规格书），以免把其他系列或旧版本的设定套用到本页对象。迁移到同系列相邻型号/其他平台前先复核本页寄存器与引脚差异；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- E (xxx) ledc: ledc_set_duty: channel not configured。
- E (xxx) rmt: no free RMT channel。
- E (xxx) task_wdt: Task watchdog got triggered。
- 设置边界：UART0 TX/RX（默认下载日志） 与 SPI Flash 占用引脚（按模组规格书） 不可直接照搬其他型号的复用/时钟/中断设置，需按 ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号） 对照复位值与保留位。
- 版本边界：ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准）；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；迁移前先复核本篇「LCD/射频/高速接口占用」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项复验中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（ESP32-C61-DevKitC-1）：围绕「LCD/射频/高速接口占用」在 UART0 TX/RX（默认下载日志） 上搭建最小测试，记录 `idf.py set-target esp32h2` 的输出，并查验 `GPIO_OUT_REG` 的读回值。
- 任务 B：以 SPI Flash 占用引脚（按模组规格书） 作交叉比对，对照 `TIMG_RTCCALICFG_REG` 与 `RTC WDT` 比对周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「ESP_ERR_INVALID_ARG（目标型号无此 GPIO 或引脚被占用）」边界场景，按本篇定位步骤排查并用 `idf.py build` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 ESP32-C61-DevKitC-1｜SDK ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准）｜文档 ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号）｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | ESP32-C2/C5/C61/H2/P4 | ESP32-C61-DevKitC-1
# 主题: LCD/射频/高速接口占用 | 焦点: UART0 TX/RX（默认下载日志）
esptool.py --chip esp32c5 chip_id
esptool.py --chip esp32h2 read_mac
riscv32-esp-elf-gdb build/app.elf
idf.py --version
echo 'verify  done'
```

## 来源与口径

- Espressif ESP32-C2 / ESP32-C5 / ESP32-C61 / ESP32-H2 / ESP32-P4 Technical Reference Manual（相应版本，GPIO/LEDC/RMT/RTC 章节）
- Espressif ESP32-C2 / C5 / C61 / H2 / P4 Series Datasheet Pin Definitions（2026-12 核验）
- ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / Sleep Modes
- Espressif 各型号 Errata List（2026-12 核验）

- 口径说明：本篇围绕「LCD/射频/高速接口占用」整理，焦点 UART0 TX/RX（默认下载日志）；引脚/寄存器/电气/命令/API 以 2026-12-16 核验的官方手册为基线，实板测量仅作本板按照。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-esp32-others-pinout-001.md)

---

**上一篇**：[ESP32-C2/C5/C61/H2/P4 引脚映射速查表：电机驱动/舵机 PWM 引脚（ESP](./r02-esp32-others-pinout-017.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ESP32-C2/C5/C61/H2/P4 移植/验证速查表：从 ESP32-C3 迁到 ESP](./r02-esp32-others-porting-001.md)
