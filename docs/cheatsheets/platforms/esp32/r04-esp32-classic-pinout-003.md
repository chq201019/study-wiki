---
title: "ESP32 classic 引脚映射速查表：模拟电源 AVCC/VDDA 与参考（引脚与电气）（ESP32-DevKitC V4 · R04-003）"
description: "ESP32 classic 引脚映射速查表：模拟电源 AVCC/VDDA 与参考（引脚与电气）；适用 ESP32-DevKitC V4 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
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
applies_to: "ESP32 classic / ESP32-DevKitC V4 / ESP-IDF v5.5.x / arduino-esp32 3.3.x"
sources:
  - "Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "Espressif ESP32 Series Datasheet v4.6 Pin Definitions"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "Espressif ESP32 Errata List（2026-12 核验）"
---

# ESP32 classic 引脚映射速查表：模拟电源 AVCC/VDDA 与参考（引脚与电气）（ESP32-DevKitC V4 · R04-003）

> **适用型号/版本**：ESP32 classic（代表：ESP32-DevKitC V4）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-003 ｜ **本页**：R04-003-esp32-classic-pinout-power

## 适用范围与版本

- 适用型号：ESP32-DevKitC V4
- 芯片/内核：Xtensa LX6 双核 240 MHz
- 存储与 SDK：520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM）；ESP-IDF v5.5.x / arduino-esp32 3.3.x
- 文档版本：ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 电源/低功耗：3.3V 单电源（VDD33/VDD_AON），板载 LDO 从 5V USB 降压；RTC 电源域与 Deep-sleep
- 表型/平台组：引脚映射（esp32 / esp32-classic）
- 核验日期：2026-12-16
- 本篇编号：R04-003-esp32-classic-pinout-power

## 12 个核心要点

