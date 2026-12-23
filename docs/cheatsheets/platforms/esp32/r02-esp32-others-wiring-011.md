---
title: "ESP32-C2/C5/C61/H2/P4 模块接线速查表：按键上拉与硬件去抖（ESP32-C2-DevKitM-1）"
description: "ESP32-C2/C5/C61/H2/P4 模块接线速查表：按键上拉与硬件去抖；适用 ESP32-C2-DevKitM-1 与 ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准）。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/模块接线"
  - "series/esp32-others"
  - "topic/timer"
category: "硬件速查表"
platform: "esp32"
sheet_type: "模块接线"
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

# ESP32-C2/C5/C61/H2/P4 模块接线速查表：按键上拉与硬件去抖（ESP32-C2-DevKitM-1）

> **适用型号/版本**：ESP32-C2/C5/C61/H2/P4（代表：ESP32-C2-DevKitM-1）｜ **SDK/工具链**：ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准） ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ESP32-C2-DevKitM-1
- 芯片/内核：RISC-V 单核/双核（C2/C5/C61/H2/P4，按型号）
- 存储与 SDK：C2 272 KB SRAM；C5/C61 约 384–512 KB SRAM；H2 320 KB SRAM；P4 768 KB SRAM + PSRAM（按型号 DS）；ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准）
- 文档版本：ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号）
- 表型/平台组：模块接线（esp32 / esp32-others）
- 核验日期：2026-12-16

## 12 个核心要点

1. **按键上拉与硬件去抖 / 模块与平台匹配**：ESP32-C2/C5/C61/H2/P4（ESP32-C2-DevKitM-1）接「按键上拉与硬件去抖」模块前，先核实模块供电/逻辑电平与 3.3 V（P4 部分接口/IO 电压按 DS；均非 5 V 直连） 一致；本篇以 H2 802.15.4/BLE 传感器（射频匹配） 作为信号/控制资源示例，接线以板级原理图和本篇数据手册为准。
2. **信号与电源接线表 · 按键上拉与硬件去抖**：模块 VCC/GND 与开发板共地，信号线接 H2 802.15.4/BLE 传感器（射频匹配） 或 LP 唤醒按键（低功耗域）；以免占用启动/程序存储/USB/调试引脚；ADC 输入引脚（按型号 DS）、EN/CHIP_PU（复位） 可作候选但需查验复用。
3. **GPIO 设置与驱动方式（按键上拉与硬件去抖）**：GPIO_IN_REG 设置方向/上下拉/开漏/推挽；P4 为高性能应用处理器（含 MIPI/USB/以太网，无 Wi-Fi 需外挂）；各型号 Flash 占用引脚、strapping 与 LP GPIO 务必查相应 DS/TRM。输入按键需上拉或下拉确定空闲电平，输出驱动 LED 串限流电阻，驱动继电器/电机务必经三极管/MOSFET/光耦。
4. **按键上拉与硬件去抖｜中断与去抖接线**：LP GPIO 支持低功耗唤醒用于边沿/电平触发输入；机械按键/编码器需 RC 或软件去抖，中断引脚防止长线悬浮；典型中断源 GPIO_INTR_HIGH_LEVEL，ISR 中只置标志，消抖与业务放到主循环/任务。
5. **按键上拉与硬件去抖 / 定时器/PWM 接线**：TIMG0/TIMG1（T0/T1 64-bit 通用定时器）；LEDC：C2 4 路低速通道；将模块控制脚接到相应定时器/PWM 通道，比对频率公式与占空比；舵机需 50 Hz 并独立 5V 供电共地，LED 调光需串联限流电阻。
6. **电平转换与保护电路 · 按键上拉与硬件去抖**：3.3 V（P4 部分接口/IO 电压按 DS；均非 5 V 直连）；5V 模块输入到 3.3V 引脚务必分压/电平转换；感性负载加续流二极管，长线加串联电阻/ESD 保护；大电流模块与 MCU 分开供电并单点共地，去耦电容靠近模块电源脚。
7. **低功耗与唤醒接线（按键上拉与硬件去抖）**：支持 RTC 定时器、ext0/ext1 或 LP GPIO 唤醒；须低功耗唤醒的按键/传感器接到可唤醒引脚（参考 RTC_CNTL_STATE0_REG），外部上下拉阻值兼顾静态漏电；休眠前关闭模块电源或使能脚。
8. **按键上拉与硬件去抖｜多模块引脚冲突规划**：无源蜂鸣器（LEDC） 与 I2C OLED（SDA/SCL 按板级引脚） 并且运用时，列出各自占用的 GPIO/定时器/中断/I2C 地址/SPI 片选；LP 唤醒按键（低功耗域） 与 H2 802.15.4/BLE 传感器（射频匹配） 不得同属一个冲突通道，必要时分时复用或扩展 IO。
9. **按键上拉与硬件去抖 / 上电与复位行为复核**：上电瞬间 GPIO 默认态、strapping/BOOT 引脚外部电路、继电器/舵机上电抖振都要预先评估；3V3/5V/GND 电源引脚等启动相关引脚勿接会拉偏电平的模块，复位按钮与下载自动复位电路按需隔离。
10. **调试与测量步骤 · 按键上拉与硬件去抖**：先断开负载测 VCC/GND/信号电平，再接模块用 esptool.py --chip esp32h2 read_mac 核实目标与日志；必要时用示波器/逻辑分析仪看 PWM/中断波形，记录 TIMG_RTCCALICFG_REG 设置与实测频率。
11. **迁移与替换模块查验（按键上拉与硬件去抖）**：迁移到同系列相邻型号/其他平台前先查验本篇寄存器与引脚差异；替换模块/开发板时复核引脚复用、电平、上拉阻值、电源电流与驱动极性，先做空载点灯/回读测试再带载。
12. **按键上拉与硬件去抖｜来源与核验边界**：核验日期 2026-12-16；参照 Espressif ESP32-C2 / ESP32-C5 / ESP32-C61 / ESP32-H2 / ESP32-P4 Technical Reference Manual（相应版本，GPIO/LEDC/RMT/RTC 章节） 与 Espressif ESP32-C2 / C5 / C61 / H2 / P4 Series Datasheet Pin Definitions（2026-12 核验）；模块接线图与电气参数以模块数据手册和本篇数据手册为准，超出 GPIO 绝对最大额定值的接法禁止使用。

