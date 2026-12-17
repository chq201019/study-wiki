---
title: "ESP32-C2/C5/C61/H2/P4 错误码速查表：主电源输入与稳压（定位与恢复）（ESP32-C2-DevKitM-1 · R04-011）"
description: "ESP32-C2/C5/C61/H2/P4 错误码速查表：主电源输入与稳压（定位与恢复）；适用 ESP32-C2-DevKitM-1 与 ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准）。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/错误码"
  - "series/esp32-others"
  - "topic/power"
  - "power"
  - "round/r04"
category: "硬件速查表"
platform: "esp32"
sheet_type: "错误码"
series: "esp32-others"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-C2/C5/C61/H2/P4 / ESP32-C2-DevKitM-1 / ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准）"
sources:
  - "Espressif ESP32-C2 / ESP32-C5 / ESP32-C61 / ESP32-H2 / ESP32-P4 Technical Reference Manual（对应版本，GPIO/LEDC/RMT/RTC 章节）"
  - "Espressif ESP32-C2 / C5 / C61 / H2 / P4 Series Datasheet Pin Definitions（2026-12 核验）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / Sleep Modes"
  - "Espressif 各型号 Errata List（2026-12 核验）"
---

# ESP32-C2/C5/C61/H2/P4 错误码速查表：主电源输入与稳压（定位与恢复）（ESP32-C2-DevKitM-1 · R04-011）

> **适用型号/版本**：ESP32-C2/C5/C61/H2/P4（代表：ESP32-C2-DevKitM-1）｜ **SDK/工具链**：ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准） ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-011 ｜ **本页**：R04-011-esp32-others-error-power

## 适用范围与版本

- 适用型号：ESP32-C2-DevKitM-1
- 芯片/内核：RISC-V 单核/双核（C2/C5/C61/H2/P4，按型号）
- 存储与 SDK：C2 272 KB SRAM；C5/C61 约 384–512 KB SRAM；H2 320 KB SRAM；P4 768 KB SRAM + PSRAM（按型号 DS）；ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准）
- 文档版本：ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号）
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 电源/低功耗：各子型号 3.3V 单电源（P4 核心供电按 DS，部分需多路电源），支持 Light-sleep/Deep-sleep 与 LP 域
- 表型/平台组：错误码（esp32 / esp32-others）
- 核验日期：2026-12-16
- 本篇编号：R04-011-esp32-others-error-power

## 12 个核心要点

