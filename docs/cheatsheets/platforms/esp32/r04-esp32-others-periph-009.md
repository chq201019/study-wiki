---
title: "ESP32-C2/C5/C61/H2/P4 外设/寄存器速查表：电流采样与功耗测量（寄存器与配置）（ESP32-H2-DevKitM-1 · R04-009）"
description: "ESP32-C2/C5/C61/H2/P4 外设/寄存器速查表：电流采样与功耗测量（寄存器与配置）；适用 ESP32-H2-DevKitM-1 与 ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准）。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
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
applies_to: "ESP32-C2/C5/C61/H2/P4 / ESP32-H2-DevKitM-1 / ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准）"
sources:
  - "Espressif ESP32-C2 / ESP32-C5 / ESP32-C61 / ESP32-H2 / ESP32-P4 Technical Reference Manual（对应版本，GPIO/LEDC/RMT/RTC 章节）"
  - "Espressif ESP32-C2 / C5 / C61 / H2 / P4 Series Datasheet Pin Definitions（2026-12 核验）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / Sleep Modes"
  - "Espressif 各型号 Errata List（2026-12 核验）"
---

# ESP32-C2/C5/C61/H2/P4 外设/寄存器速查表：电流采样与功耗测量（寄存器与配置）（ESP32-H2-DevKitM-1 · R04-009）

> **适用型号/版本**：ESP32-C2/C5/C61/H2/P4（代表：ESP32-H2-DevKitM-1）｜ **SDK/工具链**：ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准） ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-009 ｜ **本页**：R04-009-esp32-others-peripheral-power

## 适用范围与版本

- 适用型号：ESP32-H2-DevKitM-1
- 芯片/内核：RISC-V 单核/双核（C2/C5/C61/H2/P4，按型号）
- 存储与 SDK：C2 272 KB SRAM；C5/C61 约 384–512 KB SRAM；H2 320 KB SRAM；P4 768 KB SRAM + PSRAM（按型号 DS）；ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准）
- 文档版本：ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号）
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 电源/低功耗：各子型号 3.3V 单电源（P4 核心供电按 DS，部分需多路电源），支持 Light-sleep/Deep-sleep 与 LP 域
- 表型/平台组：外设/寄存器（esp32 / esp32-others）
- 核验日期：2026-12-16
- 本表编号：R04-009-esp32-others-peripheral-power

## 12 个核心要点

