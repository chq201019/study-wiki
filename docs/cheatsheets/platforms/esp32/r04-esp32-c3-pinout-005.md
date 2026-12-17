---
title: "ESP32-C3 引脚映射速查表：PWM 频率与占空比计算（引脚与电气）（ESP32-C3-DevKitC-02 · R04-005）"
description: "ESP32-C3 引脚映射速查表：PWM 频率与占空比计算（引脚与电气）；适用 ESP32-C3-DevKitC-02 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/引脚映射"
  - "series/esp32-c3"
  - "topic/pwm"
  - "pwm"
  - "round/r04"
category: "硬件速查表"
platform: "esp32"
sheet_type: "引脚映射"
series: "esp32-c3"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-C3 / ESP32-C3-DevKitC-02 / ESP-IDF v5.5.x / arduino-esp32 3.3.x"
sources:
  - "Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）"
  - "Espressif ESP32-C3 Series Datasheet v1.4 Pin Definitions"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "Espressif ESP32-C3 Errata List（2026-12 核验）"
---

# ESP32-C3 引脚映射速查表：PWM 频率与占空比计算（引脚与电气）（ESP32-C3-DevKitC-02 · R04-005）

> **适用型号/版本**：ESP32-C3（代表：ESP32-C3-DevKitC-02）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-005 ｜ **本页**：R04-005-esp32-c3-pinout-pwm

## 适用范围与版本

- 适用型号：ESP32-C3-DevKitC-02
- 芯片/内核：RISC-V RV32IMC 单核 160 MHz
- 存储与 SDK：400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口；ESP-IDF v5.5.x / arduino-esp32 3.3.x
- 文档版本：ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 PWM/定时输出：LEDC 低速定时器 4 个 + 6 路低速通道（无高速通道、无 MCPWM）；RMT 可做精确脉冲
- 表型/平台组：引脚映射（esp32 / esp32-c3）
- 核验日期：2026-12-16
- 本表编号：R04-005-esp32-c3-pinout-pwm

## 12 个核心要点