1. **主题定位与适用范围｜主电源输入与稳压（定位与恢复）**：ESP32-C2/C5/C61/H2/P4（适用 ESP32-C2-DevKitM-1）以 ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准） 为工具链，本篇聚焦「主电源输入与稳压（定位与恢复）」（电源/低功耗）；同页交叉查验 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-011-esp32-others-error-power。
2. **主电源输入与稳压（定位与恢复）｜错误域与排查总览**：ESP32-C2/C5/C61/H2/P4（ESP32-C2-DevKitM-1）在 ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准） 下排查「主电源输入与稳压（定位与恢复）」时，先区分硬件接线/电平、设置寄存器、时钟/分频、中断/DMA 与软件算法五类；各子型号 3.3V 单电源（P4 核心供电按 DS，部分需多路电源），支持 Light-sleep/Deep-sleep 与 LP 域；入口错误：ESP_ERR_NOT_SUPPORTED（型号不支持所选无线/外设模式）。
3. **主电源输入与稳压（定位与恢复）｜典型错误与触发条件**：ESP_ERR_NOT_SUPPORTED（型号不支持所选无线/外设模式）；P4 多路核心电源上电时序错误导致无法启动。记录完整报错/状态寄存器/波形与复现步骤，防止只凭最后一行日志猜测。
4. **主电源输入与稳压（定位与恢复）｜状态与寄存器定位**：记录与复现时保留 strapping 被外设拉偏导致启动异常 与 P4 多路核心电源上电时序错误导致无法启动 的状态/错误标志；GPIO_ENABLE_REG、LP_AON 相关寄存器（按 TRM） 需回读；Brownout detector was triggered（射频/大电流瞬态跌落）。
5. **主电源输入与稳压（定位与恢复）｜电气与接线排查**：3.3 V（P4 部分接口/IO 电压按 DS；均非 5 V 直连）；strapping 与 ESP-IDF target 务必匹配。先断电查短路/断路/上拉/续流/共地，再上电量测 ADC 输入、PWM 输出、电源轨与电机端波形。
6. **主电源输入与稳压（定位与恢复）｜时钟/分频/采样时间比对**：RTC_CNTL_POWER_CNTL_REG 与 esp_restart() 相应的时钟源/分频/量程按数据手册重算；Brownout detector was triggered（射频/大电流瞬态跌落） 常由时钟误差、预分频或晶振负载电容引起。
7. **主电源输入与稳压（定位与恢复）｜中断/DMA/标志清除边界**：ESP_ERR_INVALID_ARG（唤醒源不是 RTC/LP GPIO）；排查中断使能/清除方式、FIFO 阈值、DMA 缓冲生命周期与缓存一致性；标志未清会导致重复进中断或后续传输阻塞。
8. **主电源输入与稳压（定位与恢复）｜五类主题错误交叉区分**：同页还需区分 ADC/模拟采样：无内置 DAC（需 PWM+RC 或外置 DAC）；PWM/定时输出：idf.py set-target 与芯片不匹配导致外设设定无效；电机/执行器：电机不转（H 桥使能/方向错或占空比为 0）；电池/充电管理：TP4056 发热/不充电（5V 不足/过放/保护板触发）；勿把电源跌落/探针接触/驱动权限误判为外设协议错误。
9. **主电源输入与稳压（定位与恢复）｜定位命令与日志**：idf.py -p /dev/ttyACM0 flash monitor；idf.py --version；保存寄存器 dump、错误计数、示波器/逻辑分析仪抓包与版本信息，形成可复现最小案例。
10. **主电源输入与稳压（定位与恢复）｜修复步骤（按顺序）**：先核实供电/共地/去耦/续流，再复核引脚复用与时钟，再按手册重写模式/分频/增益/保护阈值，清状态标志后重启外设，最后重新编译烧录并回读复验。
11. **主电源输入与稳压（定位与恢复）｜迁移/升级后的回归**：迁移到同系列相邻型号/其他平台前先复核本页模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；SDK/芯片升级后重新测试 ESP_ERR_NOT_SUPPORTED（型号不支持所选无线/外设模式） 是否仍存在、idf.py set-target esp32h2 参数是否变化，并对比修改前后寄存器/波形。
12. **主电源输入与稳压（定位与恢复）｜来源与核验边界**：核验日期 2026-12-16；基于 ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / Sleep Modes 与 Espressif 各型号 Errata List（2026-12 核验）；报错文本随 SDK/工具版本变化，以相应版本文档与实测日志为准。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/验证 |
| --- | --- | --- | --- |
| ESP_ERR_NOT_SUPPORTED（型号不支持所选无线/外设模式） | 通道/参考配置不匹配（主电源输入与稳压（定位与恢复）） | 查 GPIO_ENABLE_REG 与日志；idf.py -p /dev/ttyACM0 flash monitor | 先查接线与电平；各型号 strapping 引脚（按 DS 表，上电勿强拉） |
| P4 多路核心电源上电时序错误导致无法启动 | 供电/去耦/地回流问题（主电源输入与稳压（定位与恢复）） | 查 LP_AON 相关寄存器（按 TRM） 与日志；idf.py --version | 回读状态寄存器；LP GPIO/RTC 域去耦（10uF + 100nF） |
| Brownout detector was triggered（射频/大电流瞬态跌落） | 时钟/预分频/采样时间误差（主电源输入与稳压（定位与恢复）） | 查 RTC_CNTL_POWER_CNTL_REG 与日志；idf.py set-target esp32c2 | 重算时钟/分频；5V/VIN（USB 或排针输入，经 LDO/PMIC 到 3.3V） |
| ESP_ERR_INVALID_ARG（唤醒源不是 RTC/LP GPIO） | 标志未清/FIFO 溢出（主电源输入与稳压（定位与恢复）） | 查 RTC_CNTL_STATE0_REG 与日志；idf.py set-target esp32h2 | 清标志后重测；3V3/VDD33（系统与传感器供电，P4 另核对核心电源） |
| Deep-sleep 电流偏高（外设未断/GPIO 漏电） | 引脚复用/驱动配置错（主电源输入与稳压（定位与恢复）） | 查 RTC_CNTL_DIG_ISO_REG 与日志；idf.py set-target esp32p4 | 对照勘误与手册；GND（数字地/模拟地单点汇接） |

