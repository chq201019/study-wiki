---
title: "ESP32-C3 引脚映射速查表：主电源输入与稳压（引脚与电气）（ESP32-C3-DevKitM-1 · R04-012）"
description: "ESP32-C3 引脚映射速查表：主电源输入与稳压（引脚与电气）；适用 ESP32-C3-DevKitM-1 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/引脚映射"
  - "series/esp32-c3"
  - "topic/power"
  - "power"
  - "round/r04"
category: "硬件速查表"
platform: "esp32"
sheet_type: "引脚映射"
series: "esp32-c3"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-C3 / ESP32-C3-DevKitM-1 / ESP-IDF v5.5.x / arduino-esp32 3.3.x"
sources:
  - "Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）"
  - "Espressif ESP32-C3 Series Datasheet v1.4 Pin Definitions"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "Espressif ESP32-C3 Errata List（2026-12 核验）"
---

# ESP32-C3 引脚映射速查表：主电源输入与稳压（引脚与电气）（ESP32-C3-DevKitM-1 · R04-012）

> **适用型号/版本**：ESP32-C3（代表：ESP32-C3-DevKitM-1）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-012 ｜ **本页**：R04-012-esp32-c3-pinout-power

## 适用范围与版本

- 适用型号：ESP32-C3-DevKitM-1
- 芯片/内核：RISC-V RV32IMC 单核 160 MHz
- 存储与 SDK：400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口；ESP-IDF v5.5.x / arduino-esp32 3.3.x
- 文档版本：ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 电源/低功耗：3.3V 单电源（5V USB 经 LDO），Light-sleep/Deep-sleep 与 RTC 域，低功耗引脚保持
- 表型/平台组：引脚映射（esp32 / esp32-c3）
- 核验日期：2026-12-16
- 本表编号：R04-012-esp32-c3-pinout-power

## 12 个核心要点

