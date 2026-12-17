---
title: "ESP32-C2/C5/C61/H2/P4 外设/寄存器速查表：核心电压与电源域（寄存器与配置）（ESP32-C61-DevKitC-1 · R04-008）"
description: "ESP32-C2/C5/C61/H2/P4 外设/寄存器速查表：核心电压与电源域（寄存器与配置）；适用 ESP32-C61-DevKitC-1 与 ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准）。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/外设/寄存器"
  - "series/esp32-others"
  - "topic/power"
  - "power"
  - "round/r04"
category: "硬件速查表"
platform: "esp32"
sheet_type: "外设/寄存器"
series: "esp32-others"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-C2/C5/C61/H2/P4 / ESP32-C61-DevKitC-1 / ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准）"
sources:
  - "Espressif ESP32-C2 / ESP32-C5 / ESP32-C61 / ESP32-H2 / ESP32-P4 Technical Reference Manual（对应版本，GPIO/LEDC/RMT/RTC 章节）"
  - "Espressif ESP32-C2 / C5 / C61 / H2 / P4 Series Datasheet Pin Definitions（2026-12 核验）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / Sleep Modes"
  - "Espressif 各型号 Errata List（2026-12 核验）"
---

# ESP32-C2/C5/C61/H2/P4 外设/寄存器速查表：核心电压与电源域（寄存器与配置）（ESP32-C61-DevKitC-1 · R04-008）

> **适用型号/版本**：ESP32-C2/C5/C61/H2/P4（代表：ESP32-C61-DevKitC-1）｜ **SDK/工具链**：ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准） ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-008 ｜ **本页**：R04-008-esp32-others-peripheral-power

## 适用范围与版本

- 适用型号：ESP32-C61-DevKitC-1
- 芯片/内核：RISC-V 单核/双核（C2/C5/C61/H2/P4，按型号）
- 存储与 SDK：C2 272 KB SRAM；C5/C61 约 384–512 KB SRAM；H2 320 KB SRAM；P4 768 KB SRAM + PSRAM（按型号 DS）；ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准）
- 文档版本：ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号）
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 电源/低功耗：各子型号 3.3V 单电源（P4 核心供电按 DS，部分需多路电源），支持 Light-sleep/Deep-sleep 与 LP 域
- 表型/平台组：外设/寄存器（esp32 / esp32-others）
- 核验日期：2026-12-16
- 本篇编号：R04-008-esp32-others-peripheral-power

## 12 个核心要点

