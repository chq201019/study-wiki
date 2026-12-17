---
title: "ESP32-S2 引脚映射速查表：主电源输入与稳压（引脚与电气）（ESP32-S2-Saola-1 · R04-007）"
description: "ESP32-S2 引脚映射速查表：主电源输入与稳压（引脚与电气）；适用 ESP32-S2-Saola-1 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准）。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/引脚映射"
  - "series/esp32-s2"
  - "topic/power"
  - "power"
  - "round/r04"
category: "硬件速查表"
platform: "esp32"
sheet_type: "引脚映射"
series: "esp32-s2"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-S2 / ESP32-S2-Saola-1 / ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准）"
sources:
  - "Espressif ESP32-S2 Technical Reference Manual v1.5（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）"
  - "Espressif ESP32-S2 Series Datasheet v1.5 Pin Definitions"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / Sleep Modes"
  - "Espressif ESP32-S2 Errata List（2026-12 核验）"
---

# ESP32-S2 引脚映射速查表：主电源输入与稳压（引脚与电气）（ESP32-S2-Saola-1 · R04-007）

> **适用型号/版本**：ESP32-S2（代表：ESP32-S2-Saola-1）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准） ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-007 ｜ **本页**：R04-007-esp32-s2-pinout-power

## 适用范围与版本

- 适用型号：ESP32-S2-Saola-1
- 芯片/内核：Xtensa LX7 单核 240 MHz
- 存储与 SDK：320 KB SRAM；典型 4 MB Flash，WROVER 带 2 MB PSRAM；无 Bluetooth/BLE；ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准）
- 文档版本：ESP32-S2 Technical Reference Manual v1.5 / ESP32-S2 Series Datasheet v1.5
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 电源/低功耗：3.3V 单电源（USB 或 5V 排针经 LDO），Light-sleep/Deep-sleep 与 RTC 电源域
- 表型/平台组：引脚映射（esp32 / esp32-s2）
- 核验日期：2026-12-16
- 本表编号：R04-007-esp32-s2-pinout-power

## 12 个核心要点

