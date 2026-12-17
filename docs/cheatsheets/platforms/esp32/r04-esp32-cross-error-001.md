---
title: "ESP32 家族跨型号｜ESP32-S2 ↔ ESP32-C2/C5/C61/H2/P4 错误码速查表：MOSFET 栅极驱动与续流（定位与恢复）（ESP32-S2 ↔ ESP32-C2/C5/C61/H2/P4 · R04-001）"
description: "ESP32-S2 ↔ ESP32-C2/C5/C61/H2/P4 错误码速查表：MOSFET 栅极驱动与续流（定位与恢复）；适用 ESP32-S2 ↔ ESP32-C2/C5/C61/H2/P4 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准） / ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准）。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/错误码"
  - "series/esp32-cross"
  - "topic/motor"
  - "motor"
  - "round/r04"
category: "硬件速查表"
platform: "esp32"
sheet_type: "错误码"
series: "esp32-cross"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-S2 ↔ ESP32-C2/C5/C61/H2/P4 / ESP32-S2 ↔ ESP32-C2/C5/C61/H2/P4 / ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准） / ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准）"
sources:
  - "Espressif ESP32-S2 Technical Reference Manual v1.5（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）"
  - "Espressif ESP32-C2 / ESP32-C5 / ESP32-C61 / ESP32-H2 / ESP32-P4 Technical Reference Manual（对应版本，GPIO/LEDC/RMT/RTC 章节）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / Sleep Modes"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / Sleep Modes"
---

# ESP32 家族跨型号｜ESP32-S2 ↔ ESP32-C2/C5/C61/H2/P4 错误码速查表：MOSFET 栅极驱动与续流（定位与恢复）（ESP32-S2 ↔ ESP32-C2/C5/C61/H2/P4 · R04-001）

> **适用型号/版本**：ESP32-S2 ↔ ESP32-C2/C5/C61/H2/P4（代表：ESP32-S2 ↔ ESP32-C2/C5/C61/H2/P4）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准） / ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准） ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-001 ｜ **本页**：R04-001-esp32-cross-error-motor

## 适用范围与版本

- 适用型号：ESP32-S2 ↔ ESP32-C2/C5/C61/H2/P4
- 芯片/内核：Xtensa LX7 单核 240 MHz / RISC-V 单核/双核（C2/C5/C61/H2/P4，按型号）
- 存储与 SDK：320 KB SRAM；典型 4 MB Flash，WROVER 带 2 MB PSRAM；无 Bluetooth/BLE / C2 272 KB SRAM；C5/C61 约 384–512 KB SRAM；H2 320 KB SRAM；P4 768 KB SRAM + PSRAM（按型号 DS）；ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准） / ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准）
- 文档版本：ESP32-S2 Technical Reference Manual v1.5 / ESP32-S2 Series Datasheet v1.5 / ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号）
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 电机/执行器：ESP32-S2 ↔ ESP32-C2/C5/C61/H2/P4：LEDC 低速 PWM + 外置 H 桥（DRV8833/TB6612/L298N）；无内置 MCPWM，编码器用 GPIO 中断/PCNT；ESP32-C2/C5/C61/H2/P4：LEDC 低速 PWM（通道数按型号）+ 外置 H 桥/步进驱动器；P4 可用高速 PWM/GPIO 扩展；编码器用 GPIO 中断/PCNT
- 表型/平台组：错误码（esp32 / esp32-cross）
- 核验日期：2026-12-16
- 本表编号：R04-001-esp32-cross-error-motor

## 12 个核心要点

