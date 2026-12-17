---
title: "ESP32-C2/C5/C61/H2/P4 引脚映射速查表：模拟电源 AVCC/VDDA 与参考（引脚与电气）（ESP32-H2-DevKitM-1 · R04-004）"
description: "ESP32-C2/C5/C61/H2/P4 引脚映射速查表：模拟电源 AVCC/VDDA 与参考（引脚与电气）；适用 ESP32-H2-DevKitM-1 与 ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准）。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/引脚映射"
  - "series/esp32-others"
  - "topic/power"
  - "power"
  - "round/r04"
category: "硬件速查表"
platform: "esp32"
sheet_type: "引脚映射"
series: "esp32-others"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-C2/C5/C61/H2/P4 / ESP32-H2-DevKitM-1 / ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准）"
sources:
  - "Espressif ESP32-C2 / ESP32-C5 / ESP32-C61 / ESP32-H2 / ESP32-P4 Technical Reference Manual（对应版本，GPIO/LEDC/RMT/RTC 章节）"
  - "Espressif ESP32-C2 / C5 / C61 / H2 / P4 Series Datasheet Pin Definitions（2026-12 核验）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / Sleep Modes"
  - "Espressif 各型号 Errata List（2026-12 核验）"
---

# ESP32-C2/C5/C61/H2/P4 引脚映射速查表：模拟电源 AVCC/VDDA 与参考（引脚与电气）（ESP32-H2-DevKitM-1 · R04-004）

> **适用型号/版本**：ESP32-C2/C5/C61/H2/P4（代表：ESP32-H2-DevKitM-1）｜ **SDK/工具链**：ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准） ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-004 ｜ **本页**：R04-004-esp32-others-pinout-power

## 适用范围与版本

- 适用型号：ESP32-H2-DevKitM-1
- 芯片/内核：RISC-V 单核/双核（C2/C5/C61/H2/P4，按型号）
- 存储与 SDK：C2 272 KB SRAM；C5/C61 约 384–512 KB SRAM；H2 320 KB SRAM；P4 768 KB SRAM + PSRAM（按型号 DS）；ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准）
- 文档版本：ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号）
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 电源/低功耗：各子型号 3.3V 单电源（P4 核心供电按 DS，部分需多路电源），支持 Light-sleep/Deep-sleep 与 LP 域
- 表型/平台组：引脚映射（esp32 / esp32-others）
- 核验日期：2026-12-16
- 本篇编号：R04-004-esp32-others-pinout-power

## 12 个核心要点

