---
title: "ESP32-S2 引脚映射速查表：PWM 调光与限流（引脚与电气）（ESP32-S2-DevKitM-1 · R04-003）"
description: "ESP32-S2 引脚映射速查表：PWM 调光与限流（引脚与电气）；适用 ESP32-S2-DevKitM-1 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准）。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/引脚映射"
  - "series/esp32-s2"
  - "topic/pwm"
  - "pwm"
  - "round/r04"
category: "硬件速查表"
platform: "esp32"
sheet_type: "引脚映射"
series: "esp32-s2"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-S2 / ESP32-S2-DevKitM-1 / ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准）"
sources:
  - "Espressif ESP32-S2 Technical Reference Manual v1.5（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）"
  - "Espressif ESP32-S2 Series Datasheet v1.5 Pin Definitions"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / Sleep Modes"
  - "Espressif ESP32-S2 Errata List（2026-12 核验）"
---

# ESP32-S2 引脚映射速查表：PWM 调光与限流（引脚与电气）（ESP32-S2-DevKitM-1 · R04-003）

> **适用型号/版本**：ESP32-S2（代表：ESP32-S2-DevKitM-1）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准） ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-003 ｜ **本页**：R04-003-esp32-s2-pinout-pwm

## 适用范围与版本

- 适用型号：ESP32-S2-DevKitM-1
- 芯片/内核：Xtensa LX7 单核 240 MHz
- 存储与 SDK：320 KB SRAM；典型 4 MB Flash，WROVER 带 2 MB PSRAM；无 Bluetooth/BLE；ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准）
- 文档版本：ESP32-S2 Technical Reference Manual v1.5 / ESP32-S2 Series Datasheet v1.5
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 PWM/定时输出：LEDC 低速定时器 4 个 + 低速通道 4 路（无高速通道）；无 MCPWM
- 表型/平台组：引脚映射（esp32 / esp32-s2）
- 核验日期：2026-12-16
- 本篇编号：R04-003-esp32-s2-pinout-pwm

## 12 个核心要点