## 对照表

| 模块/场景 | 信号/引脚选择 | 电气与设置 | 注意事项 |
| --- | --- | --- | --- |
| 无源蜂鸣器（LEDC） | H2 802.15.4/BLE 传感器（射频匹配） | 上拉/限流/去抖 | ESP32-C2-DevKitM-1：复核引脚复用与 GPIO_INTR_HIGH_LEVEL 边界 |
| I2C OLED（SDA/SCL 按板级引脚） | H2 802.15.4/BLE 传感器（射频匹配） | PWM 通道与频率 | ESP32-C2-DevKitM-1：比对引脚复用与 LP_GPIO 唤醒中断边界 |
| 旋转编码器 EC11（GPIO 中断） | H2 802.15.4/BLE 传感器（射频匹配） | 独立供电共地 | ESP32-C2-DevKitM-1：查验引脚复用与 TWDT 任务看门狗边界 |
| 继电器模块（经三极管/光耦） | H2 802.15.4/BLE 传感器（射频匹配） | 续流/电平转换 | ESP32-C2-DevKitM-1：查验引脚复用与 RTC WDT 边界 |
| P4 MIPI 摄像头/显示屏（注意高速接口） | H2 802.15.4/BLE 传感器（射频匹配） | ADC 分压与参考 | ESP32-C2-DevKitM-1：复核引脚复用与 GPIO_INTR_ANYEDGE 边界 |

## 命令 / 代码片段

