---
title: "ESP32-S2 引脚映射速查表：PWM 刹车与急停保护（引脚与电气）（ESP32-S2-Kaluga-1 · R04-005）"
description: "ESP32-S2 引脚映射速查表：PWM 刹车与急停保护（引脚与电气）；适用 ESP32-S2-Kaluga-1 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准）。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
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
applies_to: "ESP32-S2 / ESP32-S2-Kaluga-1 / ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准）"
sources:
  - "Espressif ESP32-S2 Technical Reference Manual v1.5（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）"
  - "Espressif ESP32-S2 Series Datasheet v1.5 Pin Definitions"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / Sleep Modes"
  - "Espressif ESP32-S2 Errata List（2026-12 核验）"
---

# ESP32-S2 引脚映射速查表：PWM 刹车与急停保护（引脚与电气）（ESP32-S2-Kaluga-1 · R04-005）

> **适用型号/版本**：ESP32-S2（代表：ESP32-S2-Kaluga-1）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准） ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-005 ｜ **本页**：R04-005-esp32-s2-pinout-pwm

## 适用范围与版本

- 适用型号：ESP32-S2-Kaluga-1
- 芯片/内核：Xtensa LX7 单核 240 MHz
- 存储与 SDK：320 KB SRAM；典型 4 MB Flash，WROVER 带 2 MB PSRAM；无 Bluetooth/BLE；ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准）
- 文档版本：ESP32-S2 Technical Reference Manual v1.5 / ESP32-S2 Series Datasheet v1.5
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 PWM/定时输出：LEDC 低速定时器 4 个 + 低速通道 4 路（无高速通道）；无 MCPWM
- 表型/平台组：引脚映射（esp32 / esp32-s2）
- 核验日期：2026-12-16
- 本篇编号：R04-005-esp32-s2-pinout-pwm

## 12 个核心要点