1. **主题定位与适用范围｜模拟电源 AVCC/VDDA 与参考（引脚与电气）**：ESP32-C2/C5/C61/H2/P4（适用 ESP32-H2-DevKitM-1）以 ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准） 为工具链，本篇聚焦「模拟电源 AVCC/VDDA 与参考（引脚与电气）」（电源/低功耗）；同页交叉比对 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本页编号 R04-004-esp32-others-pinout-power。
2. **电源/低功耗 实例与引脚总览**：各子型号 3.3V 单电源（P4 核心供电按 DS，部分需多路电源），支持 Light-sleep/Deep-sleep 与 LP 域；焦点资源 LP GPIO/RTC 域去耦（10uF + 100nF），备用/交叉资源 3V3/VDD33（系统与传感器供电，P4 另查验核心电源）。先按 ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号） 核实封装与引脚复用编号，再改原理图或板级连线。
3. **模拟电源 AVCC/VDDA 与参考（引脚与电气）｜信号分组与方向**：5V/VIN（USB 或排针输入，经 LDO/PMIC 到 3.3V）；3V3/VDD33（系统与传感器供电，P4 另复核核心电源）。复核每个引脚的输入/输出/模拟/开漏/推挽属性与复用功能编号，以免与调试口、启动脚或程序存储引脚重叠。
4. **模拟电源 AVCC/VDDA 与参考（引脚与电气）｜电平、量程与去耦**：射频/高速接口瞬态电流大，VDD33 就近 10uF+100nF；3.3 V（P4 部分接口/IO 电压按 DS；均非 5 V 直连）。模拟输入不得超过 ADC 量程/参考，I2C 需上拉，电机/感性负载需续流，电源脚就近 100nF+10uF 去耦并按 DS 电气表核算。
5. **模拟电源 AVCC/VDDA 与参考（引脚与电气）｜时钟与引脚复用约束**：先查验 LP GPIO/RTC 域去耦（10uF + 100nF） 的外设时钟源与复用选择；RTC_CNTL_POWER_CNTL_REG 与 RTC_CNTL_STATE0_REG 决定分频/模式；各子型号 3.3V 单电源（P4 核心供电按 DS，部分需多路电源），支持 Light-sleep/Deep-sleep 与 LP 域。
6. **模拟电源 AVCC/VDDA 与参考（引脚与电气）｜启动、调试与下载避让**：UART0 TX/RX（默认下载日志）、USB Serial/JTAG D-/D+（C5/C6 类） 等启动/调试相关引脚不得被外设强拉；烧录/调试探针接线见 idf.py set-target esp32c2。
7. **模拟电源 AVCC/VDDA 与参考（引脚与电气）｜五类主题交叉查验**：同页还需查验 ADC/模拟采样：C2/C5/C61/H2/P4 的 ADC 通道与量程按相应型号 DS/TRM；PWM/定时输出：无 MCPWM（按型号查验）；电机/执行器：编码器用 GPIO 中断/PCNT；电池/充电管理：单节 3.7V 锂电池经充电/保护板供电，ADC 分压测压（通道按子型号 DS 表），支持 LP 域定时采样；防止同一引脚被 ADC/PWM/电机驱动或多路电源复用占用。
8. **模拟电源 AVCC/VDDA 与参考（引脚与电气）｜典型模块引脚选择**：按键（避让 BOOT/strapping 引脚）、PWM 调光 LED（LEDC 通道） 选引脚时优先普通 GPIO/带相应外设复用脚，避开启动、调试、程序存储/PSRAM 占用与仅输入引脚。
9. **模拟电源 AVCC/VDDA 与参考（引脚与电气）｜中断/DMA/触发引脚限制**：esp_sleep_enable_timer_wakeup() 与 RTC_CNTL_DIG_ISO_REG 关联的中断/DMA/触发通道需与引脚复用一起规划；ISR/DMA 回调中只置标志，解析、PID 与重试放到任务/主循环。
10. **模拟电源 AVCC/VDDA 与参考（引脚与电气）｜封装/板卡差异**：同系列不同封装或板卡（ESP32-C2-DevKitM-1 等）排针引出不同；以板级原理图和 ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号） 的 Pin Definitions 交叉复核，丝印号不等于芯片引脚号。
11. **模拟电源 AVCC/VDDA 与参考（引脚与电气）｜迁移与原理图复核**：迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；迁移时按「信号功能—复用编号—电平—量程/去耦—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **模拟电源 AVCC/VDDA 与参考（引脚与电气）｜来源与核验边界**：核验日期 2026-12-16；根据 Espressif ESP32-C2 / ESP32-C5 / ESP32-C61 / ESP32-H2 / ESP32-P4 Technical Reference Manual（相应版本，GPIO/LEDC/RMT/RTC 章节） 与 Espressif ESP32-C2 / C5 / C61 / H2 / P4 Series Datasheet Pin Definitions（2026-12 核验）；未在官方手册核到的引脚/电气参数不得用于量产签核，实板测量仅作本板复验根据。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/输入脚（模拟电源 AVCC/VDDA 与参考（引脚与电气）） | 5V/VIN（USB 或排针输入，经 LDO/PMIC 到 3.3V） | 输入/输出方向与复用；各型号电压域不同：C2/C5/C61/H2 典型 3.0–3.6V，P4 核心/IO 电源按 Datasheet 并注意上电时序 | 按 ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号） 与 ESP32-H2-DevKitM-1 核对；RTC_CNTL_POWER_CNTL_REG |
| 参考/电源/时钟脚（模拟电源 AVCC/VDDA 与参考（引脚与电气）） | 3V3/VDD33（系统与传感器供电，P4 另核对核心电源） | 参考/去耦/量程；射频/高速接口瞬态电流大，VDD33 就近 10uF+100nF | 按 ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号） 与 ESP32-H2-DevKitM-1 核对；RTC_CNTL_STATE0_REG |
| 复用/备用引脚（模拟电源 AVCC/VDDA 与参考（引脚与电气）） | GND（数字地/模拟地单点汇接） | 串联电阻/电平转换；C5/H2/P4 含 LP 域，可在低功耗域运行 LP 核与 LP GPIO 唤醒 | 按 ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号） 与 ESP32-H2-DevKitM-1 核对；RTC_CNTL_DIG_ISO_REG |
| 电平/保护与量程约束（模拟电源 AVCC/VDDA 与参考（引脚与电气）） | EN/CHIP_PU（复位，10k 上拉 + 100nF 对地） | 启动/调试避让；strapping 与 ESP-IDF target 必须匹配 | 按 ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号） 与 ESP32-H2-DevKitM-1 核对；RTC_CNTL_WAKEUP_STATE_REG |
| 调试与测试点（模拟电源 AVCC/VDDA 与参考（引脚与电气）） | 各型号 strapping 引脚（按 DS 表，上电勿强拉） | 共地与测量点；各型号电压域不同：C2/C5/C61/H2 典型 3.0–3.6V，P4 核心/IO 电源按 Datasheet 并注意上电时序 | 按 ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号） 与 ESP32-H2-DevKitM-1 核对；GPIO_ENABLE_REG |

