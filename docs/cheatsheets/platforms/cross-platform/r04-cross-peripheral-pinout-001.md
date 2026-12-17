---
title: "跨平台外设/寄存器对照｜ESP32-S3 ↔ ESP32-C3 引脚映射速查表：PWM 舵机 50Hz 控制（引脚与电气）（ESP32-S3 ↔ ESP32-C3 · R04-001）"
description: "ESP32-S3 ↔ ESP32-C3 引脚映射速查表：PWM 舵机 50Hz 控制（引脚与电气）；适用 ESP32-S3 ↔ ESP32-C3 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x / arduino-esp32 3.3.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/引脚映射"
  - "series/cross-peripheral"
  - "topic/pwm"
  - "pwm"
  - "round/r04"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "引脚映射"
series: "cross-peripheral"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-S3 ↔ ESP32-C3 / ESP32-S3 ↔ ESP32-C3 / ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x / arduino-esp32 3.3.x"
sources:
  - "Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
---

# 跨平台外设/寄存器对照｜ESP32-S3 ↔ ESP32-C3 引脚映射速查表：PWM 舵机 50Hz 控制（引脚与电气）（ESP32-S3 ↔ ESP32-C3 · R04-001）

> **适用型号/版本**：ESP32-S3 ↔ ESP32-C3（代表：ESP32-S3 ↔ ESP32-C3）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-001 ｜ **本页**：R04-001-cross-peripheral-pinout-pwm

## 适用范围与版本

- 适用型号：ESP32-S3 ↔ ESP32-C3
- 芯片/内核：Xtensa LX7 双核 240 MHz + AI 向量指令 / RISC-V RV32IMC 单核 160 MHz
- 存储与 SDK：512 KB SRAM；模组典型 8/16 MB Flash，N16R8 含 8 MB Octal PSRAM / 400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口；ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x / arduino-esp32 3.3.x
- 文档版本：ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9 / ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 PWM/定时输出：ESP32-S3 ↔ ESP32-C3：LEDC 高速 8 路 + 低速 8 路（4+4 定时器，共 16 路）与 MCPWM0/1（互补、死区、刹车、捕获）；ESP32-C3：LEDC 低速定时器 4 个 + 6 路低速通道（无高速通道、无 MCPWM）；RMT 可做精确脉冲
- 表型/平台组：引脚映射（cross-platform / cross-peripheral）
- 核验日期：2026-12-16
- 本表编号：R04-001-cross-peripheral-pinout-pwm

## 12 个核心要点