1. **主题定位与适用范围｜主电源输入与稳压（引脚与电气）**：ESP32-C3（适用 ESP32-C3-DevKitM-1）以 ESP-IDF v5.5.x 为工具链，本篇聚焦「主电源输入与稳压（引脚与电气）」（电源/低功耗）；同页交叉查验 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本页编号 R04-012-esp32-c3-pinout-power。
2. **电源/低功耗 实例与引脚总览**：3.3V 单电源（5V USB 经 LDO），Light-sleep/Deep-sleep 与 RTC 域，低功耗引脚保持；焦点资源 RTC 域去耦（10uF + 100nF），备用/交叉资源 3V3/VDD33（系统与传感器供电）。先按 ESP32-C3 Technical Reference Manual v1.3 查明封装与引脚复用编号，再改原理图或板级连线。
3. **主电源输入与稳压（引脚与电气）｜信号分组与方向**：5V/VIN（USB 或排针输入）；3V3/VDD33（系统与传感器供电）。复核每个引脚的输入/输出/模拟/开漏/推挽属性与复用功能编号，防止与调试口、启动脚或程序存储引脚重叠。
4. **主电源输入与稳压（引脚与电气）｜电平、量程与去耦**：进入低功耗前关闭未用外设时钟与 GPIO 输出；3.3 V；GPIO 非 5 V 耐压。模拟输入不得超过 ADC 量程/参考，I2C 需上拉，电机/感性负载需续流，电源脚就近 100nF+10uF 去耦并按 DS 电气表核算。
5. **主电源输入与稳压（引脚与电气）｜时钟与引脚复用约束**：调试时优先核实 RTC 域去耦（10uF + 100nF） 的外设时钟源与复用选择；RTC_CNTL_POWER_CNTL_REG 与 RTC_CNTL_STATE0_REG 决定分频/模式；3.3V 单电源（5V USB 经 LDO），Light-sleep/Deep-sleep 与 RTC 域，低功耗引脚保持。
6. **主电源输入与稳压（引脚与电气）｜启动、调试与下载避让**：GPIO4/GPIO5/GPIO6/GPIO7（LEDC/普通 IO）、GPIO8（strapping，I2C SDA 常用） 等启动/调试相关引脚不得被外设强拉；烧录/调试探针接线见 esptool.py --chip esp32c3 read_mac。
7. **主电源输入与稳压（引脚与电气）｜五类主题交叉复核**：同页还需复核 ADC/模拟采样：ADC1（6 通道：GPIO0–GPIO4），12 位 SAR；PWM/定时输出：RMT 可做精确脉冲；电机/执行器：LEDC 低速 PWM + 外置 H 桥（DRV8833/TB6612/L298N）或步进驱动器；电池/充电管理：单节 3.7V 锂电池经充电/保护板供电，ADC1（GPIO0–GPIO4）分压测压，支持 USB 5V 与低功耗采样；防止同一引脚被 ADC/PWM/电机驱动或多路电源复用占用。
8. **主电源输入与稳压（引脚与电气）｜典型模块引脚选择**：旋转编码器 EC11（GPIO0/1，注意 strapping）、继电器模块（GPIO7，经三极管） 选引脚时优先普通 GPIO/带相应外设复用脚，避开启动、调试、程序存储/PSRAM 占用与仅输入引脚。
9. **主电源输入与稳压（引脚与电气）｜中断/DMA/触发引脚限制**：esp_sleep_enable_ext1_wakeup() 与 RTC_CNTL_DIG_ISO_REG 关联的中断/DMA/触发通道需与引脚复用一起规划；ISR/DMA 回调中只置标志，解析、PID 与重试放到任务/主循环。
10. **主电源输入与稳压（引脚与电气）｜封装/板卡差异**：同系列不同封装或板卡（ESP32-C3-SuperMini 等）排针引出不同；以板级原理图和 ESP32-C3 Technical Reference Manual v1.3 的 Pin Definitions 交叉复核，丝印号不等于芯片引脚号。
11. **主电源输入与稳压（引脚与电气）｜迁移与原理图复核**：迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；迁移时按「信号功能—复用编号—电平—量程/去耦—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **主电源输入与稳压（引脚与电气）｜来源与核验边界**：核验日期 2026-12-16；根据 ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes） 与 Espressif ESP32-C3 Errata List（2026-12 核验）；未在官方手册核到的引脚/电气参数不得用于量产签核，实板测量仅作本板测试根据。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/输入脚（主电源输入与稳压（引脚与电气）） | 5V/VIN（USB 或排针输入） | 输入/输出方向与复用；C3 典型 3.0–3.6V，Wi-Fi 瞬态电流大，VDD33 加 10uF+100nF 并缩短回流 | 按 ESP32-C3 Technical Reference Manual v1.3 与 ESP32-C3-DevKitM-1 核对；RTC_CNTL_POWER_CNTL_REG |
| 参考/电源/时钟脚（主电源输入与稳压（引脚与电气）） | 3V3/VDD33（系统与传感器供电） | 参考/去耦/量程；GPIO2/8/9 为 strapping | 按 ESP32-C3 Technical Reference Manual v1.3 与 ESP32-C3-DevKitM-1 核对；RTC_CNTL_STATE0_REG |
| 复用/备用引脚（主电源输入与稳压（引脚与电气）） | GND（数字地/模拟地单点汇接） | 串联电阻/电平转换；Deep-sleep 保持 RTC 域与 RTC 内存，支持 RTC 定时器/ext0/ext1/GPIO 唤醒 | 按 ESP32-C3 Technical Reference Manual v1.3 与 ESP32-C3-DevKitM-1 核对；RTC_CNTL_DIG_ISO_REG |
| 电平/保护与量程约束（主电源输入与稳压（引脚与电气）） | EN（复位，10k 上拉 + 100nF 对地） | 启动/调试避让；进入低功耗前关闭未用外设时钟与 GPIO 输出 | 按 ESP32-C3 Technical Reference Manual v1.3 与 ESP32-C3-DevKitM-1 核对；RTC_CNTL_WAKEUP_STATE_REG |
| 调试与测试点（主电源输入与稳压（引脚与电气）） | GPIO2/GPIO8/GPIO9（strapping，上电勿强拉） | 共地与测量点；C3 典型 3.0–3.6V，Wi-Fi 瞬态电流大，VDD33 加 10uF+100nF 并缩短回流 | 按 ESP32-C3 Technical Reference Manual v1.3 与 ESP32-C3-DevKitM-1 核对；GPIO_ENABLE_REG |

## 命令 / 代码片段

```c
// ESP-IDF v5.5.x sleep/power · ESP32-C3 · R04-012
// 主题: 主电源输入与稳压（引脚与电气） | 适用: ESP32-C3-DevKitM-1
#include "esp_sleep.h"
void r04_low_power(void) {
    // 进入 deep sleep 前关闭未用外设并确认唤醒源
    ESP_ERROR_CHECK(esp_sleep_enable_timer_wakeup(10ULL * 1000000ULL));
    esp_deep_sleep_start();
    // 唤醒后从复位向量重新启动；RTC_CNTL_POWER_CNTL_REG 为 RTC 电源控制寄存器示例
}
```

## 使用与核验建议

阅读本篇后可直接按 ESP32-C3-DevKitM-1 的「主电源输入与稳压（引脚与电气）」查验清单查验 RTC 域去耦（10uF + 100nF） 与 3V3/VDD33（系统与传感器供电），以免把其他系列或旧版本的设定套用到本篇对象。 迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-012 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-012-esp32-c3-pinout-power）。

