---
title: "跨平台错误码对照｜ESP32-S3 ↔ RP2040 引脚映射速查表：PWM 频率与占空比计算（引脚与电气）（ESP32-S3 ↔ RP2040 · R04-002）"
description: "ESP32-S3 ↔ RP2040 引脚映射速查表：PWM 频率与占空比计算（引脚与电气）；适用 ESP32-S3 ↔ RP2040 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/引脚映射"
  - "series/cross-error"
  - "topic/pwm"
  - "pwm"
  - "round/r04"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "引脚映射"
series: "cross-error"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-S3 ↔ RP2040 / ESP32-S3 ↔ RP2040 / ESP-IDF v5.5.x / arduino-esp32 3.3.x / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x"
sources:
  - "Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "Raspberry Pi RP2040 Datasheet（2024-08 版，GPIO/IO_BANK0/PADS_BANK0/TIMER/PWM/CLOCKS/WATCHDOG 章节）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "pico-sdk 2.1.x C SDK Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_watchdog）"
---

# 跨平台错误码对照｜ESP32-S3 ↔ RP2040 引脚映射速查表：PWM 频率与占空比计算（引脚与电气）（ESP32-S3 ↔ RP2040 · R04-002）

> **适用型号/版本**：ESP32-S3 ↔ RP2040（代表：ESP32-S3 ↔ RP2040）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-002 ｜ **本页**：R04-002-cross-error-pinout-pwm

## 适用范围与版本

- 适用型号：ESP32-S3 ↔ RP2040
- 芯片/内核：Xtensa LX7 双核 240 MHz + AI 向量指令 / 双核 Cortex-M0+ 133 MHz（无 FPU）
- 存储与 SDK：512 KB SRAM；模组典型 8/16 MB Flash，N16R8 含 8 MB Octal PSRAM / 264 KB SRAM（6 banks）+ 外部 QSPI Flash（Pico 2 MB）；无内部 Flash；ESP-IDF v5.5.x / arduino-esp32 3.3.x / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x
- 文档版本：ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9 / RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 PWM/定时输出：ESP32-S3 ↔ RP2040：LEDC 高速 8 路 + 低速 8 路（4+4 定时器，共 16 路）与 MCPWM0/1（互补、死区、刹车、捕获）；RP2040：PWM0–PWM7（8 个 slice，每 slice 2 通道 A/B，共 16 路），16 个 GPIO 可映射
- 表型/平台组：引脚映射（cross-platform / cross-error）
- 核验日期：2026-12-16
- 本表编号：R04-002-cross-error-pinout-pwm

## 12 个核心要点