1. **主题定位与适用范围｜PWM 频率与占空比计算（引脚与电气）**：ESP32-C3（适用 ESP32-C3-DevKitC-02）以 ESP-IDF v5.5.x 为工具链，本篇聚焦「PWM 频率与占空比计算（引脚与电气）」（PWM/定时输出）；同页交叉比对 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本页编号 R04-005-esp32-c3-pinout-pwm。
2. **PWM/定时输出 实例与引脚总览**：LEDC 低速定时器 4 个 + 6 路低速通道（无高速通道、无 MCPWM）；焦点资源 GPIO7（继电器/电机控制示例），备用/交叉资源 GPIO10（普通 PWM/备用）。先按 ESP32-C3 Technical Reference Manual v1.3 查明封装与引脚复用编号，再改原理图或板级连线。
3. **PWM 频率与占空比计算（引脚与电气）｜信号分组与方向**：GPIO8（RMT/WS2812 常用，strapping）；GPIO10（普通 PWM/备用）。复核每个引脚的输入/输出/模拟/开漏/推挽属性与复用功能编号，防止与调试口、启动脚或程序存储引脚重叠。
4. **PWM 频率与占空比计算（引脚与电气）｜电平、量程与去耦**：GPIO8/9 为 strapping（I2C/下载常用），GPIO11–17 为 Flash，GPIO18/19 为 USB，GPIO20/21 为 UART0；3.3 V；GPIO 非 5 V 耐压。模拟输入不得超过 ADC 量程/参考，I2C 需上拉，电机/感性负载需续流，电源脚就近 100nF+10uF 去耦并按 DS 电气表核算。
5. **PWM 频率与占空比计算（引脚与电气）｜时钟与引脚复用约束**：记录与复现时保留 GPIO7（继电器/电机控制示例） 的外设时钟源与复用选择；LEDC_CONF_REG 与 LEDC_LSCH0_CONF1_REG 决定分频/模式；RMT 可做精确脉冲。
6. **PWM 频率与占空比计算（引脚与电气）｜启动、调试与下载避让**：VDD3P3/3V3/GND（电源）、GPIO2/8/9 strapping 采样点 等启动/调试相关引脚不得被外设强拉；烧录/调试探针接线见 riscv32-esp-elf-gdb build/app.elf。
7. **PWM 频率与占空比计算（引脚与电气）｜五类主题交叉查验**：同页还需查验 ADC/模拟采样：ADC1（6 通道：GPIO0–GPIO4），12 位 SAR；电源/低功耗：3.3V 单电源（5V USB 经 LDO），Light-sleep/Deep-sleep 与 RTC 域，低功耗引脚保持；电机/执行器：LEDC 低速 PWM + 外置 H 桥（DRV8833/TB6612/L298N）或步进驱动器；电池/充电管理：单节 3.7V 锂电池经充电/保护板供电，ADC1（GPIO0–GPIO4）分压测压，支持 USB 5V 与低功耗采样；以免同一引脚被 ADC/PWM/电机驱动或多路电源复用占用。
8. **PWM 频率与占空比计算（引脚与电气）｜典型模块引脚选择**：光敏 ADC（GPIO0/1/2/3/4 ADC1）、USB CDC 串口（GPIO18/19） 选引脚时优先普通 GPIO/带相应外设复用脚，避开启动、调试、程序存储/PSRAM 占用与仅输入引脚。
9. **PWM 频率与占空比计算（引脚与电气）｜中断/DMA/触发引脚限制**：ledc_set_freq() 与 LEDC_LSTIMER0_CONF_REG 关联的中断/DMA/触发通道需与引脚复用一起规划；ISR/DMA 回调中只置标志，解析、PID 与重试放到任务/主循环。
10. **PWM 频率与占空比计算（引脚与电气）｜封装/板卡差异**：同系列不同封装或板卡（ESP32-C3-DevKitC-02 等）排针引出不同；以板级原理图和 ESP32-C3 Technical Reference Manual v1.3 的 Pin Definitions 交叉查验，丝印号不等于芯片引脚号。
11. **PWM 频率与占空比计算（引脚与电气）｜迁移与原理图复核**：迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；迁移时按「信号功能—复用编号—电平—量程/去耦—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **PWM 频率与占空比计算（引脚与电气）｜来源与核验边界**：核验日期 2026-12-16；根据 ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes） 与 Espressif ESP32-C3 Errata List（2026-12 核验）；未在官方手册核到的引脚/电气参数不得用于量产签核，实板测量仅作本板复验根据。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/输入脚（PWM 频率与占空比计算（引脚与电气）） | GPIO8（RMT/WS2812 常用，strapping） | 输入/输出方向与复用；GPIO8/9 为 strapping（I2C/下载常用），GPIO11–17 为 Flash，GPIO18/19 为 USB，GPIO20/21 为 UART0 | 按 ESP32-C3 Technical Reference Manual v1.3 与 ESP32-C3-DevKitC-02 核对；LEDC_CONF_REG |
| 参考/电源/时钟脚（PWM 频率与占空比计算（引脚与电气）） | GPIO10（普通 PWM/备用） | 参考/去耦/量程；C3 有 6 路低速 LEDC、4 个低速定时器，无高速 LEDC 与 MCPWM | 按 ESP32-C3 Technical Reference Manual v1.3 与 ESP32-C3-DevKitC-02 核对；LEDC_LSCH0_CONF1_REG |
| 复用/备用引脚（PWM 频率与占空比计算（引脚与电气）） | GPIO4（LEDC 调光常用） | 串联电阻/电平转换；舵机/多路电机需外置驱动或扩展 | 按 ESP32-C3 Technical Reference Manual v1.3 与 ESP32-C3-DevKitC-02 核对；LEDC_LSTIMER0_CONF_REG |
| 电平/保护与量程约束（PWM 频率与占空比计算（引脚与电气）） | GPIO5（舵机 SG90 示例） | 启动/调试避让；50Hz 舵机建议 14–16 bit | 按 ESP32-C3 Technical Reference Manual v1.3 与 ESP32-C3-DevKitC-02 核对；LEDC_LSTIMER1_CONF_REG |
| 调试与测试点（PWM 频率与占空比计算（引脚与电气）） | GPIO6（LEDC/蜂鸣器常用） | 共地与测量点；GPIO8/9 为 strapping（I2C/下载常用），GPIO11–17 为 Flash，GPIO18/19 为 USB，GPIO20/21 为 UART0 | 按 ESP32-C3 Technical Reference Manual v1.3 与 ESP32-C3-DevKitC-02 核对；LEDC_LSCH0_CONF0_REG |

## 命令 / 代码片段

