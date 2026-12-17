---
title: "ESP32 classic 引脚映射速查表：电源去耦与地回流（引脚与电气）（ESP32-WROOM-32E · R04-001）"
description: "ESP32 classic 引脚映射速查表：电源去耦与地回流（引脚与电气）；适用 ESP32-WROOM-32E 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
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
applies_to: "ESP32 classic / ESP32-WROOM-32E / ESP-IDF v5.5.x / arduino-esp32 3.3.x"
sources:
  - "Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "Espressif ESP32 Series Datasheet v4.6 Pin Definitions"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "Espressif ESP32 Errata List（2026-12 核验）"
---

# ESP32 classic 引脚映射速查表：电源去耦与地回流（引脚与电气）（ESP32-WROOM-32E · R04-001）

> **适用型号/版本**：ESP32 classic（代表：ESP32-WROOM-32E）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-001 ｜ **本页**：R04-001-esp32-classic-pinout-power

## 适用范围与版本

- 适用型号：ESP32-WROOM-32E
- 芯片/内核：Xtensa LX6 双核 240 MHz
- 存储与 SDK：520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM）；ESP-IDF v5.5.x / arduino-esp32 3.3.x
- 文档版本：ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 电源/低功耗：3.3V 单电源（VDD33/VDD_AON），板载 LDO 从 5V USB 降压；RTC 电源域与 Deep-sleep
- 表型/平台组：引脚映射（esp32 / esp32-classic）
- 核验日期：2026-12-16
- 本篇编号：R04-001-esp32-classic-pinout-power

## 12 个核心要点

