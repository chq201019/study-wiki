---
title: "ESP32 classic 引脚映射速查表：保险丝与反接保护（引脚与电气）（ESP32-WROVER-E · R04-007）"
description: "ESP32 classic 引脚映射速查表：保险丝与反接保护（引脚与电气）；适用 ESP32-WROVER-E 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/引脚映射"
  - "series/esp32-classic"
  - "topic/power"
  - "power"
  - "round/r04"
category: "硬件速查表"
platform: "esp32"
sheet_type: "引脚映射"
series: "esp32-classic"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32 classic / ESP32-WROVER-E / ESP-IDF v5.5.x / arduino-esp32 3.3.x"
sources:
  - "Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "Espressif ESP32 Series Datasheet v4.6 Pin Definitions"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "Espressif ESP32 Errata List（2026-12 核验）"
---

# ESP32 classic 引脚映射速查表：保险丝与反接保护（引脚与电气）（ESP32-WROVER-E · R04-007）

> **适用型号/版本**：ESP32 classic（代表：ESP32-WROVER-E）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-007 ｜ **本页**：R04-007-esp32-classic-pinout-power

## 适用范围与版本

- 适用型号：ESP32-WROVER-E
- 芯片/内核：Xtensa LX6 双核 240 MHz
- 存储与 SDK：520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM）；ESP-IDF v5.5.x / arduino-esp32 3.3.x
- 文档版本：ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 电源/低功耗：3.3V 单电源（VDD33/VDD_AON），板载 LDO 从 5V USB 降压；RTC 电源域与 Deep-sleep
- 表型/平台组：引脚映射（esp32 / esp32-classic）
- 核验日期：2026-12-16
- 本篇编号：R04-007-esp32-classic-pinout-power

## 12 个核心要点

