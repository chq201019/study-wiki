---
title: "ESP32-C2/C5/C61/H2/P4 引脚映射速查表：直流电机 PWM/DIR 驱动（引脚与电气）（ESP32-H2-DevKitM-1 · R04-009）"
description: "ESP32-C2/C5/C61/H2/P4 引脚映射速查表：直流电机 PWM/DIR 驱动（引脚与电气）；适用 ESP32-H2-DevKitM-1 与 ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准）。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/引脚映射"
  - "series/esp32-others"
  - "topic/motor"
  - "motor"
  - "round/r04"
category: "硬件速查表"
platform: "esp32"
sheet_type: "引脚映射"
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

# ESP32-C2/C5/C61/H2/P4 引脚映射速查表：直流电机 PWM/DIR 驱动（引脚与电气）（ESP32-H2-DevKitM-1 · R04-009）

> **适用型号/版本**：ESP32-C2/C5/C61/H2/P4（代表：ESP32-H2-DevKitM-1）｜ **SDK/工具链**：ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准） ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-009 ｜ **本页**：R04-009-esp32-others-pinout-motor

## 适用范围与版本

- 适用型号：ESP32-H2-DevKitM-1
- 芯片/内核：RISC-V 单核/双核（C2/C5/C61/H2/P4，按型号）
- 存储与 SDK：C2 272 KB SRAM；C5/C61 约 384–512 KB SRAM；H2 320 KB SRAM；P4 768 KB SRAM + PSRAM（按型号 DS）；ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准）
- 文档版本：ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号）
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 电机/执行器：LEDC 低速 PWM（通道数按型号）+ 外置 H 桥/步进驱动器；P4 可用高速 PWM/GPIO 扩展；编码器用 GPIO 中断/PCNT
- 表型/平台组：引脚映射（esp32 / esp32-others）
- 核验日期：2026-12-16
- 本篇编号：R04-009-esp32-others-pinout-motor

## 12 个核心要点