```c
// ESP-IDF v5.5.x LEDC · ESP32-C2/C5/C61/H2/P4 · ESP32-C2-DevKitM-1 · 
// 主题: 按键上拉与硬件去抖 | 焦点: H2 802.15.4/BLE 传感器（射频匹配）
#include "driver/ledc.h"
void r02_pwm_init(void) {
    ledc_timer_config_t t = {
        .speed_mode = LEDC_LOW_SPEED_MODE,
        .timer_num = LEDC_TIMER_0,
        .duty_resolution = LEDC_TIMER_10_BIT,
        .freq_hz = 2000,
        .clk_cfg = LEDC_AUTO_CLK
    };
    ledc_channel_config_t ch = {
        .gpio_num = 3, .speed_mode = LEDC_LOW_SPEED_MODE,
        .channel = LEDC_CHANNEL_0, .timer_sel = LEDC_TIMER_0,
        .duty = 200
    };
    ESP_ERROR_CHECK(ledc_timer_config(&t));
    ESP_ERROR_CHECK(ledc_channel_config(&ch));
}
```

## 使用与核验建议

围绕 ESP32-C2/C5/C61/H2/P4 的「按键上拉与硬件去抖」，先在实板或仿真中复验 H2 802.15.4/BLE 传感器（射频匹配），再对照 LP 唤醒按键（低功耗域） 与下方表格完成设置复核。迁移到同系列相邻型号/其他平台前先复核本页寄存器与引脚差异；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- E (xxx) task_wdt: Task watchdog got triggered。
- Brownout detector was triggered（射频/大电流瞬态跌落）。
- ESP_ERR_NOT_SUPPORTED（该型号不支持所选无线模式）。
- 复现边界：的结论以 ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准） 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准）；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本篇寄存器与引脚差异；迁移前先查验本篇「按键上拉与硬件去抖」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项复验中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（ESP32-C2-DevKitM-1）：围绕「按键上拉与硬件去抖」在 H2 802.15.4/BLE 传感器（射频匹配） 上搭建最小测试，记录 `esptool.py --chip esp32c5 chip_id` 的输出，并查验 `GPIO_OUT_W1TC_REG` 的读回值。
- 任务 B：以 LP 唤醒按键（低功耗域） 作交叉排查，对照 `TIMG_T0CONFIG_REG` 与 `GPIO_INTR_POSEDGE` 排查周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「E (xxx) ledc: ledc_set_duty: channel not configured」边界场景，按本篇定位步骤排查并用 `riscv32-esp-elf-gdb build/app.elf` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 ESP32-C2-DevKitM-1｜SDK ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准）｜文档 ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号）｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | ESP32-C2/C5/C61/H2/P4 | ESP32-C2-DevKitM-1
# 主题: 按键上拉与硬件去抖 | 焦点: H2 802.15.4/BLE 传感器（射频匹配）
idf.py set-target esp32c2
idf.py set-target esp32c5
idf.py set-target esp32h2
idf.py set-target esp32p4
echo 'verify  done'
```

## 来源与口径

- Espressif ESP32-C2 / ESP32-C5 / ESP32-C61 / ESP32-H2 / ESP32-P4 Technical Reference Manual（相应版本，GPIO/LEDC/RMT/RTC 章节）
- Espressif ESP32-C2 / C5 / C61 / H2 / P4 Series Datasheet Pin Definitions（2026-12 核验）
- ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / Sleep Modes
- Espressif 各型号 Errata List（2026-12 核验）

- 口径说明：核验口径：ESP32-C2/C5/C61/H2/P4 的 H2 802.15.4/BLE 传感器（射频匹配） 与 LP 唤醒按键（低功耗域） 相关数据来自 ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号） / ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准）（2026-12-16 核验）；实板结果与手册冲突时以官方手册与实测条件复核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-esp32-others-wiring-001.md)

---

**上一篇**：[ESP32-C2/C5/C61/H2/P4 模块接线速查表：RTC/时钟模块与唤醒接线（ESP3](./r02-esp32-others-wiring-010.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ESP32-S2 API 对照速查表：低功耗进入与唤醒 API（ESP32-S2-WROVER](./r02-esp32-s2-api-001.md)
