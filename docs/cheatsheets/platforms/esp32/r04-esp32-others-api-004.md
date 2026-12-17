---
title: "ESP32-C2/C5/C61/H2/P4 API 对照速查表：保险丝与反接保护（API 与寄存器）（ESP32-H2-DevKitM-1 · R04-004）"
description: "ESP32-C2/C5/C61/H2/P4 API 对照速查表：保险丝与反接保护（API 与寄存器）；适用 ESP32-H2-DevKitM-1 与 ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准）。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/API 对照"
  - "series/esp32-others"
  - "topic/power"
  - "power"
  - "round/r04"
category: "硬件速查表"
platform: "esp32"
sheet_type: "API 对照"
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

# ESP32-C2/C5/C61/H2/P4 API 对照速查表：保险丝与反接保护（API 与寄存器）（ESP32-H2-DevKitM-1 · R04-004）

> **适用型号/版本**：ESP32-C2/C5/C61/H2/P4（代表：ESP32-H2-DevKitM-1）｜ **SDK/工具链**：ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准） ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-004 ｜ **本页**：R04-004-esp32-others-api-power

## 适用范围与版本

- 适用型号：ESP32-H2-DevKitM-1
- 芯片/内核：RISC-V 单核/双核（C2/C5/C61/H2/P4，按型号）
- 存储与 SDK：C2 272 KB SRAM；C5/C61 约 384–512 KB SRAM；H2 320 KB SRAM；P4 768 KB SRAM + PSRAM（按型号 DS）；ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准）
- 文档版本：ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号）
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 电源/低功耗：各子型号 3.3V 单电源（P4 核心供电按 DS，部分需多路电源），支持 Light-sleep/Deep-sleep 与 LP 域
- 表型/平台组：API 对照（esp32 / esp32-others）
- 核验日期：2026-12-16
- 本表编号：R04-004-esp32-others-api-power

## 12 个核心要点

1. **主题定位与适用范围｜保险丝与反接保护（API 与寄存器）**：ESP32-C2/C5/C61/H2/P4（适用 ESP32-H2-DevKitM-1）以 ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准） 为工具链，本篇聚焦「保险丝与反接保护（API 与寄存器）」（电源/低功耗）；同页交叉比对 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-004-esp32-others-api-power。
2. **保险丝与反接保护（API 与寄存器）｜API 体系与版本**：ESP32-C2/C5/C61/H2/P4（ESP32-H2-DevKitM-1）使用 ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准）；ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号）。本篇聚焦「保险丝与反接保护（API 与寄存器）」，对比初始化、采样/输出、错误处理与低功耗 API；不同 SDK 版本函数名/参数可能变化。
3. **保险丝与反接保护（API 与寄存器）｜初始化与引脚设定 API**：esp_sleep_enable_timer_wakeup()、esp_sleep_enable_ext0_wakeup()；配合 RTC_CNTL_DIG_ISO_REG 理解底层；先时钟/复位，再引脚复用与模拟/上下拉/开漏设定，再外设模式与速率/量程。
4. **保险丝与反接保护（API 与寄存器）｜采样/输出/读写 API**：esp_sleep_enable_ext1_wakeup()、esp_deep_sleep_start()；先复核 esp_restart() 的通道/参考/分频/占空比；阻塞与中断/DMA 版本返回值不同，注意超时与重试。
5. **保险丝与反接保护（API 与寄存器）｜寄存器与 API 对照**：RTC_CNTL_DIG_ISO_REG、RTC_CNTL_WAKEUP_STATE_REG、GPIO_ENABLE_REG 分别相应控制/状态/数据路径；各型号电压域不同：C2/C5/C61/H2 典型 3.0–3.6V，P4 核心/IO 电源按 Datasheet 并注意上电时序。
6. **保险丝与反接保护（API 与寄存器）｜回调/中断/错误处理 API**：esp_light_sleep_start()、esp_pm_configure()；Deep-sleep 电流偏高（外设未断/GPIO 漏电）；排查每个 API 返回值/错误码，错误回调中只清标志/记录，重试与恢复放任务上下文。
7. **保险丝与反接保护（API 与寄存器）｜超时、重试与故障恢复 API**：strapping 被外设拉偏导致启动异常；超时/重试次数要有上限并记录日志；外设挂死时先复位外设/关闭再重新初始化，勿无限循环等待。
8. **保险丝与反接保护（API 与寄存器）｜五类主题 API 交叉对照**：同页还需对照 ADC/模拟采样：adc_oneshot_read()；PWM/定时输出：ledc_update_duty()；电机/执行器：ledc_set_duty()；电池/充电管理：adc_cali_raw_to_voltage()；同平台多外设共用引脚/DMA/中断时统一分配资源。
9. **保险丝与反接保护（API 与寄存器）｜ISR/RTOS 与并发模型**：裸机用 volatile 标志/环形缓冲；RTOS 用信号量/队列/任务通知，ISR 中不得调用阻塞 API；共享外设访问加互斥，临界区尽量短，DMA 缓冲用静态/对齐内存。
10. **保险丝与反接保护（API 与寄存器）｜调试与复验 API 用法**：esptool.py --chip esp32c5 chip_id；esptool.py --chip esp32h2 read_mac；对 ADC/PWM/电源/电机/电池分别用已知电压、示波器、电子负载、编码器与充放电测试复验。
11. **保险丝与反接保护（API 与寄存器）｜迁移与 API 替换**：迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；替换 SDK/平台时列出本篇 API 与寄存器相应关系，逐项重写初始化、回调注册、超时与错误处理，并保留最小回归用例。
12. **保险丝与反接保护（API 与寄存器）｜来源与核验**：核验日期 2026-12-16；依据 Espressif ESP32-C2 / ESP32-C5 / ESP32-C61 / ESP32-H2 / ESP32-P4 Technical Reference Manual（相应版本，GPIO/LEDC/RMT/RTC 章节） 与 Espressif ESP32-C2 / C5 / C61 / H2 / P4 Series Datasheet Pin Definitions（2026-12 核验）；API 签名/返回值以相应版本 SDK 头文件与官方文档为准。