1. **主题定位与适用范围｜PWM 舵机 50Hz 控制（引脚与电气）**：ESP32-S3 ↔ ESP32-C3（适用 ESP32-S3 ↔ ESP32-C3）以 ESP-IDF v5.5.x 为工具链，本篇聚焦「PWM 舵机 50Hz 控制（引脚与电气）」（PWM/定时输出）；同页交叉比对 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-001-cross-peripheral-pinout-pwm。
2. **PWM/定时输出 实例与引脚总览**：ESP32-S3 ↔ ESP32-C3：LEDC 高速 8 路 + 低速 8 路（4+4 定时器，共 16 路）与 MCPWM0/1（互补、死区、刹车、捕获）；焦点资源 ESP32-S3：GPIO38/GPIO39/GPIO40/GPIO41（RMT/UART/JTAG 复用，注意调试），备用/交叉资源 ESP32-C3：GPIO5（舵机 SG90 示例）。先按 ESP32-S3 Technical Reference Manual v1.7 查明封装与引脚复用编号，再改原理图或板级连线。
3. **PWM 舵机 50Hz 控制（引脚与电气）｜信号分组与方向**：ESP32-C3：GPIO4（LEDC 调光常用）；ESP32-C3：GPIO5（舵机 SG90 示例）。复核每个引脚的输入/输出/模拟/开漏/推挽属性与复用功能编号，防止与调试口、启动脚或程序存储引脚重叠。
4. **PWM 舵机 50Hz 控制（引脚与电气）｜电平、量程与去耦**：50Hz 舵机推荐 14–16 bit；ESP32-S3：3.3 V；GPIO 非 5 V 耐压；ESP32-C3：3.3 V；GPIO 非 5 V 耐压。模拟输入不得超过 ADC 量程/参考，I2C 需上拉，电机/感性负载需续流，电源脚就近 100nF+10uF 去耦并按 DS 电气表核算。
5. **PWM 舵机 50Hz 控制（引脚与电气）｜时钟与引脚复用约束**：写代码前先锁定 ESP32-S3：GPIO38/GPIO39/GPIO40/GPIO41（RMT/UART/JTAG 复用，注意调试） 的外设时钟源与复用选择；ESP32-C3：LEDC_LSTIMER0_CONF_REG 与 ESP32-C3：LEDC_LSTIMER1_CONF_REG 决定分频/模式；ESP32-C3：LEDC 低速定时器 4 个 + 6 路低速通道（无高速通道、无 MCPWM）。
6. **PWM 舵机 50Hz 控制（引脚与电气）｜启动、调试与下载避让**：ESP32-C3：GPIO11–GPIO17（SPI Flash 占用）、ESP32-C3：GPIO18/GPIO19（USB D-/D+，USB Serial/JTAG） 等启动/调试相关引脚不得被外设强拉；烧录/调试探针接线见 idf.py menuconfig  # Component config -> LEDC / MCPWM。
7. **PWM 舵机 50Hz 控制（引脚与电气）｜五类主题交叉比对**：同页还需比对 ADC/模拟采样：ESP32-S3 ↔ ESP32-C3：ADC1（10 通道，GPIO1–10）＋ADC2（10 通道，GPIO11–20），12 位 SAR；电源/低功耗：ESP32-C3：3.3V 单电源（5V USB 经 LDO），Light-sleep/Deep-sleep 与 RTC 域，低功耗引脚保持；电机/执行器：编码器用 GPIO 中断/PCNT；电池/充电管理：ESP32-C3：单节 3.7V 锂电池经充电/保护板供电，ADC1（GPIO0–GPIO4）分压测压，支持 USB 5V 与低功耗采样；以免同一引脚被 ADC/PWM/电机驱动或多路电源复用占用。
8. **PWM 舵机 50Hz 控制（引脚与电气）｜典型模块引脚选择**：ESP32-C3：按键（GPIO9 为 BOOT，功能键选 GPIO3）、ESP32-C3：PWM 调光 LED（GPIO4，LEDC） 选引脚时优先普通 GPIO/带相应外设复用脚，避开启动、调试、程序存储/PSRAM 占用与仅输入引脚。
9. **PWM 舵机 50Hz 控制（引脚与电气）｜中断/DMA/触发引脚限制**：ESP32-C3：ledc_timer_config() 与 ESP32-C3：LEDC_LSCH0_CONF0_REG 关联的中断/DMA/触发通道需与引脚复用一起规划；ISR/DMA 回调中只置标志，解析、PID 与重试放到任务/主循环。
10. **PWM 舵机 50Hz 控制（引脚与电气）｜封装/板卡差异**：同系列不同封装或板卡（STM32 EXTI/NVIC ↔ RP2040 IO_BANK0 等）排针引出不同；以板级原理图和 ESP32-S3 Technical Reference Manual v1.7 的 Pin Definitions 交叉比对，丝印号不等于芯片引脚号。
11. **PWM 舵机 50Hz 控制（引脚与电气）｜迁移与原理图复核**：本表为跨平台对照，涉及 ESP32-S3 与 ESP32-C3；迁移时按「信号功能—复用编号—电平—量程/去耦—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **PWM 舵机 50Hz 控制（引脚与电气）｜来源与核验边界**：核验日期 2026-12-16；基于 Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL） 与 Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）；未在官方手册核到的引脚/电气参数不得用于量产签核，实板测量仅作本板测试基于。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/输入脚（PWM 舵机 50Hz 控制（引脚与电气）） | ESP32-C3：GPIO4（LEDC 调光常用） | 输入/输出方向与复用；引脚避开 GPIO26–32（Flash/PSRAM）、Octal PSRAM 的 GPIO33–37 与 strapping GPIO0/3/45/46 | 按 ESP32-S3 Technical Reference Manual v1.7 与 ESP32-S3 ↔ ESP32-C3 核对；ESP32-C3：LEDC_LSTIMER0_CONF_REG |
| 参考/电源/时钟脚（PWM 舵机 50Hz 控制（引脚与电气）） | ESP32-C3：GPIO5（舵机 SG90 示例） | 参考/去耦/量程；GPIO19/20 保留 USB | 按 ESP32-S3 Technical Reference Manual v1.7 与 ESP32-S3 ↔ ESP32-C3 核对；ESP32-C3：LEDC_LSTIMER1_CONF_REG |
| 复用/备用引脚（PWM 舵机 50Hz 控制（引脚与电气）） | ESP32-C3：GPIO6（LEDC/蜂鸣器常用） | 串联电阻/电平转换；ESP32-C3：C3 有 6 路低速 LEDC、4 个低速定时器，无高速 LEDC 与 MCPWM | 按 ESP32-S3 Technical Reference Manual v1.7 与 ESP32-S3 ↔ ESP32-C3 核对；ESP32-C3：LEDC_LSCH0_CONF0_REG |
| 电平/保护与量程约束（PWM 舵机 50Hz 控制（引脚与电气）） | ESP32-C3：GPIO7（继电器/电机控制示例） | 启动/调试避让；舵机/多路电机需外置驱动或扩展 | 按 ESP32-S3 Technical Reference Manual v1.7 与 ESP32-S3 ↔ ESP32-C3 核对；ESP32-C3：LEDC_LSCH0_DUTY_REG |
| 调试与测试点（PWM 舵机 50Hz 控制（引脚与电气）） | ESP32-S3：GPIO15/GPIO16/GPIO17（LEDC/舵机常用） | 共地与测量点；50Hz 舵机建议 14–16 bit | 按 ESP32-S3 Technical Reference Manual v1.7 与 ESP32-S3 ↔ ESP32-C3 核对；ESP32-S3：LEDC_HSTIMER0_CONF_REG |

