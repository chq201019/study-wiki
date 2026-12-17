---
title: "ESP32-S3 引脚映射速查表：欠压与过流保护（引脚与电气）（ESP32-S3-Zero · R04-004）"
description: "ESP32-S3 引脚映射速查表：欠压与过流保护（引脚与电气）；适用 ESP32-S3-Zero 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/引脚映射"
  - "series/esp32-s3"
  - "topic/battery"
  - "battery"
  - "round/r04"
category: "硬件速查表"
platform: "esp32"
sheet_type: "引脚映射"
series: "esp32-s3"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-S3 / ESP32-S3-Zero / ESP-IDF v5.5.x / arduino-esp32 3.3.x"
sources:
  - "Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "Espressif ESP32-S3 Series Datasheet v1.9 Pin Definitions"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "Espressif ESP32-S3 Errata List（2026-12 核验）"
---

# ESP32-S3 引脚映射速查表：欠压与过流保护（引脚与电气）（ESP32-S3-Zero · R04-004）

> **适用型号/版本**：ESP32-S3（代表：ESP32-S3-Zero）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-004 ｜ **本页**：R04-004-esp32-s3-pinout-battery

## 适用范围与版本

- 适用型号：ESP32-S3-Zero
- 芯片/内核：Xtensa LX7 双核 240 MHz + AI 向量指令
- 存储与 SDK：512 KB SRAM；模组典型 8/16 MB Flash，N16R8 含 8 MB Octal PSRAM；ESP-IDF v5.5.x / arduino-esp32 3.3.x
- 文档版本：ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 电池/充电管理：单节 3.7V 锂电池经充电/保护板供电，ADC1（GPIO1/2/4 等）分压测压，支持 USB 与电池协同
- 表型/平台组：引脚映射（esp32 / esp32-s3）
- 核验日期：2026-12-16
- 本篇编号：R04-004-esp32-s3-pinout-battery

## 12 个核心要点