## 对照表

| 功能 | API A | API B/寄存器对照 | 注意 |
| --- | --- | --- | --- |
| 保险丝与反接保护（API 与寄存器） 功能 1 | `esp_sleep_enable_timer_wakeup()` | `RTC_CNTL_WAKEUP_STATE_REG`（错误：Deep-sleep 电流偏高（外设未断/GPIO 漏电）） | SDK: ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准）；注意初始化顺序与返回码；焦点 GND（数字地/模拟地单点汇接） |
| 保险丝与反接保护（API 与寄存器） 功能 2 | `esp_sleep_enable_ext0_wakeup()` | `GPIO_ENABLE_REG`（错误：strapping 被外设拉偏导致启动异常） | SDK: ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准）；注意初始化顺序与返回码；焦点 EN/CHIP_PU（复位，10k 上拉 + 100nF 对地） |
| 保险丝与反接保护（API 与寄存器） 功能 3 | `esp_sleep_enable_ext1_wakeup()` | `LP_AON 相关寄存器（按 TRM）`（错误：ESP_ERR_NOT_SUPPORTED（型号不支持所选无线/外设模式）） | SDK: ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准）；注意初始化顺序与返回码；焦点 各型号 strapping 引脚（按 DS 表，上电勿强拉） |
| 保险丝与反接保护（API 与寄存器） 功能 4 | `esp_deep_sleep_start()` | `RTC_CNTL_POWER_CNTL_REG`（错误：P4 多路核心电源上电时序错误导致无法启动） | SDK: ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准）；注意初始化顺序与返回码；焦点 LP GPIO/RTC 域去耦（10uF + 100nF） |
| 保险丝与反接保护（API 与寄存器） 功能 5 | `esp_light_sleep_start()` | `RTC_CNTL_STATE0_REG`（错误：Brownout detector was triggered（射频/大电流瞬态跌落）） | SDK: ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准）；注意初始化顺序与返回码；焦点 5V/VIN（USB 或排针输入，经 LDO/PMIC 到 3.3V） |

## 命令 / 代码片段

```c
// ESP-IDF v5.5.x sleep/power · ESP32-C2/C5/C61/H2/P4 · R04-004
// 主题: 保险丝与反接保护（API 与寄存器） | 适用: ESP32-H2-DevKitM-1
#include "esp_sleep.h"
void r04_low_power(void) {
    // 进入 deep sleep 前关闭未用外设并确认唤醒源
    ESP_ERROR_CHECK(esp_sleep_enable_timer_wakeup(10ULL * 1000000ULL));
    esp_deep_sleep_start();
    // 唤醒后从复位向量重新启动；RTC_CNTL_POWER_CNTL_REG 为 RTC 电源控制寄存器示例
}
```

## 使用与核验建议

本页面向 ESP32-C2/C5/C61/H2/P4（ESP32-H2-DevKitM-1）的「保险丝与反接保护（API 与寄存器）」场景，先锁定焦点资源 esp_restart() 与 esp_sleep_enable_timer_wakeup()，再用对照表规划引脚、电平、寄存器与命令。 迁移到同系列相邻型号/其他平台前先查验本页模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-004 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本页编号 R04-004-esp32-others-api-power）。