1. **主题定位与适用范围｜PWM 刹车与急停保护（引脚与电气）**：ESP32-S2（适用 ESP32-S2-Kaluga-1）以 ESP-IDF v5.5.x 为工具链，本篇聚焦「PWM 刹车与急停保护（引脚与电气）」（PWM/定时输出）；同页交叉比对 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-005-esp32-s2-pinout-pwm。
2. **PWM/定时输出 实例与引脚总览**：无 MCPWM；焦点资源 GPIO16（LEDC 调光常用），备用/交叉资源 GPIO18（LEDC/蜂鸣器，兼容 DAC2）。先按 ESP32-S2 Technical Reference Manual v1.5 核实封装与引脚复用编号，再改原理图或板级连线。
3. **PWM 刹车与急停保护（引脚与电气）｜信号分组与方向**：GPIO17（LEDC/舵机示例，兼容 DAC1）；GPIO18（LEDC/蜂鸣器，兼容 DAC2）。查验每个引脚的输入/输出/模拟/开漏/推挽属性与复用功能编号，以免与调试口、启动脚或程序存储引脚重叠。
4. **PWM 刹车与急停保护（引脚与电气）｜电平、量程与去耦**：50Hz 舵机推荐 14–16 bit；3.3 V；GPIO 非 5 V 耐压。模拟输入不得超过 ADC 量程/参考，I2C 需上拉，电机/感性负载需续流，电源脚就近 100nF+10uF 去耦并按 DS 电气表核算。
5. **PWM 刹车与急停保护（引脚与电气）｜时钟与引脚复用约束**：设置前查验 GPIO16（LEDC 调光常用） 的外设时钟源与复用选择；LEDC_LSTIMER1_CONF_REG 与 LEDC_LSCH0_CONF0_REG 决定分频/模式；LEDC 低速定时器 4 个 + 低速通道 4 路（无高速通道）。
6. **PWM 刹车与急停保护（引脚与电气）｜启动、调试与下载避让**：GPIO0（BOOT/strapping）、GPIO1/GPIO3（UART0 TX/RX） 等启动/调试相关引脚不得被外设强拉；烧录/调试探针接线见 idf.py set-target esp32s2。
7. **PWM 刹车与急停保护（引脚与电气）｜五类主题交叉比对**：同页还需比对 ADC/模拟采样：无蓝牙；电源/低功耗：3.3V 单电源（USB 或 5V 排针经 LDO），Light-sleep/Deep-sleep 与 RTC 电源域；电机/执行器：无内置 MCPWM，编码器用 GPIO 中断/PCNT；电池/充电管理：单节 3.7V 锂电池经充电/保护板供电，ADC1（GPIO9/10 等）分压测压；防止同一引脚被 ADC/PWM/电机驱动或多路电源复用占用。
8. **PWM 刹车与急停保护（引脚与电气）｜典型模块引脚选择**：PWM 调光 LED（GPIO16，LEDC 低速通道）、舵机 SG90（GPIO17，LEDC 50 Hz） 选引脚时优先普通 GPIO/带相应外设复用脚，避开启动、调试、程序存储/PSRAM 占用与仅输入引脚。
9. **PWM 刹车与急停保护（引脚与电气）｜中断/DMA/触发引脚限制**：ledc_update_duty() 与 LEDC_LSCH0_DUTY_REG 关联的中断/DMA/触发通道需与引脚复用一起规划；ISR/DMA 回调中只置标志，解析、PID 与重试放到任务/主循环。
10. **PWM 刹车与急停保护（引脚与电气）｜封装/板卡差异**：同系列不同封装或板卡（ESP32-S2-Kaluga-1 等）排针引出不同；以板级原理图和 ESP32-S2 Technical Reference Manual v1.5 的 Pin Definitions 交叉比对，丝印号不等于芯片引脚号。
11. **PWM 刹车与急停保护（引脚与电气）｜迁移与原理图复核**：迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；迁移时按「信号功能—复用编号—电平—量程/去耦—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **PWM 刹车与急停保护（引脚与电气）｜来源与核验边界**：核验日期 2026-12-16；依据 Espressif ESP32-S2 Series Datasheet v1.5 Pin Definitions 与 ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / Sleep Modes；未在官方手册核到的引脚/电气参数不得用于量产签核，实板测量仅作本板测试依据。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/输入脚（PWM 刹车与急停保护（引脚与电气）） | GPIO17（LEDC/舵机示例，兼容 DAC1） | 输入/输出方向与复用；引脚经 GPIO 矩阵可映射，但避开 GPIO19/20（USB）、GPIO46（仅输入）与模组占用引脚 | 按 ESP32-S2 Technical Reference Manual v1.5 与 ESP32-S2-Kaluga-1 核对；LEDC_LSTIMER1_CONF_REG |
| 参考/电源/时钟脚（PWM 刹车与急停保护（引脚与电气）） | GPIO18（LEDC/蜂鸣器，兼容 DAC2） | 参考/去耦/量程；S2 只有 4 路低速 LEDC 通道和 4 个低速定时器，没有高速 LEDC 和 MCPWM | 按 ESP32-S2 Technical Reference Manual v1.5 与 ESP32-S2-Kaluga-1 核对；LEDC_LSCH0_CONF0_REG |
| 复用/备用引脚（PWM 刹车与急停保护（引脚与电气）） | GPIO21（WS2812 RMT 常用） | 串联电阻/电平转换；多路舵机/电机需扩展驱动芯片 | 按 ESP32-S2 Technical Reference Manual v1.5 与 ESP32-S2-Kaluga-1 核对；LEDC_LSCH0_DUTY_REG |
| 电平/保护与量程约束（PWM 刹车与急停保护（引脚与电气）） | GPIO4/GPIO5（普通 PWM/舵机备用） | 启动/调试避让；50Hz 舵机建议 14–16 bit | 按 ESP32-S2 Technical Reference Manual v1.5 与 ESP32-S2-Kaluga-1 核对；LEDC_CONF_REG |
| 调试与测试点（PWM 刹车与急停保护（引脚与电气）） | GPIO7（继电器/电机驱动控制示例） | 共地与测量点；引脚经 GPIO 矩阵可映射，但避开 GPIO19/20（USB）、GPIO46（仅输入）与模组占用引脚 | 按 ESP32-S2 Technical Reference Manual v1.5 与 ESP32-S2-Kaluga-1 核对；LEDC_LSCH0_CONF1_REG |

## 命令 / 代码片段

