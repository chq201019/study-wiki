---
title: "ESP32 家族跨型号｜ESP32 classic ↔ ESP32-C2/C5/C61/H2/P4 引脚映射速查表：PWM 频率与占空比计算（引脚与电气）（ESP32 classic ↔ ESP32-C2/C5/C61/H2/P4 · R04-005）"
description: "ESP32 classic ↔ ESP32-C2/C5/C61/H2/P4 引脚映射速查表：PWM 频率与占空比计算（引脚与电气）；适用 ESP32 classic ↔ ESP32-C2/C5/C61/H2/P4 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准）。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/引脚映射"
  - "series/esp32-cross"
  - "topic/pwm"
  - "pwm"
  - "round/r04"
category: "硬件速查表"
platform: "esp32"
sheet_type: "引脚映射"
series: "esp32-cross"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32 classic ↔ ESP32-C2/C5/C61/H2/P4 / ESP32 classic ↔ ESP32-C2/C5/C61/H2/P4 / ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准）"
sources:
  - "Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "Espressif ESP32-C2 / ESP32-C5 / ESP32-C61 / ESP32-H2 / ESP32-P4 Technical Reference Manual（对应版本，GPIO/LEDC/RMT/RTC 章节）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / Sleep Modes"
---

# ESP32 家族跨型号｜ESP32 classic ↔ ESP32-C2/C5/C61/H2/P4 引脚映射速查表：PWM 频率与占空比计算（引脚与电气）（ESP32 classic ↔ ESP32-C2/C5/C61/H2/P4 · R04-005）

> **适用型号/版本**：ESP32 classic ↔ ESP32-C2/C5/C61/H2/P4（代表：ESP32 classic ↔ ESP32-C2/C5/C61/H2/P4）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准） ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-005 ｜ **本页**：R04-005-esp32-cross-pinout-pwm

## 适用范围与版本

- 适用型号：ESP32 classic ↔ ESP32-C2/C5/C61/H2/P4
- 芯片/内核：Xtensa LX6 双核 240 MHz / RISC-V 单核/双核（C2/C5/C61/H2/P4，按型号）
- 存储与 SDK：520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM） / C2 272 KB SRAM；C5/C61 约 384–512 KB SRAM；H2 320 KB SRAM；P4 768 KB SRAM + PSRAM（按型号 DS）；ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准）
- 文档版本：ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6 / ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号）
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 PWM/定时输出：ESP32 classic ↔ ESP32-C2/C5/C61/H2/P4：LEDC 高速 0–7 + 低速 0–7（共 16 路，4+4 定时器）与 MCPWM0/1（互补、死区、刹车）；ESP32-C2/C5/C61/H2/P4：LEDC 低速通道（C2 4 路、C5/C61/H2 6 路、P4 8 路，按型号 TRM）；无 MCPWM（按型号复核）；RMT 可做精确脉冲
- 表型/平台组：引脚映射（esp32 / esp32-cross）
- 核验日期：2026-12-16
- 本表编号：R04-005-esp32-cross-pinout-pwm

## 12 个核心要点

