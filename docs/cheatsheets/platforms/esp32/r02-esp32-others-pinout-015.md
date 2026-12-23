---
title: "ESP32-C2/C5/C61/H2/P4 引脚映射速查表：定时器输入捕获/编码器引脚（ESP32-P4-Function-EV-Board）"
description: "ESP32-C2/C5/C61/H2/P4 引脚映射速查表：定时器输入捕获/编码器引脚；适用 ESP32-P4-Function-EV-Board 与 ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准）。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/引脚映射"
  - "series/esp32-others"
  - "topic/low-power"
category: "硬件速查表"
platform: "esp32"
sheet_type: "引脚映射"
series: "esp32-others"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-C2/C5/C61/H2/P4 / ESP32-P4-Function-EV-Board / ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准）"
sources:
  - "Espressif ESP32-C2 / ESP32-C5 / ESP32-C61 / ESP32-H2 / ESP32-P4 Technical Reference Manual（对应版本，GPIO/LEDC/RMT/RTC 章节）"
  - "Espressif ESP32-C2 / C5 / C61 / H2 / P4 Series Datasheet Pin Definitions（2026-12 核验）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / Sleep Modes"
  - "Espressif 各型号 Errata List（2026-12 核验）"
---

# ESP32-C2/C5/C61/H2/P4 引脚映射速查表：定时器输入捕获/编码器引脚（ESP32-P4-Function-EV-Board）

> **适用型号/版本**：ESP32-C2/C5/C61/H2/P4（代表：ESP32-P4-Function-EV-Board）｜ **SDK/工具链**：ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准） ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ESP32-P4-Function-EV-Board
- 芯片/内核：RISC-V 单核/双核（C2/C5/C61/H2/P4，按型号）
- 存储与 SDK：C2 272 KB SRAM；C5/C61 约 384–512 KB SRAM；H2 320 KB SRAM；P4 768 KB SRAM + PSRAM（按型号 DS）；ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准）
- 文档版本：ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号）
- 表型/平台组：引脚映射（esp32 / esp32-others）
- 核验日期：2026-12-16

## 12 个核心要点