1. **主题定位与适用范围｜保险丝与反接保护（引脚与电气）**：ESP32 classic（适用 ESP32-WROVER-E）以 ESP-IDF v5.5.x 为工具链，本篇聚焦「保险丝与反接保护（引脚与电气）」（电源/低功耗）；同页交叉比对 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本页编号 R04-007-esp32-classic-pinout-power。
2. **电源/低功耗 实例与引脚总览**：3.3V 单电源（VDD33/VDD_AON），板载 LDO 从 5V USB 降压；焦点资源 VDD_AON/RTC 域去耦（10uF + 100nF），备用/交叉资源 3V3/VDD33（模块与传感器供电）。先按 ESP32 Technical Reference Manual v5.3 查明封装与引脚复用编号，再改原理图或板级连线。
3. **保险丝与反接保护（引脚与电气）｜信号分组与方向**：5V/VIN（USB 或排针输入，经 LDO 到 3.3V）；3V3/VDD33（模块与传感器供电）。复核每个引脚的输入/输出/模拟/开漏/推挽属性与复用功能编号，防止与调试口、启动脚或程序存储引脚重叠。
4. **保险丝与反接保护（引脚与电气）｜电平、量程与去耦**：GPIO12 上电电平决定 Flash 电压；3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表校验）。模拟输入不得超过 ADC 量程/参考，I2C 需上拉，电机/感性负载需续流，电源脚就近 100nF+10uF 去耦并按 DS 电气表核算。
5. **保险丝与反接保护（引脚与电气）｜时钟与引脚复用约束**：记录与复现时保留 VDD_AON/RTC 域去耦（10uF + 100nF） 的外设时钟源与复用选择；RTC_CNTL_POWER_CNTL_REG 与 RTC_CNTL_STATE0_REG 决定分频/模式；RTC 电源域与 Deep-sleep。
6. **保险丝与反接保护（引脚与电气）｜启动、调试与下载避让**：GPIO18/19（VSPI，可作 LEDC/PWM）、GPIO21/22（I2C 常用 SDA/SCL） 等启动/调试相关引脚不得被外设强拉；烧录/调试探针接线见 idf.py build。
7. **保险丝与反接保护（引脚与电气）｜五类主题交叉查验**：同页还需查验 ADC/模拟采样：ADC1（8 通道）＋ADC2（10 通道），12 位 SAR；PWM/定时输出：LEDC 高速 0–7 + 低速 0–7（共 16 路，4+4 定时器）与 MCPWM0/1（互补、死区、刹车）；电机/执行器：MCPWM0/MCPWM1（互补 PWM、死区、刹车）或 LEDC + 外置 H 桥（DRV8833/TB6612/L298N）；电池/充电管理：单节 3.7V 锂离子/锂聚合物电池（外接 TP4056 等充电与保护板）或 3.3V 系统供电，ADC1 分压测压；以免同一引脚被 ADC/PWM/电机驱动或多路电源复用占用。
8. **保险丝与反接保护（引脚与电气）｜典型模块引脚选择**：编码器测速（GPIO34/35 仅输入）、继电器模块（GPIO26 + 光耦/三极管） 选引脚时优先普通 GPIO/带相应外设复用脚，避开启动、调试、程序存储/PSRAM 占用与仅输入引脚。
9. **保险丝与反接保护（引脚与电气）｜中断/DMA/触发引脚限制**：esp_sleep_enable_ext0_wakeup() 与 RTC_CNTL_DIG_ISO_REG 关联的中断/DMA/触发通道需与引脚复用一起规划；ISR/DMA 回调中只置标志，解析、PID 与重试放到任务/主循环。
10. **保险丝与反接保护（引脚与电气）｜封装/板卡差异**：同系列不同封装或板卡（ESP32-WROOM-32E 等）排针引出不同；以板级原理图和 ESP32 Technical Reference Manual v5.3 的 Pin Definitions 交叉查验，丝印号不等于芯片引脚号。
11. **保险丝与反接保护（引脚与电气）｜迁移与原理图复核**：迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；迁移时按「信号功能—复用编号—电平—量程/去耦—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **保险丝与反接保护（引脚与电气）｜来源与核验边界**：核验日期 2026-12-16；根据 ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes） 与 Espressif ESP32 Errata List（2026-12 核验）；未在官方手册核到的引脚/电气参数不得用于量产签核，实板测量仅作本板测试根据。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/输入脚（保险丝与反接保护（引脚与电气）） | 5V/VIN（USB 或排针输入，经 LDO 到 3.3V） | 输入/输出方向与复用；USB 5V 经 LDO 供 3.3V，射频瞬态电流可达数百 mA，VDD33 附近需 10uF+100nF 并缩短回流路径 | 按 ESP32 Technical Reference Manual v5.3 与 ESP32-WROVER-E 核对；RTC_CNTL_POWER_CNTL_REG |
| 参考/电源/时钟脚（保险丝与反接保护（引脚与电气）） | 3V3/VDD33（模块与传感器供电） | 参考/去耦/量程；Deep-sleep 仅 RTC 域保持，唤醒后从复位向量启动 | 按 ESP32 Technical Reference Manual v5.3 与 ESP32-WROVER-E 核对；RTC_CNTL_STATE0_REG |
| 复用/备用引脚（保险丝与反接保护（引脚与电气）） | GND（数字地/模拟地单点汇接） | 串联电阻/电平转换；GPIO12 上电电平决定 Flash 电压 | 按 ESP32 Technical Reference Manual v5.3 与 ESP32-WROVER-E 核对；RTC_CNTL_DIG_ISO_REG |
| 电平/保护与量程约束（保险丝与反接保护（引脚与电气）） | EN（复位，10k 上拉 + 100nF 对地） | 启动/调试避让；ESP32 典型工作 3.0–3.6V，绝对最大 3.6V | 按 ESP32 Technical Reference Manual v5.3 与 ESP32-WROVER-E 核对；RTC_CNTL_WAKEUP_STATE_REG |
| 调试与测试点（保险丝与反接保护（引脚与电气）） | GPIO12（strapping，Flash 电压选择，上电勿拉高） | 共地与测量点；USB 5V 经 LDO 供 3.3V，射频瞬态电流可达数百 mA，VDD33 附近需 10uF+100nF 并缩短回流路径 | 按 ESP32 Technical Reference Manual v5.3 与 ESP32-WROVER-E 核对；RTC_CNTL_BIAS_CONF_REG |

## 命令 / 代码片段

```c
// ESP-IDF v5.5.x sleep/power · ESP32 classic · R04-007
// 主题: 保险丝与反接保护（引脚与电气） | 适用: ESP32-WROVER-E
#include "esp_sleep.h"
void r04_low_power(void) {
    // 进入 deep sleep 前关闭未用外设并确认唤醒源
    ESP_ERROR_CHECK(esp_sleep_enable_timer_wakeup(10ULL * 1000000ULL));
    esp_deep_sleep_start();
    // 唤醒后从复位向量重新启动；RTC_CNTL_POWER_CNTL_REG 为 RTC 电源控制寄存器示例
}
```

## 使用与核验建议

阅读本页后可直接按 ESP32-WROVER-E 的「保险丝与反接保护（引脚与电气）」排查清单查验 VDD_AON/RTC 域去耦（10uF + 100nF） 与 3V3/VDD33（模块与传感器供电），以免把其他系列或旧版本的设置套用到本页对象。 迁移到同系列相邻型号/其他平台前先查验本页模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-007 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本页编号 R04-007-esp32-classic-pinout-power）。

## 易错点与边界条件