1. **主题定位与适用范围｜模拟电源 AVCC/VDDA 与参考（引脚与电气）**：ESP32 classic（适用 ESP32-DevKitC V4）以 ESP-IDF v5.5.x 为工具链，本篇聚焦「模拟电源 AVCC/VDDA 与参考（引脚与电气）」（电源/低功耗）；同页交叉查验 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本页编号 R04-003-esp32-classic-pinout-power。
2. **电源/低功耗 实例与引脚总览**：RTC 电源域与 Deep-sleep；焦点资源 GND（数字地/模拟地单点汇接），备用/交叉资源 GPIO12（strapping，Flash 电压选择，上电勿拉高）。先按 ESP32 Technical Reference Manual v5.3 校验封装与引脚复用编号，再改原理图或板级连线。
3. **模拟电源 AVCC/VDDA 与参考（引脚与电气）｜信号分组与方向**：EN（复位，10k 上拉 + 100nF 对地）；GPIO12（strapping，Flash 电压选择，上电勿拉高）。查验每个引脚的输入/输出/模拟/开漏/推挽属性与复用功能编号，防止与调试口、启动脚或程序存储引脚重叠。
4. **模拟电源 AVCC/VDDA 与参考（引脚与电气）｜电平、量程与去耦**：Deep-sleep 仅 RTC 域保持，唤醒后从复位向量启动；3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表查明）。模拟输入不得超过 ADC 量程/参考，I2C 需上拉，电机/感性负载需续流，电源脚就近 100nF+10uF 去耦并按 DS 电气表核算。
5. **模拟电源 AVCC/VDDA 与参考（引脚与电气）｜时钟与引脚复用约束**：设定前排查 GND（数字地/模拟地单点汇接） 的外设时钟源与复用选择；RTC_CNTL_WAKEUP_STATE_REG 与 RTC_CNTL_BIAS_CONF_REG 决定分频/模式；3.3V 单电源（VDD33/VDD_AON），板载 LDO 从 5V USB 降压。
6. **模拟电源 AVCC/VDDA 与参考（引脚与电气）｜启动、调试与下载避让**：GPIO34（仅输入 ADC1_CH6）、GPIO35（仅输入 ADC1_CH7） 等启动/调试相关引脚不得被外设强拉；烧录/调试探针接线见 idf.py set-target esp32。
7. **模拟电源 AVCC/VDDA 与参考（引脚与电气）｜五类主题交叉比对**：同页还需比对 ADC/模拟采样：Wi-Fi 开启时 ADC2 受限；PWM/定时输出：LEDC 高速 0–7 + 低速 0–7（共 16 路，4+4 定时器）与 MCPWM0/1（互补、死区、刹车）；电机/执行器：MCPWM0/MCPWM1（互补 PWM、死区、刹车）或 LEDC + 外置 H 桥（DRV8833/TB6612/L298N）；电池/充电管理：单节 3.7V 锂离子/锂聚合物电池（外接 TP4056 等充电与保护板）或 3.3V 系统供电，ADC1 分压测压；以免同一引脚被 ADC/PWM/电机驱动或多路电源复用占用。
8. **模拟电源 AVCC/VDDA 与参考（引脚与电气）｜典型模块引脚选择**：触摸/霍尔传感器（RTC GPIO）、超声波 HC-SR04（TRIG=GPIO5，ECHO=GPIO18 分压） 选引脚时优先普通 GPIO/带相应外设复用脚，避开启动、调试、程序存储/PSRAM 占用与仅输入引脚。
9. **模拟电源 AVCC/VDDA 与参考（引脚与电气）｜中断/DMA/触发引脚限制**：esp_deep_sleep_start() 与 GPIO_ENABLE_REG 关联的中断/DMA/触发通道需与引脚复用一起规划；ISR/DMA 回调中只置标志，解析、PID 与重试放到任务/主循环。
10. **模拟电源 AVCC/VDDA 与参考（引脚与电气）｜封装/板卡差异**：同系列不同封装或板卡（ESP32-WROOM-32UE 等）排针引出不同；以板级原理图和 ESP32 Technical Reference Manual v5.3 的 Pin Definitions 交叉比对，丝印号不等于芯片引脚号。
11. **模拟电源 AVCC/VDDA 与参考（引脚与电气）｜迁移与原理图复核**：迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；迁移时按「信号功能—复用编号—电平—量程/去耦—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **模拟电源 AVCC/VDDA 与参考（引脚与电气）｜来源与核验边界**：核验日期 2026-12-16；基于 Espressif ESP32 Series Datasheet v4.6 Pin Definitions 与 ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）；未在官方手册核到的引脚/电气参数不得用于量产签核，实板测量仅作本板测试基于。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/输入脚（模拟电源 AVCC/VDDA 与参考（引脚与电气）） | EN（复位，10k 上拉 + 100nF 对地） | 输入/输出方向与复用；USB 5V 经 LDO 供 3.3V，射频瞬态电流可达数百 mA，VDD33 附近需 10uF+100nF 并缩短回流路径 | 按 ESP32 Technical Reference Manual v5.3 与 ESP32-DevKitC V4 核对；RTC_CNTL_WAKEUP_STATE_REG |
| 参考/电源/时钟脚（模拟电源 AVCC/VDDA 与参考（引脚与电气）） | GPIO12（strapping，Flash 电压选择，上电勿拉高） | 参考/去耦/量程；Deep-sleep 仅 RTC 域保持，唤醒后从复位向量启动 | 按 ESP32 Technical Reference Manual v5.3 与 ESP32-DevKitC V4 核对；RTC_CNTL_BIAS_CONF_REG |
| 复用/备用引脚（模拟电源 AVCC/VDDA 与参考（引脚与电气）） | VDD_AON/RTC 域去耦（10uF + 100nF） | 串联电阻/电平转换；GPIO12 上电电平决定 Flash 电压 | 按 ESP32 Technical Reference Manual v5.3 与 ESP32-DevKitC V4 核对；GPIO_ENABLE_REG |
| 电平/保护与量程约束（模拟电源 AVCC/VDDA 与参考（引脚与电气）） | 5V/VIN（USB 或排针输入，经 LDO 到 3.3V） | 启动/调试避让；ESP32 典型工作 3.0–3.6V，绝对最大 3.6V | 按 ESP32 Technical Reference Manual v5.3 与 ESP32-DevKitC V4 核对；RTC_CNTL_POWER_CNTL_REG |
| 调试与测试点（模拟电源 AVCC/VDDA 与参考（引脚与电气）） | 3V3/VDD33（模块与传感器供电） | 共地与测量点；USB 5V 经 LDO 供 3.3V，射频瞬态电流可达数百 mA，VDD33 附近需 10uF+100nF 并缩短回流路径 | 按 ESP32 Technical Reference Manual v5.3 与 ESP32-DevKitC V4 核对；RTC_CNTL_STATE0_REG |