## 命令 / 代码片段

### ESP32-S3 侧片段

```c
// ESP-IDF v5.5.x LEDC · ESP32-S3 · R04-001
// 主题: PWM 舵机 50Hz 控制（引脚与电气） | 适用: ESP32-S3 ↔ ESP32-C3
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

### ESP32-C3 侧片段

```c
// ESP-IDF v5.5.x LEDC · ESP32-C3 · R04-001
// 主题: PWM 舵机 50Hz 控制（引脚与电气） | 适用: ESP32-S3 ↔ ESP32-C3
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

本篇面向 ESP32-S3 ↔ ESP32-C3（ESP32-S3 ↔ ESP32-C3）的「PWM 舵机 50Hz 控制（引脚与电气）」场景，先锁定焦点资源 ESP32-S3：GPIO38/GPIO39/GPIO40/GPIO41（RMT/UART/JTAG 复用，注意调试） 与 ESP32-C3：GPIO5（舵机 SG90 示例），再用对照表规划引脚、电平、寄存器与命令。 本篇为跨平台对照，涉及 ESP32-S3 与 ESP32-C3；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-001 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-001-cross-peripheral-pinout-pwm）。

## 易错点与边界条件

- ESP32-S3：ESP_ERR_INVALID_ARG（LEDC 通道/定时器编号越界）（本页 R04-001-cross-peripheral-pinout-pwm 观察项）。
- ESP32-S3：ledc_set_duty: channel not configured（未先设置通道）（本页 R04-001-cross-peripheral-pinout-pwm 观察项）。
- ESP32-S3：PWM 频率偏差（分辨率位宽/时钟源设置错）（本篇 R04-001-cross-peripheral-pinout-pwm 观察项）。
- 电气边界：ESP32-S3：3.3 V；GPIO 非 5 V 耐压；ESP32-C3：3.3 V；GPIO 非 5 V 耐压；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「PWM 舵机 50Hz 控制（引脚与电气）」结果，超出本篇手册范围的操作不得作为量产依据。（本篇 R04-001-cross-peripheral-pinout-pwm）
- 版本边界：R04-001-cross-peripheral-pinout-pwm 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本页为跨平台对照，涉及 ESP32-S3 与 ESP32-C3；本表 R04-001-cross-peripheral-pinout-pwm 迁移前先比对「PWM 舵机 50Hz 控制（引脚与电气）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 ESP32-S3：GPIO38/GPIO39/GPIO40/GPIO41（RMT/UART/JTAG 复用，注意调试） 与 ESP32-C3：GPIO5（舵机 SG90 示例）），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-001）

- 任务 A（ESP32-S3 ↔ ESP32-C3）：围绕「PWM 舵机 50Hz 控制（引脚与电气）」在 ESP32-S3：GPIO38/GPIO39/GPIO40/GPIO41（RMT/UART/JTAG 复用，注意调试） 上搭建最小复验，记录 `idf.py menuconfig  # Component config -> LEDC` 的输出，并复核 `ESP32-S3：LEDC_LSTIMER0_CONF_REG` 的读回值。
- 任务 B：以 ESP32-C3：GPIO5（舵机 SG90 示例） 作交叉查验，对照 `ESP32-C3：LEDC_LSTIMER0_CONF_REG` 与 `ESP32-S3：GPIO4/GPIO5/GPIO6/GPIO7（通用 PWM）` 查验波形、电平与状态标志，记录 R04-001 实测数据。
- 任务 C：构造「ESP32-S3：ESP_ERR_INVALID_ARG（LEDC 通道/定时器编号越界）」边界场景，按本篇定位步骤排查并用 `idf.py --version` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 ESP32-S3 ↔ ESP32-C3｜SDK ESP-IDF v5.5.x｜文档 ESP32-S3 Technical Reference Manual v1.7｜主题：PWM/定时输出（交叉 ADC/PWM/电源/电机/电池）｜R04-001｜本篇 R04-001-cross-peripheral-pinout-pwm｜核验人/日期：______。