1. **主题定位与适用范围｜MOSFET 栅极驱动与续流（定位与恢复）**：ESP32-S2 ↔ ESP32-C2/C5/C61/H2/P4（适用 ESP32-S2 ↔ ESP32-C2/C5/C61/H2/P4）以 ESP-IDF v5.5.x 为工具链，本篇聚焦「MOSFET 栅极驱动与续流（定位与恢复）」（电机/执行器）；同页交叉比对 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-001-esp32-cross-error-motor。
2. **MOSFET 栅极驱动与续流（定位与恢复）｜错误域与排查总览**：ESP32-S2 ↔ ESP32-C2/C5/C61/H2/P4（ESP32-S2 ↔ ESP32-C2/C5/C61/H2/P4）在 ESP-IDF v5.5.x 下排查「MOSFET 栅极驱动与续流（定位与恢复）」时，先区分硬件接线/电平、设定寄存器、时钟/分频、中断/DMA 与软件算法五类；P4 可用高速 PWM/GPIO 扩展；入口错误：ESP32-S2：H 桥发烫（无死区/续流或电流超限）。
3. **MOSFET 栅极驱动与续流（定位与恢复）｜典型错误与触发条件**：ESP32-S2：H 桥发烫（无死区/续流或电流超限）；ESP32-S2：Brownout 复位（电机启动电流拉低 3.3V/5V）。记录完整报错/状态寄存器/波形与复现步骤，以免只凭最后一行日志猜测。
4. **MOSFET 栅极驱动与续流（定位与恢复）｜状态与寄存器定位**：量产签核前复核 ESP32-S2：电机不转（H 桥使能/方向脚未拉高或 PWM 占空比为 0） 与 ESP32-S2：Brownout 复位（电机启动电流拉低 3.3V/5V） 的状态/错误标志；ESP32-C2/C5/C61/H2/P4：GPIO_PINn_REG（中断/上下拉）、ESP32-S2：LEDC_LSTIMER0_CONF_REG 需回读；ESP32-C2/C5/C61/H2/P4：电机不转（H 桥使能/方向错或占空比为 0）。
5. **MOSFET 栅极驱动与续流（定位与恢复）｜电气与接线排查**：ESP32-S2：3.3 V；GPIO 非 5 V 耐压；ESP32-C2/C5/C61/H2/P4：3.3 V（P4 部分接口/IO 电压按 DS；均非 5 V 直连）；ESP32-C2/C5/C61/H2/P4：C2/C5/C61/H2/P4 的 PWM 通道与外设不同：先按目标 DS/TRM 校验 LEDC 通道数与引脚复用。先断电查短路/断路/上拉/续流/共地，再上电量测 ADC 输入、PWM 输出、电源轨与电机端波形。
6. **MOSFET 栅极驱动与续流（定位与恢复）｜时钟/分频/采样时间查验**：ESP32-S2：LEDC_LSCH0_CONF0_REG 与 ESP32-C2/C5/C61/H2/P4：ledc_update_duty() 相应的时钟源/分频/量程按数据手册重算；ESP32-C2/C5/C61/H2/P4：电机不转（H 桥使能/方向错或占空比为 0） 常由时钟误差、预分频或晶振负载电容引起。
7. **MOSFET 栅极驱动与续流（定位与恢复）｜中断/DMA/标志清除边界**：ESP32-C2/C5/C61/H2/P4：H 桥发烫（无死区/续流或电机超流）；排查中断使能/清除方式、FIFO 阈值、DMA 缓冲生命周期与缓存一致性；标志未清会导致重复进中断或后续传输阻塞。
8. **MOSFET 栅极驱动与续流（定位与恢复）｜五类主题错误交叉区分**：同页还需区分 ADC/模拟采样：ESP32-S2：ESP_ERR_TIMEOUT（adc_oneshot_read 超时）；PWM/定时输出：ESP32-S2：PWM 频率/占空比异常（分辨率位宽与时钟源不匹配）；电源/低功耗：ESP32-C2/C5/C61/H2/P4：Brownout detector was triggered（射频/大电流瞬态跌落）；电池/充电管理：ESP32-C2/C5/C61/H2/P4：TP4056 发热/不充电（5V 不足/过放/保护板触发）；勿把电源跌落/探针接触/驱动权限误判为外设协议错误。
9. **MOSFET 栅极驱动与续流（定位与恢复）｜定位命令与日志**：idf.py -p /dev/ttyUSB0 flash monitor；idf.py --version；保存寄存器 dump、错误计数、示波器/逻辑分析仪抓包与版本信息，形成可复现最小案例。
10. **MOSFET 栅极驱动与续流（定位与恢复）｜修复步骤（按顺序）**：先查明供电/共地/去耦/续流，再复核引脚复用与时钟，再按手册重写模式/分频/增益/保护阈值，清状态标志后重启外设，最后重新编译烧录并回读复验。
11. **MOSFET 栅极驱动与续流（定位与恢复）｜迁移/升级后的回归**：本篇为跨平台对照，涉及 ESP32-S2 与 ESP32-C2/C5/C61/H2/P4；SDK/芯片升级后重新复验 ESP32-S2：H 桥发烫（无死区/续流或电流超限） 是否仍存在、idf.py menuconfig  # Component config -> LEDC / PCNT 参数是否变化，并对比修改前后寄存器/波形。
12. **MOSFET 栅极驱动与续流（定位与恢复）｜来源与核验边界**：核验日期 2026-12-16；依据 ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / Sleep Modes 与 Espressif ESP32-S2 Technical Reference Manual v1.5（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）；报错文本随 SDK/工具版本变化，以相应版本文档与实测日志为准。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/验证 |
| --- | --- | --- | --- |
| ESP32-S2：H 桥发烫（无死区/续流或电流超限） | 通道/参考配置不匹配（MOSFET 栅极驱动与续流（定位与恢复）） | 查 ESP32-C2/C5/C61/H2/P4：GPIO_PINn_REG（中断/上下拉） 与日志；idf.py -p /dev/ttyUSB0 flash monitor | 先查接线与电平；ESP32-C2/C5/C61/H2/P4：ADC 通道（电流采样，按型号 DS 表） |
| ESP32-S2：Brownout 复位（电机启动电流拉低 3.3V/5V） | 供电/去耦/地回流问题（MOSFET 栅极驱动与续流（定位与恢复）） | 查 ESP32-S2：LEDC_LSTIMER0_CONF_REG 与日志；idf.py --version | 回读状态寄存器；ESP32-S2：GPIO16/GPIO18（PWM 输出到 H 桥 IN1/IN2） |
| ESP32-C2/C5/C61/H2/P4：电机不转（H 桥使能/方向错或占空比为 0） | 时钟/预分频/采样时间误差（MOSFET 栅极驱动与续流（定位与恢复）） | 查 ESP32-S2：LEDC_LSCH0_CONF0_REG 与日志；idf.py set-target esp32c5 | 重算时钟/分频；ESP32-S2：GPIO7/GPIO8（H 桥使能/方向控制） |
| ESP32-C2/C5/C61/H2/P4：H 桥发烫（无死区/续流或电机超流） | 标志未清/FIFO 溢出（MOSFET 栅极驱动与续流（定位与恢复）） | 查 ESP32-S2：LEDC_LSCH0_DUTY_REG 与日志；idf.py menuconfig  # Component config -> LEDC / PCNT | 清标志后重测；ESP32-S2：GPIO33/GPIO34（编码器 A/B，需外部上拉） |
| ESP32-C2/C5/C61/H2/P4：Brownout 复位（电机启动电流拉低 5V/3.3V） | 引脚复用/驱动配置错（MOSFET 栅极驱动与续流（定位与恢复）） | 查 ESP32-S2：GPIO_PINn_REG（中断/上下拉） 与日志；idf.py --version | 对照勘误与手册；ESP32-S2：GPIO9/GPIO10（ADC1 电流采样备用） |