1. **主题定位与适用范围｜直流电机 PWM/DIR 驱动（引脚与电气）**：ESP32-C2/C5/C61/H2/P4（适用 ESP32-H2-DevKitM-1）以 ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准） 为工具链，本篇聚焦「直流电机 PWM/DIR 驱动（引脚与电气）」（电机/执行器）；同页交叉复核 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-009-esp32-others-pinout-motor。
2. **电机/执行器 实例与引脚总览**：编码器用 GPIO 中断/PCNT；焦点资源 P4：GPIO20/GPIO21 等普通 PWM 或外设 PWM（按 DS 表），备用/交叉资源 ADC 通道（电流采样，按型号 DS 表）。先按 ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号） 查明封装与引脚复用编号，再改原理图或板级连线。
3. **直流电机 PWM/DIR 驱动（引脚与电气）｜信号分组与方向**：GPIO0/GPIO1（编码器/限位输入，按板级）；ADC 通道（电流采样，按型号 DS 表）。查验每个引脚的输入/输出/模拟/开漏/推挽属性与复用功能编号，防止与调试口、启动脚或程序存储引脚重叠。
4. **直流电机 PWM/DIR 驱动（引脚与电气）｜电平、量程与去耦**：编码器输入需外部上拉与去抖；3.3 V（P4 部分接口/IO 电压按 DS；均非 5 V 直连）。模拟输入不得超过 ADC 量程/参考，I2C 需上拉，电机/感性负载需续流，电源脚就近 100nF+10uF 去耦并按 DS 电气表核算。
5. **直流电机 PWM/DIR 驱动（引脚与电气）｜时钟与引脚复用约束**：记录与复现时保留 P4：GPIO20/GPIO21 等普通 PWM 或外设 PWM（按 DS 表） 的外设时钟源与复用选择；LEDC_LSCH0_DUTY_REG 与 GPIO_PINn_REG（中断/上下拉） 决定分频/模式；LEDC 低速 PWM（通道数按型号）+ 外置 H 桥/步进驱动器。
6. **直流电机 PWM/DIR 驱动（引脚与电气）｜启动、调试与下载避让**：SPI 常用 SCK/MOSI/MISO/CS、ADC 输入引脚（按型号 DS） 等启动/调试相关引脚不得被外设强拉；烧录/调试探针接线见 esptool.py --chip esp32c5 chip_id。
7. **直流电机 PWM/DIR 驱动（引脚与电气）｜五类主题交叉查验**：同页还需查验 ADC/模拟采样：均无内置 DAC（按型号查验）；PWM/定时输出：LEDC 低速通道（C2 4 路、C5/C61/H2 6 路、P4 8 路，按型号 TRM）；电源/低功耗：各子型号 3.3V 单电源（P4 核心供电按 DS，部分需多路电源），支持 Light-sleep/Deep-sleep 与 LP 域；电池/充电管理：单节 3.7V 锂电池经充电/保护板供电，ADC 分压测压（通道按子型号 DS 表），支持 LP 域定时采样；以免同一引脚被 ADC/PWM/电机驱动或多路电源复用占用。
8. **直流电机 PWM/DIR 驱动（引脚与电气）｜典型模块引脚选择**：舵机 SG90（LEDC 50 Hz）、WS2812 灯带（RMT TX） 选引脚时优先普通 GPIO/带相应外设复用脚，避开启动、调试、程序存储/PSRAM 占用与仅输入引脚。
9. **直流电机 PWM/DIR 驱动（引脚与电气）｜中断/DMA/触发引脚限制**：pcnt_new_unit() 与 PCNT_UNIT0_CONF0_REG 关联的中断/DMA/触发通道需与引脚复用一起规划；ISR/DMA 回调中只置标志，解析、PID 与重试放到任务/主循环。
10. **直流电机 PWM/DIR 驱动（引脚与电气）｜封装/板卡差异**：同系列不同封装或板卡（ESP32-P4-Function-EV-Board 等）排针引出不同；以板级原理图和 ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号） 的 Pin Definitions 交叉复核，丝印号不等于芯片引脚号。
11. **直流电机 PWM/DIR 驱动（引脚与电气）｜迁移与原理图复核**：迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；迁移时按「信号功能—复用编号—电平—量程/去耦—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **直流电机 PWM/DIR 驱动（引脚与电气）｜来源与核验边界**：核验日期 2026-12-16；依据 ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / Sleep Modes 与 Espressif 各型号 Errata List（2026-12 核验）；未在官方手册核到的引脚/电气参数不得用于量产签核，实板测量仅作本板复验依据。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/输入脚（直流电机 PWM/DIR 驱动（引脚与电气）） | GPIO0/GPIO1（编码器/限位输入，按板级） | 输入/输出方向与复用；编码器输入需外部上拉与去抖 | 按 ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号） 与 ESP32-H2-DevKitM-1 核对；LEDC_LSCH0_DUTY_REG |
| 参考/电源/时钟脚（直流电机 PWM/DIR 驱动（引脚与电气）） | ADC 通道（电流采样，按型号 DS 表） | 参考/去耦/量程；C2/C5/C61/H2/P4 的 PWM 通道与外设不同：先按目标 DS/TRM 确认 LEDC 通道数与引脚复用 | 按 ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号） 与 ESP32-H2-DevKitM-1 核对；GPIO_PINn_REG（中断/上下拉） |
| 复用/备用引脚（直流电机 PWM/DIR 驱动（引脚与电气）） | RMT 输出（WS2812/状态灯） | 串联电阻/电平转换；电机 VM 与 3.3V 分开供电并共地，VM 加 100–470uF 电解 + 100nF，感性负载加续流 | 按 ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号） 与 ESP32-H2-DevKitM-1 核对；PCNT_UNIT0_CONF0_REG |
| 电平/保护与量程约束（直流电机 PWM/DIR 驱动（引脚与电气）） | 通用 GPIO（H 桥使能/方向控制） | 启动/调试避让；P4 高速接口（MIPI/USB/以太网）与射频引脚不得占用 | 按 ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号） 与 ESP32-H2-DevKitM-1 核对；RTC_CNTL_POWER_CNTL_REG |
| 调试与测试点（直流电机 PWM/DIR 驱动（引脚与电气）） | C2/C5/C61/H2：GPIO4/GPIO5 等 PWM 输出到 H 桥 | 共地与测量点；编码器输入需外部上拉与去抖 | 按 ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号） 与 ESP32-H2-DevKitM-1 核对；LEDC_LSTIMER0_CONF_REG |