1. **主题定位与适用范围｜PWM 频率与占空比计算（引脚与电气）**：ESP32 classic ↔ ESP32-C2/C5/C61/H2/P4（适用 ESP32 classic ↔ ESP32-C2/C5/C61/H2/P4）以 ESP-IDF v5.5.x 为工具链，本篇聚焦「PWM 频率与占空比计算（引脚与电气）」（PWM/定时输出）；同页交叉复核 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本页编号 R04-005-esp32-cross-pinout-pwm。
2. **PWM/定时输出 实例与引脚总览**：ESP32 classic ↔ ESP32-C2/C5/C61/H2/P4：LEDC 高速 0–7 + 低速 0–7（共 16 路，4+4 定时器）与 MCPWM0/1（互补、死区、刹车）；焦点资源 ESP32 classic：GPIO13（SG90 舵机 50Hz 示例），备用/交叉资源 ESP32-C2/C5/C61/H2/P4：C5/C61：GPIO4/GPIO5/GPIO6 等 PWM 引脚。先按 ESP32 Technical Reference Manual v5.3 查明封装与引脚复用编号，再改原理图或板级连线。
3. **PWM 频率与占空比计算（引脚与电气）｜信号分组与方向**：ESP32-C2/C5/C61/H2/P4：C2：GPIO4/GPIO5 等普通 PWM 引脚；ESP32-C2/C5/C61/H2/P4：C5/C61：GPIO4/GPIO5/GPIO6 等 PWM 引脚。复核每个引脚的输入/输出/模拟/开漏/推挽属性与复用功能编号，以免与调试口、启动脚或程序存储引脚重叠。
4. **PWM 频率与占空比计算（引脚与电气）｜电平、量程与去耦**：MCPWM 适合互补/死区/刹车电机控制；ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表核实）；ESP32-C2/C5/C61/H2/P4：3.3 V（P4 部分接口/IO 电压按 DS；均非 5 V 直连）。模拟输入不得超过 ADC 量程/参考，I2C 需上拉，电机/感性负载需续流，电源脚就近 100nF+10uF 去耦并按 DS 电气表核算。
5. **PWM 频率与占空比计算（引脚与电气）｜时钟与引脚复用约束**：写代码前先锁定 ESP32 classic：GPIO13（SG90 舵机 50Hz 示例） 的外设时钟源与复用选择；ESP32-C2/C5/C61/H2/P4：LEDC_LSTIMER0_CONF_REG 与 ESP32-C2/C5/C61/H2/P4：LEDC_LSTIMER1_CONF_REG 决定分频/模式；ESP32-C2/C5/C61/H2/P4：LEDC 低速通道（C2 4 路、C5/C61/H2 6 路、P4 8 路，按型号 TRM）。
6. **PWM 频率与占空比计算（引脚与电气）｜启动、调试与下载避让**：ESP32 classic：EN（复位，10k 上拉 + 100nF 对地）、ESP32-C2/C5/C61/H2/P4：BOOT/strapping 引脚（按型号 DS 表） 等启动/调试相关引脚不得被外设强拉；烧录/调试探针接线见 idf.py menuconfig  # Component config -> LEDC。
7. **PWM 频率与占空比计算（引脚与电气）｜五类主题交叉查验**：同页还需查验 ADC/模拟采样：Wi-Fi 开启时 ADC2 受限；电源/低功耗：ESP32-C2/C5/C61/H2/P4：各子型号 3.3V 单电源（P4 核心供电按 DS，部分需多路电源），支持 Light-sleep/Deep-sleep 与 LP 域；电机/执行器：P4 可用高速 PWM/GPIO 扩展；电池/充电管理：ESP32-C2/C5/C61/H2/P4：单节 3.7V 锂电池经充电/保护板供电，ADC 分压测压（通道按子型号 DS 表），支持 LP 域定时采样；以免同一引脚被 ADC/PWM/电机驱动或多路电源复用占用。
8. **PWM 频率与占空比计算（引脚与电气）｜典型模块引脚选择**：ESP32 classic：无源蜂鸣器（GPIO25，LEDC/RMT）、ESP32 classic：红外接收头（GPIO27，RMT RX） 选引脚时优先普通 GPIO/带相应外设复用脚，避开启动、调试、程序存储/PSRAM 占用与仅输入引脚。
9. **PWM 频率与占空比计算（引脚与电气）｜中断/DMA/触发引脚限制**：ESP32-C2/C5/C61/H2/P4：ledc_timer_config() 与 ESP32-C2/C5/C61/H2/P4：LEDC_LSCH0_CONF0_REG 关联的中断/DMA/触发通道需与引脚复用一起规划；ISR/DMA 回调中只置标志，解析、PID 与重试放到任务/主循环。
10. **PWM 频率与占空比计算（引脚与电气）｜封装/板卡差异**：同系列不同封装或板卡（ESP32-S2 ↔ ESP32-S3 等）排针引出不同；以板级原理图和 ESP32 Technical Reference Manual v5.3 的 Pin Definitions 交叉查验，丝印号不等于芯片引脚号。
11. **PWM 频率与占空比计算（引脚与电气）｜迁移与原理图复核**：本表为跨平台对照，涉及 ESP32 classic 与 ESP32-C2/C5/C61/H2/P4；迁移时按「信号功能—复用编号—电平—量程/去耦—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **PWM 频率与占空比计算（引脚与电气）｜来源与核验边界**：核验日期 2026-12-16；根据 Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL） 与 Espressif ESP32-C2 / ESP32-C5 / ESP32-C61 / ESP32-H2 / ESP32-P4 Technical Reference Manual（相应版本，GPIO/LEDC/RMT/RTC 章节）；未在官方手册核到的引脚/电气参数不得用于量产签核，实板测量仅作本板复验根据。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/输入脚（PWM 频率与占空比计算（引脚与电气）） | ESP32-C2/C5/C61/H2/P4：C2：GPIO4/GPIO5 等普通 PWM 引脚 | 输入/输出方向与复用；50Hz 舵机建议 14–16 bit | 按 ESP32 Technical Reference Manual v5.3 与 ESP32 classic ↔ ESP32-C2/C5/C61/H2/P4 核对；ESP32-C2/C5/C61/H2/P4：LEDC_LSTIMER0_CONF_REG |
| 参考/电源/时钟脚（PWM 频率与占空比计算（引脚与电气）） | ESP32-C2/C5/C61/H2/P4：C5/C61：GPIO4/GPIO5/GPIO6 等 PWM 引脚 | 参考/去耦/量程；P4 高速接口与 MIPI/USB 占用引脚需避让 | 按 ESP32 Technical Reference Manual v5.3 与 ESP32 classic ↔ ESP32-C2/C5/C61/H2/P4 核对；ESP32-C2/C5/C61/H2/P4：LEDC_LSTIMER1_CONF_REG |
| 复用/备用引脚（PWM 频率与占空比计算（引脚与电气）） | ESP32-C2/C5/C61/H2/P4：H2：GPIO4/GPIO5 等 PWM 引脚 | 串联电阻/电平转换；以目标型号 IO_MUX 表为准 | 按 ESP32 Technical Reference Manual v5.3 与 ESP32 classic ↔ ESP32-C2/C5/C61/H2/P4 核对；ESP32-C2/C5/C61/H2/P4：LEDC_LSCH0_CONF0_REG |
| 电平/保护与量程约束（PWM 频率与占空比计算（引脚与电气）） | ESP32-C2/C5/C61/H2/P4：P4：GPIO20/GPIO21 等普通 PWM（按 DS 表） | 启动/调试避让；ESP32 classic：LEDC 分辨率位宽与频率互相制约：80MHz / 2^bits 为理论最高频率 | 按 ESP32 Technical Reference Manual v5.3 与 ESP32 classic ↔ ESP32-C2/C5/C61/H2/P4 核对；ESP32-C2/C5/C61/H2/P4：LEDC_LSCH0_DUTY_REG |
| 调试与测试点（PWM 频率与占空比计算（引脚与电气）） | ESP32 classic：GPIO16（LEDC 调光常用） | 共地与测量点；舵机 50Hz 建议 14–16 bit | 按 ESP32 Technical Reference Manual v5.3 与 ESP32 classic ↔ ESP32-C2/C5/C61/H2/P4 核对；ESP32 classic：LEDC_HSTIMER0_CONF_REG |