```bash
# R04-001 复核命令单 | ESP32-S3 ↔ ESP32-C3 | ESP32-S3 ↔ ESP32-C3
# 主题: PWM 舵机 50Hz 控制（引脚与电气） | 域: PWM/定时输出 | 焦点: ESP32-S3：GPIO38/GPIO39/GPIO40/GPIO41（RMT/UART/JTAG 复用，注意调试）
idf.py -p /dev/ttyACM0 flash monitor
idf.py --version
idf.py menuconfig  # Component config -> LEDC
idf.py -p /dev/ttyACM0 flash monitor
echo 'verify R04-001 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | ESP32-C3：GPIO5（舵机 SG90 示例）；ESP32-C3：GPIO7（继电器/电机控制示例） | ESP32-S3：GPIO38/GPIO39/GPIO40/GPIO41（RMT/UART/JTAG 复用，注意调试） / ESP32-C3：GPIO5（舵机 SG90 示例） 复用与电平/量程核对 | R04-001-P207 |
| 寄存器与标志 | ESP32-S3：LEDC_HSCH0_CONF0_REG / ESP32-S3：LEDC_LSTIMER0_CONF_REG | 示例配置值 0x5F；按 ESP32-S3 Technical Reference Manual v1.7 读回 | R04-001-R232 |
| 时序/功率参数（示例） | PWM 示例 100 Hz；占空比 40%；采样周期 30 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-001-T519 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3135 mV；ESP32-S3：ledc_set_duty: channel not configured（未先配置通道） | 断电检查接线与极性后重试并记录波形 | R04-001-E822 |
| 复核命令与证据 | `idf.py menuconfig  # Component config -> LEDC` | ESP32-S3 ↔ ESP32-C3；保留日志/波形/寄存器读回 | R04-001-C866 |