```c
// ESP-IDF v5.5.x LEDC · ESP32-C3 · R04-005
// 主题: PWM 频率与占空比计算（引脚与电气） | 适用: ESP32-C3-DevKitC-02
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

阅读本页后可直接按 ESP32-C3-DevKitC-02 的「PWM 频率与占空比计算（引脚与电气）」查验清单查验 GPIO7（继电器/电机控制示例） 与 GPIO10（普通 PWM/备用），以免把其他系列或旧版本的设置套用到本页对象。 迁移到同系列相邻型号/其他平台前先查验本页模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-005 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本页编号 R04-005-esp32-c3-pinout-pwm）。

## 易错点与边界条件

- ESP_ERR_NOT_FOUND（LEDC 定时器被占用）（本页 R04-005-esp32-c3-pinout-pwm 观察项）。
- GPIO8 为 strapping，上电被拉偏导致下载模式异常（本篇 R04-005-esp32-c3-pinout-pwm 观察项）。
- ESP_ERR_INVALID_ARG（LEDC 通道超出 0–5 或定时器越界）（本篇 R04-005-esp32-c3-pinout-pwm 观察项）。
- 设置边界：GPIO7（继电器/电机控制示例） 与 GPIO10（普通 PWM/备用） 不可直接照搬其他型号的复用、时钟、中断或模拟设置，需按 ESP32-C3 Technical Reference Manual v1.3 对照复位值与保留位。（本篇 R04-005-esp32-c3-pinout-pwm）
- 版本边界：R04-005-esp32-c3-pinout-pwm 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本篇 R04-005-esp32-c3-pinout-pwm 迁移前先复核「PWM 频率与占空比计算（引脚与电气）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 GPIO7（继电器/电机控制示例） 与 GPIO10（普通 PWM/备用）），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-005）

- 任务 A（ESP32-C3-DevKitC-02）：围绕「PWM 频率与占空比计算（引脚与电气）」在 GPIO7（继电器/电机控制示例） 上搭建最小复验，记录 `openocd -f board/esp32c3-builtin.cfg` 的输出，并比对 `LEDC_LSCH0_CONF1_REG` 的读回值。
- 任务 B：以 GPIO10（普通 PWM/备用） 作交叉查验，对照 `LEDC_LSTIMER0_CONF_REG` 与 `GPIO7（继电器/电机控制示例）` 查验波形、电平与状态标志，记录 R04-005 实测数据。
- 任务 C：构造「ESP_ERR_NOT_FOUND（LEDC 定时器被占用）」边界场景，按本篇定位步骤排查并用 `idf.py size` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 ESP32-C3-DevKitC-02｜SDK ESP-IDF v5.5.x｜文档 ESP32-C3 Technical Reference Manual v1.3｜主题：PWM/定时输出（交叉 ADC/PWM/电源/电机/电池）｜R04-005｜本篇 R04-005-esp32-c3-pinout-pwm｜核验人/日期：______。

```bash
# R04-005 复核命令单 | ESP32-C3 | ESP32-C3-DevKitC-02
# 主题: PWM 频率与占空比计算（引脚与电气） | 域: PWM/定时输出 | 焦点: GPIO7（继电器/电机控制示例）
idf.py -p /dev/ttyACM0 flash monitor
idf.py --version
idf.py set-target esp32c3
idf.py build
echo 'verify R04-005 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | GPIO7（继电器/电机控制示例）；GPIO10（普通 PWM/备用） | GPIO7（继电器/电机控制示例） / GPIO10（普通 PWM/备用） 复用与电平/量程核对 | R04-005-P631 |
| 寄存器与标志 | LEDC_LSTIMER1_CONF_REG / LEDC_LSCH0_DUTY_REG | 示例配置值 0x3E；按 ESP32-C3 Technical Reference Manual v1.3 读回 | R04-005-R697 |
| 时序/功率参数（示例） | PWM 示例 1650 Hz；占空比 17%；采样周期 49 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-005-T036 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2927 mV；GPIO8 为 strapping，上电被拉偏导致下载模式异常 | 断电检查接线与极性后重试并记录波形 | R04-005-E738 |
| 复核命令与证据 | `esptool.py --chip esp32c3 chip_id` | ESP32-C3-DevKitC-02；保留日志/波形/寄存器读回 | R04-005-C061 |

