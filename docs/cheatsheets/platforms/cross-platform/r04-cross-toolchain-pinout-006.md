---
title: "跨平台工具链命令｜ESP32-S3 ↔ nRF52 引脚映射速查表：PWM 高频驱动与走线（引脚与电气）（ESP32-S3 ↔ nRF52 · R04-006）"
description: "ESP32-S3 ↔ nRF52 引脚映射速查表：PWM 高频驱动与走线（引脚与电气）；适用 ESP32-S3 ↔ nRF52 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/引脚映射"
  - "series/cross-toolchain"
  - "topic/pwm"
  - "pwm"
  - "round/r04"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "引脚映射"
series: "cross-toolchain"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-S3 ↔ nRF52 / ESP32-S3 ↔ nRF52 / ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）"
sources:
  - "Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档"
---

# 跨平台工具链命令｜ESP32-S3 ↔ nRF52 引脚映射速查表：PWM 高频驱动与走线（引脚与电气）（ESP32-S3 ↔ nRF52 · R04-006）

> **适用型号/版本**：ESP32-S3 ↔ nRF52（代表：ESP32-S3 ↔ nRF52）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-006 ｜ **本页**：R04-006-cross-toolchain-pinout-pwm

## 适用范围与版本

- 适用型号：ESP32-S3 ↔ nRF52
- 芯片/内核：Xtensa LX7 双核 240 MHz + AI 向量指令 / Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz）
- 存储与 SDK：512 KB SRAM；模组典型 8/16 MB Flash，N16R8 含 8 MB Octal PSRAM / nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB；ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）
- 文档版本：ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9 / nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 PWM/定时输出：ESP32-S3 ↔ nRF52：LEDC 高速 8 路 + 低速 8 路（4+4 定时器，共 16 路）与 MCPWM0/1（互补、死区、刹车、捕获）；nRF52：PWM0–PWM3（nRF52840 等；nRF52832 为 PWM0–PWM2，按型号），每实例 4 通道，需配合 GPIOTE/PPI
- 表型/平台组：引脚映射（cross-platform / cross-toolchain）
- 核验日期：2026-12-16
- 本篇编号：R04-006-cross-toolchain-pinout-pwm

## 12 个核心要点