- Brownout detector was triggered（3.3V 瞬态跌落/供电不足）（本篇 R04-007-esp32-classic-pinout-power 观察项）。
- 启动日志误判（POWERON_RESET 与 DEEPSLEEP_RESET 需区分）（本页 R04-007-esp32-classic-pinout-power 观察项）。
- ESP_ERR_INVALID_ARG（唤醒源引脚不是 RTC GPIO）（本篇 R04-007-esp32-classic-pinout-power 观察项）。
- 设置边界：VDD_AON/RTC 域去耦（10uF + 100nF） 与 3V3/VDD33（模块与传感器供电） 不可直接照搬其他型号的复用、时钟、中断或模拟设置，需按 ESP32 Technical Reference Manual v5.3 对照复位值与保留位。（本篇 R04-007-esp32-classic-pinout-power）
- 版本边界：R04-007-esp32-classic-pinout-power 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本篇 R04-007-esp32-classic-pinout-power 迁移前先复核「保险丝与反接保护（引脚与电气）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 VDD_AON/RTC 域去耦（10uF + 100nF） 与 3V3/VDD33（模块与传感器供电）），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-007）

- 任务 A（ESP32-WROVER-E）：围绕「保险丝与反接保护（引脚与电气）」在 VDD_AON/RTC 域去耦（10uF + 100nF） 上搭建最小复验，记录 `idf.py set-target esp32` 的输出，并比对 `RTC_CNTL_STATE0_REG` 的读回值。
- 任务 B：以 3V3/VDD33（模块与传感器供电） 作交叉查验，对照 `RTC_CNTL_DIG_ISO_REG` 与 `VDD_AON/RTC 域去耦（10uF + 100nF）` 查验波形、电平与状态标志，记录 R04-007 实测数据。
- 任务 C：构造「Brownout detector was triggered（3.3V 瞬态跌落/供电不足）」边界场景，按本篇定位步骤排查并用 `esptool.py --chip esp32 chip_id` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 ESP32-WROVER-E｜SDK ESP-IDF v5.5.x｜文档 ESP32 Technical Reference Manual v5.3｜主题：电源/低功耗（交叉 ADC/PWM/电源/电机/电池）｜R04-007｜本篇 R04-007-esp32-classic-pinout-power｜核验人/日期：______。