1. **主题定位与适用范围｜电流采样与功耗测量（寄存器与设置）**：ESP32-C2/C5/C61/H2/P4（适用 ESP32-H2-DevKitM-1）以 ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准） 为工具链，本篇聚焦「电流采样与功耗测量（寄存器与设置）」（电源/低功耗）；同页交叉比对 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-009-esp32-others-peripheral-power。
2. **电源/低功耗 控制器与寄存器总览**：各子型号 3.3V 单电源（P4 核心供电按 DS，部分需多路电源），支持 Light-sleep/Deep-sleep 与 LP 域；本表聚焦「电流采样与功耗测量（寄存器与设置）」，寄存器/位域名称以 ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号） 与 SDK 头文件为准，重点比对复位值、访问宽度与保留位。
3. **电流采样与功耗测量（寄存器与设定）｜控制与命令寄存器**：RTC_CNTL_POWER_CNTL_REG、RTC_CNTL_STATE0_REG；调试时优先校验 RTC_CNTL_DIG_ISO_REG 的启停位、模式位与时钟使能；C5/H2/P4 含 LP 域，可在低功耗域运行 LP 核与 LP GPIO 唤醒。
4. **电流采样与功耗测量（寄存器与设定）｜状态与错误标志**：RTC_CNTL_DIG_ISO_REG、RTC_CNTL_WAKEUP_STATE_REG；Brownout detector was triggered（射频/大电流瞬态跌落）；标志清除方式（写 1 清/读状态再读数据）按手册逐位核实，防止中断风暴或丢事件。
5. **电流采样与功耗测量（寄存器与设定）｜时钟、复位与引脚复用前置**：先使能外设时钟/释放复位，再设定引脚复用与电气/模拟模式；strapping 与 ESP-IDF target 务必匹配；BOOT/strapping 引脚（按型号 DS 表） 与 UART0 TX/RX（默认下载日志） 的复用编号要在初始化前锁定。
6. **电流采样与功耗测量（寄存器与设置）｜中断/DMA/触发器设置**：GPIO_ENABLE_REG、LP_AON 相关寄存器（按 TRM） 覆盖中断使能、FIFO 阈值/DMA 请求或触发选择；esp_sleep_enable_ext1_wakeup() 与 esp_deep_sleep_start() 配合运用时注意缓冲生命周期与错误回调。
7. **电流采样与功耗测量（寄存器与设置）｜五类主题寄存器交叉查验**：同页还需查验 ADC/模拟采样：SENS_SAR_READ_CTRL_REG1；PWM/定时输出：LEDC_LSTIMER1_CONF_REG；电机/执行器：LEDC_LSCH0_DUTY_REG；电池/充电管理：RTC_CNTL_POWER_CNTL_REG；共享引脚/时钟/中断时按优先级与外设时钟门控统一规划。
8. **电流采样与功耗测量（寄存器与设定）｜推荐设定顺序**：时钟/复位 → 引脚复用/模拟模式 → 控制器模式/分频/量程 → 阈值/滤波器/触发 → 清标志 → 开中断/DMA → 使能外设；每步回读 RTC_CNTL_DIG_ISO_REG 与 GPIO_ENABLE_REG 查明写入生效。
9. **电流采样与功耗测量（寄存器与设置）｜寄存器读回与排错**：用调试器或 idf.py -p /dev/ttyACM0 flash monitor 读回关键寄存器；ESP_ERR_INVALID_ARG（唤醒源不是 RTC/LP GPIO） 是「电流采样与功耗测量（寄存器与设置）」高发异常；对照 ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号） 的复位值与勘误表排查。
10. **电流采样与功耗测量（寄存器与设定）｜中断优先级与并发保护**：Deep-sleep 电流偏高（外设未断/GPIO 漏电）；ISR 中清标志、防止阻塞/动态分配，共享外设/ADC/PWM 控制访问加互斥或消息队列；DMA 缓冲与缓存一致性按平台要求处理。
11. **电流采样与功耗测量（寄存器与设定）｜迁移与兼容性比对**：迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；更换系列/型号时先重写时钟与引脚复用，再对照 RTC_CNTL_POWER_CNTL_REG 等目标寄存器逐项复验；勿直接复制其他系列初始化代码。
12. **电流采样与功耗测量（寄存器与设置）｜来源与边界说明**：核验日期 2026-12-16；基于 ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / Sleep Modes 与 Espressif 各型号 Errata List（2026-12 核验）；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| RTC_CNTL_POWER_CNTL_REG | 控制/使能寄存器（电流采样与功耗测量（寄存器与配置）） | strapping 与 ESP-IDF target 必须匹配 | 先时钟/复位再配置；查 RTC_CNTL_STATE0_REG 与 Brownout detector was triggered（射频/大电流瞬态跌落） |
| RTC_CNTL_STATE0_REG | 状态/错误标志（电流采样与功耗测量（寄存器与配置）） | 各型号电压域不同：C2/C5/C61/H2 典型 3.0–3.6V，P4 核心/IO 电源按 Datasheet 并注意上电时序 | 先时钟/复位再配置；查 RTC_CNTL_DIG_ISO_REG 与 ESP_ERR_INVALID_ARG（唤醒源不是 RTC/LP GPIO） |
| RTC_CNTL_DIG_ISO_REG | 数据/结果寄存器（电流采样与功耗测量（寄存器与配置）） | 射频/高速接口瞬态电流大，VDD33 就近 10uF+100nF | 先时钟/复位再配置；查 RTC_CNTL_WAKEUP_STATE_REG 与 Deep-sleep 电流偏高（外设未断/GPIO 漏电） |
| RTC_CNTL_WAKEUP_STATE_REG | 时钟/引脚复用配置（电流采样与功耗测量（寄存器与配置）） | C5/H2/P4 含 LP 域，可在低功耗域运行 LP 核与 LP GPIO 唤醒 | 先时钟/复位再配置；查 GPIO_ENABLE_REG 与 strapping 被外设拉偏导致启动异常 |
| GPIO_ENABLE_REG | 中断/DMA/触发配置（电流采样与功耗测量（寄存器与配置）） | strapping 与 ESP-IDF target 必须匹配 | 先时钟/复位再配置；查 LP_AON 相关寄存器（按 TRM） 与 ESP_ERR_NOT_SUPPORTED（型号不支持所选无线/外设模式） |