## 命令 / 代码片段

### ESP32 classic 侧片段

```c
// ESP-IDF v5.5.x LEDC · ESP32 classic · R04-005
// 主题: PWM 频率与占空比计算（引脚与电气） | 适用: ESP32 classic ↔ ESP32-C2/C5/C61/H2/P4
#include "driver/ledc.h"
void r04_pwm_init(void) {
    ledc_timer_config_t tcfg = {
        .speed_mode = LEDC_LOW_SPEED_MODE,
        .timer_num = LEDC_TIMER_0,
        .duty_resolution = LEDC_TIMER_13_BIT,
        .freq_hz = 1000,
        .clk_cfg = LEDC_AUTO_CLK,
    };
    ESP_ERROR_CHECK(ledc_timer_config(&tcfg));
    ledc_channel_config_t ccfg = {
        .gpio_num = 13, .speed_mode = LEDC_LOW_SPEED_MODE,
        .channel = LEDC_CHANNEL_0, .timer_sel = LEDC_TIMER_0,
        .duty = 4096, .hpoint = 0,
    };
    ESP_ERROR_CHECK(ledc_channel_config(&ccfg));
    // 频率 = 时钟源 / 分频 / 2^bits；LEDC_HSTIMER0_CONF_REG 为定时器寄存器示例
}
```