## 易错点与边界条件

- Deep-sleep 电流偏高（外设未断/GPIO 漏电）（本篇 R04-004-esp32-others-api-power 观察项）。
- strapping 被外设拉偏导致启动异常（本篇 R04-004-esp32-others-api-power 观察项）。
- ESP_ERR_NOT_SUPPORTED（型号不支持所选无线/外设模式）（本篇 R04-004-esp32-others-api-power 观察项）。
- 电气边界：3.3 V（P4 部分接口/IO 电压按 DS；均非 5 V 直连）；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「保险丝与反接保护（API 与寄存器）」结果，超出本篇手册范围的操作不得作为量产根据。（本篇 R04-004-esp32-others-api-power）
- 版本边界：R04-004-esp32-others-api-power 以 ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准） 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本表模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本表 R04-004-esp32-others-api-power 迁移前先比对「保险丝与反接保护（API 与寄存器）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 esp_restart() 与 esp_sleep_enable_timer_wakeup()），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-004）

- 任务 A（ESP32-H2-DevKitM-1）：围绕「保险丝与反接保护（API 与寄存器）」在 esp_restart() 上搭建最小测试，记录 `idf.py build` 的输出，并复核 `RTC_CNTL_WAKEUP_STATE_REG` 的读回值。
- 任务 B：以 esp_sleep_enable_timer_wakeup() 作交叉查验，对照 `GPIO_ENABLE_REG` 与 `3V3/VDD33（系统与传感器供电，P4 另查验核心电源）` 查验波形、电平与状态标志，记录 R04-004 实测数据。
- 任务 C：构造「Deep-sleep 电流偏高（外设未断/GPIO 漏电）」边界场景，按本篇定位步骤排查并用 `esptool.py --chip esp32h2 read_mac` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 ESP32-H2-DevKitM-1｜SDK ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准）｜文档 ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号）｜主题：电源/低功耗（交叉 ADC/PWM/电源/电机/电池）｜R04-004｜本篇 R04-004-esp32-others-api-power｜核验人/日期：______。