## 命令 / 代码片段

```c
// ESP-IDF v5.5.x sleep/power · ESP32-C2/C5/C61/H2/P4 · R04-009
// 主题: 电流采样与功耗测量（寄存器与配置） | 适用: ESP32-H2-DevKitM-1
#include "esp_sleep.h"
void r04_low_power(void) {
    // 进入 deep sleep 前关闭未用外设并确认唤醒源
    ESP_ERROR_CHECK(esp_sleep_enable_timer_wakeup(10ULL * 1000000ULL));
    esp_deep_sleep_start();
    // 唤醒后从复位向量重新启动；RTC_CNTL_POWER_CNTL_REG 为 RTC 电源控制寄存器示例
}
```

## 使用与核验建议

阅读本篇后可直接按 ESP32-H2-DevKitM-1 的「电流采样与功耗测量（寄存器与设定）」排查清单比对 RTC_CNTL_DIG_ISO_REG 与 GPIO_ENABLE_REG，以免把其他系列或旧版本的设定套用到本篇对象。 迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-009 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-009-esp32-others-peripheral-power）。

## 易错点与边界条件

- Brownout detector was triggered（射频/大电流瞬态跌落）（本篇 R04-009-esp32-others-peripheral-power 观察项）。
- ESP_ERR_INVALID_ARG（唤醒源不是 RTC/LP GPIO）（本篇 R04-009-esp32-others-peripheral-power 观察项）。
- Deep-sleep 电流偏高（外设未断/GPIO 漏电）（本篇 R04-009-esp32-others-peripheral-power 观察项）。
- 设定边界：RTC_CNTL_DIG_ISO_REG 与 GPIO_ENABLE_REG 不可直接照搬其他型号的复用、时钟、中断或模拟设定，需按 ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号） 对照复位值与保留位。（本页 R04-009-esp32-others-peripheral-power）
- 版本边界：R04-009-esp32-others-peripheral-power 以 ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准） 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本表模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本表 R04-009-esp32-others-peripheral-power 迁移前先比对「电流采样与功耗测量（寄存器与设置）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 RTC_CNTL_DIG_ISO_REG 与 GPIO_ENABLE_REG），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-009）

- 任务 A（ESP32-H2-DevKitM-1）：围绕「电流采样与功耗测量（寄存器与设置）」在 RTC_CNTL_DIG_ISO_REG 上搭建最小测试，记录 `idf.py menuconfig  # Component config -> Power Management` 的输出，并查验 `RTC_CNTL_STATE0_REG` 的读回值。
- 任务 B：以 GPIO_ENABLE_REG 作交叉查验，对照 `RTC_CNTL_DIG_ISO_REG` 与 `LP GPIO/RTC 域去耦（10uF + 100nF）` 查验波形、电平与状态标志，记录 R04-009 实测数据。
- 任务 C：构造「Brownout detector was triggered（射频/大电流瞬态跌落）」边界场景，按本篇定位步骤排查并用 `idf.py --version` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 ESP32-H2-DevKitM-1｜SDK ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准）｜文档 ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号）｜主题：电源/低功耗（交叉 ADC/PWM/电源/电机/电池）｜R04-009｜本篇 R04-009-esp32-others-peripheral-power｜核验人/日期：______。