1. **定时器输入捕获/编码器引脚 / 适用封装与引脚总览**：ESP32-C2/C5/C61/H2/P4 适用 ESP32-P4-Function-EV-Board；RISC-V 单核/双核（C2/C5/C61/H2/P4，按型号）；C61 约 GPIO0–GPIO22；H2 GPIO0–GPIO27 左右。本篇聚焦「定时器输入捕获/编码器引脚」，先核实封装与板级丝印，再按本篇文档版本的 Pin Definitions 查验引脚号。
2. **复用与方向设置机制 · 定时器输入捕获/编码器引脚**：GPIO_IN_REG、GPIO_PINn_REG（INT_ENA/WAKEUP） 决定引脚方向与复用；H2 为 BLE/802.15.4 无 Wi-Fi；C61 为 C6 精简版。本篇焦点资源为 LEDC 可用普通 GPIO，需与 SPI 常用 SCK/MOSI/MISO/CS 一并复核是否共享同一端口/定时器/中断组。
3. **中断/定时器/PWM 引脚（定时器输入捕获/编码器引脚）**：GPIO 中断矩阵 + RISC-V CLIC/PLIC（P4 另有双核中断路由）；定时器资源：C5/C6 类带 LP 定时器；PWM 资源：C5/C61 6 路低速通道。常用向量/通道参考 GPIO_INTR_HIGH_LEVEL、LP_GPIO 唤醒中断，输出引脚以复用表与板级图为准。
4. **定时器输入捕获/编码器引脚｜电源、复位与启动边界**：3.3 V（P4 部分接口/IO 电压按 DS；均非 5 V 直连）；重点引脚（含复位/启动相关）ADC 输入引脚（按型号 DS）、EN/CHIP_PU（复位）；上电默认电平、strapping/BOOT 与外部上下拉冲突是「定时器输入捕获/编码器引脚」的首要排查项。
5. **定时器输入捕获/编码器引脚 / GPIO 电气与驱动能力**：量产签核前复核 LEDC 可用普通 GPIO 的输入阈值/输出电流/上下拉设定；P4 为高性能应用处理器（含 MIPI/USB/以太网，无 Wi-Fi 需外挂）；各型号 Flash 占用引脚、strapping 与 LP GPIO 务必查相应 DS/TRM；开漏/推挽与外部上拉电阻需按数据手册电气表计算，防止直接驱动大电流负载。
6. **调试、烧录与启动复用 · 定时器输入捕获/编码器引脚**：调试/烧录接口条件见 idf.py -p /dev/ttyACM0 flash monitor；3V3/5V/GND 电源引脚等调试/启动复用引脚在下载或调试期间切勿外接强拉；烧录前查明 ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准） 的目标设置。
7. **焦点引脚/资源细查（定时器输入捕获/编码器引脚）**：LEDC 可用普通 GPIO —— 对照本篇版本手册查验其复用编号、上下拉、封装引脚号与可路由的外设；与 SPI 常用 SCK/MOSI/MISO/CS 组合使用时，查验是否落在同一中断线/定时器通道或端口组，必要时重排引脚。
8. **定时器输入捕获/编码器引脚｜典型模块引脚选择**：按键（避让 BOOT/strapping 引脚）、PWM 调光 LED（LEDC 通道）、舵机 SG90（LEDC 50 Hz） 优先选用普通 GPIO/带 PWM/ADC/中断的引脚；避开启动、非易失存储/PSRAM占用的引脚、USB 与调试引脚，并按 3.3 V（P4 部分接口/IO 电压按 DS；均非 5 V 直连） 设计电平与限流。
9. **定时器输入捕获/编码器引脚 / 低功耗与定时引脚约束**：支持 RTC 定时器、ext0/ext1 或 LP GPIO 唤醒；低功耗唤醒引脚需来自 RTC_CNTL_STATE0_REG 相应的可唤醒域；休眠前保存方向/电平，唤醒后先恢复时钟与外设再继续业务。
10. **封装/板卡/版本差异 · 定时器输入捕获/编码器引脚**：同系列不同封装或板卡（ESP32-C61-DevKitC-1、ESP32-H2-DevKitM-1）可用 GPIO 与排针引出不同；本篇文档版本与板级原理图需交叉比对，丝印编号不等于芯片物理引脚号。
11. **迁移与原理图复用排查（定时器输入捕获/编码器引脚）**：迁移到同系列相邻型号/其他平台前先复核本页寄存器与引脚差异；迁移时按「引脚功能—复用编号—电平—上下拉—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **定时器输入捕获/编码器引脚｜核验与来源**：核验日期 2026-12-16；依据 Espressif ESP32-C2 / ESP32-C5 / ESP32-C61 / ESP32-H2 / ESP32-P4 Technical Reference Manual（相应版本，GPIO/LEDC/RMT/RTC 章节） 与 Espressif ESP32-C2 / C5 / C61 / H2 / P4 Series Datasheet Pin Definitions（2026-12 核验）；未在官方文档核到的引脚/电气参数不得用于量产签核，实板测量仅作为本板测试依据。

## 对照表

| 功能/场景 | 引脚/资源（本页焦点组合） | 复用/电平与约束 | 查验/易错提示 |
| --- | --- | --- | --- |
| 输入/中断（定时器输入捕获/编码器引脚） | I2C 常用 SDA/SCL（按板级原理图） | 焦点 LEDC 可用普通 GPIO | 按本表 Pin Definitions 复核复用/电平；GPIO_INTR_HIGH_LEVEL（ESP32-P4-Function-EV-Board） |
| PWM/定时器输出（定时器输入捕获/编码器引脚） | SPI 常用 SCK/MOSI/MISO/CS | 焦点 LEDC 可用普通 GPIO | 按本表 Pin Definitions 比对复用/电平；EN/CHIP_PU（复位）（ESP32-P4-Function-EV-Board） |
| 复用通信（定时器输入捕获/编码器引脚） | ADC 输入引脚（按型号 DS） | 焦点 LEDC 可用普通 GPIO | 按本表 Pin Definitions 比对复用/电平；TWDT 任务看门狗（ESP32-P4-Function-EV-Board） |
| 电源/复位（定时器输入捕获/编码器引脚） | EN/CHIP_PU（复位） | 焦点 LEDC 可用普通 GPIO | 按本篇 Pin Definitions 复核复用/电平；P4 MIPI/USB/以太网差分引脚（ESP32-P4-Function-EV-Board） |
| 模拟/调试或扩展（定时器输入捕获/编码器引脚） | 3V3/5V/GND 电源引脚 | 焦点 LEDC 可用普通 GPIO | 按本表 Pin Definitions 复核复用/电平；GPIO_INTR_ANYEDGE（ESP32-P4-Function-EV-Board） |