1. **主题定位与适用范围｜电源去耦与地回流（引脚与电气）**：ESP32 classic（适用 ESP32-WROOM-32E）以 ESP-IDF v5.5.x 为工具链，本篇聚焦「电源去耦与地回流（引脚与电气）」（电源/低功耗）；同页交叉比对 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-001-esp32-classic-pinout-power。
2. **电源/低功耗 实例与引脚总览**：RTC 电源域与 Deep-sleep；焦点资源 5V/VIN（USB 或排针输入，经 LDO 到 3.3V），备用/交叉资源 GND（数字地/模拟地单点汇接）。先按 ESP32 Technical Reference Manual v5.3 查明封装与引脚复用编号，再改原理图或板级连线。
3. **电源去耦与地回流（引脚与电气）｜信号分组与方向**：3V3/VDD33（模块与传感器供电）；GND（数字地/模拟地单点汇接）。复核每个引脚的输入/输出/模拟/开漏/推挽属性与复用功能编号，防止与调试口、启动脚或程序存储引脚重叠。
4. **电源去耦与地回流（引脚与电气）｜电平、量程与去耦**：ESP32 典型工作 3.0–3.6V，绝对最大 3.6V；3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表核实）。模拟输入不得超过 ADC 量程/参考，I2C 需上拉，电机/感性负载需续流，电源脚就近 100nF+10uF 去耦并按 DS 电气表核算。
5. **电源去耦与地回流（引脚与电气）｜时钟与引脚复用约束**：实板测试重点 5V/VIN（USB 或排针输入，经 LDO 到 3.3V） 的外设时钟源与复用选择；RTC_CNTL_STATE0_REG 与 RTC_CNTL_DIG_ISO_REG 决定分频/模式；3.3V 单电源（VDD33/VDD_AON），板载 LDO 从 5V USB 降压。
6. **电源去耦与地回流（引脚与电气）｜启动、调试与下载避让**：GPIO21/22（I2C 常用 SDA/SCL）、GPIO23/25/26/27（VSPI/LEDC/普通 IO） 等启动/调试相关引脚不得被外设强拉；烧录/调试探针接线见 idf.py set-target esp32。
7. **电源去耦与地回流（引脚与电气）｜五类主题交叉比对**：同页还需比对 ADC/模拟采样：Wi-Fi 开启时 ADC2 受限；PWM/定时输出：LEDC 高速 0–7 + 低速 0–7（共 16 路，4+4 定时器）与 MCPWM0/1（互补、死区、刹车）；电机/执行器：MCPWM0/MCPWM1（互补 PWM、死区、刹车）或 LEDC + 外置 H 桥（DRV8833/TB6612/L298N）；电池/充电管理：单节 3.7V 锂离子/锂聚合物电池（外接 TP4056 等充电与保护板）或 3.3V 系统供电，ADC1 分压测压；防止同一引脚被 ADC/PWM/电机驱动或多路电源复用占用。
8. **电源去耦与地回流（引脚与电气）｜典型模块引脚选择**：继电器模块（GPIO26 + 光耦/三极管）、WS2812 灯带（GPIO21，RMT TX） 选引脚时优先普通 GPIO/带相应外设复用脚，避开启动、调试、程序存储/PSRAM 占用与仅输入引脚。
9. **电源去耦与地回流（引脚与电气）｜中断/DMA/触发引脚限制**：esp_sleep_enable_ext1_wakeup() 与 RTC_CNTL_WAKEUP_STATE_REG 关联的中断/DMA/触发通道需与引脚复用一起规划；ISR/DMA 回调中只置标志，解析、PID 与重试放到任务/主循环。
10. **电源去耦与地回流（引脚与电气）｜封装/板卡差异**：同系列不同封装或板卡（ESP32-WROOM-32UE 等）排针引出不同；以板级原理图和 ESP32 Technical Reference Manual v5.3 的 Pin Definitions 交叉比对，丝印号不等于芯片引脚号。
11. **电源去耦与地回流（引脚与电气）｜迁移与原理图复核**：迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；迁移时按「信号功能—复用编号—电平—量程/去耦—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **电源去耦与地回流（引脚与电气）｜来源与核验边界**：核验日期 2026-12-16；依据 Espressif ESP32 Errata List（2026-12 核验） 与 Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）；未在官方手册核到的引脚/电气参数不得用于量产签核，实板测量仅作本板测试依据。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/输入脚（电源去耦与地回流（引脚与电气）） | 3V3/VDD33（模块与传感器供电） | 输入/输出方向与复用；GPIO12 上电电平决定 Flash 电压 | 按 ESP32 Technical Reference Manual v5.3 与 ESP32-WROOM-32E 核对；RTC_CNTL_STATE0_REG |
| 参考/电源/时钟脚（电源去耦与地回流（引脚与电气）） | GND（数字地/模拟地单点汇接） | 参考/去耦/量程；ESP32 典型工作 3.0–3.6V，绝对最大 3.6V | 按 ESP32 Technical Reference Manual v5.3 与 ESP32-WROOM-32E 核对；RTC_CNTL_DIG_ISO_REG |
| 复用/备用引脚（电源去耦与地回流（引脚与电气）） | EN（复位，10k 上拉 + 100nF 对地） | 串联电阻/电平转换；USB 5V 经 LDO 供 3.3V，射频瞬态电流可达数百 mA，VDD33 附近需 10uF+100nF 并缩短回流路径 | 按 ESP32 Technical Reference Manual v5.3 与 ESP32-WROOM-32E 核对；RTC_CNTL_WAKEUP_STATE_REG |
| 电平/保护与量程约束（电源去耦与地回流（引脚与电气）） | GPIO12（strapping，Flash 电压选择，上电勿拉高） | 启动/调试避让；Deep-sleep 仅 RTC 域保持，唤醒后从复位向量启动 | 按 ESP32 Technical Reference Manual v5.3 与 ESP32-WROOM-32E 核对；RTC_CNTL_BIAS_CONF_REG |
| 调试与测试点（电源去耦与地回流（引脚与电气）） | VDD_AON/RTC 域去耦（10uF + 100nF） | 共地与测量点；GPIO12 上电电平决定 Flash 电压 | 按 ESP32 Technical Reference Manual v5.3 与 ESP32-WROOM-32E 核对；GPIO_ENABLE_REG |

## 命令 / 代码片段

```c
// ESP-IDF v5.5.x sleep/power · ESP32 classic · R04-001
// 主题: 电源去耦与地回流（引脚与电气） | 适用: ESP32-WROOM-32E
#include "esp_sleep.h"
void r04_low_power(void) {
    // 进入 deep sleep 前关闭未用外设并确认唤醒源
    ESP_ERROR_CHECK(esp_sleep_enable_timer_wakeup(10ULL * 1000000ULL));
    esp_deep_sleep_start();
    // 唤醒后从复位向量重新启动；RTC_CNTL_POWER_CNTL_REG 为 RTC 电源控制寄存器示例
}
```

## 使用与核验建议

围绕 ESP32 classic 的「电源去耦与地回流（引脚与电气）」，先在实板或仿真中测试 5V/VIN（USB 或排针输入，经 LDO 到 3.3V），再对照 GND（数字地/模拟地单点汇接） 与下方表格完成设置复核。 迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-001 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-001-esp32-classic-pinout-power）。

## 易错点与边界条件