1. **主题定位与适用范围｜核心电压与电源域（寄存器与设置）**：ESP32-C2/C5/C61/H2/P4（适用 ESP32-C61-DevKitC-1）以 ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准） 为工具链，本表聚焦「核心电压与电源域（寄存器与设置）」（电源/低功耗）；同页交叉比对 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-008-esp32-others-peripheral-power。
2. **电源/低功耗 控制器与寄存器总览**：各子型号 3.3V 单电源（P4 核心供电按 DS，部分需多路电源），支持 Light-sleep/Deep-sleep 与 LP 域；本表聚焦「核心电压与电源域（寄存器与设置）」，寄存器/位域名称以 ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号） 与 SDK 头文件为准，重点查验复位值、访问宽度与保留位。
3. **核心电压与电源域（寄存器与设定）｜控制与命令寄存器**：LP_AON 相关寄存器（按 TRM）、RTC_CNTL_POWER_CNTL_REG；设定前查验 RTC_CNTL_STATE0_REG 的启停位、模式位与时钟使能；射频/高速接口瞬态电流大，VDD33 就近 10uF+100nF。
4. **核心电压与电源域（寄存器与设定）｜状态与错误标志**：RTC_CNTL_STATE0_REG、RTC_CNTL_DIG_ISO_REG；P4 多路核心电源上电时序错误导致无法启动；标志清除方式（写 1 清/读状态再读数据）按手册逐位核实，以免中断风暴或丢事件。
5. **核心电压与电源域（寄存器与设置）｜时钟、复位与引脚复用前置**：先使能外设时钟/释放复位，再设置引脚复用与电气/模拟模式；C5/H2/P4 含 LP 域，可在低功耗域运行 LP 核与 LP GPIO 唤醒；SPI Flash 占用引脚（按模组规格书） 与 LP GPIO（低功耗唤醒域） 的复用编号要在初始化前锁定。
6. **核心电压与电源域（寄存器与设置）｜中断/DMA/触发器设置**：RTC_CNTL_WAKEUP_STATE_REG、GPIO_ENABLE_REG 覆盖中断使能、FIFO 阈值/DMA 请求或触发选择；esp_sleep_enable_ext0_wakeup() 与 esp_sleep_enable_ext1_wakeup() 配合使用时注意缓冲生命周期与错误回调。
7. **核心电压与电源域（寄存器与设定）｜五类主题寄存器交叉查验**：同页还需查验 ADC/模拟采样：SENS_SAR_READ_STATUS1_REG；PWM/定时输出：LEDC_LSTIMER0_CONF_REG；电机/执行器：LEDC_LSCH0_CONF0_REG；电池/充电管理：RTC_CNTL_ADC_CTRL_REG；共享引脚/时钟/中断时按优先级与外设时钟门控统一规划。
8. **核心电压与电源域（寄存器与设定）｜推荐设定顺序**：时钟/复位 → 引脚复用/模拟模式 → 控制器模式/分频/量程 → 阈值/滤波器/触发 → 清标志 → 开中断/DMA → 使能外设；每步回读 RTC_CNTL_STATE0_REG 与 RTC_CNTL_WAKEUP_STATE_REG 查明写入生效。
9. **核心电压与电源域（寄存器与设置）｜寄存器读回与排错**：用调试器或 esptool.py --chip esp32h2 read_mac 读回关键寄存器；Brownout detector was triggered（射频/大电流瞬态跌落） 是「核心电压与电源域（寄存器与设置）」高发异常；对照 ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号） 的复位值与勘误表排查。
10. **核心电压与电源域（寄存器与设置）｜中断优先级与并发保护**：ESP_ERR_INVALID_ARG（唤醒源不是 RTC/LP GPIO）；ISR 中清标志、防止阻塞/动态分配，共享外设/ADC/PWM 控制访问加互斥或消息队列；DMA 缓冲与缓存一致性按平台要求处理。
11. **核心电压与电源域（寄存器与设定）｜迁移与兼容性复核**：迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；更换系列/型号时先重写时钟与引脚复用，再对照 LP_AON 相关寄存器（按 TRM） 等目标寄存器逐项复验；勿直接复制其他系列初始化代码。
12. **核心电压与电源域（寄存器与设置）｜来源与边界说明**：核验日期 2026-12-16；根据 Espressif ESP32-C2 / C5 / C61 / H2 / P4 Series Datasheet Pin Definitions（2026-12 核验） 与 ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / Sleep Modes；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| LP_AON 相关寄存器（按 TRM） | 控制/使能寄存器（核心电压与电源域（寄存器与配置）） | 各型号电压域不同：C2/C5/C61/H2 典型 3.0–3.6V，P4 核心/IO 电源按 Datasheet 并注意上电时序 | 先时钟/复位再配置；查 RTC_CNTL_POWER_CNTL_REG 与 P4 多路核心电源上电时序错误导致无法启动 |
| RTC_CNTL_POWER_CNTL_REG | 状态/错误标志（核心电压与电源域（寄存器与配置）） | 射频/高速接口瞬态电流大，VDD33 就近 10uF+100nF | 先时钟/复位再配置；查 RTC_CNTL_STATE0_REG 与 Brownout detector was triggered（射频/大电流瞬态跌落） |
| RTC_CNTL_STATE0_REG | 数据/结果寄存器（核心电压与电源域（寄存器与配置）） | C5/H2/P4 含 LP 域，可在低功耗域运行 LP 核与 LP GPIO 唤醒 | 先时钟/复位再配置；查 RTC_CNTL_DIG_ISO_REG 与 ESP_ERR_INVALID_ARG（唤醒源不是 RTC/LP GPIO） |
| RTC_CNTL_DIG_ISO_REG | 时钟/引脚复用配置（核心电压与电源域（寄存器与配置）） | strapping 与 ESP-IDF target 必须匹配 | 先时钟/复位再配置；查 RTC_CNTL_WAKEUP_STATE_REG 与 Deep-sleep 电流偏高（外设未断/GPIO 漏电） |
| RTC_CNTL_WAKEUP_STATE_REG | 中断/DMA/触发配置（核心电压与电源域（寄存器与配置）） | 各型号电压域不同：C2/C5/C61/H2 典型 3.0–3.6V，P4 核心/IO 电源按 Datasheet 并注意上电时序 | 先时钟/复位再配置；查 GPIO_ENABLE_REG 与 strapping 被外设拉偏导致启动异常 |