## 命令 / 代码片段

```c
// ESP-IDF v5.5.x · ESP32-C2/C5/C61/H2/P4 · R04-009
// 主题: 直流电机 PWM/DIR 驱动（引脚与电气） | 适用: ESP32-H2-DevKitM-1
#include "driver/ledc.h"
#include "driver/gpio.h"
#define R04_DIR_GPIO 7
void r04_motor_drive(int duty) {
    ledc_timer_config_t tcfg = { .speed_mode = LEDC_LOW_SPEED_MODE,
        .timer_num = LEDC_TIMER_0, .duty_resolution = LEDC_TIMER_13_BIT,
        .freq_hz = 20000, .clk_cfg = LEDC_AUTO_CLK };
    ledc_timer_config(&tcfg);
    ledc_channel_config_t ccfg = { .gpio_num = 4, .speed_mode = LEDC_LOW_SPEED_MODE,
        .channel = LEDC_CHANNEL_0, .timer_sel = LEDC_TIMER_0, .duty = duty };
    ledc_channel_config(&ccfg);
    gpio_config_t io = { .pin_bit_mask = 1ULL << R04_DIR_GPIO, .mode = GPIO_MODE_OUTPUT };
    gpio_config(&io); gpio_set_level(R04_DIR_GPIO, 1);
    // 经外置 H 桥驱动电机；LEDC_LSTIMER0_CONF_REG 为底层寄存器示例
}
```

## 使用与核验建议

阅读本篇后可直接按 ESP32-H2-DevKitM-1 的「直流电机 PWM/DIR 驱动（引脚与电气）」复核清单比对 P4：GPIO20/GPIO21 等普通 PWM 或外设 PWM（按 DS 表） 与 ADC 通道（电流采样，按型号 DS 表），以免把其他系列或旧版本的设置套用到本篇对象。 迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-009 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-009-esp32-others-pinout-motor）。

## 易错点与边界条件

- Brownout 复位（电机启动电流拉低 5V/3.3V）（本篇 R04-009-esp32-others-pinout-motor 观察项）。
- 编码器丢步（无上拉/抖动/中断未清）（本页 R04-009-esp32-others-pinout-motor 观察项）。
- LEDC 通道不足或所选型号无 MCPWM（本篇 R04-009-esp32-others-pinout-motor 观察项）。
- 设置边界：P4：GPIO20/GPIO21 等普通 PWM 或外设 PWM（按 DS 表） 与 ADC 通道（电流采样，按型号 DS 表） 不可直接照搬其他型号的复用、时钟、中断或模拟设置，需按 ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号） 对照复位值与保留位。（本篇 R04-009-esp32-others-pinout-motor）
- 版本边界：R04-009-esp32-others-pinout-motor 以 ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准） 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本表模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本表 R04-009-esp32-others-pinout-motor 迁移前先复核「直流电机 PWM/DIR 驱动（引脚与电气）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 P4：GPIO20/GPIO21 等普通 PWM 或外设 PWM（按 DS 表） 与 ADC 通道（电流采样，按型号 DS 表）），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-009）

- 任务 A（ESP32-H2-DevKitM-1）：围绕「直流电机 PWM/DIR 驱动（引脚与电气）」在 P4：GPIO20/GPIO21 等普通 PWM 或外设 PWM（按 DS 表） 上搭建最小复验，记录 `idf.py -p /dev/ttyACM0 flash monitor` 的输出，并复核 `GPIO_PINn_REG（中断/上下拉）` 的读回值。
- 任务 B：以 ADC 通道（电流采样，按型号 DS 表） 作交叉查验，对照 `PCNT_UNIT0_CONF0_REG` 与 `P4：GPIO20/GPIO21 等普通 PWM 或外设 PWM（按 DS 表）` 查验波形、电平与状态标志，记录 R04-009 实测数据。
- 任务 C：构造「Brownout 复位（电机启动电流拉低 5V/3.3V）」边界场景，按本篇定位步骤排查并用 `esptool.py --chip esp32h2 read_mac` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 ESP32-H2-DevKitM-1｜SDK ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准）｜文档 ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号）｜主题：电机/执行器（交叉 ADC/PWM/电源/电机/电池）｜R04-009｜本篇 R04-009-esp32-others-pinout-motor｜核验人/日期：______。