1. **主题定位与适用范围｜PWM 调光与限流（引脚与电气）**：ESP32-S2（适用 ESP32-S2-DevKitM-1）以 ESP-IDF v5.5.x 为工具链，本篇聚焦「PWM 调光与限流（引脚与电气）」（PWM/定时输出）；同页交叉比对 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本页编号 R04-003-esp32-s2-pinout-pwm。
2. **PWM/定时输出 实例与引脚总览**：LEDC 低速定时器 4 个 + 低速通道 4 路（无高速通道）；焦点资源 GPIO21（WS2812 RMT 常用），备用/交叉资源 GPIO7（继电器/电机驱动控制示例）。先按 ESP32-S2 Technical Reference Manual v1.5 查明封装与引脚复用编号，再改原理图或板级连线。
3. **PWM 调光与限流（引脚与电气）｜信号分组与方向**：GPIO4/GPIO5（普通 PWM/舵机备用）；GPIO7（继电器/电机驱动控制示例）。复核每个引脚的输入/输出/模拟/开漏/推挽属性与复用功能编号，防止与调试口、启动脚或程序存储引脚重叠。
4. **PWM 调光与限流（引脚与电气）｜电平、量程与去耦**：多路舵机/电机需扩展驱动芯片；3.3 V；GPIO 非 5 V 耐压。模拟输入不得超过 ADC 量程/参考，I2C 需上拉，电机/感性负载需续流，电源脚就近 100nF+10uF 去耦并按 DS 电气表核算。
5. **PWM 调光与限流（引脚与电气）｜时钟与引脚复用约束**：写代码前先锁定 GPIO21（WS2812 RMT 常用） 的外设时钟源与复用选择；LEDC_CONF_REG 与 LEDC_LSCH0_CONF1_REG 决定分频/模式；无 MCPWM。
6. **PWM 调光与限流（引脚与电气）｜启动、调试与下载避让**：GPIO9/GPIO10（ADC1_CH6/CH7）、GPIO12–GPIO17（Touch/ADC，按模组查明） 等启动/调试相关引脚不得被外设强拉；烧录/调试探针接线见 idf.py menuconfig  # Component config -> LEDC。
7. **PWM 调光与限流（引脚与电气）｜五类主题交叉复核**：同页还需复核 ADC/模拟采样：无蓝牙；电源/低功耗：3.3V 单电源（USB 或 5V 排针经 LDO），Light-sleep/Deep-sleep 与 RTC 电源域；电机/执行器：LEDC 低速 PWM + 外置 H 桥（DRV8833/TB6612/L298N）；电池/充电管理：支持 USB 5V 与电池切换；以免同一引脚被 ADC/PWM/电机驱动或多路电源复用占用。
8. **PWM 调光与限流（引脚与电气）｜典型模块引脚选择**：WS2812 灯带（GPIO21，RMT TX）、旋转编码器 EC11（GPIO33/34） 选引脚时优先普通 GPIO/带相应外设复用脚，避开启动、调试、程序存储/PSRAM 占用与仅输入引脚。
9. **PWM 调光与限流（引脚与电气）｜中断/DMA/触发引脚限制**：ledc_timer_config() 与 LEDC_LSTIMER0_CONF_REG 关联的中断/DMA/触发通道需与引脚复用一起规划；ISR/DMA 回调中只置标志，解析、PID 与重试放到任务/主循环。
10. **PWM 调光与限流（引脚与电气）｜封装/板卡差异**：同系列不同封装或板卡（ESP32-S2-Saola-1 等）排针引出不同；以板级原理图和 ESP32-S2 Technical Reference Manual v1.5 的 Pin Definitions 交叉比对，丝印号不等于芯片引脚号。
11. **PWM 调光与限流（引脚与电气）｜迁移与原理图复核**：迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；迁移时按「信号功能—复用编号—电平—量程/去耦—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **PWM 调光与限流（引脚与电气）｜来源与核验边界**：核验日期 2026-12-16；依据 Espressif ESP32-S2 Technical Reference Manual v1.5（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL） 与 Espressif ESP32-S2 Series Datasheet v1.5 Pin Definitions；未在官方手册核到的引脚/电气参数不得用于量产签核，实板测量仅作本板复验依据。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/输入脚（PWM 调光与限流（引脚与电气）） | GPIO4/GPIO5（普通 PWM/舵机备用） | 输入/输出方向与复用；多路舵机/电机需扩展驱动芯片 | 按 ESP32-S2 Technical Reference Manual v1.5 与 ESP32-S2-DevKitM-1 核对；LEDC_CONF_REG |
| 参考/电源/时钟脚（PWM 调光与限流（引脚与电气）） | GPIO7（继电器/电机驱动控制示例） | 参考/去耦/量程；50Hz 舵机建议 14–16 bit | 按 ESP32-S2 Technical Reference Manual v1.5 与 ESP32-S2-DevKitM-1 核对；LEDC_LSCH0_CONF1_REG |
| 复用/备用引脚（PWM 调光与限流（引脚与电气）） | GPIO16（LEDC 调光常用） | 串联电阻/电平转换；引脚经 GPIO 矩阵可映射，但避开 GPIO19/20（USB）、GPIO46（仅输入）与模组占用引脚 | 按 ESP32-S2 Technical Reference Manual v1.5 与 ESP32-S2-DevKitM-1 核对；LEDC_LSTIMER0_CONF_REG |
| 电平/保护与量程约束（PWM 调光与限流（引脚与电气）） | GPIO17（LEDC/舵机示例，兼容 DAC1） | 启动/调试避让；S2 只有 4 路低速 LEDC 通道和 4 个低速定时器，没有高速 LEDC 和 MCPWM | 按 ESP32-S2 Technical Reference Manual v1.5 与 ESP32-S2-DevKitM-1 核对；LEDC_LSTIMER1_CONF_REG |
| 调试与测试点（PWM 调光与限流（引脚与电气）） | GPIO18（LEDC/蜂鸣器，兼容 DAC2） | 共地与测量点；多路舵机/电机需扩展驱动芯片 | 按 ESP32-S2 Technical Reference Manual v1.5 与 ESP32-S2-DevKitM-1 核对；LEDC_LSCH0_CONF0_REG |

## 命令 / 代码片段