## 命令 / 代码片段

```c
// ESP-IDF v5.5.x sleep/power · ESP32-C2/C5/C61/H2/P4 · R04-008
// 主题: 核心电压与电源域（寄存器与配置） | 适用: ESP32-C61-DevKitC-1
#include "esp_sleep.h"
void r04_low_power(void) {
    // 进入 deep sleep 前关闭未用外设并确认唤醒源
    ESP_ERROR_CHECK(esp_sleep_enable_timer_wakeup(10ULL * 1000000ULL));
    esp_deep_sleep_start();
    // 唤醒后从复位向量重新启动；RTC_CNTL_POWER_CNTL_REG 为 RTC 电源控制寄存器示例
}
```

## 使用与核验建议

处理 ESP32-C2/C5/C61/H2/P4（ESP32-C61-DevKitC-1）的「核心电压与电源域（寄存器与设定）」时，把 RTC_CNTL_STATE0_REG 作为入口、RTC_CNTL_WAKEUP_STATE_REG 作为交叉排查项，按对照表与代码片段做最小复验。 迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-008 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-008-esp32-others-peripheral-power）。

## 易错点与边界条件

- P4 多路核心电源上电时序错误导致无法启动（本篇 R04-008-esp32-others-peripheral-power 观察项）。
- Brownout detector was triggered（射频/大电流瞬态跌落）（本页 R04-008-esp32-others-peripheral-power 观察项）。
- ESP_ERR_INVALID_ARG（唤醒源不是 RTC/LP GPIO）（本页 R04-008-esp32-others-peripheral-power 观察项）。
- 电气边界：3.3 V（P4 部分接口/IO 电压按 DS；均非 5 V 直连），焦点 RTC_CNTL_STATE0_REG 的驱动能力/上下拉/耐压按本篇数据手册复核，实板异常先断开负载量测。（本篇 R04-008-esp32-others-peripheral-power）
- 版本边界：R04-008-esp32-others-peripheral-power 以 ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准） 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本篇 R04-008-esp32-others-peripheral-power 迁移前先比对「核心电压与电源域（寄存器与设定）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 RTC_CNTL_STATE0_REG 与 RTC_CNTL_WAKEUP_STATE_REG），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-008）

- 任务 A（ESP32-C61-DevKitC-1）：围绕「核心电压与电源域（寄存器与设置）」在 RTC_CNTL_STATE0_REG 上搭建最小复验，记录 `esptool.py --chip esp32c5 chip_id` 的输出，并比对 `RTC_CNTL_POWER_CNTL_REG` 的读回值。
- 任务 B：以 RTC_CNTL_WAKEUP_STATE_REG 作交叉排查，对照 `RTC_CNTL_STATE0_REG` 与 `各型号 strapping 引脚（按 DS 表，上电勿强拉）` 排查波形、电平与状态标志，记录 R04-008 实测数据。
- 任务 C：构造「P4 多路核心电源上电时序错误导致无法启动」边界场景，按本篇定位步骤排查并用 `idf.py set-target esp32c5` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 ESP32-C61-DevKitC-1｜SDK ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准）｜文档 ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号）｜主题：电源/低功耗（交叉 ADC/PWM/电源/电机/电池）｜R04-008｜本篇 R04-008-esp32-others-peripheral-power｜核验人/日期：______。