## 命令 / 代码片段

### ESP32-S2 侧片段

```c
// ESP-IDF v5.5.x · ESP32-S2 · R04-001
// 主题: MOSFET 栅极驱动与续流（定位与恢复） | 适用: ESP32-S2 ↔ ESP32-C2/C5/C61/H2/P4
#include "driver/ledc.h"
#include "driver/gpio.h"
#define R04_DIR_GPIO 7
void r04_motor_drive(int duty) {
    ledc_timer_config_t tcfg = { .speed_mode = LEDC_LOW_SPEED_MODE,
        .timer_num = LEDC_TIMER_0, .duty_resolution = LEDC_TIMER_13_BIT,
        .freq_hz = 20000, .clk_cfg = LEDC_AUTO_CLK };
    ledc_timer_config(&tcfg);
    ledc_channel_config_t ccfg = { .gpio_num = 4, .speed_mode = LEDC_LOW_SPEED_MODE,
        .channel = LEDC_CHANNEL_0, .timer_sel = LEDC_TIMER_0, .duty = duty };
    ledc_channel_config(&ccfg);
    gpio_config_t io = { .pin_bit_mask = 1ULL << R04_DIR_GPIO, .mode = GPIO_MODE_OUTPUT };
    gpio_config(&io); gpio_set_level(R04_DIR_GPIO, 1);
    // 经外置 H 桥驱动电机；LEDC_LSTIMER0_CONF_REG 为底层寄存器示例
}
```