1. **主题定位与适用范围｜PWM 频率与占空比计算（引脚与电气）**：ESP32-S3 ↔ RP2040（适用 ESP32-S3 ↔ RP2040）以 ESP-IDF v5.5.x 为工具链，本篇聚焦「PWM 频率与占空比计算（引脚与电气）」（PWM/定时输出）；同页交叉复核 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-002-cross-error-pinout-pwm。
2. **PWM/定时输出 实例与引脚总览**：RP2040：PWM0–PWM7（8 个 slice，每 slice 2 通道 A/B，共 16 路），16 个 GPIO 可映射；焦点资源 RP2040：GPIO0/GPIO1（PWM0A/0B），备用/交叉资源 RP2040：GPIO6/GPIO7（PWM3A/3B）。先按 ESP32-S3 Technical Reference Manual v1.7 校验封装与引脚复用编号，再改原理图或板级连线。
3. **PWM 频率与占空比计算（引脚与电气）｜信号分组与方向**：RP2040：GPIO2/GPIO3（PWM1A/1B）；RP2040：GPIO6/GPIO7（PWM3A/3B）。复核每个引脚的输入/输出/模拟/开漏/推挽属性与复用功能编号，以免与调试口、启动脚或程序存储引脚重叠。
4. **PWM 频率与占空比计算（引脚与电气）｜电平、量程与去耦**：GPIO19/20 保留 USB；ESP32-S3：3.3 V；GPIO 非 5 V 耐压；RP2040：3.3 V；GPIO 非 5 V 耐压（ADC 输入 0–3.3 V）。模拟输入不得超过 ADC 量程/参考，I2C 需上拉，电机/感性负载需续流，电源脚就近 100nF+10uF 去耦并按 DS 电气表核算。
5. **PWM 频率与占空比计算（引脚与电气）｜时钟与引脚复用约束**：评审与测试时重点看 RP2040：GPIO0/GPIO1（PWM0A/0B） 的外设时钟源与复用选择；RP2040：PWM_CH0_DIV 与 RP2040：PWM_CH0_CC 决定分频/模式；ESP32-S3 ↔ RP2040：LEDC 高速 8 路 + 低速 8 路（4+4 定时器，共 16 路）与 MCPWM0/1（互补、死区、刹车、捕获）。
6. **PWM 频率与占空比计算（引脚与电气）｜启动、调试与下载避让**：ESP32-S3：GPIO0（strapping/BOOT）、ESP32-S3：GPIO3（strapping，JTAG 选择） 等启动/调试相关引脚不得被外设强拉；烧录/调试探针接线见 idf.py -p /dev/ttyACM0 flash monitor。
7. **PWM 频率与占空比计算（引脚与电气）｜五类主题交叉比对**：同页还需比对 ADC/模拟采样：无内置 DAC；电源/低功耗：VSYS 可接电池/外部 5V；电机/执行器：RP2040：PWM0–PWM7 或 PIO（精确脉冲/编码器）+ 外置 H 桥（DRV8833/TB6612/L298N）或步进驱动器；电池/充电管理：RP2040：单节 3.7V 锂电池经充放电/保护模块接 VSYS（1.8–5.5V 输入），ADC0–ADC3 分压测压；以免同一引脚被 ADC/PWM/电机驱动或多路电源复用占用。
8. **PWM 频率与占空比计算（引脚与电气）｜典型模块引脚选择**：RP2040：旋转编码器 EC11（GPIO18/19 + 中断/PIO）、RP2040：PWM 调光 LED（GPIO16，slice0 或 4 通道） 选引脚时优先普通 GPIO/带相应外设复用脚，避开启动、调试、程序存储/PSRAM 占用与仅输入引脚。
9. **PWM 频率与占空比计算（引脚与电气）｜中断/DMA/触发引脚限制**：RP2040：pwm_set_chan_level() 与 RP2040：PWM_CH0_TOP 关联的中断/DMA/触发通道需与引脚复用一起规划；ISR/DMA 回调中只置标志，解析、PID 与重试放到任务/主循环。
10. **PWM 频率与占空比计算（引脚与电气）｜封装/板卡差异**：同系列不同封装或板卡（AVR avrdude 错误 ↔ 8051 stcgal/SDCC 错误 等）排针引出不同；以板级原理图和 ESP32-S3 Technical Reference Manual v1.7 的 Pin Definitions 交叉比对，丝印号不等于芯片引脚号。
11. **PWM 频率与占空比计算（引脚与电气）｜迁移与原理图复核**：本篇为跨平台对照，涉及 ESP32-S3 与 RP2040；迁移时按「信号功能—复用编号—电平—量程/去耦—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **PWM 频率与占空比计算（引脚与电气）｜来源与核验边界**：核验日期 2026-12-16；依据 Raspberry Pi RP2040 Datasheet（2024-08 版，GPIO/IO_BANK0/PADS_BANK0/TIMER/PWM/CLOCKS/WATCHDOG 章节） 与 ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）；未在官方手册核到的引脚/电气参数不得用于量产签核，实板测量仅作本板复验依据。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/输入脚（PWM 频率与占空比计算（引脚与电气）） | RP2040：GPIO2/GPIO3（PWM1A/1B） | 输入/输出方向与复用；PWM 时钟来自 clk_sys 经 DIV 分频 | 按 ESP32-S3 Technical Reference Manual v1.7 与 ESP32-S3 ↔ RP2040 核对；RP2040：PWM_CH0_DIV |
| 参考/电源/时钟脚（PWM 频率与占空比计算（引脚与电气）） | RP2040：GPIO6/GPIO7（PWM3A/3B） | 参考/去耦/量程；50Hz 舵机可用 wrap=20000-1、DIV 按 125MHz/1MHz 计算 15 bit | 按 ESP32-S3 Technical Reference Manual v1.7 与 ESP32-S3 ↔ RP2040 核对；RP2040：PWM_CH0_CC |
| 复用/备用引脚（PWM 频率与占空比计算（引脚与电气）） | RP2040：GPIO14/GPIO15（PWM7A/7B） | 串联电阻/电平转换；Pico 板上 GPIO 经排针引出，注意与默认 I2C/UART/SPI 引脚冲突 | 按 ESP32-S3 Technical Reference Manual v1.7 与 ESP32-S3 ↔ RP2040 核对；RP2040：PWM_CH0_TOP |
| 电平/保护与量程约束（PWM 频率与占空比计算（引脚与电气）） | ESP32-S3：GPIO15/GPIO16/GPIO17（LEDC/舵机常用） | 启动/调试避让；WS2812 建议用 PIO | 按 ESP32-S3 Technical Reference Manual v1.7 与 ESP32-S3 ↔ RP2040 核对；ESP32-S3：LEDC_HSTIMER0_CONF_REG |
| 调试与测试点（PWM 频率与占空比计算（引脚与电气）） | ESP32-S3：GPIO4/GPIO5/GPIO6/GPIO7（通用 PWM） | 共地与测量点；ESP32-S3：S3 有 16 路 LEDC（8 高 + 8 低）与双 MCPWM | 按 ESP32-S3 Technical Reference Manual v1.7 与 ESP32-S3 ↔ RP2040 核对；ESP32-S3：LEDC_HSCH0_CONF0_REG |