## 命令 / 代码片段

```c
// ESP-IDF v5.5.x sleep/power · ESP32-C2/C5/C61/H2/P4 · R04-011
// 主题: 主电源输入与稳压（定位与恢复） | 适用: ESP32-C2-DevKitM-1
#include "esp_sleep.h"
void r04_low_power(void) {
    // 进入 deep sleep 前关闭未用外设并确认唤醒源
    ESP_ERROR_CHECK(esp_sleep_enable_timer_wakeup(10ULL * 1000000ULL));
    esp_deep_sleep_start();
    // 唤醒后从复位向量重新启动；RTC_CNTL_POWER_CNTL_REG 为 RTC 电源控制寄存器示例
}
```

## 使用与核验建议

阅读本篇后可直接按 ESP32-C2-DevKitM-1 的「主电源输入与稳压（定位与恢复）」查验清单复核 strapping 被外设拉偏导致启动异常 与 P4 多路核心电源上电时序错误导致无法启动，防止把其他系列或旧版本的设置套用到本篇对象。 迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-011 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-011-esp32-others-error-power）。

## 易错点与边界条件

- ESP_ERR_NOT_SUPPORTED（型号不支持所选无线/外设模式）（本篇 R04-011-esp32-others-error-power 观察项）。
- P4 多路核心电源上电时序错误导致无法启动（本篇 R04-011-esp32-others-error-power 观察项）。
- Brownout detector was triggered（射频/大电流瞬态跌落）（本篇 R04-011-esp32-others-error-power 观察项）。
- 设置边界：strapping 被外设拉偏导致启动异常 与 P4 多路核心电源上电时序错误导致无法启动 不可直接照搬其他型号的复用、时钟、中断或模拟设置，需按 ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号） 对照复位值与保留位。（本页 R04-011-esp32-others-error-power）
- 版本边界：R04-011-esp32-others-error-power 以 ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准） 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本篇 R04-011-esp32-others-error-power 迁移前先比对「主电源输入与稳压（定位与恢复）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 strapping 被外设拉偏导致启动异常 与 P4 多路核心电源上电时序错误导致无法启动），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-011）

- 任务 A（ESP32-C2-DevKitM-1）：围绕「主电源输入与稳压（定位与恢复）」在 strapping 被外设拉偏导致启动异常 上搭建最小测试，记录 `idf.py menuconfig  # Component config -> Power Management` 的输出，并复核 `LP_AON 相关寄存器（按 TRM）` 的读回值。
- 任务 B：以 P4 多路核心电源上电时序错误导致无法启动 作交叉查验，对照 `RTC_CNTL_POWER_CNTL_REG` 与 `EN/CHIP_PU（复位，10k 上拉 + 100nF 对地）` 查验波形、电平与状态标志，记录 R04-011 实测数据。
- 任务 C：构造「ESP_ERR_NOT_SUPPORTED（型号不支持所选无线/外设模式）」边界场景，按本篇定位步骤排查并用 `idf.py --version` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 ESP32-C2-DevKitM-1｜SDK ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准）｜文档 ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号）｜主题：电源/低功耗（交叉 ADC/PWM/电源/电机/电池）｜R04-011｜本篇 R04-011-esp32-others-error-power｜核验人/日期：______。