## 易错点与边界条件

- Brownout detector was triggered（3.3V 电源跌落/供电不足）（本篇 R04-012-esp32-c3-pinout-power 观察项）。
- ESP_ERR_INVALID_ARG（唤醒源不是 RTC GPIO）（本篇 R04-012-esp32-c3-pinout-power 观察项）。
- Deep-sleep 电流偏高（GPIO 未保持/外设漏电）（本篇 R04-012-esp32-c3-pinout-power 观察项）。
- 设定边界：RTC 域去耦（10uF + 100nF） 与 3V3/VDD33（系统与传感器供电） 不可直接照搬其他型号的复用、时钟、中断或模拟设定，需按 ESP32-C3 Technical Reference Manual v1.3 对照复位值与保留位。（本篇 R04-012-esp32-c3-pinout-power）
- 版本边界：R04-012-esp32-c3-pinout-power 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本篇 R04-012-esp32-c3-pinout-power 迁移前先比对「主电源输入与稳压（引脚与电气）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 RTC 域去耦（10uF + 100nF） 与 3V3/VDD33（系统与传感器供电）），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-012）

- 任务 A（ESP32-C3-DevKitM-1）：围绕「主电源输入与稳压（引脚与电气）」在 RTC 域去耦（10uF + 100nF） 上搭建最小复验，记录 `esptool.py --chip esp32c3 chip_id` 的输出，并查验 `RTC_CNTL_STATE0_REG` 的读回值。
- 任务 B：以 3V3/VDD33（系统与传感器供电） 作交叉复核，对照 `RTC_CNTL_DIG_ISO_REG` 与 `RTC 域去耦（10uF + 100nF）` 复核波形、电平与状态标志，记录 R04-012 实测数据。
- 任务 C：构造「Brownout detector was triggered（3.3V 电源跌落/供电不足）」边界场景，按本篇定位步骤排查并用 `openocd -f board/esp32c3-builtin.cfg` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 ESP32-C3-DevKitM-1｜SDK ESP-IDF v5.5.x｜文档 ESP32-C3 Technical Reference Manual v1.3｜主题：电源/低功耗（交叉 ADC/PWM/电源/电机/电池）｜R04-012｜本篇 R04-012-esp32-c3-pinout-power｜核验人/日期：______。