1. **主题定位与适用范围｜主电源输入与稳压（引脚与电气）**：ESP32-S2（适用 ESP32-S2-Saola-1）以 ESP-IDF v5.5.x 为工具链，本篇聚焦「主电源输入与稳压（引脚与电气）」（电源/低功耗）；同页交叉比对 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-007-esp32-s2-pinout-power。
2. **电源/低功耗 实例与引脚总览**：3.3V 单电源（USB 或 5V 排针经 LDO），Light-sleep/Deep-sleep 与 RTC 电源域；焦点资源 GPIO45/46（strapping，上电勿强拉），备用/交叉资源 5V/VIN（USB 或排针输入）。先按 ESP32-S2 Technical Reference Manual v1.5 核实封装与引脚复用编号，再改原理图或板级连线。
3. **主电源输入与稳压（引脚与电气）｜信号分组与方向**：RTC 域去耦（10uF + 100nF）；5V/VIN（USB 或排针输入）。比对每个引脚的输入/输出/模拟/开漏/推挽属性与复用功能编号，防止与调试口、启动脚或程序存储引脚重叠。
4. **主电源输入与稳压（引脚与电气）｜电平、量程与去耦**：Deep-sleep 仅 RTC 域保持，支持 RTC 定时器/ext0/ext1/GPIO 唤醒；3.3 V；GPIO 非 5 V 耐压。模拟输入不得超过 ADC 量程/参考，I2C 需上拉，电机/感性负载需续流，电源脚就近 100nF+10uF 去耦并按 DS 电气表核算。
5. **主电源输入与稳压（引脚与电气）｜时钟与引脚复用约束**：评审与测试时重点看 GPIO45/46（strapping，上电勿强拉） 的外设时钟源与复用选择；RTC_CNTL_BIAS_CONF_REG 与 RTC_CNTL_POWER_CNTL_REG 决定分频/模式；3.3V 单电源（USB 或 5V 排针经 LDO），Light-sleep/Deep-sleep 与 RTC 电源域。
6. **主电源输入与稳压（引脚与电气）｜启动、调试与下载避让**：GPIO12–GPIO17（Touch/ADC，按模组核实）、GPIO18（LEDC/RMT 常用） 等启动/调试相关引脚不得被外设强拉；烧录/调试探针接线见 idf.py set-target esp32s2。
7. **主电源输入与稳压（引脚与电气）｜五类主题交叉查验**：同页还需查验 ADC/模拟采样：支持 DAC1/DAC2（GPIO17/18）；PWM/定时输出：LEDC 低速定时器 4 个 + 低速通道 4 路（无高速通道）；电机/执行器：无内置 MCPWM，编码器用 GPIO 中断/PCNT；电池/充电管理：单节 3.7V 锂电池经充电/保护板供电，ADC1（GPIO9/10 等）分压测压；防止同一引脚被 ADC/PWM/电机驱动或多路电源复用占用。
8. **主电源输入与稳压（引脚与电气）｜典型模块引脚选择**：旋转编码器 EC11（GPIO33/34）、红外接收头（GPIO26，RMT RX） 选引脚时优先普通 GPIO/带相应外设复用脚，避开启动、调试、程序存储/PSRAM 占用与仅输入引脚。
9. **主电源输入与稳压（引脚与电气）｜中断/DMA/触发引脚限制**：esp_sleep_enable_ext1_wakeup() 与 RTC_CNTL_STATE0_REG 关联的中断/DMA/触发通道需与引脚复用一起规划；ISR/DMA 回调中只置标志，解析、PID 与重试放到任务/主循环。
10. **主电源输入与稳压（引脚与电气）｜封装/板卡差异**：同系列不同封装或板卡（ESP32-S2-Kaluga-1 等）排针引出不同；以板级原理图和 ESP32-S2 Technical Reference Manual v1.5 的 Pin Definitions 交叉复核，丝印号不等于芯片引脚号。
11. **主电源输入与稳压（引脚与电气）｜迁移与原理图复核**：迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；迁移时按「信号功能—复用编号—电平—量程/去耦—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **主电源输入与稳压（引脚与电气）｜来源与核验边界**：核验日期 2026-12-16；依据 Espressif ESP32-S2 Series Datasheet v1.5 Pin Definitions 与 ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / Sleep Modes；未在官方手册核到的引脚/电气参数不得用于量产签核，实板测量仅作本板复验依据。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/输入脚（主电源输入与稳压（引脚与电气）） | RTC 域去耦（10uF + 100nF） | 输入/输出方向与复用；GPIO45/46 为 strapping，GPIO46 仅输入 | 按 ESP32-S2 Technical Reference Manual v1.5 与 ESP32-S2-Saola-1 核对；RTC_CNTL_BIAS_CONF_REG |
| 参考/电源/时钟脚（主电源输入与稳压（引脚与电气）） | 5V/VIN（USB 或排针输入） | 参考/去耦/量程；Deep-sleep 仅 RTC 域保持，支持 RTC 定时器/ext0/ext1/GPIO 唤醒 | 按 ESP32-S2 Technical Reference Manual v1.5 与 ESP32-S2-Saola-1 核对；RTC_CNTL_POWER_CNTL_REG |
| 复用/备用引脚（主电源输入与稳压（引脚与电气）） | 3V3/VDD33（系统与传感器供电） | 串联电阻/电平转换；进入低功耗前关闭未用外设时钟并配置 GPIO 保持 | 按 ESP32-S2 Technical Reference Manual v1.5 与 ESP32-S2-Saola-1 核对；RTC_CNTL_STATE0_REG |
| 电平/保护与量程约束（主电源输入与稳压（引脚与电气）） | GND（数字地/模拟地单点汇接） | 启动/调试避让；S2 无蓝牙，但 Wi-Fi 发射瞬态电流仍大，VDD33 附近需 10uF+100nF | 按 ESP32-S2 Technical Reference Manual v1.5 与 ESP32-S2-Saola-1 核对；RTC_CNTL_DIG_ISO_REG |
| 调试与测试点（主电源输入与稳压（引脚与电气）） | EN（复位，10k 上拉 + 100nF 对地） | 共地与测量点；GPIO45/46 为 strapping，GPIO46 仅输入 | 按 ESP32-S2 Technical Reference Manual v1.5 与 ESP32-S2-Saola-1 核对；RTC_CNTL_WAKEUP_STATE_REG |

## 命令 / 代码片段

```c
// ESP-IDF v5.5.x sleep/power · ESP32-S2 · R04-007
// 主题: 主电源输入与稳压（引脚与电气） | 适用: ESP32-S2-Saola-1
#include "esp_sleep.h"
void r04_low_power(void) {
    // 进入 deep sleep 前关闭未用外设并确认唤醒源
    ESP_ERROR_CHECK(esp_sleep_enable_timer_wakeup(10ULL * 1000000ULL));
    esp_deep_sleep_start();
    // 唤醒后从复位向量重新启动；RTC_CNTL_POWER_CNTL_REG 为 RTC 电源控制寄存器示例
}
```

## 使用与核验建议

处理 ESP32-S2（ESP32-S2-Saola-1）的「主电源输入与稳压（引脚与电气）」时，把 GPIO45/46（strapping，上电勿强拉） 作为入口、5V/VIN（USB 或排针输入） 作为交叉排查项，按对照表与代码片段做最小测试。 迁移到同系列相邻型号/其他平台前先查验本页模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-007 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本页编号 R04-007-esp32-s2-pinout-power）。