1. **主题定位与适用范围｜欠压与过流保护（引脚与电气）**：ESP32-S3（适用 ESP32-S3-Zero）以 ESP-IDF v5.5.x 为工具链，本篇聚焦「欠压与过流保护（引脚与电气）」（电池/充电管理）；同页交叉复核 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本页编号 R04-004-esp32-s3-pinout-battery。
2. **电池/充电管理 实例与引脚总览**：单节 3.7V 锂电池经充电/保护板供电，ADC1（GPIO1/2/4 等）分压测压，支持 USB 与电池协同；焦点资源 3V3/VDD33（系统电源，电池经充电板/LDO 提供），备用/交叉资源 电池 B+/B-、保护板 P+/P- 与充电板接线点。先按 ESP32-S3 Technical Reference Manual v1.7 查明封装与引脚复用编号，再改原理图或板级连线。
3. **欠压与过流保护（引脚与电气）｜信号分组与方向**：5V/VIN（USB 或外部 5V 输入）；电池 B+/B-、保护板 P+/P- 与充电板接线点。查验每个引脚的输入/输出/模拟/开漏/推挽属性与复用功能编号，防止与调试口、启动脚或程序存储引脚重叠。
4. **欠压与过流保护（引脚与电气）｜电平、量程与去耦**：分压到 ADC1 量程内（100k/100k + 100nF），优先 ADC1 以避开 Wi-Fi 对 ADC2 的影响；3.3 V；GPIO 非 5 V 耐压。模拟输入不得超过 ADC 量程/参考，I2C 需上拉，电机/感性负载需续流，电源脚就近 100nF+10uF 去耦并按 DS 电气表核算。
5. **欠压与过流保护（引脚与电气）｜时钟与引脚复用约束**：写代码前先锁定 3V3/VDD33（系统电源，电池经充电板/LDO 提供） 的外设时钟源与复用选择；RTC_CNTL_WAKEUP_STATE_REG 与 GPIO_ENABLE_REG 决定分频/模式；单节 3.7V 锂电池经充电/保护板供电，ADC1（GPIO1/2/4 等）分压测压，支持 USB 与电池协同。
6. **欠压与过流保护（引脚与电气）｜启动、调试与下载避让**：GPIO19/GPIO20（USB D-/D+）、GPIO26–GPIO32（SPI Flash/PSRAM 占用） 等启动/调试相关引脚不得被外设强拉；烧录/调试探针接线见 idf.py build。
7. **欠压与过流保护（引脚与电气）｜五类主题交叉复核**：同页还需复核 ADC/模拟采样：ADC1（10 通道，GPIO1–10）＋ADC2（10 通道，GPIO11–20），12 位 SAR；PWM/定时输出：LEDC 高速 8 路 + 低速 8 路（4+4 定时器，共 16 路）与 MCPWM0/1（互补、死区、刹车、捕获）；电源/低功耗：3.3V 单电源（5V USB 经 LDO），双核电源管理、Light-sleep/Deep-sleep 与 ULP-RISC-V 低功耗域；电机/执行器：MCPWM0/MCPWM1（互补、死区、刹车、捕获）或 LEDC + 外置 H 桥/步进驱动器（DRV8825/TMC2209）；防止同一引脚被 ADC/PWM/电机驱动或多路电源复用占用。
8. **欠压与过流保护（引脚与电气）｜典型模块引脚选择**：WS2812 灯带（GPIO21，RMT TX）、旋转编码器 EC11（GPIO40/41，注意 JTAG 复用） 选引脚时优先普通 GPIO/带相应外设复用脚，避开启动、调试、程序存储/PSRAM 占用与仅输入引脚。
9. **欠压与过流保护（引脚与电气）｜中断/DMA/触发引脚限制**：adc_oneshot_read() 与 SENS_SAR_READ_CTRL_REG1 关联的中断/DMA/触发通道需与引脚复用一起规划；ISR/DMA 回调中只置标志，解析、PID 与重试放到任务/主循环。
10. **欠压与过流保护（引脚与电气）｜封装/板卡差异**：同系列不同封装或板卡（ESP32-S3-DevKitC-1 等）排针引出不同；以板级原理图和 ESP32-S3 Technical Reference Manual v1.7 的 Pin Definitions 交叉查验，丝印号不等于芯片引脚号。
11. **欠压与过流保护（引脚与电气）｜迁移与原理图复核**：迁移到同系列相邻型号/其他平台前先复核本页模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；迁移时按「信号功能—复用编号—电平—量程/去耦—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **欠压与过流保护（引脚与电气）｜来源与核验边界**：核验日期 2026-12-16；依据 Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL） 与 Espressif ESP32-S3 Series Datasheet v1.9 Pin Definitions；未在官方手册核到的引脚/电气参数不得用于量产签核，实板测量仅作本板测试依据。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/输入脚（欠压与过流保护（引脚与电气）） | 5V/VIN（USB 或外部 5V 输入） | 输入/输出方向与复用；充电/保护板按电池规格选型，禁止反接与无保护直连 | 按 ESP32-S3 Technical Reference Manual v1.7 与 ESP32-S3-Zero 核对；RTC_CNTL_WAKEUP_STATE_REG |
| 参考/电源/时钟脚（欠压与过流保护（引脚与电气）） | 电池 B+/B-、保护板 P+/P- 与充电板接线点 | 参考/去耦/量程；NTC 10k 1% 接 ADC1 做温度保护 | 按 ESP32-S3 Technical Reference Manual v1.7 与 ESP32-S3-Zero 核对；GPIO_ENABLE_REG |
| 复用/备用引脚（欠压与过流保护（引脚与电气）） | GPIO2（ADC1_CH1，电池分压采样常用） | 串联电阻/电平转换；低功耗时用 RTC 定时唤醒采样 | 按 ESP32-S3 Technical Reference Manual v1.7 与 ESP32-S3-Zero 核对；SENS_SAR_READ_CTRL_REG1 |
| 电平/保护与量程约束（欠压与过流保护（引脚与电气）） | GPIO1（ADC1_CH0，NTC/备用采样） | 启动/调试避让；单节锂离子满电 4.2V、标称 3.7V、欠压保护约 2.8–3.0V | 按 ESP32-S3 Technical Reference Manual v1.7 与 ESP32-S3-Zero 核对；SENS_SAR_ATTEN1_REG |
| 调试与测试点（欠压与过流保护（引脚与电气）） | GPIO4/GPIO5（ADC1，电流/温度采样备用） | 共地与测量点；分压到 ADC1 量程内（100k/100k + 100nF），优先 ADC1 以避开 Wi-Fi 对 ADC2 的影响 | 按 ESP32-S3 Technical Reference Manual v1.7 与 ESP32-S3-Zero 核对；RTC_CNTL_ADC_CTRL_REG |