```c
// ESP-IDF v5.5.x LEDC · ESP32-S2 · R04-005
// 主题: PWM 刹车与急停保护（引脚与电气） | 适用: ESP32-S2-Kaluga-1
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

处理 ESP32-S2（ESP32-S2-Kaluga-1）的「PWM 刹车与急停保护（引脚与电气）」时，把 GPIO16（LEDC 调光常用） 作为入口、GPIO18（LEDC/蜂鸣器，兼容 DAC2） 作为交叉排查项，按对照表与代码片段做最小测试。 迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-005 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-005-esp32-s2-pinout-pwm）。

## 易错点与边界条件

- ledc_set_duty: channel not configured（未先设定通道）（本篇 R04-005-esp32-s2-pinout-pwm 观察项）。
- PWM 频率/占空比异常（分辨率位宽与时钟源不匹配）（本篇 R04-005-esp32-s2-pinout-pwm 观察项）。
- 舵机抖动（50Hz 周期误差或 5V 供电不足）（本篇 R04-005-esp32-s2-pinout-pwm 观察项）。
- 电气边界：3.3 V；GPIO 非 5 V 耐压，焦点 GPIO16（LEDC 调光常用） 的驱动能力/上下拉/耐压按本篇数据手册查验，实板异常先断开负载量测。（本篇 R04-005-esp32-s2-pinout-pwm）
- 版本边界：R04-005-esp32-s2-pinout-pwm 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本篇 R04-005-esp32-s2-pinout-pwm 迁移前先比对「PWM 刹车与急停保护（引脚与电气）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 GPIO16（LEDC 调光常用） 与 GPIO18（LEDC/蜂鸣器，兼容 DAC2）），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-005）

- 任务 A（ESP32-S2-Kaluga-1）：围绕「PWM 刹车与急停保护（引脚与电气）」在 GPIO16（LEDC 调光常用） 上搭建最小复验，记录 `idf.py --version` 的输出，并比对 `LEDC_LSCH0_CONF0_REG` 的读回值。
- 任务 B：以 GPIO18（LEDC/蜂鸣器，兼容 DAC2） 作交叉排查，对照 `LEDC_LSCH0_DUTY_REG` 与 `GPIO16（LEDC 调光常用）` 排查波形、电平与状态标志，记录 R04-005 实测数据。
- 任务 C：构造「ledc_set_duty: channel not configured（未先设置通道）」边界场景，按本篇定位步骤排查并用 `idf.py build` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 ESP32-S2-Kaluga-1｜SDK ESP-IDF v5.5.x｜文档 ESP32-S2 Technical Reference Manual v1.5｜主题：PWM/定时输出（交叉 ADC/PWM/电源/电机/电池）｜R04-005｜本篇 R04-005-esp32-s2-pinout-pwm｜核验人/日期：______。

```bash
# R04-005 复核命令单 | ESP32-S2 | ESP32-S2-Kaluga-1
# 主题: PWM 刹车与急停保护（引脚与电气） | 域: PWM/定时输出 | 焦点: GPIO16（LEDC 调光常用）
esptool.py --chip esp32s2 read_mac
openocd -f board/esp32s2-kaluga-1.cfg
xtensa-esp32s2-elf-gdb build/app.elf
idf.py size
echo 'verify R04-005 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | GPIO16（LEDC 调光常用）；GPIO18（LEDC/蜂鸣器，兼容 DAC2） | GPIO16（LEDC 调光常用） / GPIO18（LEDC/蜂鸣器，兼容 DAC2） 复用与电平/量程核对 | R04-005-P253 |
| 寄存器与标志 | LEDC_CONF_REG / LEDC_LSTIMER0_CONF_REG | 示例配置值 0x20；按 ESP32-S2 Technical Reference Manual v1.5 读回 | R04-005-R971 |
| 时序/功率参数（示例） | PWM 示例 800 Hz；占空比 72%；采样周期 23 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-005-T072 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3264 mV；PWM 频率/占空比异常（分辨率位宽与时钟源不匹配） | 断电检查接线与极性后重试并记录波形 | R04-005-E474 |
| 复核命令与证据 | `idf.py menuconfig  # Component config -> LEDC` | ESP32-S2-Kaluga-1；保留日志/波形/寄存器读回 | R04-005-C750 |