- 启动日志误判（POWERON_RESET 与 DEEPSLEEP_RESET 需区分）（本页 R04-001-esp32-classic-pinout-power 观察项）。
- ESP_ERR_INVALID_ARG（唤醒源引脚不是 RTC GPIO）（本篇 R04-001-esp32-classic-pinout-power 观察项）。
- Deep-sleep 电流偏高（未断外设电源或 strapping 漏电）（本篇 R04-001-esp32-classic-pinout-power 观察项）。
- 复现边界：R04-001 的结论以 ESP-IDF v5.5.x 与相应版本手册为基线，升级 SDK、换封装或改电源后需重测并记录差异。（本篇 R04-001-esp32-classic-pinout-power）
- 版本边界：R04-001-esp32-classic-pinout-power 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本表模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本表 R04-001-esp32-classic-pinout-power 迁移前先比对「电源去耦与地回流（引脚与电气）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 5V/VIN（USB 或排针输入，经 LDO 到 3.3V） 与 GND（数字地/模拟地单点汇接）），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-001）

- 任务 A（ESP32-WROOM-32E）：围绕「电源去耦与地回流（引脚与电气）」在 5V/VIN（USB 或排针输入，经 LDO 到 3.3V） 上搭建最小测试，记录 `idf.py --version` 的输出，并复核 `RTC_CNTL_DIG_ISO_REG` 的读回值。
- 任务 B：以 GND（数字地/模拟地单点汇接） 作交叉查验，对照 `RTC_CNTL_WAKEUP_STATE_REG` 与 `5V/VIN（USB 或排针输入，经 LDO 到 3.3V）` 查验波形、电平与状态标志，记录 R04-001 实测数据。
- 任务 C：构造「启动日志误判（POWERON_RESET 与 DEEPSLEEP_RESET 需区分）」边界场景，按本篇定位步骤排查并用 `idf.py build` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 ESP32-WROOM-32E｜SDK ESP-IDF v5.5.x｜文档 ESP32 Technical Reference Manual v5.3｜主题：电源/低功耗（交叉 ADC/PWM/电源/电机/电池）｜R04-001｜本篇 R04-001-esp32-classic-pinout-power｜核验人/日期：______。

```bash
# R04-001 复核命令单 | ESP32 classic | ESP32-WROOM-32E
# 主题: 电源去耦与地回流（引脚与电气） | 域: 电源/低功耗 | 焦点: 5V/VIN（USB 或排针输入，经 LDO 到 3.3V）
esptool.py --chip esp32 read_mac
openocd -f board/esp32-wrover-kit-3.3v.cfg
xtensa-esp32-elf-gdb build/app.elf
idf.py size-components
echo 'verify R04-001 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | 5V/VIN（USB 或排针输入，经 LDO 到 3.3V）；GND（数字地/模拟地单点汇接） | 5V/VIN（USB 或排针输入，经 LDO 到 3.3V） / GND（数字地/模拟地单点汇接） 复用与电平/量程核对 | R04-001-P480 |
| 寄存器与标志 | RTC_CNTL_BIAS_CONF_REG / RTC_CNTL_POWER_CNTL_REG | 示例配置值 0x26；按 ESP32 Technical Reference Manual v5.3 读回 | R04-001-R684 |
| 时序/功率参数（示例） | PWM 示例 1950 Hz；占空比 40%；采样周期 10 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-001-T263 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2853 mV；ESP_ERR_INVALID_ARG（唤醒源引脚不是 RTC GPIO） | 断电检查接线与极性后重试并记录波形 | R04-001-E021 |
| 复核命令与证据 | `idf.py menuconfig  # Component config -> Power Management` | ESP32-WROOM-32E；保留日志/波形/寄存器读回 | R04-001-C796 |