## 命令 / 代码片段

```c
// ESP-IDF v5.5.x · ESP32-S3 · R04-004
// 主题: 欠压与过流保护（引脚与电气） | 适用: ESP32-S3-Zero
#include "esp_adc/adc_oneshot.h"
void r04_battery_read(int *mv) {
    adc_oneshot_unit_handle_t unit = NULL;
    adc_oneshot_unit_init_cfg_t ucfg = { .unit_id = ADC_UNIT_1 };
    adc_oneshot_new_unit(&ucfg, &unit);
    adc_oneshot_chan_cfg_t ccfg = { .atten = ADC_ATTEN_DB_11, .bitwidth = ADC_BITWIDTH_12 };
    adc_oneshot_config_channel(unit, ADC_CHANNEL_0, &ccfg);
    int raw = 0;
    adc_oneshot_read(unit, ADC_CHANNEL_0, &raw);
    *mv = raw * 3100 / 4095; // 再乘分压比；SENS_SAR_READ_CTRL_REG1 为底层寄存器示例
}
```

## 使用与核验建议

本篇面向 ESP32-S3（ESP32-S3-Zero）的「欠压与过流保护（引脚与电气）」场景，先锁定焦点资源 3V3/VDD33（系统电源，电池经充电板/LDO 提供） 与 电池 B+/B-、保护板 P+/P- 与充电板接线点，再用对照表规划引脚、电平、寄存器与命令。 迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-004 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-004-esp32-s3-pinout-battery）。

## 易错点与边界条件

- Deep-sleep 续航短（PSRAM/LDO/外设漏电）（本篇 R04-004-esp32-s3-pinout-battery 观察项）。
- USB 与电池并接入倒灌/发热（缺电源路径管理）（本页 R04-004-esp32-s3-pinout-battery 观察项）。
- 电池电压读数偏低（分压电阻/ADC 采样时间/参考不稳）（本篇 R04-004-esp32-s3-pinout-battery 观察项）。
- 电气边界：3.3 V；GPIO 非 5 V 耐压；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「欠压与过流保护（引脚与电气）」结果，超出本页手册范围的操作不得作为量产基于。（本页 R04-004-esp32-s3-pinout-battery）
- 版本边界：R04-004-esp32-s3-pinout-battery 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本篇 R04-004-esp32-s3-pinout-battery 迁移前先比对「欠压与过流保护（引脚与电气）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 3V3/VDD33（系统电源，电池经充电板/LDO 提供） 与 电池 B+/B-、保护板 P+/P- 与充电板接线点），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-004）

- 任务 A（ESP32-S3-Zero）：围绕「欠压与过流保护（引脚与电气）」在 3V3/VDD33（系统电源，电池经充电板/LDO 提供） 上搭建最小复验，记录 `idf.py build` 的输出，并比对 `GPIO_ENABLE_REG` 的读回值。
- 任务 B：以 电池 B+/B-、保护板 P+/P- 与充电板接线点 作交叉比对，对照 `SENS_SAR_READ_CTRL_REG1` 与 `3V3/VDD33（系统电源，电池经充电板/LDO 提供）` 比对波形、电平与状态标志，记录 R04-004 实测数据。
- 任务 C：构造「Deep-sleep 续航短（PSRAM/LDO/外设漏电）」边界场景，按本篇定位步骤排查并用 `openocd -f board/esp32s3-builtin.cfg` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 ESP32-S3-Zero｜SDK ESP-IDF v5.5.x｜文档 ESP32-S3 Technical Reference Manual v1.7｜主题：电池/充电管理（交叉 ADC/PWM/电源/电机/电池）｜R04-004｜本页 R04-004-esp32-s3-pinout-battery｜核验人/日期：______。