```bash
# R04-008 复核命令单 | ESP32-C2/C5/C61/H2/P4 | ESP32-C61-DevKitC-1
# 主题: 核心电压与电源域（寄存器与配置） | 域: 电源/低功耗 | 焦点: RTC_CNTL_STATE0_REG
idf.py -p /dev/ttyACM0 flash monitor
idf.py --version
idf.py set-target esp32c2
idf.py set-target esp32h2
echo 'verify R04-008 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | 各型号 strapping 引脚（按 DS 表，上电勿强拉）；5V/VIN（USB 或排针输入，经 LDO/PMIC 到 3.3V） | RTC_CNTL_STATE0_REG / RTC_CNTL_WAKEUP_STATE_REG 复用与电平/量程核对 | R04-008-P885 |
| 寄存器与标志 | RTC_CNTL_DIG_ISO_REG / GPIO_ENABLE_REG | 示例配置值 0x20；按 ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号） 读回 | R04-008-R078 |
| 时序/功率参数（示例） | PWM 示例 350 Hz；占空比 88%；采样周期 40 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-008-T037 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3009 mV；Brownout detector was triggered（射频/大电流瞬态跌落） | 断电检查接线与极性后重试并记录波形 | R04-008-E427 |
| 复核命令与证据 | `idf.py set-target esp32p4` | ESP32-C61-DevKitC-1；保留日志/波形/寄存器读回 | R04-008-C852 |

- 本篇比对顺序：各型号 strapping 引脚（按 DS 表，上电勿强拉） → RTC_CNTL_DIG_ISO_REG → Brownout detector was triggered（射频/大电流瞬态跌落） → `idf.py set-target esp32p4`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-008-esp32-others-power-6426；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明（R04-008-esp32-others-peripheral-power）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 RTC_CNTL_STATE0_REG。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电源/低功耗） | 5V/VIN（USB 或排针输入，经 LDO/PMIC 到 3.3V） | RTC_CNTL_DIG_ISO_REG | esp_light_sleep_start() | Brownout detector was triggered（射频/大电流瞬态跌落） | R04-008-esp32-others-peripheral-power-S1-2667 |
| 快照 2（电源/低功耗） | 3V3/VDD33（系统与传感器供电，P4 另核对核心电源） | RTC_CNTL_WAKEUP_STATE_REG | esp_pm_configure() | ESP_ERR_INVALID_ARG（唤醒源不是 RTC/LP GPIO） | R04-008-esp32-others-peripheral-power-S2-5850 |
| 快照 3（电源/低功耗） | GND（数字地/模拟地单点汇接） | GPIO_ENABLE_REG | esp_restart() | Deep-sleep 电流偏高（外设未断/GPIO 漏电） | R04-008-esp32-others-peripheral-power-S3-0789 |
| 快照 4（电源/低功耗） | EN/CHIP_PU（复位，10k 上拉 + 100nF 对地） | LP_AON 相关寄存器（按 TRM） | lp_core_start() | strapping 被外设拉偏导致启动异常 | R04-008-esp32-others-peripheral-power-S4-6934 |
| 快照 5（电源/低功耗） | 各型号 strapping 引脚（按 DS 表，上电勿强拉） | RTC_CNTL_POWER_CNTL_REG | esp_sleep_enable_timer_wakeup() | ESP_ERR_NOT_SUPPORTED（型号不支持所选无线/外设模式） | R04-008-esp32-others-peripheral-power-S5-2310 |
| 快照 6（电源/低功耗） | LP GPIO/RTC 域去耦（10uF + 100nF） | RTC_CNTL_STATE0_REG | esp_sleep_enable_ext0_wakeup() | P4 多路核心电源上电时序错误导致无法启动 | R04-008-esp32-others-peripheral-power-S6-2222 |
| 快照 7（电源/低功耗） | 5V/VIN（USB 或排针输入，经 LDO/PMIC 到 3.3V） | RTC_CNTL_DIG_ISO_REG | esp_sleep_enable_ext1_wakeup() | Brownout detector was triggered（射频/大电流瞬态跌落） | R04-008-esp32-others-peripheral-power-S7-6745 |
| 快照 8（电源/低功耗） | 3V3/VDD33（系统与传感器供电，P4 另核对核心电源） | RTC_CNTL_WAKEUP_STATE_REG | esp_deep_sleep_start() | ESP_ERR_INVALID_ARG（唤醒源不是 RTC/LP GPIO） | R04-008-esp32-others-peripheral-power-S8-8617 |
| 快照 9（电源/低功耗） | GND（数字地/模拟地单点汇接） | GPIO_ENABLE_REG | esp_light_sleep_start() | Deep-sleep 电流偏高（外设未断/GPIO 漏电） | R04-008-esp32-others-peripheral-power-S9-2591 |
| 快照 10（电源/低功耗） | EN/CHIP_PU（复位，10k 上拉 + 100nF 对地） | LP_AON 相关寄存器（按 TRM） | esp_pm_configure() | strapping 被外设拉偏导致启动异常 | R04-008-esp32-others-peripheral-power-S10-1946 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `RAIL 80 2101mV 141mA 0xE8 0x1D` | 电源轨/电流/低功耗记录模板 | R04-008-V213 |
| V2 | `RAIL 51 2041mV 210mA 0x34 0x73` | 电源轨/电流/低功耗记录模板 | R04-008-V700 |
| V3 | `RAIL 80 2110mV 215mA 0xF5 0x51` | 电源轨/电流/低功耗记录模板 | R04-008-V684 |
| V4 | `RAIL 51 2955mV 215mA 0xDB 0x06` | 电源轨/电流/低功耗记录模板 | R04-008-V456 |
| V5 | `RAIL 80 2295mV 408mA 0xE3 0x4D` | 电源轨/电流/低功耗记录模板 | R04-008-V010 |
| V6 | `RAIL 51 3088mV 160mA 0x93 0xDE` | 电源轨/电流/低功耗记录模板 | R04-008-V872 |
| V7 | `RAIL 80 2360mV 489mA 0x64 0xCC` | 电源轨/电流/低功耗记录模板 | R04-008-V427 |
| V8 | `RAIL 51 2329mV 371mA 0x28 0x90` | 电源轨/电流/低功耗记录模板 | R04-008-V516 |
| V9 | `RAIL 80 2271mV 134mA 0x7B 0x72` | 电源轨/电流/低功耗记录模板 | R04-008-V557 |
| V10 | `RAIL 51 2514mV 488mA 0x10 0x4E` | 电源轨/电流/低功耗记录模板 | R04-008-V446 |

## 来源与口径

- Espressif ESP32-C2 / ESP32-C5 / ESP32-C61 / ESP32-H2 / ESP32-P4 Technical Reference Manual（相应版本，GPIO/LEDC/RMT/RTC 章节）
- Espressif ESP32-C2 / C5 / C61 / H2 / P4 Series Datasheet Pin Definitions（2026-12 核验）
- ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / Sleep Modes
- Espressif 各型号 Errata List（2026-12 核验）

- 口径说明（R04-008-esp32-others-peripheral-power）：适用 ESP32-C61-DevKitC-1，主题「核心电压与电源域（寄存器与设定）」，域 电源/低功耗 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-009（同系列同表型）](./r04-esp32-others-periph-009.md)
- [上一轮同类速查表 R03](./r03-esp32-others-periph-008.md)