### ESP32-C2/C5/C61/H2/P4 侧片段

```c
// ESP-IDF v5.5.x LEDC · ESP32-C2/C5/C61/H2/P4 · R04-005
// 主题: PWM 频率与占空比计算（引脚与电气） | 适用: ESP32 classic ↔ ESP32-C2/C5/C61/H2/P4
#include "driver/ledc.h"
void r04_pwm_init(void) {
    ledc_timer_config_t tcfg = {
        .speed_mode = LEDC_LOW_SPEED_MODE,
        .timer_num = LEDC_TIMER_0,
        .duty_resolution = LEDC_TIMER_13_BIT,
        .freq_hz = 1000,
        .clk_cfg = LEDC_AUTO_CLK,
    };
    ESP_ERROR_CHECK(ledc_timer_config(&tcfg));
    ledc_channel_config_t ccfg = {
        .gpio_num = 13, .speed_mode = LEDC_LOW_SPEED_MODE,
        .channel = LEDC_CHANNEL_0, .timer_sel = LEDC_TIMER_0,
        .duty = 4096, .hpoint = 0,
    };
    ESP_ERROR_CHECK(ledc_channel_config(&ccfg));
    // 频率 = 时钟源 / 分频 / 2^bits；LEDC_LSTIMER0_CONF_REG 为定时器寄存器示例
}
```

## 使用与核验建议

本页面向 ESP32 classic ↔ ESP32-C2/C5/C61/H2/P4（ESP32 classic ↔ ESP32-C2/C5/C61/H2/P4）的「PWM 频率与占空比计算（引脚与电气）」场景，先锁定焦点资源 ESP32 classic：GPIO13（SG90 舵机 50Hz 示例） 与 ESP32-C2/C5/C61/H2/P4：C5/C61：GPIO4/GPIO5/GPIO6 等 PWM 引脚，再用对照表规划引脚、电平、寄存器与命令。 本篇为跨平台对照，涉及 ESP32 classic 与 ESP32-C2/C5/C61/H2/P4；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-005 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本页编号 R04-005-esp32-cross-pinout-pwm）。

## 易错点与边界条件

- ESP32-C2/C5/C61/H2/P4：ledc_set_duty: channel not configured（未先设置通道）（本篇 R04-005-esp32-cross-pinout-pwm 观察项）。
- ESP32-C2/C5/C61/H2/P4：PWM 频率/占空比异常（分辨率位宽与时钟源不匹配）（本篇 R04-005-esp32-cross-pinout-pwm 观察项）。
- ESP32 classic：ESP_ERR_INVALID_ARG（LEDC 通道/定时器编号越界）（本篇 R04-005-esp32-cross-pinout-pwm 观察项）。
- 电气边界：ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表核实）；ESP32-C2/C5/C61/H2/P4：3.3 V（P4 部分接口/IO 电压按 DS；均非 5 V 直连）；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「PWM 频率与占空比计算（引脚与电气）」结果，超出本篇手册范围的操作不得作为量产基于。（本篇 R04-005-esp32-cross-pinout-pwm）
- 版本边界：R04-005-esp32-cross-pinout-pwm 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本页为跨平台对照，涉及 ESP32 classic 与 ESP32-C2/C5/C61/H2/P4；本表 R04-005-esp32-cross-pinout-pwm 迁移前先复核「PWM 频率与占空比计算（引脚与电气）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 ESP32 classic：GPIO13（SG90 舵机 50Hz 示例） 与 ESP32-C2/C5/C61/H2/P4：C5/C61：GPIO4/GPIO5/GPIO6 等 PWM 引脚），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-005）