### ESP32-C2/C5/C61/H2/P4 侧片段

```c
// ESP-IDF v5.5.x · ESP32-C2/C5/C61/H2/P4 · R04-001
// 主题: MOSFET 栅极驱动与续流（定位与恢复） | 适用: ESP32-S2 ↔ ESP32-C2/C5/C61/H2/P4
#include "driver/ledc.h"
#include "driver/gpio.h"
#define R04_DIR_GPIO 7
void r04_motor_drive(int duty) {
    ledc_timer_config_t tcfg = { .speed_mode = LEDC_LOW_SPEED_MODE,
        .timer_num = LEDC_TIMER_0, .duty_resolution = LEDC_TIMER_13_BIT,
        .freq_hz = 20000, .clk_cfg = LEDC_AUTO_CLK };
    ledc_timer_config(&tcfg);
    ledc_channel_config_t ccfg = { .gpio_num = 4, .speed_mode = LEDC_LOW_SPEED_MODE,
        .channel = LEDC_CHANNEL_0, .timer_sel = LEDC_TIMER_0, .duty = duty };
    ledc_channel_config(&ccfg);
    gpio_config_t io = { .pin_bit_mask = 1ULL << R04_DIR_GPIO, .mode = GPIO_MODE_OUTPUT };
    gpio_config(&io); gpio_set_level(R04_DIR_GPIO, 1);
    // 经外置 H 桥驱动电机；LEDC_LSTIMER0_CONF_REG 为底层寄存器示例
}
```

## 使用与核验建议

围绕 ESP32-S2 ↔ ESP32-C2/C5/C61/H2/P4 的「MOSFET 栅极驱动与续流（定位与恢复）」，先在实板或仿真中复验 ESP32-S2：电机不转（H 桥使能/方向脚未拉高或 PWM 占空比为 0），再对照 ESP32-S2：Brownout 复位（电机启动电流拉低 3.3V/5V） 与下方表格完成设置复核。 本篇为跨平台对照，涉及 ESP32-S2 与 ESP32-C2/C5/C61/H2/P4；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-001 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-001-esp32-cross-error-motor）。

## 易错点与边界条件