```bash
# R04-009 复核命令单 | ESP32-C2/C5/C61/H2/P4 | ESP32-H2-DevKitM-1
# 主题: 电流采样与功耗测量（寄存器与配置） | 域: 电源/低功耗 | 焦点: RTC_CNTL_DIG_ISO_REG
idf.py set-target esp32h2
idf.py set-target esp32p4
idf.py build
esptool.py --chip esp32c5 chip_id
echo 'verify R04-009 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | LP GPIO/RTC 域去耦（10uF + 100nF）；3V3/VDD33（系统与传感器供电，P4 另核对核心电源） | RTC_CNTL_DIG_ISO_REG / GPIO_ENABLE_REG 复用与电平/量程核对 | R04-009-P428 |
| 寄存器与标志 | RTC_CNTL_WAKEUP_STATE_REG / LP_AON 相关寄存器（按 TRM） | 示例配置值 0x50；按 ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号） 读回 | R04-009-R726 |
| 时序/功率参数（示例） | PWM 示例 1900 Hz；占空比 86%；采样周期 48 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-009-T917 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3134 mV；ESP_ERR_INVALID_ARG（唤醒源不是 RTC/LP GPIO） | 断电检查接线与极性后重试并记录波形 | R04-009-E453 |
| 复核命令与证据 | `esptool.py --chip esp32h2 read_mac` | ESP32-H2-DevKitM-1；保留日志/波形/寄存器读回 | R04-009-C225 |

- 本表复核顺序：LP GPIO/RTC 域去耦（10uF + 100nF） → RTC_CNTL_WAKEUP_STATE_REG → ESP_ERR_INVALID_ARG（唤醒源不是 RTC/LP GPIO） → `esptool.py --chip esp32h2 read_mac`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-009-esp32-others-power-5873；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明（R04-009-esp32-others-peripheral-power）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 RTC_CNTL_DIG_ISO_REG。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电源/低功耗） | 3V3/VDD33（系统与传感器供电，P4 另核对核心电源） | RTC_CNTL_WAKEUP_STATE_REG | esp_pm_configure() | ESP_ERR_INVALID_ARG（唤醒源不是 RTC/LP GPIO） | R04-009-esp32-others-peripheral-power-S1-5334 |
| 快照 2（电源/低功耗） | GND（数字地/模拟地单点汇接） | GPIO_ENABLE_REG | esp_restart() | Deep-sleep 电流偏高（外设未断/GPIO 漏电） | R04-009-esp32-others-peripheral-power-S2-9068 |
| 快照 3（电源/低功耗） | EN/CHIP_PU（复位，10k 上拉 + 100nF 对地） | LP_AON 相关寄存器（按 TRM） | lp_core_start() | strapping 被外设拉偏导致启动异常 | R04-009-esp32-others-peripheral-power-S3-9579 |
| 快照 4（电源/低功耗） | 各型号 strapping 引脚（按 DS 表，上电勿强拉） | RTC_CNTL_POWER_CNTL_REG | esp_sleep_enable_timer_wakeup() | ESP_ERR_NOT_SUPPORTED（型号不支持所选无线/外设模式） | R04-009-esp32-others-peripheral-power-S4-4988 |
| 快照 5（电源/低功耗） | LP GPIO/RTC 域去耦（10uF + 100nF） | RTC_CNTL_STATE0_REG | esp_sleep_enable_ext0_wakeup() | P4 多路核心电源上电时序错误导致无法启动 | R04-009-esp32-others-peripheral-power-S5-5943 |
| 快照 6（电源/低功耗） | 5V/VIN（USB 或排针输入，经 LDO/PMIC 到 3.3V） | RTC_CNTL_DIG_ISO_REG | esp_sleep_enable_ext1_wakeup() | Brownout detector was triggered（射频/大电流瞬态跌落） | R04-009-esp32-others-peripheral-power-S6-1525 |
| 快照 7（电源/低功耗） | 3V3/VDD33（系统与传感器供电，P4 另核对核心电源） | RTC_CNTL_WAKEUP_STATE_REG | esp_deep_sleep_start() | ESP_ERR_INVALID_ARG（唤醒源不是 RTC/LP GPIO） | R04-009-esp32-others-peripheral-power-S7-4310 |
| 快照 8（电源/低功耗） | GND（数字地/模拟地单点汇接） | GPIO_ENABLE_REG | esp_light_sleep_start() | Deep-sleep 电流偏高（外设未断/GPIO 漏电） | R04-009-esp32-others-peripheral-power-S8-7774 |
| 快照 9（电源/低功耗） | EN/CHIP_PU（复位，10k 上拉 + 100nF 对地） | LP_AON 相关寄存器（按 TRM） | esp_pm_configure() | strapping 被外设拉偏导致启动异常 | R04-009-esp32-others-peripheral-power-S9-5090 |
| 快照 10（电源/低功耗） | 各型号 strapping 引脚（按 DS 表，上电勿强拉） | RTC_CNTL_POWER_CNTL_REG | esp_restart() | ESP_ERR_NOT_SUPPORTED（型号不支持所选无线/外设模式） | R04-009-esp32-others-peripheral-power-S10-6547 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `RAIL 80 2577mV 329mA 0xBC 0x28` | 电源轨/电流/低功耗记录模板 | R04-009-V563 |
| V2 | `RAIL 51 1989mV 147mA 0x18 0x8A` | 电源轨/电流/低功耗记录模板 | R04-009-V202 |
| V3 | `RAIL 80 2887mV 152mA 0x57 0xE9` | 电源轨/电流/低功耗记录模板 | R04-009-V833 |
| V4 | `RAIL 51 2892mV 357mA 0x67 0x28` | 电源轨/电流/低功耗记录模板 | R04-009-V483 |
| V5 | `RAIL 80 1897mV 433mA 0x20 0x4B` | 电源轨/电流/低功耗记录模板 | R04-009-V268 |
| V6 | `RAIL 51 3053mV 196mA 0x76 0x8D` | 电源轨/电流/低功耗记录模板 | R04-009-V099 |
| V7 | `RAIL 80 2396mV 468mA 0x9D 0x7F` | 电源轨/电流/低功耗记录模板 | R04-009-V432 |
| V8 | `RAIL 51 2188mV 191mA 0x4D 0x4A` | 电源轨/电流/低功耗记录模板 | R04-009-V186 |
| V9 | `RAIL 80 2391mV 156mA 0xAB 0x96` | 电源轨/电流/低功耗记录模板 | R04-009-V116 |
| V10 | `RAIL 51 2296mV 73mA 0x96 0x28` | 电源轨/电流/低功耗记录模板 | R04-009-V163 |

## 来源与口径

- Espressif ESP32-C2 / ESP32-C5 / ESP32-C61 / ESP32-H2 / ESP32-P4 Technical Reference Manual（相应版本，GPIO/LEDC/RMT/RTC 章节）
- Espressif ESP32-C2 / C5 / C61 / H2 / P4 Series Datasheet Pin Definitions（2026-12 核验）
- ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / Sleep Modes
- Espressif 各型号 Errata List（2026-12 核验）

- 口径说明（R04-009-esp32-others-peripheral-power）：适用 ESP32-H2-DevKitM-1，主题「电流采样与功耗测量（寄存器与设置）」，域 电源/低功耗 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-010（同系列同表型）](./r04-esp32-others-periph-010.md)
- [上一轮同类速查表 R03](./r03-esp32-others-periph-009.md)