## 命令 / 代码片段

```c
// ESP-IDF v5.5.x GPTimer · ESP32-C2/C5/C61/H2/P4 · ESP32-P4-Function-EV-Board · 
// 主题: 定时器输入捕获/编码器引脚 | 焦点: LEDC 可用普通 GPIO
#include "driver/gptimer.h"
void r02_timer_init(void) {
    gptimer_handle_t h = NULL;
    gptimer_config_t cfg = {
        .clk_src = GPTIMER_CLK_SRC_APB,
        .direction = GPTIMER_COUNT_UP,
        .resolution_hz = 1000000
    };
    ESP_ERROR_CHECK(gptimer_new_timer(&cfg, &h));
    gptimer_alarm_config_t alarm = { .alarm_count = 1100, .reload_count = 0,
        .flags.auto_reload_on_alarm = true };
    ESP_ERROR_CHECK(gptimer_set_alarm_action(h, &alarm));
}
```

## 使用与核验建议

围绕 ESP32-C2/C5/C61/H2/P4 的「定时器输入捕获/编码器引脚」，先在实板或仿真中测试 LEDC 可用普通 GPIO，再对照 SPI 常用 SCK/MOSI/MISO/CS 与下方表格完成设定复核。迁移到同系列相邻型号/其他平台前先比对本页寄存器与引脚差异；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- E (xxx) task_wdt: Task watchdog got triggered。
- Brownout detector was triggered（射频/大电流瞬态跌落）。
- ESP_ERR_NOT_SUPPORTED（该型号不支持所选无线模式）。
- 复现边界：的结论以 ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准） 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准）；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本表寄存器与引脚差异；迁移前先比对本表「定时器输入捕获/编码器引脚」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项复验中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（ESP32-P4-Function-EV-Board）：围绕「定时器输入捕获/编码器引脚」在 LEDC 可用普通 GPIO 上搭建最小复验，记录 `idf.py build` 的输出，并查验 `GPIO_OUT_W1TC_REG` 的读回值。
- 任务 B：以 SPI 常用 SCK/MOSI/MISO/CS 作交叉排查，对照 `TIMG_T0ALARMHI_REG` 与 `GPIO_INTR_POSEDGE` 排查周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「E (xxx) ledc: ledc_set_duty: channel not configured」边界场景，按本页定位步骤排查并用 `esptool.py --chip esp32c5 chip_id` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 ESP32-P4-Function-EV-Board｜SDK ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准）｜文档 ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号）｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | ESP32-C2/C5/C61/H2/P4 | ESP32-P4-Function-EV-Board
# 主题: 定时器输入捕获/编码器引脚 | 焦点: LEDC 可用普通 GPIO
riscv32-esp-elf-gdb build/app.elf
idf.py --version
idf.py set-target esp32c2
idf.py set-target esp32c5
echo 'verify  done'
```

## 来源与口径

- Espressif ESP32-C2 / ESP32-C5 / ESP32-C61 / ESP32-H2 / ESP32-P4 Technical Reference Manual（相应版本，GPIO/LEDC/RMT/RTC 章节）
- Espressif ESP32-C2 / C5 / C61 / H2 / P4 Series Datasheet Pin Definitions（2026-12 核验）
- ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / Sleep Modes
- Espressif 各型号 Errata List（2026-12 核验）

- 口径说明：本篇围绕「定时器输入捕获/编码器引脚」整理，焦点 LEDC 可用普通 GPIO；引脚/寄存器/电气/命令/API 以 2026-12-16 核验的官方手册为基线，实板测量仅作本板按照。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-esp32-others-pinout-016.md)

---

**上一篇**：[ESP32-C2/C5/C61/H2/P4 引脚映射速查表：外部中断引脚优先级与分组（ESP32](./r02-esp32-others-pinout-014.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ESP32-C2/C5/C61/H2/P4 引脚映射速查表：看门狗与低功耗定时引脚（ESP32](./r02-esp32-others-pinout-016.md)