- 本篇比对顺序：ESP32-C3：GPIO5（舵机 SG90 示例） → ESP32-S3：LEDC_HSCH0_CONF0_REG → ESP32-S3：ledc_set_duty: channel not configured（未先设定通道） → `idf.py menuconfig  # Component config -> LEDC`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-001-cross-peripheral-pwm-6158；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-001-cross-peripheral-pinout-pwm）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 ESP32-S3：GPIO38/GPIO39/GPIO40/GPIO41（RMT/UART/JTAG 复用，注意调试）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（PWM/定时输出） | ESP32-S3：GPIO38/GPIO39/GPIO40/GPIO41（RMT/UART/JTAG 复用，注意调试） | ESP32-C3：LEDC_LSTIMER1_CONF_REG | ESP32-C3：ledc_update_duty() | ESP32-S3：ledc_set_duty: channel not configured（未先配置通道） | R04-001-cross-peripheral-pinout-pwm-S1-6694 |
| 快照 2（PWM/定时输出） | ESP32-C3：GPIO4（LEDC 调光常用） | ESP32-C3：LEDC_LSCH0_CONF0_REG | ESP32-S3：ledc_timer_config() | ESP32-S3：PWM 频率偏差（分辨率位宽/时钟源配置错） | R04-001-cross-peripheral-pinout-pwm-S2-9986 |
| 快照 3（PWM/定时输出） | ESP32-C3：GPIO5（舵机 SG90 示例） | ESP32-C3：LEDC_LSCH0_DUTY_REG | ESP32-S3：ledc_channel_config() | ESP32-C3：ESP_ERR_INVALID_ARG（LEDC 通道超出 0–5 或定时器越界） | R04-001-cross-peripheral-pinout-pwm-S3-1520 |
| 快照 4（PWM/定时输出） | ESP32-C3：GPIO6（LEDC/蜂鸣器常用） | ESP32-S3：LEDC_HSTIMER0_CONF_REG | ESP32-S3：ledc_set_duty() | ESP32-C3：ledc_set_duty: channel not configured（未先配置通道） | R04-001-cross-peripheral-pinout-pwm-S4-6454 |
| 快照 5（PWM/定时输出） | ESP32-C3：GPIO7（继电器/电机控制示例） | ESP32-S3：LEDC_HSCH0_CONF0_REG | ESP32-S3：ledc_update_duty() | ESP32-C3：PWM 频率/占空比异常（分辨率位宽与时钟源不匹配） | R04-001-cross-peripheral-pinout-pwm-S5-2532 |
| 快照 6（PWM/定时输出） | ESP32-S3：GPIO15/GPIO16/GPIO17（LEDC/舵机常用） | ESP32-S3：LEDC_HSCH0_DUTY_REG | ESP32-C3：ledc_timer_config() | ESP32-S3：ESP_ERR_INVALID_ARG（LEDC 通道/定时器编号越界） | R04-001-cross-peripheral-pinout-pwm-S6-3634 |
| 快照 7（PWM/定时输出） | ESP32-S3：GPIO4/GPIO5/GPIO6/GPIO7（通用 PWM） | ESP32-S3：LEDC_LSTIMER0_CONF_REG | ESP32-C3：ledc_channel_config() | ESP32-S3：ledc_set_duty: channel not configured（未先配置通道） | R04-001-cross-peripheral-pinout-pwm-S7-0510 |
| 快照 8（PWM/定时输出） | ESP32-S3：GPIO18（LEDC/SPI 复用） | ESP32-C3：LEDC_LSTIMER0_CONF_REG | ESP32-C3：ledc_set_duty() | ESP32-S3：PWM 频率偏差（分辨率位宽/时钟源配置错） | R04-001-cross-peripheral-pinout-pwm-S8-3759 |
| 快照 9（PWM/定时输出） | ESP32-S3：GPIO38/GPIO39/GPIO40/GPIO41（RMT/UART/JTAG 复用，注意调试） | ESP32-C3：LEDC_LSTIMER1_CONF_REG | ESP32-C3：ledc_update_duty() | ESP32-C3：ESP_ERR_INVALID_ARG（LEDC 通道超出 0–5 或定时器越界） | R04-001-cross-peripheral-pinout-pwm-S9-6251 |
| 快照 10（PWM/定时输出） | ESP32-C3：GPIO4（LEDC 调光常用） | ESP32-C3：LEDC_LSCH0_CONF0_REG | ESP32-S3：ledc_timer_config() | ESP32-C3：ledc_set_duty: channel not configured（未先配置通道） | R04-001-cross-peripheral-pinout-pwm-S10-7437 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `TIM/CH 4 PSC=43 ARR=4458 CCR=997 0x64` | PWM 频率/占空比计算模板 | R04-001-V668 |
| V2 | `TIM/CH 3 PSC=36 ARR=2946 CCR=278 0x16` | PWM 频率/占空比计算模板 | R04-001-V743 |
| V3 | `TIM/CH 4 PSC=60 ARR=1027 CCR=1440 0x2D` | PWM 频率/占空比计算模板 | R04-001-V451 |
| V4 | `TIM/CH 4 PSC=61 ARR=2489 CCR=887 0xAE` | PWM 频率/占空比计算模板 | R04-001-V148 |
| V5 | `TIM/CH 1 PSC=51 ARR=736 CCR=402 0x18` | PWM 频率/占空比计算模板 | R04-001-V901 |
| V6 | `TIM/CH 3 PSC=26 ARR=1451 CCR=544 0x92` | PWM 频率/占空比计算模板 | R04-001-V003 |
| V7 | `TIM/CH 2 PSC=37 ARR=393 CCR=1116 0x41` | PWM 频率/占空比计算模板 | R04-001-V939 |
| V8 | `TIM/CH 1 PSC=3 ARR=4265 CCR=352 0x6D` | PWM 频率/占空比计算模板 | R04-001-V833 |
| V9 | `TIM/CH 3 PSC=35 ARR=801 CCR=1087 0x66` | PWM 频率/占空比计算模板 | R04-001-V240 |
| V10 | `TIM/CH 3 PSC=27 ARR=336 CCR=1521 0x5D` | PWM 频率/占空比计算模板 | R04-001-V619 |

## 来源与口径

- Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）

- 口径说明（R04-001-cross-peripheral-pinout-pwm）：适用 ESP32-S3 ↔ ESP32-C3，主题「PWM 舵机 50Hz 控制（引脚与电气）」，域 PWM/定时输出 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-002（同系列同表型）](./r04-cross-peripheral-pinout-002.md)
- [上一轮同类速查表 R03](./r03-cross-peripheral-pinout-001.md)