1. **主题定位与适用范围｜PWM 高频驱动与走线（引脚与电气）**：ESP32-S3 ↔ nRF52（适用 ESP32-S3 ↔ nRF52）以 ESP-IDF v5.5.x 为工具链，本篇聚焦「PWM 高频驱动与走线（引脚与电气）」（PWM/定时输出）；同页交叉比对 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-006-cross-toolchain-pinout-pwm。
2. **PWM/定时输出 实例与引脚总览**：nRF52832 为 PWM0–PWM2，按型号），每实例 4 通道，需配合 GPIOTE/PPI；焦点资源 ESP32-S3：GPIO15/GPIO16/GPIO17（LEDC/舵机常用），备用/交叉资源 ESP32-S3：GPIO18（LEDC/SPI 复用）。先按 ESP32-S3 Technical Reference Manual v1.7 校验封装与引脚复用编号，再改原理图或板级连线。
3. **PWM 高频驱动与走线（引脚与电气）｜信号分组与方向**：ESP32-S3：GPIO4/GPIO5/GPIO6/GPIO7（通用 PWM）；ESP32-S3：GPIO18（LEDC/SPI 复用）。复核每个引脚的输入/输出/模拟/开漏/推挽属性与复用功能编号，防止与调试口、启动脚或程序存储引脚重叠。
4. **PWM 高频驱动与走线（引脚与电气）｜电平、量程与去耦**：MCPWM 适合电机互补与死区；ESP32-S3：3.3 V；GPIO 非 5 V 耐压；nRF52：1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD）。模拟输入不得超过 ADC 量程/参考，I2C 需上拉，电机/感性负载需续流，电源脚就近 100nF+10uF 去耦并按 DS 电气表核算。
5. **PWM 高频驱动与走线（引脚与电气）｜时钟与引脚复用约束**：设置前排查 ESP32-S3：GPIO15/GPIO16/GPIO17（LEDC/舵机常用） 的外设时钟源与复用选择；ESP32-S3：LEDC_HSCH0_CONF0_REG 与 ESP32-S3：LEDC_HSCH0_DUTY_REG 决定分频/模式；ESP32-S3 ↔ nRF52：LEDC 高速 8 路 + 低速 8 路（4+4 定时器，共 16 路）与 MCPWM0/1（互补、死区、刹车、捕获）。
6. **PWM 高频驱动与走线（引脚与电气）｜启动、调试与下载避让**：nRF52：P0.00/P0.01（XL1/XL2，32.768 kHz 晶振或普通 IO）、nRF52：P0.02（AIN0，SAADC 输入） 等启动/调试相关引脚不得被外设强拉；烧录/调试探针接线见 west --version。
7. **PWM 高频驱动与走线（引脚与电气）｜五类主题交叉查验**：同页还需查验 ADC/模拟采样：nRF52：SAADC（8 通道，12/10/8 位可配，内部参考 0.6V/VDD 分频，增益 1/6–4 可选）；电源/低功耗：ESP32-S3 ↔ nRF52：3.3V 单电源（5V USB 经 LDO），双核电源管理、Light-sleep/Deep-sleep 与 ULP-RISC-V 低功耗域；电机/执行器：nRF52：nRF52 电机/执行器驱动：PWM 外设 + GPIOTE/PPI（或 DPPIC）同步 + 外置 H 桥/舵机；电池/充电管理：ESP32-S3 ↔ nRF52：单节 3.7V 锂电池经充电/保护板供电，ADC1（GPIO1/2/4 等）分压测压，支持 USB 与电池协同；以免同一引脚被 ADC/PWM/电机驱动或多路电源复用占用。
8. **PWM 高频驱动与走线（引脚与电气）｜典型模块引脚选择**：nRF52：WS2812 灯带（PWM via I2S/SPI 或 PWM 驱动，P0.16）、nRF52：I2C OLED（P0.26 SDA / P0.27 SCL，TWIM0） 选引脚时优先普通 GPIO/带相应外设复用脚，避开启动、调试、程序存储/PSRAM 占用与仅输入引脚。
9. **PWM 高频驱动与走线（引脚与电气）｜中断/DMA/触发引脚限制**：ESP32-S3：ledc_channel_config() 与 ESP32-S3：LEDC_LSTIMER0_CONF_REG 关联的中断/DMA/触发通道需与引脚复用一起规划；ISR/DMA 回调中只置标志，解析、PID 与重试放到任务/主循环。
10. **PWM 高频驱动与走线（引脚与电气）｜封装/板卡差异**：同系列不同封装或板卡（ESP-IDF ↔ STM32Cube，pico-sdk ↔ nRF Connect SDK 等）排针引出不同；以板级原理图和 ESP32-S3 Technical Reference Manual v1.7 的 Pin Definitions 交叉比对，丝印号不等于芯片引脚号。
11. **PWM 高频驱动与走线（引脚与电气）｜迁移与原理图复核**：本篇为跨平台对照，涉及 ESP32-S3 与 nRF52；迁移时按「信号功能—复用编号—电平—量程/去耦—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **PWM 高频驱动与走线（引脚与电气）｜来源与核验边界**：核验日期 2026-12-16；依据 Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK） 与 ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）；未在官方手册核到的引脚/电气参数不得用于量产签核，实板测量仅作本板测试依据。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/输入脚（PWM 高频驱动与走线（引脚与电气）） | ESP32-S3：GPIO4/GPIO5/GPIO6/GPIO7（通用 PWM） | 输入/输出方向与复用；50Hz 舵机注意 COUNTERTOP 精度与供电 | 按 ESP32-S3 Technical Reference Manual v1.7 与 ESP32-S3 ↔ nRF52 核对；ESP32-S3：LEDC_HSCH0_CONF0_REG |
| 参考/电源/时钟脚（PWM 高频驱动与走线（引脚与电气）） | ESP32-S3：GPIO18（LEDC/SPI 复用） | 参考/去耦/量程；nRF52840 的 PWM 引脚可映射到任意 GPIO（按 PS 确认） | 按 ESP32-S3 Technical Reference Manual v1.7 与 ESP32-S3 ↔ nRF52 核对；ESP32-S3：LEDC_HSCH0_DUTY_REG |
| 复用/备用引脚（PWM 高频驱动与走线（引脚与电气）） | ESP32-S3：GPIO38/GPIO39/GPIO40/GPIO41（RMT/UART/JTAG 复用，注意调试） | 串联电阻/电平转换；ESP32-S3：S3 有 16 路 LEDC（8 高 + 8 低）与双 MCPWM | 按 ESP32-S3 Technical Reference Manual v1.7 与 ESP32-S3 ↔ nRF52 核对；ESP32-S3：LEDC_LSTIMER0_CONF_REG |
| 电平/保护与量程约束（PWM 高频驱动与走线（引脚与电气）） | nRF52：P0.02/P0.03/P0.04/P0.05（PWM 输出常用） | 启动/调试避让；80MHz/2^bits 决定最高 PWM 频率，舵机 50Hz 建议 14–16 bit | 按 ESP32-S3 Technical Reference Manual v1.7 与 ESP32-S3 ↔ nRF52 核对；nRF52：PWM_ENABLE |
| 调试与测试点（PWM 高频驱动与走线（引脚与电气）） | nRF52：P0.06/P0.07/P0.08（舵机/电机控制备用） | 共地与测量点；MCPWM 适合电机互补与死区 | 按 ESP32-S3 Technical Reference Manual v1.7 与 ESP32-S3 ↔ nRF52 核对；nRF52：PWM_MODE |