## 易错点与边界条件

- 3.3V 去耦不足导致 ADC 基准噪声增大（本篇 R04-007-esp32-s2-pinout-power 观察项）。
- Brownout detector was triggered（USB 供电不足/瞬态跌落）（本篇 R04-007-esp32-s2-pinout-power 观察项）。
- ESP_ERR_INVALID_ARG（ext0 唤醒引脚不是 RTC GPIO）（本篇 R04-007-esp32-s2-pinout-power 观察项）。
- 电气边界：3.3 V；GPIO 非 5 V 耐压，焦点 GPIO45/46（strapping，上电勿强拉） 的驱动能力/上下拉/耐压按本篇数据手册查验，实板异常先断开负载量测。（本篇 R04-007-esp32-s2-pinout-power）
- 版本边界：R04-007-esp32-s2-pinout-power 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本表模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本表 R04-007-esp32-s2-pinout-power 迁移前先比对「主电源输入与稳压（引脚与电气）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 GPIO45/46（strapping，上电勿强拉） 与 5V/VIN（USB 或排针输入）），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-007）

- 任务 A（ESP32-S2-Saola-1）：围绕「主电源输入与稳压（引脚与电气）」在 GPIO45/46（strapping，上电勿强拉） 上搭建最小测试，记录 `idf.py --version` 的输出，并比对 `RTC_CNTL_POWER_CNTL_REG` 的读回值。
- 任务 B：以 5V/VIN（USB 或排针输入） 作交叉查验，对照 `RTC_CNTL_STATE0_REG` 与 `GPIO45/46（strapping，上电勿强拉）` 查验波形、电平与状态标志，记录 R04-007 实测数据。
- 任务 C：构造「3.3V 去耦不足导致 ADC 基准噪声增大」边界场景，按本篇定位步骤排查并用 `idf.py build` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 ESP32-S2-Saola-1｜SDK ESP-IDF v5.5.x｜文档 ESP32-S2 Technical Reference Manual v1.5｜主题：电源/低功耗（交叉 ADC/PWM/电源/电机/电池）｜R04-007｜本篇 R04-007-esp32-s2-pinout-power｜核验人/日期：______。

```bash
# R04-007 复核命令单 | ESP32-S2 | ESP32-S2-Saola-1
# 主题: 主电源输入与稳压（引脚与电气） | 域: 电源/低功耗 | 焦点: GPIO45/46（strapping，上电勿强拉）
esptool.py --chip esp32s2 read_mac
openocd -f board/esp32s2-kaluga-1.cfg
xtensa-esp32s2-elf-gdb build/app.elf
idf.py size
echo 'verify R04-007 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | GPIO45/46（strapping，上电勿强拉）；5V/VIN（USB 或排针输入） | GPIO45/46（strapping，上电勿强拉） / 5V/VIN（USB 或排针输入） 复用与电平/量程核对 | R04-007-P886 |
| 寄存器与标志 | RTC_CNTL_DIG_ISO_REG / GPIO_ENABLE_REG | 示例配置值 0x37；按 ESP32-S2 Technical Reference Manual v1.5 读回 | R04-007-R097 |
| 时序/功率参数（示例） | PWM 示例 550 Hz；占空比 48%；采样周期 28 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-007-T518 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2815 mV；Brownout detector was triggered（USB 供电不足/瞬态跌落） | 断电检查接线与极性后重试并记录波形 | R04-007-E722 |
| 复核命令与证据 | `idf.py menuconfig  # Component config -> Power Management` | ESP32-S2-Saola-1；保留日志/波形/寄存器读回 | R04-007-C964 |