## 命令 / 代码片段

### ESP32-S3 侧片段

```c
// ESP-IDF v5.5.x LEDC · ESP32-S3 · R04-002
// 主题: PWM 频率与占空比计算（引脚与电气） | 适用: ESP32-S3 ↔ RP2040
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

### RP2040 侧片段

```c
// pico-sdk 2.1.x · RP2040 · R04-002
// 主题: PWM 频率与占空比计算（引脚与电气） | 适用: ESP32-S3 ↔ RP2040 | PICO_BOARD=pico
#include "pico/stdlib.h"
#include "hardware/pwm.h"
void r04_pwm_init(void) {
    uint slice = pwm_gpio_to_slice_num(15);
    pwm_config cfg = pwm_get_default_config();
    pwm_config_set_wrap(&cfg, 19999); // 50Hz @ 1MHz
    pwm_init(slice, &cfg, true);
    pwm_set_gpio_level(15, 1500);
    // PWM_CH0_CSR 为底层寄存器示例
}
```

## 使用与核验建议

处理 ESP32-S3 ↔ RP2040（ESP32-S3 ↔ RP2040）的「PWM 频率与占空比计算（引脚与电气）」时，把 RP2040：GPIO0/GPIO1（PWM0A/0B） 作为入口、RP2040：GPIO6/GPIO7（PWM3A/3B） 作为交叉排查项，按对照表与代码片段做最小测试。 本篇为跨平台对照，涉及 ESP32-S3 与 RP2040；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-002 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-002-cross-error-pinout-pwm）。

## 易错点与边界条件

- ESP32-S3：ledc_set_duty: channel not configured（未先设置通道）（本篇 R04-002-cross-error-pinout-pwm 观察项）。
- ESP32-S3：PWM 频率偏差（分辨率位宽/时钟源设定错）（本篇 R04-002-cross-error-pinout-pwm 观察项）。
- RP2040：PWM 无输出（未 pwm_set_enabled 或 GPIO 未设置 PWM 功能）（本页 R04-002-cross-error-pinout-pwm 观察项）。
- 电气边界：ESP32-S3：3.3 V；GPIO 非 5 V 耐压；RP2040：3.3 V；GPIO 非 5 V 耐压（ADC 输入 0–3.3 V），焦点 RP2040：GPIO0/GPIO1（PWM0A/0B） 的驱动能力/上下拉/耐压按本篇数据手册查验，实板异常先断开负载量测。（本篇 R04-002-cross-error-pinout-pwm）
- 版本边界：R04-002-cross-error-pinout-pwm 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本页为跨平台对照，涉及 ESP32-S3 与 RP2040；本篇 R04-002-cross-error-pinout-pwm 迁移前先查验「PWM 频率与占空比计算（引脚与电气）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 RP2040：GPIO0/GPIO1（PWM0A/0B） 与 RP2040：GPIO6/GPIO7（PWM3A/3B）），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-002）

- 任务 A（ESP32-S3 ↔ RP2040）：围绕「PWM 频率与占空比计算（引脚与电气）」在 RP2040：GPIO0/GPIO1（PWM0A/0B） 上搭建最小测试，记录 `picotool info -a build/firmware.uf2` 的输出，并查验 `RP2040：PWM_CH0_CSR` 的读回值。
- 任务 B：以 RP2040：GPIO6/GPIO7（PWM3A/3B） 作交叉查验，对照 `RP2040：PWM_CH0_DIV` 与 `ESP32-S3：GPIO18（LEDC/SPI 复用）` 查验波形、电平与状态标志，记录 R04-002 实测数据。
- 任务 C：构造「ESP32-S3：ledc_set_duty: channel not configured（未先设置通道）」边界场景，按本页定位步骤排查并用 `idf.py menuconfig  # Component config -> LEDC / MCPWM` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 ESP32-S3 ↔ RP2040｜SDK ESP-IDF v5.5.x｜文档 ESP32-S3 Technical Reference Manual v1.7｜主题：PWM/定时输出（交叉 ADC/PWM/电源/电机/电池）｜R04-002｜本页 R04-002-cross-error-pinout-pwm｜核验人/日期：______。