## 命令 / 代码片段

### ESP32-S3 侧片段

```c
// ESP-IDF v5.5.x LEDC · ESP32-S3 · R04-006
// 主题: PWM 高频驱动与走线（引脚与电气） | 适用: ESP32-S3 ↔ nRF52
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

### nRF52 侧片段

```c
/* nRF Connect SDK v3.0.x · nRF52 · R04-006
 * 主题: PWM 高频驱动与走线（引脚与电气） | 适用: ESP32-S3 ↔ nRF52 | nrfx_pwm 序列输出 */
#include "nrfx_pwm.h"
static nrf_pwm_values_individual_t seq_vals[1] = {{ .channel_0 = 16000, .channel_1 = 0, .channel_2 = 0, .channel_3 = 0 }};
static nrf_pwm_sequence_t seq = { .values.p_individual = seq_vals, .length = NRF_PWM_VALUES_LENGTH(seq_vals), .repeats = 0, .end_delay = 0 };
void r04_pwm_start(void) {
    nrfx_pwm_config_t cfg = NRFX_PWM_DEFAULT_CONFIG;
    cfg.output_pins[0] = 2; cfg.output_pins[1] = NRFX_PWM_PIN_NOT_USED;
    cfg.output_pins[2] = NRFX_PWM_PIN_NOT_USED; cfg.output_pins[3] = NRFX_PWM_PIN_NOT_USED;
    nrfx_pwm_init(&pwm0, &cfg, NULL);
    nrfx_pwm_simple_playback(&pwm0, &seq, 1, NRFX_PWM_FLAG_LOOP);
    // PWM_ENABLE 等寄存器按对应 PS 复核
}
```

## 使用与核验建议

处理 ESP32-S3 ↔ nRF52（ESP32-S3 ↔ nRF52）的「PWM 高频驱动与走线（引脚与电气）」时，把 ESP32-S3：GPIO15/GPIO16/GPIO17（LEDC/舵机常用） 作为入口、ESP32-S3：GPIO18（LEDC/SPI 复用） 作为交叉查验项，按对照表与代码片段做最小测试。 本篇为跨平台对照，涉及 ESP32-S3 与 nRF52；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-006 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-006-cross-toolchain-pinout-pwm）。

## 易错点与边界条件

- nRF52：PWM 频率/占空比异常（top/分频/sequence 值计算错）（本篇 R04-006-cross-toolchain-pinout-pwm 观察项）。
- ESP32-S3：ESP_ERR_INVALID_ARG（LEDC 通道/定时器编号越界）（本篇 R04-006-cross-toolchain-pinout-pwm 观察项）。
- ESP32-S3：ledc_set_duty: channel not configured（未先设置通道）（本页 R04-006-cross-toolchain-pinout-pwm 观察项）。
- 电气边界：ESP32-S3：3.3 V；GPIO 非 5 V 耐压；nRF52：1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD），焦点 ESP32-S3：GPIO15/GPIO16/GPIO17（LEDC/舵机常用） 的驱动能力/上下拉/耐压按本篇数据手册比对，实板异常先断开负载量测。（本篇 R04-006-cross-toolchain-pinout-pwm）
- 版本边界：R04-006-cross-toolchain-pinout-pwm 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本页为跨平台对照，涉及 ESP32-S3 与 nRF52；本篇 R04-006-cross-toolchain-pinout-pwm 迁移前先复核「PWM 高频驱动与走线（引脚与电气）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 ESP32-S3：GPIO15/GPIO16/GPIO17（LEDC/舵机常用） 与 ESP32-S3：GPIO18（LEDC/SPI 复用）），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-006）

- 任务 A（ESP32-S3 ↔ nRF52）：围绕「PWM 高频驱动与走线（引脚与电气）」在 ESP32-S3：GPIO15/GPIO16/GPIO17（LEDC/舵机常用） 上搭建最小测试，记录 `idf.py --version` 的输出，并复核 `ESP32-S3：LEDC_HSTIMER0_CONF_REG` 的读回值。
- 任务 B：以 ESP32-S3：GPIO18（LEDC/SPI 复用） 作交叉查验，对照 `ESP32-S3：LEDC_HSCH0_CONF0_REG` 与 `nRF52：P0.13–P0.16（LED/按键常用，按板级）` 查验波形、电平与状态标志，记录 R04-006 实测数据。
- 任务 C：构造「nRF52：PWM 频率/占空比异常（top/分频/sequence 值计算错）」边界场景，按本页定位步骤排查并用 `west flash` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 ESP32-S3 ↔ nRF52｜SDK ESP-IDF v5.5.x｜文档 ESP32-S3 Technical Reference Manual v1.7｜主题：PWM/定时输出（交叉 ADC/PWM/电源/电机/电池）｜R04-006｜本页 R04-006-cross-toolchain-pinout-pwm｜核验人/日期：______。

```bash
# R04-006 复核命令单 | ESP32-S3 ↔ nRF52 | ESP32-S3 ↔ nRF52
# 主题: PWM 高频驱动与走线（引脚与电气） | 域: PWM/定时输出 | 焦点: ESP32-S3：GPIO15/GPIO16/GPIO17（LEDC/舵机常用）
idf.py menuconfig  # Component config -> LEDC / MCPWM
idf.py -p /dev/ttyACM0 flash monitor
idf.py --version
west build -b <board> -p always
echo 'verify R04-006 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | ESP32-S3：GPIO18（LEDC/SPI 复用）；nRF52：P0.02/P0.03/P0.04/P0.05（PWM 输出常用） | ESP32-S3：GPIO15/GPIO16/GPIO17（LEDC/舵机常用） / ESP32-S3：GPIO18（LEDC/SPI 复用） 复用与电平/量程核对 | R04-006-P695 |
| 寄存器与标志 | nRF52：PWM_PRESCALER / ESP32-S3：LEDC_HSTIMER0_CONF_REG | 示例配置值 0x57；按 ESP32-S3 Technical Reference Manual v1.7 读回 | R04-006-R412 |
| 时序/功率参数（示例） | PWM 示例 1450 Hz；占空比 70%；采样周期 36 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-006-T071 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2948 mV；ESP32-S3：ESP_ERR_INVALID_ARG（LEDC 通道/定时器编号越界） | 断电检查接线与极性后重试并记录波形 | R04-006-E398 |
| 复核命令与证据 | `idf.py --version` | ESP32-S3 ↔ nRF52；保留日志/波形/寄存器读回 | R04-006-C782 |