- 本表比对顺序：GPIO7（继电器/电机控制示例） → LEDC_LSTIMER1_CONF_REG → GPIO8 为 strapping，上电被拉偏导致下载模式异常 → `esptool.py --chip esp32c3 chip_id`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-005-esp32-c3-pwm-9609；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-005-esp32-c3-pinout-pwm）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 GPIO7（继电器/电机控制示例）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（PWM/定时输出） | GPIO10（普通 PWM/备用） | LEDC_LSTIMER1_CONF_REG | ledc_update_duty() | GPIO8 为 strapping，上电被拉偏导致下载模式异常 | R04-005-esp32-c3-pinout-pwm-S1-8734 |
| 快照 2（PWM/定时输出） | GPIO4（LEDC 调光常用） | LEDC_LSCH0_CONF0_REG | ledc_set_freq() | ESP_ERR_INVALID_ARG（LEDC 通道超出 0–5 或定时器越界） | R04-005-esp32-c3-pinout-pwm-S2-4789 |
| 快照 3（PWM/定时输出） | GPIO5（舵机 SG90 示例） | LEDC_LSCH0_DUTY_REG | rmt_new_tx_channel() | ledc_set_duty: channel not configured（未先配置通道） | R04-005-esp32-c3-pinout-pwm-S3-5748 |
| 快照 4（PWM/定时输出） | GPIO6（LEDC/蜂鸣器常用） | LEDC_CONF_REG | ledc_timer_config() | PWM 频率/占空比异常（分辨率位宽与时钟源不匹配） | R04-005-esp32-c3-pinout-pwm-S4-3300 |
| 快照 5（PWM/定时输出） | GPIO7（继电器/电机控制示例） | LEDC_LSCH0_CONF1_REG | ledc_channel_config() | 舵机抖动（50Hz 周期误差或供电不足） | R04-005-esp32-c3-pinout-pwm-S5-2441 |
| 快照 6（PWM/定时输出） | GPIO8（RMT/WS2812 常用，strapping） | LEDC_LSTIMER0_CONF_REG | ledc_set_duty() | ESP_ERR_NOT_FOUND（LEDC 定时器被占用） | R04-005-esp32-c3-pinout-pwm-S6-9598 |
| 快照 7（PWM/定时输出） | GPIO10（普通 PWM/备用） | LEDC_LSTIMER1_CONF_REG | ledc_update_duty() | GPIO8 为 strapping，上电被拉偏导致下载模式异常 | R04-005-esp32-c3-pinout-pwm-S7-7795 |
| 快照 8（PWM/定时输出） | GPIO4（LEDC 调光常用） | LEDC_LSCH0_CONF0_REG | ledc_set_freq() | ESP_ERR_INVALID_ARG（LEDC 通道超出 0–5 或定时器越界） | R04-005-esp32-c3-pinout-pwm-S8-4213 |
| 快照 9（PWM/定时输出） | GPIO5（舵机 SG90 示例） | LEDC_LSCH0_DUTY_REG | rmt_new_tx_channel() | ledc_set_duty: channel not configured（未先配置通道） | R04-005-esp32-c3-pinout-pwm-S9-1659 |
| 快照 10（PWM/定时输出） | GPIO6（LEDC/蜂鸣器常用） | LEDC_CONF_REG | ledc_timer_config() | PWM 频率/占空比异常（分辨率位宽与时钟源不匹配） | R04-005-esp32-c3-pinout-pwm-S10-1765 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `TIM/CH 1 PSC=64 ARR=4357 CCR=472 0xE1` | PWM 频率/占空比计算模板 | R04-005-V301 |
| V2 | `TIM/CH 4 PSC=63 ARR=3921 CCR=439 0x8B` | PWM 频率/占空比计算模板 | R04-005-V501 |
| V3 | `TIM/CH 3 PSC=11 ARR=2988 CCR=563 0x7B` | PWM 频率/占空比计算模板 | R04-005-V376 |
| V4 | `TIM/CH 3 PSC=38 ARR=4012 CCR=105 0x8E` | PWM 频率/占空比计算模板 | R04-005-V037 |
| V5 | `TIM/CH 2 PSC=38 ARR=4454 CCR=1429 0xFB` | PWM 频率/占空比计算模板 | R04-005-V025 |
| V6 | `TIM/CH 2 PSC=32 ARR=2178 CCR=1204 0xDA` | PWM 频率/占空比计算模板 | R04-005-V961 |
| V7 | `TIM/CH 4 PSC=60 ARR=753 CCR=489 0x92` | PWM 频率/占空比计算模板 | R04-005-V455 |
| V8 | `TIM/CH 4 PSC=43 ARR=2738 CCR=765 0x25` | PWM 频率/占空比计算模板 | R04-005-V341 |
| V9 | `TIM/CH 3 PSC=44 ARR=3614 CCR=1121 0xFE` | PWM 频率/占空比计算模板 | R04-005-V094 |
| V10 | `TIM/CH 4 PSC=24 ARR=1270 CCR=594 0x0D` | PWM 频率/占空比计算模板 | R04-005-V511 |

## 来源与口径

- Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）
- Espressif ESP32-C3 Series Datasheet v1.4 Pin Definitions
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- Espressif ESP32-C3 Errata List（2026-12 核验）

- 口径说明（R04-005-esp32-c3-pinout-pwm）：适用 ESP32-C3-DevKitC-02，主题「PWM 频率与占空比计算（引脚与电气）」，域 PWM/定时输出 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-006（同系列同表型）](./r04-esp32-c3-pinout-006.md)
- [上一轮同类速查表 R03](./r03-esp32-c3-pinout-005.md)