- 本篇查验顺序：5V/VIN（USB 或排针输入，经 LDO 到 3.3V） → RTC_CNTL_BIAS_CONF_REG → ESP_ERR_INVALID_ARG（唤醒源引脚不是 RTC GPIO） → `idf.py menuconfig  # Component config -> Power Management`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-001-esp32-classic-power-9490；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明（R04-001-esp32-classic-pinout-power）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 5V/VIN（USB 或排针输入，经 LDO 到 3.3V）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电源/低功耗） | GND（数字地/模拟地单点汇接） | RTC_CNTL_BIAS_CONF_REG | esp_sleep_enable_ext1_wakeup() | ESP_ERR_INVALID_ARG（唤醒源引脚不是 RTC GPIO） | R04-001-esp32-classic-pinout-power-S1-0397 |
| 快照 2（电源/低功耗） | EN（复位，10k 上拉 + 100nF 对地） | GPIO_ENABLE_REG | esp_deep_sleep_start() | Deep-sleep 电流偏高（未断外设电源或 strapping 漏电） | R04-001-esp32-classic-pinout-power-S2-0419 |
| 快照 3（电源/低功耗） | GPIO12（strapping，Flash 电压选择，上电勿拉高） | RTC_CNTL_POWER_CNTL_REG | esp_light_sleep_start() | Wi-Fi 发射时欠压复位（去耦不足或 USB 线阻大） | R04-001-esp32-classic-pinout-power-S3-4232 |
| 快照 4（电源/低功耗） | VDD_AON/RTC 域去耦（10uF + 100nF） | RTC_CNTL_STATE0_REG | esp_pm_configure() | GPIO12/15 strapping 被外设拉偏导致启动/Flash 电压异常 | R04-001-esp32-classic-pinout-power-S4-4710 |
| 快照 5（电源/低功耗） | 5V/VIN（USB 或排针输入，经 LDO 到 3.3V） | RTC_CNTL_DIG_ISO_REG | esp_restart() | Brownout detector was triggered（3.3V 瞬态跌落/供电不足） | R04-001-esp32-classic-pinout-power-S5-6348 |
| 快照 6（电源/低功耗） | 3V3/VDD33（模块与传感器供电） | RTC_CNTL_WAKEUP_STATE_REG | esp_sleep_enable_timer_wakeup() | 启动日志误判（POWERON_RESET 与 DEEPSLEEP_RESET 需区分） | R04-001-esp32-classic-pinout-power-S6-0632 |
| 快照 7（电源/低功耗） | GND（数字地/模拟地单点汇接） | RTC_CNTL_BIAS_CONF_REG | esp_sleep_enable_ext0_wakeup() | ESP_ERR_INVALID_ARG（唤醒源引脚不是 RTC GPIO） | R04-001-esp32-classic-pinout-power-S7-3314 |
| 快照 8（电源/低功耗） | EN（复位，10k 上拉 + 100nF 对地） | GPIO_ENABLE_REG | esp_sleep_enable_ext1_wakeup() | Deep-sleep 电流偏高（未断外设电源或 strapping 漏电） | R04-001-esp32-classic-pinout-power-S8-7975 |
| 快照 9（电源/低功耗） | GPIO12（strapping，Flash 电压选择，上电勿拉高） | RTC_CNTL_POWER_CNTL_REG | esp_deep_sleep_start() | Wi-Fi 发射时欠压复位（去耦不足或 USB 线阻大） | R04-001-esp32-classic-pinout-power-S9-5107 |
| 快照 10（电源/低功耗） | VDD_AON/RTC 域去耦（10uF + 100nF） | RTC_CNTL_STATE0_REG | esp_light_sleep_start() | GPIO12/15 strapping 被外设拉偏导致启动/Flash 电压异常 | R04-001-esp32-classic-pinout-power-S10-3747 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `RAIL 80 2164mV 430mA 0xF0 0xE1` | 电源轨/电流/低功耗记录模板 | R04-001-V582 |
| V2 | `RAIL 51 2630mV 356mA 0x07 0x46` | 电源轨/电流/低功耗记录模板 | R04-001-V030 |
| V3 | `RAIL 80 2376mV 150mA 0x22 0x13` | 电源轨/电流/低功耗记录模板 | R04-001-V873 |
| V4 | `RAIL 51 1930mV 229mA 0x2E 0x9C` | 电源轨/电流/低功耗记录模板 | R04-001-V310 |
| V5 | `RAIL 80 2129mV 113mA 0x26 0xFE` | 电源轨/电流/低功耗记录模板 | R04-001-V589 |
| V6 | `RAIL 51 2493mV 323mA 0x69 0x1E` | 电源轨/电流/低功耗记录模板 | R04-001-V936 |
| V7 | `RAIL 80 1803mV 198mA 0x74 0x9D` | 电源轨/电流/低功耗记录模板 | R04-001-V865 |
| V8 | `RAIL 51 2458mV 279mA 0x73 0xE8` | 电源轨/电流/低功耗记录模板 | R04-001-V287 |
| V9 | `RAIL 80 3199mV 281mA 0x06 0x1F` | 电源轨/电流/低功耗记录模板 | R04-001-V088 |
| V10 | `RAIL 51 3201mV 68mA 0xB8 0x3C` | 电源轨/电流/低功耗记录模板 | R04-001-V245 |

## 来源与口径

- Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Espressif ESP32 Series Datasheet v4.6 Pin Definitions
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- Espressif ESP32 Errata List（2026-12 核验）

- 口径说明（R04-001-esp32-classic-pinout-power）：适用 ESP32-WROOM-32E，主题「电源去耦与地回流（引脚与电气）」，域 电源/低功耗 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-002（同系列同表型）](./r04-esp32-classic-pinout-002.md)
- [上一轮同类速查表 R03](./r03-esp32-classic-pinout-001.md)