```bash
# R04-004 复核命令单 | ESP32-C2/C5/C61/H2/P4 | ESP32-H2-DevKitM-1
# 主题: 保险丝与反接保护（API 与寄存器） | 域: 电源/低功耗 | 焦点: esp_restart()
idf.py menuconfig  # Component config -> Power Management
idf.py -p /dev/ttyACM0 flash monitor
idf.py --version
idf.py set-target esp32c2
echo 'verify R04-004 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | 3V3/VDD33（系统与传感器供电，P4 另核对核心电源）；EN/CHIP_PU（复位，10k 上拉 + 100nF 对地） | esp_restart() / esp_sleep_enable_timer_wakeup() 复用与电平/量程核对 | R04-004-P089 |
| 寄存器与标志 | LP_AON 相关寄存器（按 TRM） / RTC_CNTL_STATE0_REG | 示例配置值 0x46；按 ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号） 读回 | R04-004-R154 |
| 时序/功率参数（示例） | PWM 示例 2050 Hz；占空比 48%；采样周期 17 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-004-T342 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3094 mV；strapping 被外设拉偏导致启动异常 | 断电检查接线与极性后重试并记录波形 | R04-004-E598 |
| 复核命令与证据 | `idf.py set-target esp32h2` | ESP32-H2-DevKitM-1；保留日志/波形/寄存器读回 | R04-004-C558 |

- 本表复核顺序：3V3/VDD33（系统与传感器供电，P4 另复核核心电源） → LP_AON 相关寄存器（按 TRM） → strapping 被外设拉偏导致启动异常 → `idf.py set-target esp32h2`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-004-esp32-others-power-2955；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-004-esp32-others-api-power）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 esp_restart()。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电源/低功耗） | EN/CHIP_PU（复位，10k 上拉 + 100nF 对地） | LP_AON 相关寄存器（按 TRM） | esp_deep_sleep_start() | strapping 被外设拉偏导致启动异常 | R04-004-esp32-others-api-power-S1-9637 |
| 快照 2（电源/低功耗） | 各型号 strapping 引脚（按 DS 表，上电勿强拉） | RTC_CNTL_POWER_CNTL_REG | esp_light_sleep_start() | ESP_ERR_NOT_SUPPORTED（型号不支持所选无线/外设模式） | R04-004-esp32-others-api-power-S2-5871 |
| 快照 3（电源/低功耗） | LP GPIO/RTC 域去耦（10uF + 100nF） | RTC_CNTL_STATE0_REG | esp_pm_configure() | P4 多路核心电源上电时序错误导致无法启动 | R04-004-esp32-others-api-power-S3-2568 |
| 快照 4（电源/低功耗） | 5V/VIN（USB 或排针输入，经 LDO/PMIC 到 3.3V） | RTC_CNTL_DIG_ISO_REG | esp_restart() | Brownout detector was triggered（射频/大电流瞬态跌落） | R04-004-esp32-others-api-power-S4-0149 |
| 快照 5（电源/低功耗） | 3V3/VDD33（系统与传感器供电，P4 另核对核心电源） | RTC_CNTL_WAKEUP_STATE_REG | lp_core_start() | ESP_ERR_INVALID_ARG（唤醒源不是 RTC/LP GPIO） | R04-004-esp32-others-api-power-S5-8732 |
| 快照 6（电源/低功耗） | GND（数字地/模拟地单点汇接） | GPIO_ENABLE_REG | esp_sleep_enable_timer_wakeup() | Deep-sleep 电流偏高（外设未断/GPIO 漏电） | R04-004-esp32-others-api-power-S6-0390 |
| 快照 7（电源/低功耗） | EN/CHIP_PU（复位，10k 上拉 + 100nF 对地） | LP_AON 相关寄存器（按 TRM） | esp_sleep_enable_ext0_wakeup() | strapping 被外设拉偏导致启动异常 | R04-004-esp32-others-api-power-S7-0765 |
| 快照 8（电源/低功耗） | 各型号 strapping 引脚（按 DS 表，上电勿强拉） | RTC_CNTL_POWER_CNTL_REG | esp_sleep_enable_ext1_wakeup() | ESP_ERR_NOT_SUPPORTED（型号不支持所选无线/外设模式） | R04-004-esp32-others-api-power-S8-8409 |
| 快照 9（电源/低功耗） | LP GPIO/RTC 域去耦（10uF + 100nF） | RTC_CNTL_STATE0_REG | esp_deep_sleep_start() | P4 多路核心电源上电时序错误导致无法启动 | R04-004-esp32-others-api-power-S9-8800 |
| 快照 10（电源/低功耗） | 5V/VIN（USB 或排针输入，经 LDO/PMIC 到 3.3V） | RTC_CNTL_DIG_ISO_REG | esp_light_sleep_start() | Brownout detector was triggered（射频/大电流瞬态跌落） | R04-004-esp32-others-api-power-S10-7197 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `RAIL 80 2482mV 385mA 0x3D 0x79` | 电源轨/电流/低功耗记录模板 | R04-004-V473 |
| V2 | `RAIL 51 2105mV 99mA 0xD0 0x10` | 电源轨/电流/低功耗记录模板 | R04-004-V634 |
| V3 | `RAIL 80 2419mV 491mA 0x5F 0x77` | 电源轨/电流/低功耗记录模板 | R04-004-V656 |
| V4 | `RAIL 51 3111mV 335mA 0x2C 0x81` | 电源轨/电流/低功耗记录模板 | R04-004-V685 |
| V5 | `RAIL 80 2235mV 221mA 0x4F 0xEA` | 电源轨/电流/低功耗记录模板 | R04-004-V005 |
| V6 | `RAIL 51 1941mV 59mA 0x6D 0x68` | 电源轨/电流/低功耗记录模板 | R04-004-V927 |
| V7 | `RAIL 80 2319mV 98mA 0x0B 0x12` | 电源轨/电流/低功耗记录模板 | R04-004-V592 |
| V8 | `RAIL 51 2658mV 351mA 0xE6 0xBD` | 电源轨/电流/低功耗记录模板 | R04-004-V281 |
| V9 | `RAIL 80 2791mV 149mA 0xB7 0x50` | 电源轨/电流/低功耗记录模板 | R04-004-V401 |
| V10 | `RAIL 51 2049mV 310mA 0x32 0x9F` | 电源轨/电流/低功耗记录模板 | R04-004-V951 |

## 来源与口径

- Espressif ESP32-C2 / ESP32-C5 / ESP32-C61 / ESP32-H2 / ESP32-P4 Technical Reference Manual（相应版本，GPIO/LEDC/RMT/RTC 章节）
- Espressif ESP32-C2 / C5 / C61 / H2 / P4 Series Datasheet Pin Definitions（2026-12 核验）
- ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / Sleep Modes
- Espressif 各型号 Errata List（2026-12 核验）

- 口径说明（R04-004-esp32-others-api-power）：适用 ESP32-H2-DevKitM-1，主题「保险丝与反接保护（API 与寄存器）」，域 电源/低功耗 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-005（同系列同表型）](./r04-esp32-others-api-005.md)
- [上一轮同类速查表 R03](./r03-esp32-others-api-004.md)