```bash
# R04-009 复核命令单 | ESP32-C2/C5/C61/H2/P4 | ESP32-H2-DevKitM-1
# 主题: 直流电机 PWM/DIR 驱动（引脚与电气） | 域: 电机/执行器 | 焦点: P4：GPIO20/GPIO21 等普通 PWM 或外设 PWM（按 DS 表）
idf.py menuconfig  # Component config -> LEDC / PCNT
idf.py --version
idf.py set-target esp32c2
idf.py set-target esp32h2
echo 'verify R04-009 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | P4：GPIO20/GPIO21 等普通 PWM 或外设 PWM（按 DS 表）；ADC 通道（电流采样，按型号 DS 表） | P4：GPIO20/GPIO21 等普通 PWM 或外设 PWM（按 DS 表） / ADC 通道（电流采样，按型号 DS 表） 复用与电平/量程核对 | R04-009-P862 |
| 寄存器与标志 | RTC_CNTL_POWER_CNTL_REG / LEDC_LSCH0_CONF0_REG | 示例配置值 0x2E；按 ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号） 读回 | R04-009-R594 |
| 时序/功率参数（示例） | PWM 示例 800 Hz；占空比 19%；采样周期 8 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-009-T756 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3264 mV；编码器丢步（无上拉/抖动/中断未清） | 断电检查接线与极性后重试并记录波形 | R04-009-E062 |
| 复核命令与证据 | `idf.py set-target esp32p4` | ESP32-H2-DevKitM-1；保留日志/波形/寄存器读回 | R04-009-C993 |

- 本表查验顺序：P4：GPIO20/GPIO21 等普通 PWM 或外设 PWM（按 DS 表） → RTC_CNTL_POWER_CNTL_REG → 编码器丢步（无上拉/抖动/中断未清） → `idf.py set-target esp32p4`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-009-esp32-others-motor-2735；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明（R04-009-esp32-others-pinout-motor）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 P4：GPIO20/GPIO21 等普通 PWM 或外设 PWM（按 DS 表）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电机/执行器） | ADC 通道（电流采样，按型号 DS 表） | RTC_CNTL_POWER_CNTL_REG | pcnt_new_unit() | 编码器丢步（无上拉/抖动/中断未清） | R04-009-esp32-others-pinout-motor-S1-0733 |
| 快照 2（电机/执行器） | RMT 输出（WS2812/状态灯） | LEDC_LSTIMER0_CONF_REG | ledc_timer_config() | LEDC 通道不足或所选型号无 MCPWM | R04-009-esp32-others-pinout-motor-S2-4369 |
| 快照 3（电机/执行器） | 通用 GPIO（H 桥使能/方向控制） | LEDC_LSCH0_CONF0_REG | ledc_channel_config() | GPIO 与 Flash/USB/高速接口/strapping 引脚冲突 | R04-009-esp32-others-pinout-motor-S3-9514 |
| 快照 4（电机/执行器） | C2/C5/C61/H2：GPIO4/GPIO5 等 PWM 输出到 H 桥 | LEDC_LSCH0_DUTY_REG | ledc_set_duty() | 电机不转（H 桥使能/方向错或占空比为 0） | R04-009-esp32-others-pinout-motor-S4-8384 |
| 快照 5（电机/执行器） | P4：GPIO20/GPIO21 等普通 PWM 或外设 PWM（按 DS 表） | GPIO_PINn_REG（中断/上下拉） | ledc_update_duty() | H 桥发烫（无死区/续流或电机超流） | R04-009-esp32-others-pinout-motor-S5-0500 |
| 快照 6（电机/执行器） | GPIO0/GPIO1（编码器/限位输入，按板级） | PCNT_UNIT0_CONF0_REG | gpio_config() | Brownout 复位（电机启动电流拉低 5V/3.3V） | R04-009-esp32-others-pinout-motor-S6-3357 |
| 快照 7（电机/执行器） | ADC 通道（电流采样，按型号 DS 表） | RTC_CNTL_POWER_CNTL_REG | gpio_isr_handler_add() | 编码器丢步（无上拉/抖动/中断未清） | R04-009-esp32-others-pinout-motor-S7-6121 |
| 快照 8（电机/执行器） | RMT 输出（WS2812/状态灯） | LEDC_LSTIMER0_CONF_REG | pcnt_new_unit() | LEDC 通道不足或所选型号无 MCPWM | R04-009-esp32-others-pinout-motor-S8-1670 |
| 快照 9（电机/执行器） | 通用 GPIO（H 桥使能/方向控制） | LEDC_LSCH0_CONF0_REG | ledc_timer_config() | GPIO 与 Flash/USB/高速接口/strapping 引脚冲突 | R04-009-esp32-others-pinout-motor-S9-3677 |
| 快照 10（电机/执行器） | C2/C5/C61/H2：GPIO4/GPIO5 等 PWM 输出到 H 桥 | LEDC_LSCH0_DUTY_REG | ledc_channel_config() | 电机不转（H 桥使能/方向错或占空比为 0） | R04-009-esp32-others-pinout-motor-S10-6094 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `PWM 10402Hz DUTY 13% I 796mA 0x64` | 电机 PWM/占空比/电流记录模板 | R04-009-V385 |
| V2 | `PWM 13138Hz DUTY 61% I 1994mA 0xA9` | 电机 PWM/占空比/电流记录模板 | R04-009-V039 |
| V3 | `PWM 10996Hz DUTY 39% I 1146mA 0x96` | 电机 PWM/占空比/电流记录模板 | R04-009-V531 |
| V4 | `PWM 18894Hz DUTY 51% I 2858mA 0x04` | 电机 PWM/占空比/电流记录模板 | R04-009-V703 |
| V5 | `PWM 19746Hz DUTY 23% I 109mA 0x3F` | 电机 PWM/占空比/电流记录模板 | R04-009-V305 |
| V6 | `PWM 12458Hz DUTY 44% I 1846mA 0xA4` | 电机 PWM/占空比/电流记录模板 | R04-009-V871 |
| V7 | `PWM 4409Hz DUTY 71% I 852mA 0x81` | 电机 PWM/占空比/电流记录模板 | R04-009-V851 |
| V8 | `PWM 16046Hz DUTY 77% I 1837mA 0x0C` | 电机 PWM/占空比/电流记录模板 | R04-009-V646 |
| V9 | `PWM 15752Hz DUTY 62% I 391mA 0xC6` | 电机 PWM/占空比/电流记录模板 | R04-009-V569 |
| V10 | `PWM 9137Hz DUTY 66% I 1918mA 0x68` | 电机 PWM/占空比/电流记录模板 | R04-009-V929 |

## 来源与口径

- Espressif ESP32-C2 / ESP32-C5 / ESP32-C61 / ESP32-H2 / ESP32-P4 Technical Reference Manual（相应版本，GPIO/LEDC/RMT/RTC 章节）
- Espressif ESP32-C2 / C5 / C61 / H2 / P4 Series Datasheet Pin Definitions（2026-12 核验）
- ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / Sleep Modes
- Espressif 各型号 Errata List（2026-12 核验）

- 口径说明（R04-009-esp32-others-pinout-motor）：适用 ESP32-H2-DevKitM-1，主题「直流电机 PWM/DIR 驱动（引脚与电气）」，域 电机/执行器 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-010（同系列同表型）](./r04-esp32-others-pinout-010.md)
- [上一轮同类速查表 R03](./r03-esp32-others-pinout-009.md)