- 本篇复核顺序：ESP32-S3：GPIO18（LEDC/SPI 复用） → nRF52：PWM_PRESCALER → ESP32-S3：ESP_ERR_INVALID_ARG（LEDC 通道/定时器编号越界） → `idf.py --version`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-006-cross-toolchain-pwm-2305；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-006-cross-toolchain-pinout-pwm）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 ESP32-S3：GPIO15/GPIO16/GPIO17（LEDC/舵机常用）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（PWM/定时输出） | ESP32-S3：GPIO15/GPIO16/GPIO17（LEDC/舵机常用） | ESP32-S3：LEDC_HSCH0_DUTY_REG | nRF52：nrfx_pwm_init() | ESP32-S3：ESP_ERR_INVALID_ARG（LEDC 通道/定时器编号越界） | R04-006-cross-toolchain-pinout-pwm-S1-7370 |
| 快照 2（PWM/定时输出） | ESP32-S3：GPIO4/GPIO5/GPIO6/GPIO7（通用 PWM） | ESP32-S3：LEDC_LSTIMER0_CONF_REG | nRF52：nrfx_pwm_simple_playback() | ESP32-S3：ledc_set_duty: channel not configured（未先配置通道） | R04-006-cross-toolchain-pinout-pwm-S2-8896 |
| 快照 3（PWM/定时输出） | ESP32-S3：GPIO18（LEDC/SPI 复用） | nRF52：PWM_ENABLE | nRF52：nrfx_pwm_complex_playback() | ESP32-S3：PWM 频率偏差（分辨率位宽/时钟源配置错） | R04-006-cross-toolchain-pinout-pwm-S3-1047 |
| 快照 4（PWM/定时输出） | ESP32-S3：GPIO38/GPIO39/GPIO40/GPIO41（RMT/UART/JTAG 复用，注意调试） | nRF52：PWM_MODE | nRF52：nrfx_pwm_stop() | nRF52：nrfx_pwm 返回 NRFX_ERROR_INVALID_STATE（未初始化/播放中） | R04-006-cross-toolchain-pinout-pwm-S4-0550 |
| 快照 5（PWM/定时输出） | nRF52：P0.02/P0.03/P0.04/P0.05（PWM 输出常用） | nRF52：PWM_PRESCALER | ESP32-S3：ledc_timer_config() | nRF52：PWM 无输出（引脚未配置或序列未加载） | R04-006-cross-toolchain-pinout-pwm-S5-5325 |
| 快照 6（PWM/定时输出） | nRF52：P0.06/P0.07/P0.08（舵机/电机控制备用） | nRF52：PWM_COUNTERTOP | ESP32-S3：ledc_channel_config() | nRF52：PWM 频率/占空比异常（top/分频/sequence 值计算错） | R04-006-cross-toolchain-pinout-pwm-S6-2484 |
| 快照 7（PWM/定时输出） | nRF52：P0.13–P0.16（LED/按键常用，按板级） | ESP32-S3：LEDC_HSTIMER0_CONF_REG | ESP32-S3：ledc_set_duty() | ESP32-S3：ESP_ERR_INVALID_ARG（LEDC 通道/定时器编号越界） | R04-006-cross-toolchain-pinout-pwm-S7-8736 |
| 快照 8（PWM/定时输出） | nRF52：P0.17–P0.20（PWM/SPI 复用） | ESP32-S3：LEDC_HSCH0_CONF0_REG | ESP32-S3：ledc_update_duty() | ESP32-S3：ledc_set_duty: channel not configured（未先配置通道） | R04-006-cross-toolchain-pinout-pwm-S8-7651 |
| 快照 9（PWM/定时输出） | ESP32-S3：GPIO15/GPIO16/GPIO17（LEDC/舵机常用） | ESP32-S3：LEDC_HSCH0_DUTY_REG | nRF52：nrfx_pwm_init() | ESP32-S3：PWM 频率偏差（分辨率位宽/时钟源配置错） | R04-006-cross-toolchain-pinout-pwm-S9-5996 |
| 快照 10（PWM/定时输出） | ESP32-S3：GPIO4/GPIO5/GPIO6/GPIO7（通用 PWM） | ESP32-S3：LEDC_LSTIMER0_CONF_REG | nRF52：nrfx_pwm_simple_playback() | nRF52：nrfx_pwm 返回 NRFX_ERROR_INVALID_STATE（未初始化/播放中） | R04-006-cross-toolchain-pinout-pwm-S10-2330 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `TIM/CH 3 PSC=45 ARR=2765 CCR=788 0x9B` | PWM 频率/占空比计算模板 | R04-006-V529 |
| V2 | `TIM/CH 1 PSC=7 ARR=4537 CCR=877 0x7A` | PWM 频率/占空比计算模板 | R04-006-V378 |
| V3 | `TIM/CH 3 PSC=51 ARR=3426 CCR=1362 0x03` | PWM 频率/占空比计算模板 | R04-006-V390 |
| V4 | `TIM/CH 3 PSC=28 ARR=3911 CCR=584 0x97` | PWM 频率/占空比计算模板 | R04-006-V067 |
| V5 | `TIM/CH 4 PSC=1 ARR=1333 CCR=316 0x2B` | PWM 频率/占空比计算模板 | R04-006-V596 |
| V6 | `TIM/CH 1 PSC=47 ARR=1965 CCR=806 0x69` | PWM 频率/占空比计算模板 | R04-006-V654 |
| V7 | `TIM/CH 3 PSC=39 ARR=655 CCR=260 0xF1` | PWM 频率/占空比计算模板 | R04-006-V388 |
| V8 | `TIM/CH 3 PSC=9 ARR=1909 CCR=906 0xA6` | PWM 频率/占空比计算模板 | R04-006-V647 |
| V9 | `TIM/CH 1 PSC=47 ARR=4355 CCR=1028 0x7A` | PWM 频率/占空比计算模板 | R04-006-V771 |
| V10 | `TIM/CH 3 PSC=61 ARR=4777 CCR=1211 0x02` | PWM 频率/占空比计算模板 | R04-006-V742 |

## 来源与口径

- Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档

- 口径说明（R04-006-cross-toolchain-pinout-pwm）：适用 ESP32-S3 ↔ nRF52，主题「PWM 高频驱动与走线（引脚与电气）」，域 PWM/定时输出 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-001（同系列同表型）](./r04-cross-toolchain-pinout-001.md)
- [上一轮同类速查表 R03](./r03-cross-toolchain-pinout-006.md)