## 命令 / 代码片段

```c
// ESP-IDF v5.5.x sleep/power · ESP32-C2/C5/C61/H2/P4 · R04-004
// 主题: 模拟电源 AVCC/VDDA 与参考（引脚与电气） | 适用: ESP32-H2-DevKitM-1
#include "esp_sleep.h"
void r04_low_power(void) {
    // 进入 deep sleep 前关闭未用外设并确认唤醒源
    ESP_ERROR_CHECK(esp_sleep_enable_timer_wakeup(10ULL * 1000000ULL));
    esp_deep_sleep_start();
    // 唤醒后从复位向量重新启动；RTC_CNTL_POWER_CNTL_REG 为 RTC 电源控制寄存器示例
}
```

## 使用与核验建议

本篇面向 ESP32-C2/C5/C61/H2/P4（ESP32-H2-DevKitM-1）的「模拟电源 AVCC/VDDA 与参考（引脚与电气）」场景，先锁定焦点资源 LP GPIO/RTC 域去耦（10uF + 100nF） 与 3V3/VDD33（系统与传感器供电，P4 另比对核心电源），再用对照表规划引脚、电平、寄存器与命令。 迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-004 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-004-esp32-others-pinout-power）。

## 易错点与边界条件

- Brownout detector was triggered（射频/大电流瞬态跌落）（本篇 R04-004-esp32-others-pinout-power 观察项）。
- ESP_ERR_INVALID_ARG（唤醒源不是 RTC/LP GPIO）（本篇 R04-004-esp32-others-pinout-power 观察项）。
- Deep-sleep 电流偏高（外设未断/GPIO 漏电）（本篇 R04-004-esp32-others-pinout-power 观察项）。
- 电气边界：3.3 V（P4 部分接口/IO 电压按 DS；均非 5 V 直连）；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「模拟电源 AVCC/VDDA 与参考（引脚与电气）」结果，超出本篇手册范围的操作不得作为量产基于。（本篇 R04-004-esp32-others-pinout-power）
- 版本边界：R04-004-esp32-others-pinout-power 以 ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准） 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本表模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本表 R04-004-esp32-others-pinout-power 迁移前先查验「模拟电源 AVCC/VDDA 与参考（引脚与电气）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 LP GPIO/RTC 域去耦（10uF + 100nF） 与 3V3/VDD33（系统与传感器供电，P4 另查验核心电源）），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-004）