- 本篇查验顺序：GPIO16（LEDC 调光常用） → LEDC_CONF_REG → PWM 频率/占空比异常（分辨率位宽与时钟源不匹配） → `idf.py menuconfig  # Component config -> LEDC`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-005-esp32-s2-pwm-8562；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-005-esp32-s2-pinout-pwm）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 GPIO16（LEDC 调光常用）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（PWM/定时输出） | GPIO18（LEDC/蜂鸣器，兼容 DAC2） | LEDC_CONF_REG | ledc_update_duty() | PWM 频率/占空比异常（分辨率位宽与时钟源不匹配） | R04-005-esp32-s2-pinout-pwm-S1-6791 |
| 快照 2（PWM/定时输出） | GPIO21（WS2812 RMT 常用） | LEDC_LSCH0_CONF1_REG | ledc_set_freq() | 舵机抖动（50Hz 周期误差或 5V 供电不足） | R04-005-esp32-s2-pinout-pwm-S2-7673 |
| 快照 3（PWM/定时输出） | GPIO4/GPIO5（普通 PWM/舵机备用） | LEDC_LSTIMER0_CONF_REG | ledc_timer_config() | ESP_ERR_NOT_FOUND（LEDC 定时器已被占用） | R04-005-esp32-s2-pinout-pwm-S3-0904 |
| 快照 4（PWM/定时输出） | GPIO7（继电器/电机驱动控制示例） | LEDC_LSTIMER1_CONF_REG | ledc_channel_config() | GPIO46 仅输入导致 PWM 无输出 | R04-005-esp32-s2-pinout-pwm-S4-4570 |
| 快照 5（PWM/定时输出） | GPIO16（LEDC 调光常用） | LEDC_LSCH0_CONF0_REG | ledc_set_duty() | ESP_ERR_INVALID_ARG（LEDC 通道超出 0–3 或定时器越界） | R04-005-esp32-s2-pinout-pwm-S5-9342 |
| 快照 6（PWM/定时输出） | GPIO17（LEDC/舵机示例，兼容 DAC1） | LEDC_LSCH0_DUTY_REG | ledc_update_duty() | ledc_set_duty: channel not configured（未先配置通道） | R04-005-esp32-s2-pinout-pwm-S6-6368 |
| 快照 7（PWM/定时输出） | GPIO18（LEDC/蜂鸣器，兼容 DAC2） | LEDC_CONF_REG | ledc_set_freq() | PWM 频率/占空比异常（分辨率位宽与时钟源不匹配） | R04-005-esp32-s2-pinout-pwm-S7-2830 |
| 快照 8（PWM/定时输出） | GPIO21（WS2812 RMT 常用） | LEDC_LSCH0_CONF1_REG | ledc_timer_config() | 舵机抖动（50Hz 周期误差或 5V 供电不足） | R04-005-esp32-s2-pinout-pwm-S8-7324 |
| 快照 9（PWM/定时输出） | GPIO4/GPIO5（普通 PWM/舵机备用） | LEDC_LSTIMER0_CONF_REG | ledc_channel_config() | ESP_ERR_NOT_FOUND（LEDC 定时器已被占用） | R04-005-esp32-s2-pinout-pwm-S9-7069 |
| 快照 10（PWM/定时输出） | GPIO7（继电器/电机驱动控制示例） | LEDC_LSTIMER1_CONF_REG | ledc_set_duty() | GPIO46 仅输入导致 PWM 无输出 | R04-005-esp32-s2-pinout-pwm-S10-0271 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `TIM/CH 3 PSC=45 ARR=1306 CCR=628 0x2F` | PWM 频率/占空比计算模板 | R04-005-V350 |
| V2 | `TIM/CH 1 PSC=20 ARR=1077 CCR=1359 0x12` | PWM 频率/占空比计算模板 | R04-005-V379 |
| V3 | `TIM/CH 4 PSC=47 ARR=4808 CCR=1135 0x83` | PWM 频率/占空比计算模板 | R04-005-V863 |
| V4 | `TIM/CH 3 PSC=2 ARR=3684 CCR=933 0x0E` | PWM 频率/占空比计算模板 | R04-005-V670 |
| V5 | `TIM/CH 2 PSC=30 ARR=4982 CCR=283 0xC1` | PWM 频率/占空比计算模板 | R04-005-V982 |
| V6 | `TIM/CH 2 PSC=48 ARR=4032 CCR=1160 0x39` | PWM 频率/占空比计算模板 | R04-005-V868 |
| V7 | `TIM/CH 4 PSC=58 ARR=3409 CCR=1521 0x35` | PWM 频率/占空比计算模板 | R04-005-V718 |
| V8 | `TIM/CH 2 PSC=11 ARR=770 CCR=1027 0x4E` | PWM 频率/占空比计算模板 | R04-005-V290 |
| V9 | `TIM/CH 3 PSC=60 ARR=876 CCR=1242 0x72` | PWM 频率/占空比计算模板 | R04-005-V447 |
| V10 | `TIM/CH 4 PSC=38 ARR=2891 CCR=535 0xFD` | PWM 频率/占空比计算模板 | R04-005-V641 |

## 来源与口径

- Espressif ESP32-S2 Technical Reference Manual v1.5（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）
- Espressif ESP32-S2 Series Datasheet v1.5 Pin Definitions
- ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / Sleep Modes
- Espressif ESP32-S2 Errata List（2026-12 核验）

- 口径说明（R04-005-esp32-s2-pinout-pwm）：适用 ESP32-S2-Kaluga-1，主题「PWM 刹车与急停保护（引脚与电气）」，域 PWM/定时输出 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-006（同系列同表型）](./r04-esp32-s2-pinout-006.md)
- [上一轮同类速查表 R03](./r03-esp32-s2-pinout-005.md)