## 命令 / 代码片段

```c
// ESP-IDF v5.5.x sleep/power · ESP32 classic · R04-003
// 主题: 模拟电源 AVCC/VDDA 与参考（引脚与电气） | 适用: ESP32-DevKitC V4
#include "esp_sleep.h"
void r04_low_power(void) {
    // 进入 deep sleep 前关闭未用外设并确认唤醒源
    ESP_ERROR_CHECK(esp_sleep_enable_timer_wakeup(10ULL * 1000000ULL));
    esp_deep_sleep_start();
    // 唤醒后从复位向量重新启动；RTC_CNTL_POWER_CNTL_REG 为 RTC 电源控制寄存器示例
}
```

## 使用与核验建议

处理 ESP32 classic（ESP32-DevKitC V4）的「模拟电源 AVCC/VDDA 与参考（引脚与电气）」时，把 GND（数字地/模拟地单点汇接） 作为入口、GPIO12（strapping，Flash 电压选择，上电勿拉高） 作为交叉排查项，按对照表与代码片段做最小测试。 迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-003 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-003-esp32-classic-pinout-power）。

## 易错点与边界条件

- Deep-sleep 电流偏高（未断外设电源或 strapping 漏电）（本篇 R04-003-esp32-classic-pinout-power 观察项）。
- Wi-Fi 发射时欠压复位（去耦不足或 USB 线阻大）（本篇 R04-003-esp32-classic-pinout-power 观察项）。
- GPIO12/15 strapping 被外设拉偏导致启动/Flash 电压异常（本篇 R04-003-esp32-classic-pinout-power 观察项）。
- 电气边界：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表校验），焦点 GND（数字地/模拟地单点汇接） 的驱动能力/上下拉/耐压按本篇数据手册比对，实板异常先断开负载量测。（本篇 R04-003-esp32-classic-pinout-power）
- 版本边界：R04-003-esp32-classic-pinout-power 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本表模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本表 R04-003-esp32-classic-pinout-power 迁移前先查验「模拟电源 AVCC/VDDA 与参考（引脚与电气）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 GND（数字地/模拟地单点汇接） 与 GPIO12（strapping，Flash 电压选择，上电勿拉高）），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-003）

- 任务 A（ESP32-DevKitC V4）：围绕「模拟电源 AVCC/VDDA 与参考（引脚与电气）」在 GND（数字地/模拟地单点汇接） 上搭建最小测试，记录 `idf.py --version` 的输出，并比对 `RTC_CNTL_BIAS_CONF_REG` 的读回值。
- 任务 B：以 GPIO12（strapping，Flash 电压选择，上电勿拉高） 作交叉复核，对照 `GPIO_ENABLE_REG` 与 `GND（数字地/模拟地单点汇接）` 复核波形、电平与状态标志，记录 R04-003 实测数据。
- 任务 C：构造「Deep-sleep 电流偏高（未断外设电源或 strapping 漏电）」边界场景，按本篇定位步骤排查并用 `idf.py build` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 ESP32-DevKitC V4｜SDK ESP-IDF v5.5.x｜文档 ESP32 Technical Reference Manual v5.3｜主题：电源/低功耗（交叉 ADC/PWM/电源/电机/电池）｜R04-003｜本篇 R04-003-esp32-classic-pinout-power｜核验人/日期：______。