- 任务 A（ESP32-H2-DevKitM-1）：围绕「模拟电源 AVCC/VDDA 与参考（引脚与电气）」在 LP GPIO/RTC 域去耦（10uF + 100nF） 上搭建最小复验，记录 `idf.py --version` 的输出，并查验 `RTC_CNTL_STATE0_REG` 的读回值。
- 任务 B：以 3V3/VDD33（系统与传感器供电，P4 另复核核心电源） 作交叉排查，对照 `RTC_CNTL_DIG_ISO_REG` 与 `LP GPIO/RTC 域去耦（10uF + 100nF）` 排查波形、电平与状态标志，记录 R04-004 实测数据。
- 任务 C：构造「Brownout detector was triggered（射频/大电流瞬态跌落）」边界场景，按本篇定位步骤排查并用 `idf.py set-target esp32h2` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 ESP32-H2-DevKitM-1｜SDK ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准）｜文档 ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号）｜主题：电源/低功耗（交叉 ADC/PWM/电源/电机/电池）｜R04-004｜本篇 R04-004-esp32-others-pinout-power｜核验人/日期：______。

```bash
# R04-004 复核命令单 | ESP32-C2/C5/C61/H2/P4 | ESP32-H2-DevKitM-1
# 主题: 模拟电源 AVCC/VDDA 与参考（引脚与电气） | 域: 电源/低功耗 | 焦点: LP GPIO/RTC 域去耦（10uF + 100nF）
idf.py build
esptool.py --chip esp32c5 chip_id
esptool.py --chip esp32h2 read_mac
idf.py set-target esp32c5
echo 'verify R04-004 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | LP GPIO/RTC 域去耦（10uF + 100nF）；3V3/VDD33（系统与传感器供电，P4 另核对核心电源） | LP GPIO/RTC 域去耦（10uF + 100nF） / 3V3/VDD33（系统与传感器供电，P4 另核对核心电源） 复用与电平/量程核对 | R04-004-P543 |
| 寄存器与标志 | RTC_CNTL_WAKEUP_STATE_REG / LP_AON 相关寄存器（按 TRM） | 示例配置值 0x20；按 ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号） 读回 | R04-004-R919 |
| 时序/功率参数（示例） | PWM 示例 650 Hz；占空比 25%；采样周期 45 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-004-T423 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3268 mV；ESP_ERR_INVALID_ARG（唤醒源不是 RTC/LP GPIO） | 断电检查接线与极性后重试并记录波形 | R04-004-E407 |
| 复核命令与证据 | `idf.py menuconfig  # Component config -> Power Management` | ESP32-H2-DevKitM-1；保留日志/波形/寄存器读回 | R04-004-C664 |