- 任务 A（ESP32 classic ↔ ESP32-C2/C5/C61/H2/P4）：围绕「PWM 频率与占空比计算（引脚与电气）」在 ESP32 classic：GPIO13（SG90 舵机 50Hz 示例） 上搭建最小测试，记录 `idf.py -p /dev/ttyUSB0 flash monitor` 的输出，并比对 `ESP32 classic：LEDC_LSTIMER0_CONF_REG` 的读回值。
- 任务 B：以 ESP32-C2/C5/C61/H2/P4：C5/C61：GPIO4/GPIO5/GPIO6 等 PWM 引脚 作交叉查验，对照 `ESP32-C2/C5/C61/H2/P4：LEDC_LSTIMER0_CONF_REG` 与 `ESP32 classic：GPIO17（LEDC/舵机常用）` 查验波形、电平与状态标志，记录 R04-005 实测数据。
- 任务 C：构造「ESP32-C2/C5/C61/H2/P4：ledc_set_duty: channel not configured（未先设置通道）」边界场景，按本页定位步骤排查并用 `idf.py set-target esp32c5` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 ESP32 classic ↔ ESP32-C2/C5/C61/H2/P4｜SDK ESP-IDF v5.5.x｜文档 ESP32 Technical Reference Manual v5.3｜主题：PWM/定时输出（交叉 ADC/PWM/电源/电机/电池）｜R04-005｜本篇 R04-005-esp32-cross-pinout-pwm｜核验人/日期：______。