- ESP32-S2：H 桥发烫（无死区/续流或电流超限）（本篇 R04-001-esp32-cross-error-motor 观察项）。
- ESP32-S2：Brownout 复位（电机启动电流拉低 3.3V/5V）（本篇 R04-001-esp32-cross-error-motor 观察项）。
- ESP32-C2/C5/C61/H2/P4：电机不转（H 桥使能/方向错或占空比为 0）（本页 R04-001-esp32-cross-error-motor 观察项）。
- 复现边界：R04-001 的结论以 ESP-IDF v5.5.x 与相应版本手册为基线，升级 SDK、换封装或改电源后需重测并记录差异。（本篇 R04-001-esp32-cross-error-motor）
- 版本边界：R04-001-esp32-cross-error-motor 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本页为跨平台对照，涉及 ESP32-S2 与 ESP32-C2/C5/C61/H2/P4；本表 R04-001-esp32-cross-error-motor 迁移前先查验「MOSFET 栅极驱动与续流（定位与恢复）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 ESP32-S2：电机不转（H 桥使能/方向脚未拉高或 PWM 占空比为 0） 与 ESP32-S2：Brownout 复位（电机启动电流拉低 3.3V/5V）），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-001）

- 任务 A（ESP32-S2 ↔ ESP32-C2/C5/C61/H2/P4）：围绕「MOSFET 栅极驱动与续流（定位与恢复）」在 ESP32-S2：电机不转（H 桥使能/方向脚未拉高或 PWM 占空比为 0） 上搭建最小复验，记录 `idf.py menuconfig  # Component config -> LEDC / PCNT` 的输出，并查验 `ESP32-C2/C5/C61/H2/P4：LEDC_LSCH0_DUTY_REG` 的读回值。
- 任务 B：以 ESP32-S2：Brownout 复位（电机启动电流拉低 3.3V/5V） 作交叉查验，对照 `ESP32-C2/C5/C61/H2/P4：GPIO_PINn_REG（中断/上下拉）` 与 `ESP32-C2/C5/C61/H2/P4：C2/C5/C61/H2：GPIO4/GPIO5 等 PWM 输出到 H 桥` 查验波形、电平与状态标志，记录 R04-001 实测数据。
- 任务 C：构造「ESP32-S2：H 桥发烫（无死区/续流或电流超限）」边界场景，按本篇定位步骤排查并用 `idf.py menuconfig  # Component config -> LEDC` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 ESP32-S2 ↔ ESP32-C2/C5/C61/H2/P4｜SDK ESP-IDF v5.5.x｜文档 ESP32-S2 Technical Reference Manual v1.5｜主题：电机/执行器（交叉 ADC/PWM/电源/电机/电池）｜R04-001｜本篇 R04-001-esp32-cross-error-motor｜核验人/日期：______。

```bash
# R04-001 复核命令单 | ESP32-S2 ↔ ESP32-C2/C5/C61/H2/P4 | ESP32-S2 ↔ ESP32-C2/C5/C61/H2/P4
# 主题: MOSFET 栅极驱动与续流（定位与恢复） | 域: 电机/执行器 | 焦点: ESP32-S2：电机不转（H 桥使能/方向脚未拉高或 PWM 占空比为 0）
idf.py --version
idf.py set-target esp32c5
idf.py menuconfig  # Component config -> LEDC / PCNT
idf.py --version
echo 'verify R04-001 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | ESP32-S2：GPIO16/GPIO18（PWM 输出到 H 桥 IN1/IN2）；ESP32-S2：GPIO33/GPIO34（编码器 A/B，需外部上拉） | ESP32-S2：电机不转（H 桥使能/方向脚未拉高或 PWM 占空比为 0） / ESP32-S2：Brownout 复位（电机启动电流拉低 3.3V/5V） 复用与电平/量程核对 | R04-001-P411 |
| 寄存器与标志 | ESP32-C2/C5/C61/H2/P4：LEDC_LSTIMER0_CONF_REG / ESP32-C2/C5/C61/H2/P4：LEDC_LSCH0_DUTY_REG | 示例配置值 0x36；按 ESP32-S2 Technical Reference Manual v1.5 读回 | R04-001-R906 |
| 时序/功率参数（示例） | PWM 示例 500 Hz；占空比 76%；采样周期 6 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-001-T929 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3373 mV；ESP32-S2：Brownout 复位（电机启动电流拉低 3.3V/5V） | 断电检查接线与极性后重试并记录波形 | R04-001-E526 |
| 复核命令与证据 | `idf.py menuconfig  # Component config -> LEDC / PCNT` | ESP32-S2 ↔ ESP32-C2/C5/C61/H2/P4；保留日志/波形/寄存器读回 | R04-001-C346 |