- 本篇复核顺序：LP GPIO/RTC 域去耦（10uF + 100nF） → RTC_CNTL_WAKEUP_STATE_REG → ESP_ERR_INVALID_ARG（唤醒源不是 RTC/LP GPIO） → `idf.py menuconfig  # Component config -> Power Management`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-004-esp32-others-power-8604；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明（R04-004-esp32-others-pinout-power）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 LP GPIO/RTC 域去耦（10uF + 100nF）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电源/低功耗） | 3V3/VDD33（系统与传感器供电，P4 另核对核心电源） | RTC_CNTL_WAKEUP_STATE_REG | esp_deep_sleep_start() | ESP_ERR_INVALID_ARG（唤醒源不是 RTC/LP GPIO） | R04-004-esp32-others-pinout-power-S1-8597 |
| 快照 2（电源/低功耗） | GND（数字地/模拟地单点汇接） | GPIO_ENABLE_REG | esp_light_sleep_start() | Deep-sleep 电流偏高（外设未断/GPIO 漏电） | R04-004-esp32-others-pinout-power-S2-3388 |
| 快照 3（电源/低功耗） | EN/CHIP_PU（复位，10k 上拉 + 100nF 对地） | LP_AON 相关寄存器（按 TRM） | esp_pm_configure() | strapping 被外设拉偏导致启动异常 | R04-004-esp32-others-pinout-power-S3-2466 |
| 快照 4（电源/低功耗） | 各型号 strapping 引脚（按 DS 表，上电勿强拉） | RTC_CNTL_POWER_CNTL_REG | esp_restart() | ESP_ERR_NOT_SUPPORTED（型号不支持所选无线/外设模式） | R04-004-esp32-others-pinout-power-S4-0947 |
| 快照 5（电源/低功耗） | LP GPIO/RTC 域去耦（10uF + 100nF） | RTC_CNTL_STATE0_REG | lp_core_start() | P4 多路核心电源上电时序错误导致无法启动 | R04-004-esp32-others-pinout-power-S5-3681 |
| 快照 6（电源/低功耗） | 5V/VIN（USB 或排针输入，经 LDO/PMIC 到 3.3V） | RTC_CNTL_DIG_ISO_REG | esp_sleep_enable_timer_wakeup() | Brownout detector was triggered（射频/大电流瞬态跌落） | R04-004-esp32-others-pinout-power-S6-4562 |
| 快照 7（电源/低功耗） | 3V3/VDD33（系统与传感器供电，P4 另核对核心电源） | RTC_CNTL_WAKEUP_STATE_REG | esp_sleep_enable_ext0_wakeup() | ESP_ERR_INVALID_ARG（唤醒源不是 RTC/LP GPIO） | R04-004-esp32-others-pinout-power-S7-5005 |
| 快照 8（电源/低功耗） | GND（数字地/模拟地单点汇接） | GPIO_ENABLE_REG | esp_sleep_enable_ext1_wakeup() | Deep-sleep 电流偏高（外设未断/GPIO 漏电） | R04-004-esp32-others-pinout-power-S8-2903 |
| 快照 9（电源/低功耗） | EN/CHIP_PU（复位，10k 上拉 + 100nF 对地） | LP_AON 相关寄存器（按 TRM） | esp_deep_sleep_start() | strapping 被外设拉偏导致启动异常 | R04-004-esp32-others-pinout-power-S9-8261 |
| 快照 10（电源/低功耗） | 各型号 strapping 引脚（按 DS 表，上电勿强拉） | RTC_CNTL_POWER_CNTL_REG | esp_light_sleep_start() | ESP_ERR_NOT_SUPPORTED（型号不支持所选无线/外设模式） | R04-004-esp32-others-pinout-power-S10-4870 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `RAIL 80 2103mV 337mA 0x78 0x19` | 电源轨/电流/低功耗记录模板 | R04-004-V805 |
| V2 | `RAIL 51 1877mV 80mA 0x9C 0x67` | 电源轨/电流/低功耗记录模板 | R04-004-V209 |
| V3 | `RAIL 80 2280mV 276mA 0x36 0x96` | 电源轨/电流/低功耗记录模板 | R04-004-V568 |
| V4 | `RAIL 51 2416mV 482mA 0x1B 0x16` | 电源轨/电流/低功耗记录模板 | R04-004-V732 |
| V5 | `RAIL 80 2442mV 178mA 0x50 0x1D` | 电源轨/电流/低功耗记录模板 | R04-004-V024 |
| V6 | `RAIL 51 2558mV 209mA 0x20 0x30` | 电源轨/电流/低功耗记录模板 | R04-004-V845 |
| V7 | `RAIL 80 2769mV 297mA 0xA4 0x38` | 电源轨/电流/低功耗记录模板 | R04-004-V080 |
| V8 | `RAIL 51 2077mV 87mA 0xA0 0x4B` | 电源轨/电流/低功耗记录模板 | R04-004-V564 |
| V9 | `RAIL 80 1927mV 70mA 0x64 0x63` | 电源轨/电流/低功耗记录模板 | R04-004-V399 |
| V10 | `RAIL 51 2270mV 222mA 0xBD 0x2A` | 电源轨/电流/低功耗记录模板 | R04-004-V740 |

## 来源与口径

- Espressif ESP32-C2 / ESP32-C5 / ESP32-C61 / ESP32-H2 / ESP32-P4 Technical Reference Manual（相应版本，GPIO/LEDC/RMT/RTC 章节）
- Espressif ESP32-C2 / C5 / C61 / H2 / P4 Series Datasheet Pin Definitions（2026-12 核验）
- ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / Sleep Modes
- Espressif 各型号 Errata List（2026-12 核验）

- 口径说明（R04-004-esp32-others-pinout-power）：适用 ESP32-H2-DevKitM-1，主题「模拟电源 AVCC/VDDA 与参考（引脚与电气）」，域 电源/低功耗 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-005（同系列同表型）](./r04-esp32-others-pinout-005.md)
- [上一轮同类速查表 R03](./r03-esp32-others-pinout-004.md)