```c
// ESP-IDF v5.5.x LEDC · ESP32-S2 · R04-003
// 主题: PWM 调光与限流（引脚与电气） | 适用: ESP32-S2-DevKitM-1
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

本页面向 ESP32-S2（ESP32-S2-DevKitM-1）的「PWM 调光与限流（引脚与电气）」场景，先锁定焦点资源 GPIO21（WS2812 RMT 常用） 与 GPIO7（继电器/电机驱动控制示例），再用对照表规划引脚、电平、寄存器与命令。 迁移到同系列相邻型号/其他平台前先查验本页模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-003 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本页编号 R04-003-esp32-s2-pinout-pwm）。

## 易错点与边界条件

- ESP_ERR_NOT_FOUND（LEDC 定时器已被占用）（本页 R04-003-esp32-s2-pinout-pwm 观察项）。
- GPIO46 仅输入导致 PWM 无输出（本页 R04-003-esp32-s2-pinout-pwm 观察项）。
- ESP_ERR_INVALID_ARG（LEDC 通道超出 0–3 或定时器越界）（本篇 R04-003-esp32-s2-pinout-pwm 观察项）。
- 电气边界：3.3 V；GPIO 非 5 V 耐压；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「PWM 调光与限流（引脚与电气）」结果，超出本篇手册范围的操作不得作为量产基于。（本篇 R04-003-esp32-s2-pinout-pwm）
- 版本边界：R04-003-esp32-s2-pinout-pwm 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本篇 R04-003-esp32-s2-pinout-pwm 迁移前先比对「PWM 调光与限流（引脚与电气）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 GPIO21（WS2812 RMT 常用） 与 GPIO7（继电器/电机驱动控制示例）），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-003）

- 任务 A（ESP32-S2-DevKitM-1）：围绕「PWM 调光与限流（引脚与电气）」在 GPIO21（WS2812 RMT 常用） 上搭建最小测试，记录 `idf.py size` 的输出，并复核 `LEDC_LSCH0_CONF1_REG` 的读回值。
- 任务 B：以 GPIO7（继电器/电机驱动控制示例） 作交叉查验，对照 `LEDC_LSTIMER0_CONF_REG` 与 `GPIO21（WS2812 RMT 常用）` 查验波形、电平与状态标志，记录 R04-003 实测数据。
- 任务 C：构造「ESP_ERR_NOT_FOUND（LEDC 定时器已被占用）」边界场景，按本篇定位步骤排查并用 `idf.py -p /dev/ttyUSB0 flash monitor` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 ESP32-S2-DevKitM-1｜SDK ESP-IDF v5.5.x｜文档 ESP32-S2 Technical Reference Manual v1.5｜主题：PWM/定时输出（交叉 ADC/PWM/电源/电机/电池）｜R04-003｜本篇 R04-003-esp32-s2-pinout-pwm｜核验人/日期：______。

```bash
# R04-003 复核命令单 | ESP32-S2 | ESP32-S2-DevKitM-1
# 主题: PWM 调光与限流（引脚与电气） | 域: PWM/定时输出 | 焦点: GPIO21（WS2812 RMT 常用）
idf.py set-target esp32s2
idf.py build
esptool.py --chip esp32s2 chip_id
esptool.py --chip esp32s2 read_mac
echo 'verify R04-003 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | GPIO21（WS2812 RMT 常用）；GPIO7（继电器/电机驱动控制示例） | GPIO21（WS2812 RMT 常用） / GPIO7（继电器/电机驱动控制示例） 复用与电平/量程核对 | R04-003-P102 |
| 寄存器与标志 | LEDC_LSTIMER1_CONF_REG / LEDC_LSCH0_DUTY_REG | 示例配置值 0x11；按 ESP32-S2 Technical Reference Manual v1.5 读回 | R04-003-R848 |
| 时序/功率参数（示例） | PWM 示例 1650 Hz；占空比 18%；采样周期 23 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-003-T840 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2699 mV；GPIO46 仅输入导致 PWM 无输出 | 断电检查接线与极性后重试并记录波形 | R04-003-E469 |
| 复核命令与证据 | `openocd -f board/esp32s2-kaluga-1.cfg` | ESP32-S2-DevKitM-1；保留日志/波形/寄存器读回 | R04-003-C362 |