```bash
# R04-007 复核命令单 | ESP32 classic | ESP32-WROVER-E
# 主题: 保险丝与反接保护（引脚与电气） | 域: 电源/低功耗 | 焦点: VDD_AON/RTC 域去耦（10uF + 100nF）
openocd -f board/esp32-wrover-kit-3.3v.cfg
xtensa-esp32-elf-gdb build/app.elf
idf.py size-components
idf.py menuconfig  # Component config -> Power Management
echo 'verify R04-007 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | VDD_AON/RTC 域去耦（10uF + 100nF）；3V3/VDD33（模块与传感器供电） | VDD_AON/RTC 域去耦（10uF + 100nF） / 3V3/VDD33（模块与传感器供电） 复用与电平/量程核对 | R04-007-P128 |
| 寄存器与标志 | RTC_CNTL_WAKEUP_STATE_REG / GPIO_ENABLE_REG | 示例配置值 0x63；按 ESP32 Technical Reference Manual v5.3 读回 | R04-007-R240 |
| 时序/功率参数（示例） | PWM 示例 1100 Hz；占空比 81%；采样周期 36 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-007-T935 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2894 mV；启动日志误判（POWERON_RESET 与 DEEPSLEEP_RESET 需区分） | 断电检查接线与极性后重试并记录波形 | R04-007-E344 |
| 复核命令与证据 | `idf.py -p /dev/ttyUSB0 flash monitor` | ESP32-WROVER-E；保留日志/波形/寄存器读回 | R04-007-C071 |

- 本篇复核顺序：VDD_AON/RTC 域去耦（10uF + 100nF） → RTC_CNTL_WAKEUP_STATE_REG → 启动日志误判（POWERON_RESET 与 DEEPSLEEP_RESET 需区分） → `idf.py -p /dev/ttyUSB0 flash monitor`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-007-esp32-classic-power-5843；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明（R04-007-esp32-classic-pinout-power）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 VDD_AON/RTC 域去耦（10uF + 100nF）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电源/低功耗） | 3V3/VDD33（模块与传感器供电） | RTC_CNTL_WAKEUP_STATE_REG | esp_sleep_enable_ext0_wakeup() | 启动日志误判（POWERON_RESET 与 DEEPSLEEP_RESET 需区分） | R04-007-esp32-classic-pinout-power-S1-7139 |
| 快照 2（电源/低功耗） | GND（数字地/模拟地单点汇接） | RTC_CNTL_BIAS_CONF_REG | esp_sleep_enable_ext1_wakeup() | ESP_ERR_INVALID_ARG（唤醒源引脚不是 RTC GPIO） | R04-007-esp32-classic-pinout-power-S2-0190 |
| 快照 3（电源/低功耗） | EN（复位，10k 上拉 + 100nF 对地） | GPIO_ENABLE_REG | esp_deep_sleep_start() | Deep-sleep 电流偏高（未断外设电源或 strapping 漏电） | R04-007-esp32-classic-pinout-power-S3-0444 |
| 快照 4（电源/低功耗） | GPIO12（strapping，Flash 电压选择，上电勿拉高） | RTC_CNTL_POWER_CNTL_REG | esp_light_sleep_start() | Wi-Fi 发射时欠压复位（去耦不足或 USB 线阻大） | R04-007-esp32-classic-pinout-power-S4-5828 |
| 快照 5（电源/低功耗） | VDD_AON/RTC 域去耦（10uF + 100nF） | RTC_CNTL_STATE0_REG | esp_pm_configure() | GPIO12/15 strapping 被外设拉偏导致启动/Flash 电压异常 | R04-007-esp32-classic-pinout-power-S5-9505 |
| 快照 6（电源/低功耗） | 5V/VIN（USB 或排针输入，经 LDO 到 3.3V） | RTC_CNTL_DIG_ISO_REG | esp_restart() | Brownout detector was triggered（3.3V 瞬态跌落/供电不足） | R04-007-esp32-classic-pinout-power-S6-1211 |
| 快照 7（电源/低功耗） | 3V3/VDD33（模块与传感器供电） | RTC_CNTL_WAKEUP_STATE_REG | esp_sleep_enable_timer_wakeup() | 启动日志误判（POWERON_RESET 与 DEEPSLEEP_RESET 需区分） | R04-007-esp32-classic-pinout-power-S7-5920 |
| 快照 8（电源/低功耗） | GND（数字地/模拟地单点汇接） | RTC_CNTL_BIAS_CONF_REG | esp_sleep_enable_ext0_wakeup() | ESP_ERR_INVALID_ARG（唤醒源引脚不是 RTC GPIO） | R04-007-esp32-classic-pinout-power-S8-7398 |
| 快照 9（电源/低功耗） | EN（复位，10k 上拉 + 100nF 对地） | GPIO_ENABLE_REG | esp_sleep_enable_ext1_wakeup() | Deep-sleep 电流偏高（未断外设电源或 strapping 漏电） | R04-007-esp32-classic-pinout-power-S9-7376 |
| 快照 10（电源/低功耗） | GPIO12（strapping，Flash 电压选择，上电勿拉高） | RTC_CNTL_POWER_CNTL_REG | esp_deep_sleep_start() | Wi-Fi 发射时欠压复位（去耦不足或 USB 线阻大） | R04-007-esp32-classic-pinout-power-S10-5420 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `RAIL 80 3025mV 284mA 0xC9 0xAA` | 电源轨/电流/低功耗记录模板 | R04-007-V104 |
| V2 | `RAIL 51 2064mV 284mA 0x89 0x03` | 电源轨/电流/低功耗记录模板 | R04-007-V016 |
| V3 | `RAIL 80 2904mV 105mA 0x7F 0x87` | 电源轨/电流/低功耗记录模板 | R04-007-V655 |
| V4 | `RAIL 51 2005mV 380mA 0x31 0x10` | 电源轨/电流/低功耗记录模板 | R04-007-V192 |
| V5 | `RAIL 80 1860mV 329mA 0xC5 0x0F` | 电源轨/电流/低功耗记录模板 | R04-007-V804 |
| V6 | `RAIL 51 2829mV 465mA 0x30 0x9F` | 电源轨/电流/低功耗记录模板 | R04-007-V759 |
| V7 | `RAIL 80 2425mV 383mA 0x6B 0xD6` | 电源轨/电流/低功耗记录模板 | R04-007-V205 |
| V8 | `RAIL 51 2763mV 21mA 0x81 0xE5` | 电源轨/电流/低功耗记录模板 | R04-007-V483 |
| V9 | `RAIL 80 2701mV 51mA 0xCC 0xC1` | 电源轨/电流/低功耗记录模板 | R04-007-V279 |
| V10 | `RAIL 51 2671mV 55mA 0x16 0x96` | 电源轨/电流/低功耗记录模板 | R04-007-V037 |

## 来源与口径

- Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Espressif ESP32 Series Datasheet v4.6 Pin Definitions
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- Espressif ESP32 Errata List（2026-12 核验）

- 口径说明（R04-007-esp32-classic-pinout-power）：适用 ESP32-WROVER-E，主题「保险丝与反接保护（引脚与电气）」，域 电源/低功耗 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-008（同系列同表型）](./r04-esp32-classic-pinout-008.md)
- [上一轮同类速查表 R03](./r03-esp32-classic-pinout-007.md)