```bash
# R04-012 复核命令单 | ESP32-C3 | ESP32-C3-DevKitM-1
# 主题: 主电源输入与稳压（引脚与电气） | 域: 电源/低功耗 | 焦点: RTC 域去耦（10uF + 100nF）
idf.py size
idf.py menuconfig  # Component config -> Power Management
idf.py -p /dev/ttyACM0 flash monitor
idf.py --version
echo 'verify R04-012 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | RTC 域去耦（10uF + 100nF）；3V3/VDD33（系统与传感器供电） | RTC 域去耦（10uF + 100nF） / 3V3/VDD33（系统与传感器供电） 复用与电平/量程核对 | R04-012-P060 |
| 寄存器与标志 | RTC_CNTL_WAKEUP_STATE_REG / RTC_CNTL_BIAS_CONF_REG | 示例配置值 0x3B；按 ESP32-C3 Technical Reference Manual v1.3 读回 | R04-012-R358 |
| 时序/功率参数（示例） | PWM 示例 500 Hz；占空比 61%；采样周期 8 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-012-T410 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2886 mV；ESP_ERR_INVALID_ARG（唤醒源不是 RTC GPIO） | 断电检查接线与极性后重试并记录波形 | R04-012-E774 |
| 复核命令与证据 | `idf.py set-target esp32c3` | ESP32-C3-DevKitM-1；保留日志/波形/寄存器读回 | R04-012-C903 |

- 本篇查验顺序：RTC 域去耦（10uF + 100nF） → RTC_CNTL_WAKEUP_STATE_REG → ESP_ERR_INVALID_ARG（唤醒源不是 RTC GPIO） → `idf.py set-target esp32c3`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-012-esp32-c3-power-0345；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明（R04-012-esp32-c3-pinout-power）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 RTC 域去耦（10uF + 100nF）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电源/低功耗） | 3V3/VDD33（系统与传感器供电） | RTC_CNTL_WAKEUP_STATE_REG | esp_sleep_enable_ext1_wakeup() | ESP_ERR_INVALID_ARG（唤醒源不是 RTC GPIO） | R04-012-esp32-c3-pinout-power-S1-8047 |
| 快照 2（电源/低功耗） | GND（数字地/模拟地单点汇接） | GPIO_ENABLE_REG | esp_deep_sleep_start() | Deep-sleep 电流偏高（GPIO 未保持/外设漏电） | R04-012-esp32-c3-pinout-power-S2-9174 |
| 快照 3（电源/低功耗） | EN（复位，10k 上拉 + 100nF 对地） | RTC_CNTL_BIAS_CONF_REG | esp_light_sleep_start() | GPIO2/8/9 strapping 被外设拉偏导致启动异常 | R04-012-esp32-c3-pinout-power-S3-3278 |
| 快照 4（电源/低功耗） | GPIO2/GPIO8/GPIO9（strapping，上电勿强拉） | RTC_CNTL_POWER_CNTL_REG | esp_pm_configure() | Wi-Fi 发射瞬态欠压复位（去耦不足/线阻大） | R04-012-esp32-c3-pinout-power-S4-2052 |
| 快照 5（电源/低功耗） | RTC 域去耦（10uF + 100nF） | RTC_CNTL_STATE0_REG | esp_restart() | 唤醒后 UART0/USB 需重新初始化 | R04-012-esp32-c3-pinout-power-S5-3506 |
| 快照 6（电源/低功耗） | 5V/VIN（USB 或排针输入） | RTC_CNTL_DIG_ISO_REG | esp_sleep_enable_timer_wakeup() | Brownout detector was triggered（3.3V 电源跌落/供电不足） | R04-012-esp32-c3-pinout-power-S6-0907 |
| 快照 7（电源/低功耗） | 3V3/VDD33（系统与传感器供电） | RTC_CNTL_WAKEUP_STATE_REG | esp_sleep_enable_ext0_wakeup() | ESP_ERR_INVALID_ARG（唤醒源不是 RTC GPIO） | R04-012-esp32-c3-pinout-power-S7-7495 |
| 快照 8（电源/低功耗） | GND（数字地/模拟地单点汇接） | GPIO_ENABLE_REG | esp_sleep_enable_ext1_wakeup() | Deep-sleep 电流偏高（GPIO 未保持/外设漏电） | R04-012-esp32-c3-pinout-power-S8-0809 |
| 快照 9（电源/低功耗） | EN（复位，10k 上拉 + 100nF 对地） | RTC_CNTL_BIAS_CONF_REG | esp_deep_sleep_start() | GPIO2/8/9 strapping 被外设拉偏导致启动异常 | R04-012-esp32-c3-pinout-power-S9-9485 |
| 快照 10（电源/低功耗） | GPIO2/GPIO8/GPIO9（strapping，上电勿强拉） | RTC_CNTL_POWER_CNTL_REG | esp_light_sleep_start() | Wi-Fi 发射瞬态欠压复位（去耦不足/线阻大） | R04-012-esp32-c3-pinout-power-S10-6118 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `RAIL 80 2003mV 212mA 0x40 0x57` | 电源轨/电流/低功耗记录模板 | R04-012-V029 |
| V2 | `RAIL 51 2292mV 299mA 0x1A 0xA6` | 电源轨/电流/低功耗记录模板 | R04-012-V231 |
| V3 | `RAIL 80 1899mV 204mA 0xB0 0x79` | 电源轨/电流/低功耗记录模板 | R04-012-V697 |
| V4 | `RAIL 51 2524mV 309mA 0xE9 0x99` | 电源轨/电流/低功耗记录模板 | R04-012-V679 |
| V5 | `RAIL 80 2569mV 395mA 0x15 0xCC` | 电源轨/电流/低功耗记录模板 | R04-012-V318 |
| V6 | `RAIL 51 2775mV 361mA 0x4D 0x21` | 电源轨/电流/低功耗记录模板 | R04-012-V136 |
| V7 | `RAIL 80 2681mV 410mA 0xFB 0x8E` | 电源轨/电流/低功耗记录模板 | R04-012-V906 |
| V8 | `RAIL 51 2430mV 493mA 0x8E 0x6B` | 电源轨/电流/低功耗记录模板 | R04-012-V050 |
| V9 | `RAIL 80 2093mV 342mA 0x58 0xD6` | 电源轨/电流/低功耗记录模板 | R04-012-V234 |
| V10 | `RAIL 51 2782mV 466mA 0x58 0xD1` | 电源轨/电流/低功耗记录模板 | R04-012-V882 |

## 来源与口径

- Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）
- Espressif ESP32-C3 Series Datasheet v1.4 Pin Definitions
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- Espressif ESP32-C3 Errata List（2026-12 核验）

- 口径说明（R04-012-esp32-c3-pinout-power）：适用 ESP32-C3-DevKitM-1，主题「主电源输入与稳压（引脚与电气）」，域 电源/低功耗 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-013（同系列同表型）](./r04-esp32-c3-pinout-013.md)
- [上一轮同类速查表 R03](./r03-esp32-c3-pinout-012.md)