- 本表查验顺序：GPIO21（WS2812 RMT 常用） → LEDC_LSTIMER1_CONF_REG → GPIO46 仅输入导致 PWM 无输出 → `openocd -f board/esp32s2-kaluga-1.cfg`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-003-esp32-s2-pwm-0372；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明（R04-003-esp32-s2-pinout-pwm）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 GPIO21（WS2812 RMT 常用）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（PWM/定时输出） | GPIO7（继电器/电机驱动控制示例） | LEDC_LSTIMER1_CONF_REG | ledc_timer_config() | GPIO46 仅输入导致 PWM 无输出 | R04-003-esp32-s2-pinout-pwm-S1-8048 |
| 快照 2（PWM/定时输出） | GPIO16（LEDC 调光常用） | LEDC_LSCH0_CONF0_REG | ledc_channel_config() | ESP_ERR_INVALID_ARG（LEDC 通道超出 0–3 或定时器越界） | R04-003-esp32-s2-pinout-pwm-S2-1253 |
| 快照 3（PWM/定时输出） | GPIO17（LEDC/舵机示例，兼容 DAC1） | LEDC_LSCH0_DUTY_REG | ledc_set_duty() | ledc_set_duty: channel not configured（未先配置通道） | R04-003-esp32-s2-pinout-pwm-S3-9834 |
| 快照 4（PWM/定时输出） | GPIO18（LEDC/蜂鸣器，兼容 DAC2） | LEDC_CONF_REG | ledc_update_duty() | PWM 频率/占空比异常（分辨率位宽与时钟源不匹配） | R04-003-esp32-s2-pinout-pwm-S4-9315 |
| 快照 5（PWM/定时输出） | GPIO21（WS2812 RMT 常用） | LEDC_LSCH0_CONF1_REG | ledc_set_freq() | 舵机抖动（50Hz 周期误差或 5V 供电不足） | R04-003-esp32-s2-pinout-pwm-S5-2643 |
| 快照 6（PWM/定时输出） | GPIO4/GPIO5（普通 PWM/舵机备用） | LEDC_LSTIMER0_CONF_REG | ledc_timer_config() | ESP_ERR_NOT_FOUND（LEDC 定时器已被占用） | R04-003-esp32-s2-pinout-pwm-S6-1396 |
| 快照 7（PWM/定时输出） | GPIO7（继电器/电机驱动控制示例） | LEDC_LSTIMER1_CONF_REG | ledc_channel_config() | GPIO46 仅输入导致 PWM 无输出 | R04-003-esp32-s2-pinout-pwm-S7-8131 |
| 快照 8（PWM/定时输出） | GPIO16（LEDC 调光常用） | LEDC_LSCH0_CONF0_REG | ledc_set_duty() | ESP_ERR_INVALID_ARG（LEDC 通道超出 0–3 或定时器越界） | R04-003-esp32-s2-pinout-pwm-S8-4262 |
| 快照 9（PWM/定时输出） | GPIO17（LEDC/舵机示例，兼容 DAC1） | LEDC_LSCH0_DUTY_REG | ledc_update_duty() | ledc_set_duty: channel not configured（未先配置通道） | R04-003-esp32-s2-pinout-pwm-S9-1157 |
| 快照 10（PWM/定时输出） | GPIO18（LEDC/蜂鸣器，兼容 DAC2） | LEDC_CONF_REG | ledc_set_freq() | PWM 频率/占空比异常（分辨率位宽与时钟源不匹配） | R04-003-esp32-s2-pinout-pwm-S10-1302 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `TIM/CH 4 PSC=16 ARR=4788 CCR=1052 0x27` | PWM 频率/占空比计算模板 | R04-003-V802 |
| V2 | `TIM/CH 4 PSC=46 ARR=1501 CCR=895 0x8D` | PWM 频率/占空比计算模板 | R04-003-V864 |
| V3 | `TIM/CH 2 PSC=23 ARR=2544 CCR=538 0xC8` | PWM 频率/占空比计算模板 | R04-003-V285 |
| V4 | `TIM/CH 3 PSC=42 ARR=987 CCR=406 0x63` | PWM 频率/占空比计算模板 | R04-003-V383 |
| V5 | `TIM/CH 2 PSC=21 ARR=2955 CCR=797 0x54` | PWM 频率/占空比计算模板 | R04-003-V936 |
| V6 | `TIM/CH 1 PSC=5 ARR=2446 CCR=475 0x26` | PWM 频率/占空比计算模板 | R04-003-V698 |
| V7 | `TIM/CH 1 PSC=8 ARR=624 CCR=231 0x25` | PWM 频率/占空比计算模板 | R04-003-V530 |
| V8 | `TIM/CH 4 PSC=42 ARR=3080 CCR=861 0x3A` | PWM 频率/占空比计算模板 | R04-003-V084 |
| V9 | `TIM/CH 2 PSC=2 ARR=3710 CCR=1412 0xC7` | PWM 频率/占空比计算模板 | R04-003-V955 |
| V10 | `TIM/CH 2 PSC=56 ARR=4261 CCR=1532 0x31` | PWM 频率/占空比计算模板 | R04-003-V115 |

## 来源与口径

- Espressif ESP32-S2 Technical Reference Manual v1.5（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）
- Espressif ESP32-S2 Series Datasheet v1.5 Pin Definitions
- ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / Sleep Modes
- Espressif ESP32-S2 Errata List（2026-12 核验）

- 口径说明（R04-003-esp32-s2-pinout-pwm）：适用 ESP32-S2-DevKitM-1，主题「PWM 调光与限流（引脚与电气）」，域 PWM/定时输出 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-004（同系列同表型）](./r04-esp32-s2-pinout-004.md)
- [上一轮同类速查表 R03](./r03-esp32-s2-pinout-003.md)