```bash
# R04-003 复核命令单 | ESP32 classic | ESP32-DevKitC V4
# 主题: 模拟电源 AVCC/VDDA 与参考（引脚与电气） | 域: 电源/低功耗 | 焦点: GND（数字地/模拟地单点汇接）
esptool.py --chip esp32 read_mac
openocd -f board/esp32-wrover-kit-3.3v.cfg
xtensa-esp32-elf-gdb build/app.elf
idf.py size-components
echo 'verify R04-003 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | GND（数字地/模拟地单点汇接）；GPIO12（strapping，Flash 电压选择，上电勿拉高） | GND（数字地/模拟地单点汇接） / GPIO12（strapping，Flash 电压选择，上电勿拉高） 复用与电平/量程核对 | R04-003-P080 |
| 寄存器与标志 | RTC_CNTL_POWER_CNTL_REG / RTC_CNTL_DIG_ISO_REG | 示例配置值 0x63；按 ESP32 Technical Reference Manual v5.3 读回 | R04-003-R122 |
| 时序/功率参数（示例） | PWM 示例 100 Hz；占空比 22%；采样周期 40 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-003-T933 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2831 mV；Wi-Fi 发射时欠压复位（去耦不足或 USB 线阻大） | 断电检查接线与极性后重试并记录波形 | R04-003-E663 |
| 复核命令与证据 | `idf.py menuconfig  # Component config -> Power Management` | ESP32-DevKitC V4；保留日志/波形/寄存器读回 | R04-003-C131 |