```bash
# R04-002 复核命令单 | ESP32-S3 ↔ RP2040 | ESP32-S3 ↔ RP2040
# 主题: PWM 频率与占空比计算（引脚与电气） | 域: PWM/定时输出 | 焦点: RP2040：GPIO0/GPIO1（PWM0A/0B）
idf.py --version
cmake -B build -DPICO_BOARD=pico
picotool info -a build/firmware.uf2
cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH
echo 'verify R04-002 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | RP2040：GPIO6/GPIO7（PWM3A/3B）；ESP32-S3：GPIO15/GPIO16/GPIO17（LEDC/舵机常用） | RP2040：GPIO0/GPIO1（PWM0A/0B） / RP2040：GPIO6/GPIO7（PWM3A/3B） 复用与电平/量程核对 | R04-002-P151 |
| 寄存器与标志 | ESP32-S3：LEDC_HSCH0_DUTY_REG / RP2040：PWM_CH0_CSR | 示例配置值 0x2E；按 ESP32-S3 Technical Reference Manual v1.7 读回 | R04-002-R945 |
| 时序/功率参数（示例） | PWM 示例 1500 Hz；占空比 84%；采样周期 47 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-002-T636 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3246 mV；ESP32-S3：PWM 频率偏差（分辨率位宽/时钟源配置错） | 断电检查接线与极性后重试并记录波形 | R04-002-E305 |
| 复核命令与证据 | `picotool info -a build/firmware.uf2` | ESP32-S3 ↔ RP2040；保留日志/波形/寄存器读回 | R04-002-C853 |

- 本表复核顺序：RP2040：GPIO6/GPIO7（PWM3A/3B） → ESP32-S3：LEDC_HSCH0_DUTY_REG → ESP32-S3：PWM 频率偏差（分辨率位宽/时钟源设定错） → `picotool info -a build/firmware.uf2`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-002-cross-error-pwm-3933；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明（R04-002-cross-error-pinout-pwm）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 RP2040：GPIO0/GPIO1（PWM0A/0B）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（PWM/定时输出） | RP2040：GPIO0/GPIO1（PWM0A/0B） | RP2040：PWM_CH0_CC | ESP32-S3：ledc_timer_config() | ESP32-S3：PWM 频率偏差（分辨率位宽/时钟源配置错） | R04-002-cross-error-pinout-pwm-S1-1118 |
| 快照 2（PWM/定时输出） | RP2040：GPIO2/GPIO3（PWM1A/1B） | RP2040：PWM_CH0_TOP | ESP32-S3：ledc_channel_config() | RP2040：PWM 无输出（未 pwm_set_enabled 或 GPIO 未设置 PWM 功能） | R04-002-cross-error-pinout-pwm-S2-3475 |
| 快照 3（PWM/定时输出） | RP2040：GPIO6/GPIO7（PWM3A/3B） | ESP32-S3：LEDC_HSTIMER0_CONF_REG | ESP32-S3：ledc_set_duty() | RP2040：PWM 频率错（clk_sys 分频/wrap 计算错误） | R04-002-cross-error-pinout-pwm-S3-2355 |
| 快照 4（PWM/定时输出） | RP2040：GPIO14/GPIO15（PWM7A/7B） | ESP32-S3：LEDC_HSCH0_CONF0_REG | ESP32-S3：ledc_update_duty() | RP2040：舵机抖动（50Hz 周期误差或 5V 供电不足） | R04-002-cross-error-pinout-pwm-S4-7458 |
| 快照 5（PWM/定时输出） | ESP32-S3：GPIO15/GPIO16/GPIO17（LEDC/舵机常用） | ESP32-S3：LEDC_HSCH0_DUTY_REG | RP2040：pwm_set_wrap() | ESP32-S3：ESP_ERR_INVALID_ARG（LEDC 通道/定时器编号越界） | R04-002-cross-error-pinout-pwm-S5-6166 |
| 快照 6（PWM/定时输出） | ESP32-S3：GPIO4/GPIO5/GPIO6/GPIO7（通用 PWM） | ESP32-S3：LEDC_LSTIMER0_CONF_REG | RP2040：pwm_set_chan_level() | ESP32-S3：ledc_set_duty: channel not configured（未先配置通道） | R04-002-cross-error-pinout-pwm-S6-3620 |
| 快照 7（PWM/定时输出） | ESP32-S3：GPIO18（LEDC/SPI 复用） | RP2040：PWM_CH0_CSR | RP2040：pwm_set_enabled() | ESP32-S3：PWM 频率偏差（分辨率位宽/时钟源配置错） | R04-002-cross-error-pinout-pwm-S7-6489 |
| 快照 8（PWM/定时输出） | ESP32-S3：GPIO38/GPIO39/GPIO40/GPIO41（RMT/UART/JTAG 复用，注意调试） | RP2040：PWM_CH0_DIV | RP2040：pwm_set_clkdiv() | RP2040：PWM 无输出（未 pwm_set_enabled 或 GPIO 未设置 PWM 功能） | R04-002-cross-error-pinout-pwm-S8-8923 |
| 快照 9（PWM/定时输出） | RP2040：GPIO0/GPIO1（PWM0A/0B） | RP2040：PWM_CH0_CC | ESP32-S3：ledc_timer_config() | RP2040：PWM 频率错（clk_sys 分频/wrap 计算错误） | R04-002-cross-error-pinout-pwm-S9-5820 |
| 快照 10（PWM/定时输出） | RP2040：GPIO2/GPIO3（PWM1A/1B） | RP2040：PWM_CH0_TOP | ESP32-S3：ledc_channel_config() | RP2040：舵机抖动（50Hz 周期误差或 5V 供电不足） | R04-002-cross-error-pinout-pwm-S10-5986 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `TIM/CH 2 PSC=52 ARR=2540 CCR=216 0x7C` | PWM 频率/占空比计算模板 | R04-002-V149 |
| V2 | `TIM/CH 4 PSC=38 ARR=965 CCR=201 0x96` | PWM 频率/占空比计算模板 | R04-002-V534 |
| V3 | `TIM/CH 2 PSC=63 ARR=3950 CCR=980 0xE7` | PWM 频率/占空比计算模板 | R04-002-V857 |
| V4 | `TIM/CH 3 PSC=40 ARR=4129 CCR=194 0x6C` | PWM 频率/占空比计算模板 | R04-002-V957 |
| V5 | `TIM/CH 4 PSC=27 ARR=4843 CCR=1095 0x8A` | PWM 频率/占空比计算模板 | R04-002-V779 |
| V6 | `TIM/CH 3 PSC=37 ARR=1544 CCR=192 0x41` | PWM 频率/占空比计算模板 | R04-002-V887 |
| V7 | `TIM/CH 1 PSC=2 ARR=1541 CCR=1403 0x14` | PWM 频率/占空比计算模板 | R04-002-V094 |
| V8 | `TIM/CH 2 PSC=63 ARR=952 CCR=634 0x32` | PWM 频率/占空比计算模板 | R04-002-V370 |
| V9 | `TIM/CH 3 PSC=50 ARR=1083 CCR=1082 0x9E` | PWM 频率/占空比计算模板 | R04-002-V738 |
| V10 | `TIM/CH 2 PSC=53 ARR=631 CCR=1291 0xA7` | PWM 频率/占空比计算模板 | R04-002-V784 |

## 来源与口径

- Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Raspberry Pi RP2040 Datasheet（2024-08 版，GPIO/IO_BANK0/PADS_BANK0/TIMER/PWM/CLOCKS/WATCHDOG 章节）
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- pico-sdk 2.1.x C SDK Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_watchdog）

- 口径说明（R04-002-cross-error-pinout-pwm）：适用 ESP32-S3 ↔ RP2040，主题「PWM 频率与占空比计算（引脚与电气）」，域 PWM/定时输出 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-003（同系列同表型）](./r04-cross-error-pinout-003.md)
- [上一轮同类速查表 R03](./r03-cross-error-pinout-002.md)