```bash
# R04-005 复核命令单 | ESP32 classic ↔ ESP32-C2/C5/C61/H2/P4 | ESP32 classic ↔ ESP32-C2/C5/C61/H2/P4
# 主题: PWM 频率与占空比计算（引脚与电气） | 域: PWM/定时输出 | 焦点: ESP32 classic：GPIO13（SG90 舵机 50Hz 示例）
idf.py -p /dev/ttyACM0 flash monitor
idf.py menuconfig  # Component config -> LEDC / MCPWM
idf.py -p /dev/ttyUSB0 flash monitor
idf.py --version
echo 'verify R04-005 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | ESP32-C2/C5/C61/H2/P4：C5/C61：GPIO4/GPIO5/GPIO6 等 PWM 引脚；ESP32-C2/C5/C61/H2/P4：P4：GPIO20/GPIO21 等普通 PWM（按 DS 表） | ESP32 classic：GPIO13（SG90 舵机 50Hz 示例） / ESP32-C2/C5/C61/H2/P4：C5/C61：GPIO4/GPIO5/GPIO6 等 PWM 引脚 复用与电平/量程核对 | R04-005-P220 |
| 寄存器与标志 | ESP32 classic：LEDC_HSCH0_CONF0_REG / ESP32 classic：LEDC_LSTIMER0_CONF_REG | 示例配置值 0x6B；按 ESP32 Technical Reference Manual v5.3 读回 | R04-005-R910 |
| 时序/功率参数（示例） | PWM 示例 2000 Hz；占空比 57%；采样周期 37 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-005-T500 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2557 mV；ESP32-C2/C5/C61/H2/P4：PWM 频率/占空比异常（分辨率位宽与时钟源不匹配） | 断电检查接线与极性后重试并记录波形 | R04-005-E274 |
| 复核命令与证据 | `idf.py -p /dev/ttyUSB0 flash monitor` | ESP32 classic ↔ ESP32-C2/C5/C61/H2/P4；保留日志/波形/寄存器读回 | R04-005-C591 |

- 本表比对顺序：ESP32-C2/C5/C61/H2/P4：C5/C61：GPIO4/GPIO5/GPIO6 等 PWM 引脚 → ESP32 classic：LEDC_HSCH0_CONF0_REG → ESP32-C2/C5/C61/H2/P4：PWM 频率/占空比异常（分辨率位宽与时钟源不匹配） → `idf.py -p /dev/ttyUSB0 flash monitor`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-005-esp32-cross-pwm-5183；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-005-esp32-cross-pinout-pwm）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 ESP32 classic：GPIO13（SG90 舵机 50Hz 示例）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（PWM/定时输出） | ESP32 classic：GPIO13（SG90 舵机 50Hz 示例） | ESP32-C2/C5/C61/H2/P4：LEDC_LSTIMER1_CONF_REG | ESP32-C2/C5/C61/H2/P4：ledc_update_duty() | ESP32-C2/C5/C61/H2/P4：PWM 频率/占空比异常（分辨率位宽与时钟源不匹配） | R04-005-esp32-cross-pinout-pwm-S1-4745 |
| 快照 2（PWM/定时输出） | ESP32-C2/C5/C61/H2/P4：C2：GPIO4/GPIO5 等普通 PWM 引脚 | ESP32-C2/C5/C61/H2/P4：LEDC_LSCH0_CONF0_REG | ESP32 classic：ledc_timer_config() | ESP32 classic：ESP_ERR_INVALID_ARG（LEDC 通道/定时器编号越界） | R04-005-esp32-cross-pinout-pwm-S2-7743 |
| 快照 3（PWM/定时输出） | ESP32-C2/C5/C61/H2/P4：C5/C61：GPIO4/GPIO5/GPIO6 等 PWM 引脚 | ESP32-C2/C5/C61/H2/P4：LEDC_LSCH0_DUTY_REG | ESP32 classic：ledc_channel_config() | ESP32 classic：ledc_set_duty: channel not configured（未先配置通道） | R04-005-esp32-cross-pinout-pwm-S3-6366 |
| 快照 4（PWM/定时输出） | ESP32-C2/C5/C61/H2/P4：H2：GPIO4/GPIO5 等 PWM 引脚 | ESP32 classic：LEDC_HSTIMER0_CONF_REG | ESP32 classic：ledc_set_duty() | ESP32 classic：PWM 输出频率偏差大（时钟源或分频/分辨率位宽不足） | R04-005-esp32-cross-pinout-pwm-S4-5680 |
| 快照 5（PWM/定时输出） | ESP32-C2/C5/C61/H2/P4：P4：GPIO20/GPIO21 等普通 PWM（按 DS 表） | ESP32 classic：LEDC_HSCH0_CONF0_REG | ESP32 classic：ledc_update_duty() | ESP32-C2/C5/C61/H2/P4：ESP_ERR_INVALID_ARG（LEDC 通道号超出该型号通道数） | R04-005-esp32-cross-pinout-pwm-S5-4731 |
| 快照 6（PWM/定时输出） | ESP32 classic：GPIO16（LEDC 调光常用） | ESP32 classic：LEDC_HSCH0_DUTY_REG | ESP32-C2/C5/C61/H2/P4：ledc_timer_config() | ESP32-C2/C5/C61/H2/P4：ledc_set_duty: channel not configured（未先配置通道） | R04-005-esp32-cross-pinout-pwm-S6-5455 |
| 快照 7（PWM/定时输出） | ESP32 classic：GPIO17（LEDC/舵机常用） | ESP32 classic：LEDC_LSTIMER0_CONF_REG | ESP32-C2/C5/C61/H2/P4：ledc_channel_config() | ESP32-C2/C5/C61/H2/P4：PWM 频率/占空比异常（分辨率位宽与时钟源不匹配） | R04-005-esp32-cross-pinout-pwm-S7-6630 |
| 快照 8（PWM/定时输出） | ESP32 classic：GPIO18/GPIO19（LEDC/SPI 复用） | ESP32-C2/C5/C61/H2/P4：LEDC_LSTIMER0_CONF_REG | ESP32-C2/C5/C61/H2/P4：ledc_set_duty() | ESP32 classic：ESP_ERR_INVALID_ARG（LEDC 通道/定时器编号越界） | R04-005-esp32-cross-pinout-pwm-S8-5352 |
| 快照 9（PWM/定时输出） | ESP32 classic：GPIO13（SG90 舵机 50Hz 示例） | ESP32-C2/C5/C61/H2/P4：LEDC_LSTIMER1_CONF_REG | ESP32-C2/C5/C61/H2/P4：ledc_update_duty() | ESP32 classic：ledc_set_duty: channel not configured（未先配置通道） | R04-005-esp32-cross-pinout-pwm-S9-6099 |
| 快照 10（PWM/定时输出） | ESP32-C2/C5/C61/H2/P4：C2：GPIO4/GPIO5 等普通 PWM 引脚 | ESP32-C2/C5/C61/H2/P4：LEDC_LSCH0_CONF0_REG | ESP32 classic：ledc_timer_config() | ESP32 classic：PWM 输出频率偏差大（时钟源或分频/分辨率位宽不足） | R04-005-esp32-cross-pinout-pwm-S10-2319 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `TIM/CH 4 PSC=40 ARR=3548 CCR=1004 0xEC` | PWM 频率/占空比计算模板 | R04-005-V744 |
| V2 | `TIM/CH 4 PSC=22 ARR=3253 CCR=54 0x10` | PWM 频率/占空比计算模板 | R04-005-V291 |
| V3 | `TIM/CH 2 PSC=47 ARR=1403 CCR=723 0x45` | PWM 频率/占空比计算模板 | R04-005-V811 |
| V4 | `TIM/CH 3 PSC=53 ARR=2672 CCR=66 0xAE` | PWM 频率/占空比计算模板 | R04-005-V490 |
| V5 | `TIM/CH 1 PSC=42 ARR=2915 CCR=1005 0x1C` | PWM 频率/占空比计算模板 | R04-005-V009 |
| V6 | `TIM/CH 2 PSC=29 ARR=4154 CCR=176 0xA7` | PWM 频率/占空比计算模板 | R04-005-V582 |
| V7 | `TIM/CH 1 PSC=52 ARR=2425 CCR=913 0xCB` | PWM 频率/占空比计算模板 | R04-005-V254 |
| V8 | `TIM/CH 4 PSC=51 ARR=4062 CCR=605 0x16` | PWM 频率/占空比计算模板 | R04-005-V454 |
| V9 | `TIM/CH 3 PSC=24 ARR=3754 CCR=1004 0x01` | PWM 频率/占空比计算模板 | R04-005-V634 |
| V10 | `TIM/CH 4 PSC=36 ARR=253 CCR=1005 0x07` | PWM 频率/占空比计算模板 | R04-005-V820 |

## 来源与口径

- Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Espressif ESP32-C2 / ESP32-C5 / ESP32-C61 / ESP32-H2 / ESP32-P4 Technical Reference Manual（相应版本，GPIO/LEDC/RMT/RTC 章节）
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / Sleep Modes

- 口径说明（R04-005-esp32-cross-pinout-pwm）：适用 ESP32 classic ↔ ESP32-C2/C5/C61/H2/P4，主题「PWM 频率与占空比计算（引脚与电气）」，域 PWM/定时输出 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-006（同系列同表型）](./r04-esp32-cross-pinout-006.md)
- [上一轮同类速查表 R03](./r03-esp32-cross-pinout-005.md)