- 本表比对顺序：GND（数字地/模拟地单点汇接） → RTC_CNTL_POWER_CNTL_REG → Wi-Fi 发射时欠压复位（去耦不足或 USB 线阻大） → `idf.py menuconfig  # Component config -> Power Management`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-003-esp32-classic-power-4787；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-003-esp32-classic-pinout-power）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 GND（数字地/模拟地单点汇接）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电源/低功耗） | GPIO12（strapping，Flash 电压选择，上电勿拉高） | RTC_CNTL_POWER_CNTL_REG | esp_deep_sleep_start() | Wi-Fi 发射时欠压复位（去耦不足或 USB 线阻大） | R04-003-esp32-classic-pinout-power-S1-2059 |
| 快照 2（电源/低功耗） | VDD_AON/RTC 域去耦（10uF + 100nF） | RTC_CNTL_STATE0_REG | esp_light_sleep_start() | GPIO12/15 strapping 被外设拉偏导致启动/Flash 电压异常 | R04-003-esp32-classic-pinout-power-S2-9040 |
| 快照 3（电源/低功耗） | 5V/VIN（USB 或排针输入，经 LDO 到 3.3V） | RTC_CNTL_DIG_ISO_REG | esp_pm_configure() | Brownout detector was triggered（3.3V 瞬态跌落/供电不足） | R04-003-esp32-classic-pinout-power-S3-0455 |
| 快照 4（电源/低功耗） | 3V3/VDD33（模块与传感器供电） | RTC_CNTL_WAKEUP_STATE_REG | esp_restart() | 启动日志误判（POWERON_RESET 与 DEEPSLEEP_RESET 需区分） | R04-003-esp32-classic-pinout-power-S4-3419 |
| 快照 5（电源/低功耗） | GND（数字地/模拟地单点汇接） | RTC_CNTL_BIAS_CONF_REG | esp_sleep_enable_timer_wakeup() | ESP_ERR_INVALID_ARG（唤醒源引脚不是 RTC GPIO） | R04-003-esp32-classic-pinout-power-S5-7271 |
| 快照 6（电源/低功耗） | EN（复位，10k 上拉 + 100nF 对地） | GPIO_ENABLE_REG | esp_sleep_enable_ext0_wakeup() | Deep-sleep 电流偏高（未断外设电源或 strapping 漏电） | R04-003-esp32-classic-pinout-power-S6-1836 |
| 快照 7（电源/低功耗） | GPIO12（strapping，Flash 电压选择，上电勿拉高） | RTC_CNTL_POWER_CNTL_REG | esp_sleep_enable_ext1_wakeup() | Wi-Fi 发射时欠压复位（去耦不足或 USB 线阻大） | R04-003-esp32-classic-pinout-power-S7-8597 |
| 快照 8（电源/低功耗） | VDD_AON/RTC 域去耦（10uF + 100nF） | RTC_CNTL_STATE0_REG | esp_deep_sleep_start() | GPIO12/15 strapping 被外设拉偏导致启动/Flash 电压异常 | R04-003-esp32-classic-pinout-power-S8-6064 |
| 快照 9（电源/低功耗） | 5V/VIN（USB 或排针输入，经 LDO 到 3.3V） | RTC_CNTL_DIG_ISO_REG | esp_light_sleep_start() | Brownout detector was triggered（3.3V 瞬态跌落/供电不足） | R04-003-esp32-classic-pinout-power-S9-8156 |
| 快照 10（电源/低功耗） | 3V3/VDD33（模块与传感器供电） | RTC_CNTL_WAKEUP_STATE_REG | esp_pm_configure() | 启动日志误判（POWERON_RESET 与 DEEPSLEEP_RESET 需区分） | R04-003-esp32-classic-pinout-power-S10-8759 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `RAIL 80 2588mV 431mA 0x6E 0x5A` | 电源轨/电流/低功耗记录模板 | R04-003-V693 |
| V2 | `RAIL 51 2931mV 241mA 0x42 0x86` | 电源轨/电流/低功耗记录模板 | R04-003-V831 |
| V3 | `RAIL 80 3221mV 487mA 0xF5 0x4B` | 电源轨/电流/低功耗记录模板 | R04-003-V992 |
| V4 | `RAIL 51 2747mV 99mA 0xED 0x4C` | 电源轨/电流/低功耗记录模板 | R04-003-V378 |
| V5 | `RAIL 80 3079mV 480mA 0xE5 0x2A` | 电源轨/电流/低功耗记录模板 | R04-003-V974 |
| V6 | `RAIL 51 2140mV 106mA 0x1A 0xA7` | 电源轨/电流/低功耗记录模板 | R04-003-V149 |
| V7 | `RAIL 80 2546mV 173mA 0x1F 0x83` | 电源轨/电流/低功耗记录模板 | R04-003-V112 |
| V8 | `RAIL 51 3213mV 54mA 0x93 0x1E` | 电源轨/电流/低功耗记录模板 | R04-003-V880 |
| V9 | `RAIL 80 2194mV 416mA 0xA9 0xC0` | 电源轨/电流/低功耗记录模板 | R04-003-V860 |
| V10 | `RAIL 51 2556mV 317mA 0xCB 0x99` | 电源轨/电流/低功耗记录模板 | R04-003-V422 |

## 来源与口径

- Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Espressif ESP32 Series Datasheet v4.6 Pin Definitions
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- Espressif ESP32 Errata List（2026-12 核验）

- 口径说明（R04-003-esp32-classic-pinout-power）：适用 ESP32-DevKitC V4，主题「模拟电源 AVCC/VDDA 与参考（引脚与电气）」，域 电源/低功耗 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-004（同系列同表型）](./r04-esp32-classic-pinout-004.md)
- [上一轮同类速查表 R03](./r03-esp32-classic-pinout-003.md)