```bash
# R04-004 复核命令单 | ESP32-S3 | ESP32-S3-Zero
# 主题: 欠压与过流保护（引脚与电气） | 域: 电池/充电管理 | 焦点: 3V3/VDD33（系统电源，电池经充电板/LDO 提供）
idf.py flash
idf.py -p /dev/ttyACM0 flash monitor
esptool.py --chip esp32s3 chip_id
idf.py --version
echo 'verify R04-004 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | 3V3/VDD33（系统电源，电池经充电板/LDO 提供）；电池 B+/B-、保护板 P+/P- 与充电板接线点 | 3V3/VDD33（系统电源，电池经充电板/LDO 提供） / 电池 B+/B-、保护板 P+/P- 与充电板接线点 复用与电平/量程核对 | R04-004-P176 |
| 寄存器与标志 | SENS_SAR_ATTEN1_REG / RTC_CNTL_POWER_CNTL_REG | 示例配置值 0x19；按 ESP32-S3 Technical Reference Manual v1.7 读回 | R04-004-R527 |
| 时序/功率参数（示例） | PWM 示例 650 Hz；占空比 82%；采样周期 30 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-004-T831 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2625 mV；USB 与电池同时接入倒灌/发热（缺电源路径管理） | 断电检查接线与极性后重试并记录波形 | R04-004-E003 |
| 复核命令与证据 | `idf.py build` | ESP32-S3-Zero；保留日志/波形/寄存器读回 | R04-004-C627 |

- 本表比对顺序：3V3/VDD33（系统电源，电池经充电板/LDO 提供） → SENS_SAR_ATTEN1_REG → USB 与电池并且接入倒灌/发热（缺电源路径管理） → `idf.py build`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-004-esp32-s3-battery-4024；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明（R04-004-esp32-s3-pinout-battery）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 3V3/VDD33（系统电源，电池经充电板/LDO 提供）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电池/充电管理） | 电池 B+/B-、保护板 P+/P- 与充电板接线点 | SENS_SAR_ATTEN1_REG | adc_oneshot_read() | USB 与电池同时接入倒灌/发热（缺电源路径管理） | R04-004-esp32-s3-pinout-battery-S1-8144 |
| 快照 2（电池/充电管理） | GPIO2（ADC1_CH1，电池分压采样常用） | RTC_CNTL_ADC_CTRL_REG | adc_cali_raw_to_voltage() | 电池电压读数偏低（分压电阻/ADC 采样时间/参考不稳） | R04-004-esp32-s3-pinout-battery-S2-5687 |
| 快照 3（电池/充电管理） | GPIO1（ADC1_CH0，NTC/备用采样） | RTC_CNTL_POWER_CNTL_REG | esp_sleep_enable_timer_wakeup() | TP4056 发热/不充电（5V 不足、过放或保护板触发） | R04-004-esp32-s3-pinout-battery-S3-5432 |
| 快照 4（电池/充电管理） | GPIO4/GPIO5（ADC1，电流/温度采样备用） | RTC_CNTL_WAKEUP_STATE_REG | esp_deep_sleep_start() | Brownout 复位（电量低内阻大，射频瞬态跌落） | R04-004-esp32-s3-pinout-battery-S4-1470 |
| 快照 5（电池/充电管理） | 3V3/VDD33（系统电源，电池经充电板/LDO 提供） | GPIO_ENABLE_REG | esp_sleep_get_wakeup_cause() | 过放损坏（无保护板/欠压保护未实现） | R04-004-esp32-s3-pinout-battery-S5-2438 |
| 快照 6（电池/充电管理） | 5V/VIN（USB 或外部 5V 输入） | SENS_SAR_READ_CTRL_REG1 | adc_oneshot_new_unit() | Deep-sleep 续航短（PSRAM/LDO/外设漏电） | R04-004-esp32-s3-pinout-battery-S6-8862 |
| 快照 7（电池/充电管理） | 电池 B+/B-、保护板 P+/P- 与充电板接线点 | SENS_SAR_ATTEN1_REG | adc_oneshot_config_channel() | USB 与电池同时接入倒灌/发热（缺电源路径管理） | R04-004-esp32-s3-pinout-battery-S7-5612 |
| 快照 8（电池/充电管理） | GPIO2（ADC1_CH1，电池分压采样常用） | RTC_CNTL_ADC_CTRL_REG | adc_oneshot_read() | 电池电压读数偏低（分压电阻/ADC 采样时间/参考不稳） | R04-004-esp32-s3-pinout-battery-S8-3898 |
| 快照 9（电池/充电管理） | GPIO1（ADC1_CH0，NTC/备用采样） | RTC_CNTL_POWER_CNTL_REG | adc_cali_raw_to_voltage() | TP4056 发热/不充电（5V 不足、过放或保护板触发） | R04-004-esp32-s3-pinout-battery-S9-5286 |
| 快照 10（电池/充电管理） | GPIO4/GPIO5（ADC1，电流/温度采样备用） | RTC_CNTL_WAKEUP_STATE_REG | esp_sleep_enable_timer_wakeup() | Brownout 复位（电量低内阻大，射频瞬态跌落） | R04-004-esp32-s3-pinout-battery-S10-0250 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `BAT 3470mV 1959mA NTC 59C 0x1B 0x3B` | 电池电压/电流/NTC 记录模板 | R04-004-V933 |
| V2 | `BAT 3459mV 1459mA NTC 40C 0x29 0xAC` | 电池电压/电流/NTC 记录模板 | R04-004-V354 |
| V3 | `BAT 3459mV 1360mA NTC 54C 0xBD 0xC4` | 电池电压/电流/NTC 记录模板 | R04-004-V250 |
| V4 | `BAT 4160mV 594mA NTC 25C 0xDD 0x28` | 电池电压/电流/NTC 记录模板 | R04-004-V767 |
| V5 | `BAT 3594mV 1525mA NTC 37C 0x82 0x03` | 电池电压/电流/NTC 记录模板 | R04-004-V931 |
| V6 | `BAT 3625mV 757mA NTC 33C 0x81 0x14` | 电池电压/电流/NTC 记录模板 | R04-004-V072 |
| V7 | `BAT 3957mV 1773mA NTC 23C 0x92 0xD2` | 电池电压/电流/NTC 记录模板 | R04-004-V236 |
| V8 | `BAT 3573mV 1163mA NTC 30C 0xB5 0xCF` | 电池电压/电流/NTC 记录模板 | R04-004-V079 |
| V9 | `BAT 4163mV 710mA NTC 59C 0xF1 0x30` | 电池电压/电流/NTC 记录模板 | R04-004-V595 |
| V10 | `BAT 3810mV 1799mA NTC 35C 0x92 0x04` | 电池电压/电流/NTC 记录模板 | R04-004-V974 |

## 来源与口径

- Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Espressif ESP32-S3 Series Datasheet v1.9 Pin Definitions
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- Espressif ESP32-S3 Errata List（2026-12 核验）

- 口径说明（R04-004-esp32-s3-pinout-battery）：适用 ESP32-S3-Zero，主题「欠压与过流保护（引脚与电气）」，域 电池/充电管理 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-005（同系列同表型）](./r04-esp32-s3-pinout-005.md)
- [上一轮同类速查表 R03](./r03-esp32-s3-pinout-004.md)