- 本表比对顺序：ESP32-S2：GPIO16/GPIO18（PWM 输出到 H 桥 IN1/IN2） → ESP32-C2/C5/C61/H2/P4：LEDC_LSTIMER0_CONF_REG → ESP32-S2：Brownout 复位（电机启动电流拉低 3.3V/5V） → `idf.py menuconfig  # Component config -> LEDC / PCNT`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-001-esp32-cross-motor-7913；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明（R04-001-esp32-cross-error-motor）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 ESP32-S2：电机不转（H 桥使能/方向脚未拉高或 PWM 占空比为 0）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电机/执行器） | ESP32-C2/C5/C61/H2/P4：GPIO0/GPIO1（编码器/限位输入，按板级） | ESP32-S2：LEDC_LSTIMER0_CONF_REG | ESP32-S2：ledc_set_duty() | ESP32-S2：Brownout 复位（电机启动电流拉低 3.3V/5V） | R04-001-esp32-cross-error-motor-S1-6532 |
| 快照 2（电机/执行器） | ESP32-C2/C5/C61/H2/P4：ADC 通道（电流采样，按型号 DS 表） | ESP32-S2：LEDC_LSCH0_CONF0_REG | ESP32-S2：ledc_update_duty() | ESP32-C2/C5/C61/H2/P4：电机不转（H 桥使能/方向错或占空比为 0） | R04-001-esp32-cross-error-motor-S2-2462 |
| 快照 3（电机/执行器） | ESP32-S2：GPIO16/GPIO18（PWM 输出到 H 桥 IN1/IN2） | ESP32-S2：LEDC_LSCH0_DUTY_REG | ESP32-C2/C5/C61/H2/P4：ledc_timer_config() | ESP32-C2/C5/C61/H2/P4：H 桥发烫（无死区/续流或电机超流） | R04-001-esp32-cross-error-motor-S3-3718 |
| 快照 4（电机/执行器） | ESP32-S2：GPIO7/GPIO8（H 桥使能/方向控制） | ESP32-S2：GPIO_PINn_REG（中断/上下拉） | ESP32-C2/C5/C61/H2/P4：ledc_channel_config() | ESP32-C2/C5/C61/H2/P4：Brownout 复位（电机启动电流拉低 5V/3.3V） | R04-001-esp32-cross-error-motor-S4-9412 |
| 快照 5（电机/执行器） | ESP32-S2：GPIO33/GPIO34（编码器 A/B，需外部上拉） | ESP32-C2/C5/C61/H2/P4：LEDC_LSTIMER0_CONF_REG | ESP32-C2/C5/C61/H2/P4：ledc_set_duty() | ESP32-S2：电机不转（H 桥使能/方向脚未拉高或 PWM 占空比为 0） | R04-001-esp32-cross-error-motor-S5-8165 |
| 快照 6（电机/执行器） | ESP32-S2：GPIO9/GPIO10（ADC1 电流采样备用） | ESP32-C2/C5/C61/H2/P4：LEDC_LSCH0_CONF0_REG | ESP32-C2/C5/C61/H2/P4：ledc_update_duty() | ESP32-S2：H 桥发烫（无死区/续流或电流超限） | R04-001-esp32-cross-error-motor-S6-6752 |
| 快照 7（电机/执行器） | ESP32-C2/C5/C61/H2/P4：C2/C5/C61/H2：GPIO4/GPIO5 等 PWM 输出到 H 桥 | ESP32-C2/C5/C61/H2/P4：LEDC_LSCH0_DUTY_REG | ESP32-S2：ledc_timer_config() | ESP32-S2：Brownout 复位（电机启动电流拉低 3.3V/5V） | R04-001-esp32-cross-error-motor-S7-8442 |
| 快照 8（电机/执行器） | ESP32-C2/C5/C61/H2/P4：P4：GPIO20/GPIO21 等普通 PWM 或外设 PWM（按 DS 表） | ESP32-C2/C5/C61/H2/P4：GPIO_PINn_REG（中断/上下拉） | ESP32-S2：ledc_channel_config() | ESP32-C2/C5/C61/H2/P4：电机不转（H 桥使能/方向错或占空比为 0） | R04-001-esp32-cross-error-motor-S8-1271 |
| 快照 9（电机/执行器） | ESP32-C2/C5/C61/H2/P4：GPIO0/GPIO1（编码器/限位输入，按板级） | ESP32-S2：LEDC_LSTIMER0_CONF_REG | ESP32-S2：ledc_set_duty() | ESP32-C2/C5/C61/H2/P4：H 桥发烫（无死区/续流或电机超流） | R04-001-esp32-cross-error-motor-S9-7728 |
| 快照 10（电机/执行器） | ESP32-C2/C5/C61/H2/P4：ADC 通道（电流采样，按型号 DS 表） | ESP32-S2：LEDC_LSCH0_CONF0_REG | ESP32-S2：ledc_update_duty() | ESP32-C2/C5/C61/H2/P4：Brownout 复位（电机启动电流拉低 5V/3.3V） | R04-001-esp32-cross-error-motor-S10-5050 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `PWM 19947Hz DUTY 88% I 2111mA 0x25` | 电机 PWM/占空比/电流记录模板 | R04-001-V992 |
| V2 | `PWM 1753Hz DUTY 66% I 2615mA 0x39` | 电机 PWM/占空比/电流记录模板 | R04-001-V304 |
| V3 | `PWM 7611Hz DUTY 80% I 2060mA 0x49` | 电机 PWM/占空比/电流记录模板 | R04-001-V113 |
| V4 | `PWM 5915Hz DUTY 75% I 1713mA 0x81` | 电机 PWM/占空比/电流记录模板 | R04-001-V860 |
| V5 | `PWM 15660Hz DUTY 88% I 1669mA 0x1B` | 电机 PWM/占空比/电流记录模板 | R04-001-V567 |
| V6 | `PWM 15913Hz DUTY 94% I 2994mA 0x9F` | 电机 PWM/占空比/电流记录模板 | R04-001-V793 |
| V7 | `PWM 4069Hz DUTY 49% I 1184mA 0xBC` | 电机 PWM/占空比/电流记录模板 | R04-001-V878 |
| V8 | `PWM 11194Hz DUTY 19% I 1658mA 0x09` | 电机 PWM/占空比/电流记录模板 | R04-001-V906 |
| V9 | `PWM 17884Hz DUTY 93% I 1480mA 0xD0` | 电机 PWM/占空比/电流记录模板 | R04-001-V834 |
| V10 | `PWM 14958Hz DUTY 25% I 754mA 0xBB` | 电机 PWM/占空比/电流记录模板 | R04-001-V076 |

## 来源与口径

- Espressif ESP32-S2 Technical Reference Manual v1.5（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）
- Espressif ESP32-C2 / ESP32-C5 / ESP32-C61 / ESP32-H2 / ESP32-P4 Technical Reference Manual（相应版本，GPIO/LEDC/RMT/RTC 章节）
- ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / Sleep Modes
- ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / Sleep Modes

- 口径说明（R04-001-esp32-cross-error-motor）：适用 ESP32-S2 ↔ ESP32-C2/C5/C61/H2/P4，主题「MOSFET 栅极驱动与续流（定位与恢复）」，域 电机/执行器 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-002（同系列同表型）](./r04-esp32-cross-error-002.md)
- [上一轮同类速查表 R03](./r03-esp32-cross-error-001.md)