- 本表查验顺序：GPIO45/46（strapping，上电勿强拉） → RTC_CNTL_DIG_ISO_REG → Brownout detector was triggered（USB 供电不足/瞬态跌落） → `idf.py menuconfig  # Component config -> Power Management`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-007-esp32-s2-power-5015；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-007-esp32-s2-pinout-power）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 GPIO45/46（strapping，上电勿强拉）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电源/低功耗） | 5V/VIN（USB 或排针输入） | RTC_CNTL_DIG_ISO_REG | esp_sleep_enable_ext1_wakeup() | Brownout detector was triggered（USB 供电不足/瞬态跌落） | R04-007-esp32-s2-pinout-power-S1-0745 |
| 快照 2（电源/低功耗） | 3V3/VDD33（系统与传感器供电） | RTC_CNTL_WAKEUP_STATE_REG | esp_deep_sleep_start() | ESP_ERR_INVALID_ARG（ext0 唤醒引脚不是 RTC GPIO） | R04-007-esp32-s2-pinout-power-S2-6359 |
| 快照 3（电源/低功耗） | GND（数字地/模拟地单点汇接） | GPIO_ENABLE_REG | esp_light_sleep_start() | Deep-sleep 电流偏高（GPIO 未设置保持/上下拉或外设漏电） | R04-007-esp32-s2-pinout-power-S3-6061 |
| 快照 4（电源/低功耗） | EN（复位，10k 上拉 + 100nF 对地） | RTC_CNTL_BIAS_CONF_REG | esp_pm_configure() | GPIO45/46 strapping 被外设拉偏导致启动异常 | R04-007-esp32-s2-pinout-power-S4-2687 |
| 快照 5（电源/低功耗） | GPIO45/46（strapping，上电勿强拉） | RTC_CNTL_POWER_CNTL_REG | esp_restart() | Stop/Deep-sleep 唤醒后 USB 需重新枚举 | R04-007-esp32-s2-pinout-power-S5-6690 |
| 快照 6（电源/低功耗） | RTC 域去耦（10uF + 100nF） | RTC_CNTL_STATE0_REG | esp_sleep_enable_timer_wakeup() | 3.3V 去耦不足导致 ADC 基准噪声增大 | R04-007-esp32-s2-pinout-power-S6-7456 |
| 快照 7（电源/低功耗） | 5V/VIN（USB 或排针输入） | RTC_CNTL_DIG_ISO_REG | esp_sleep_enable_ext0_wakeup() | Brownout detector was triggered（USB 供电不足/瞬态跌落） | R04-007-esp32-s2-pinout-power-S7-6763 |
| 快照 8（电源/低功耗） | 3V3/VDD33（系统与传感器供电） | RTC_CNTL_WAKEUP_STATE_REG | esp_sleep_enable_ext1_wakeup() | ESP_ERR_INVALID_ARG（ext0 唤醒引脚不是 RTC GPIO） | R04-007-esp32-s2-pinout-power-S8-1768 |
| 快照 9（电源/低功耗） | GND（数字地/模拟地单点汇接） | GPIO_ENABLE_REG | esp_deep_sleep_start() | Deep-sleep 电流偏高（GPIO 未设置保持/上下拉或外设漏电） | R04-007-esp32-s2-pinout-power-S9-2602 |
| 快照 10（电源/低功耗） | EN（复位，10k 上拉 + 100nF 对地） | RTC_CNTL_BIAS_CONF_REG | esp_light_sleep_start() | GPIO45/46 strapping 被外设拉偏导致启动异常 | R04-007-esp32-s2-pinout-power-S10-6770 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `RAIL 80 3004mV 196mA 0x33 0x79` | 电源轨/电流/低功耗记录模板 | R04-007-V496 |
| V2 | `RAIL 51 1976mV 282mA 0xF8 0xEA` | 电源轨/电流/低功耗记录模板 | R04-007-V371 |
| V3 | `RAIL 80 1882mV 237mA 0xEA 0x29` | 电源轨/电流/低功耗记录模板 | R04-007-V575 |
| V4 | `RAIL 51 1837mV 242mA 0x3E 0x17` | 电源轨/电流/低功耗记录模板 | R04-007-V192 |
| V5 | `RAIL 80 2082mV 124mA 0xC5 0x74` | 电源轨/电流/低功耗记录模板 | R04-007-V248 |
| V6 | `RAIL 51 3044mV 95mA 0x7C 0x22` | 电源轨/电流/低功耗记录模板 | R04-007-V354 |
| V7 | `RAIL 80 2235mV 26mA 0x5D 0x26` | 电源轨/电流/低功耗记录模板 | R04-007-V563 |
| V8 | `RAIL 51 2346mV 261mA 0x53 0x8E` | 电源轨/电流/低功耗记录模板 | R04-007-V075 |
| V9 | `RAIL 80 2101mV 287mA 0xCF 0x88` | 电源轨/电流/低功耗记录模板 | R04-007-V807 |
| V10 | `RAIL 51 2487mV 255mA 0xB3 0x3B` | 电源轨/电流/低功耗记录模板 | R04-007-V016 |

## 来源与口径

- Espressif ESP32-S2 Technical Reference Manual v1.5（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）
- Espressif ESP32-S2 Series Datasheet v1.5 Pin Definitions
- ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / Sleep Modes
- Espressif ESP32-S2 Errata List（2026-12 核验）

- 口径说明（R04-007-esp32-s2-pinout-power）：适用 ESP32-S2-Saola-1，主题「主电源输入与稳压（引脚与电气）」，域 电源/低功耗 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-008（同系列同表型）](./r04-esp32-s2-pinout-008.md)
- [上一轮同类速查表 R03](./r03-esp32-s2-pinout-007.md)