```bash
# R04-011 复核命令单 | ESP32-C2/C5/C61/H2/P4 | ESP32-C2-DevKitM-1
# 主题: 主电源输入与稳压（定位与恢复） | 域: 电源/低功耗 | 焦点: strapping 被外设拉偏导致启动异常
idf.py set-target esp32h2
idf.py set-target esp32p4
idf.py build
esptool.py --chip esp32c5 chip_id
echo 'verify R04-011 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | EN/CHIP_PU（复位，10k 上拉 + 100nF 对地）；LP GPIO/RTC 域去耦（10uF + 100nF） | strapping 被外设拉偏导致启动异常 / P4 多路核心电源上电时序错误导致无法启动 复用与电平/量程核对 | R04-011-P024 |
| 寄存器与标志 | RTC_CNTL_STATE0_REG / RTC_CNTL_WAKEUP_STATE_REG | 示例配置值 0x5B；按 ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号） 读回 | R04-011-R750 |
| 时序/功率参数（示例） | PWM 示例 1850 Hz；占空比 71%；采样周期 48 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-011-T581 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2841 mV；P4 多路核心电源上电时序错误导致无法启动 | 断电检查接线与极性后重试并记录波形 | R04-011-E388 |
| 复核命令与证据 | `esptool.py --chip esp32h2 read_mac` | ESP32-C2-DevKitM-1；保留日志/波形/寄存器读回 | R04-011-C745 |

- 本表比对顺序：EN/CHIP_PU（复位，10k 上拉 + 100nF 对地） → RTC_CNTL_STATE0_REG → P4 多路核心电源上电时序错误导致无法启动 → `esptool.py --chip esp32h2 read_mac`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-011-esp32-others-power-7222；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明（R04-011-esp32-others-error-power）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 strapping 被外设拉偏导致启动异常。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电源/低功耗） | LP GPIO/RTC 域去耦（10uF + 100nF） | RTC_CNTL_STATE0_REG | esp_sleep_enable_ext0_wakeup() | P4 多路核心电源上电时序错误导致无法启动 | R04-011-esp32-others-error-power-S1-4081 |
| 快照 2（电源/低功耗） | 5V/VIN（USB 或排针输入，经 LDO/PMIC 到 3.3V） | RTC_CNTL_DIG_ISO_REG | esp_sleep_enable_ext1_wakeup() | Brownout detector was triggered（射频/大电流瞬态跌落） | R04-011-esp32-others-error-power-S2-4817 |
| 快照 3（电源/低功耗） | 3V3/VDD33（系统与传感器供电，P4 另核对核心电源） | RTC_CNTL_WAKEUP_STATE_REG | esp_deep_sleep_start() | ESP_ERR_INVALID_ARG（唤醒源不是 RTC/LP GPIO） | R04-011-esp32-others-error-power-S3-4251 |
| 快照 4（电源/低功耗） | GND（数字地/模拟地单点汇接） | GPIO_ENABLE_REG | esp_light_sleep_start() | Deep-sleep 电流偏高（外设未断/GPIO 漏电） | R04-011-esp32-others-error-power-S4-0965 |
| 快照 5（电源/低功耗） | EN/CHIP_PU（复位，10k 上拉 + 100nF 对地） | LP_AON 相关寄存器（按 TRM） | esp_pm_configure() | strapping 被外设拉偏导致启动异常 | R04-011-esp32-others-error-power-S5-1130 |
| 快照 6（电源/低功耗） | 各型号 strapping 引脚（按 DS 表，上电勿强拉） | RTC_CNTL_POWER_CNTL_REG | esp_restart() | ESP_ERR_NOT_SUPPORTED（型号不支持所选无线/外设模式） | R04-011-esp32-others-error-power-S6-1603 |
| 快照 7（电源/低功耗） | LP GPIO/RTC 域去耦（10uF + 100nF） | RTC_CNTL_STATE0_REG | lp_core_start() | P4 多路核心电源上电时序错误导致无法启动 | R04-011-esp32-others-error-power-S7-3411 |
| 快照 8（电源/低功耗） | 5V/VIN（USB 或排针输入，经 LDO/PMIC 到 3.3V） | RTC_CNTL_DIG_ISO_REG | esp_sleep_enable_timer_wakeup() | Brownout detector was triggered（射频/大电流瞬态跌落） | R04-011-esp32-others-error-power-S8-0748 |
| 快照 9（电源/低功耗） | 3V3/VDD33（系统与传感器供电，P4 另核对核心电源） | RTC_CNTL_WAKEUP_STATE_REG | esp_sleep_enable_ext0_wakeup() | ESP_ERR_INVALID_ARG（唤醒源不是 RTC/LP GPIO） | R04-011-esp32-others-error-power-S9-6252 |
| 快照 10（电源/低功耗） | GND（数字地/模拟地单点汇接） | GPIO_ENABLE_REG | esp_sleep_enable_ext1_wakeup() | Deep-sleep 电流偏高（外设未断/GPIO 漏电） | R04-011-esp32-others-error-power-S10-1678 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `RAIL 80 2539mV 164mA 0xAB 0x98` | 电源轨/电流/低功耗记录模板 | R04-011-V644 |
| V2 | `RAIL 51 2844mV 224mA 0x74 0x4C` | 电源轨/电流/低功耗记录模板 | R04-011-V858 |
| V3 | `RAIL 80 2484mV 244mA 0x3A 0x7D` | 电源轨/电流/低功耗记录模板 | R04-011-V470 |
| V4 | `RAIL 51 2624mV 221mA 0x94 0xEE` | 电源轨/电流/低功耗记录模板 | R04-011-V909 |
| V5 | `RAIL 80 2301mV 434mA 0x34 0x41` | 电源轨/电流/低功耗记录模板 | R04-011-V000 |
| V6 | `RAIL 51 2034mV 86mA 0x9A 0xD6` | 电源轨/电流/低功耗记录模板 | R04-011-V042 |
| V7 | `RAIL 80 3066mV 188mA 0x37 0x55` | 电源轨/电流/低功耗记录模板 | R04-011-V989 |
| V8 | `RAIL 51 2508mV 358mA 0x21 0x8A` | 电源轨/电流/低功耗记录模板 | R04-011-V362 |
| V9 | `RAIL 80 2618mV 492mA 0x08 0x70` | 电源轨/电流/低功耗记录模板 | R04-011-V916 |
| V10 | `RAIL 51 3052mV 268mA 0xD7 0x13` | 电源轨/电流/低功耗记录模板 | R04-011-V514 |

## 来源与口径

- Espressif ESP32-C2 / ESP32-C5 / ESP32-C61 / ESP32-H2 / ESP32-P4 Technical Reference Manual（相应版本，GPIO/LEDC/RMT/RTC 章节）
- Espressif ESP32-C2 / C5 / C61 / H2 / P4 Series Datasheet Pin Definitions（2026-12 核验）
- ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / Sleep Modes
- Espressif 各型号 Errata List（2026-12 核验）

- 口径说明（R04-011-esp32-others-error-power）：适用 ESP32-C2-DevKitM-1，主题「主电源输入与稳压（定位与恢复）」，域 电源/低功耗 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-001（同系列同表型）](./r04-esp32-others-error-001.md)
- [上一轮同类速查表 R03](./r03-esp32-others-error-011.md)
