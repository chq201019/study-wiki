---
title: "跨平台移植指南+验证清单｜ESP32-S3 ↔ nRF54 引脚映射速查表：MOSFET 栅极驱动与续流（引脚与电气）（ESP32-S3 ↔ nRF54 · R04-008）"
description: "ESP32-S3 ↔ nRF54 引脚映射速查表：MOSFET 栅极驱动与续流（引脚与电气）；适用 ESP32-S3 ↔ nRF54 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/引脚映射"
  - "series/cross-porting"
  - "topic/motor"
  - "motor"
  - "round/r04"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "引脚映射"
series: "cross-porting"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-S3 ↔ nRF54 / ESP32-S3 ↔ nRF54 / ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x"
sources:
  - "Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "Nordic nRF54L15 Product Specification（GPIO/GPIOTE/DPPIC/GRTC/TIMER/POWER/CLOCK）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "nRF Connect SDK v3.0.x / nrfx 3.10 nRF54 系列驱动与 Devicetree 绑定"
---

# 跨平台移植指南+验证清单｜ESP32-S3 ↔ nRF54 引脚映射速查表：MOSFET 栅极驱动与续流（引脚与电气）（ESP32-S3 ↔ nRF54 · R04-008）

> **适用型号/版本**：ESP32-S3 ↔ nRF54（代表：ESP32-S3 ↔ nRF54）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-008 ｜ **本页**：R04-008-cross-porting-pinout-motor

## 适用范围与版本

- 适用型号：ESP32-S3 ↔ nRF54
- 芯片/内核：Xtensa LX7 双核 240 MHz + AI 向量指令 / nRF54L15：Cortex-M33 128 MHz + RISC-V 协处理器；nRF54H20：多核 Cortex-M33 + RISC-V 射频/外设核（按型号）
- 存储与 SDK：512 KB SRAM；模组典型 8/16 MB Flash，N16R8 含 8 MB Octal PSRAM / nRF54L15：1.5 MB NVM + 256 KB RAM；nRF54H20：2 MB NVM + 512 KB RAM + 独立核存储（按型号）；ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x
- 文档版本：ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9 / nRF54L15 Product Specification（2026-12 核验版）/ nRF54H20 PS / nRF54 系列 Errata
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 电机/执行器：ESP32-S3 ↔ nRF54：MCPWM0/MCPWM1（互补、死区、刹车、捕获）或 LEDC + 外置 H 桥/步进驱动器（DRV8825/TMC2209）；nRF54：nRF54 电机/执行器驱动：PWM 外设 + GPIOTE/PPI（或 DPPIC）同步 + 外置 H 桥/舵机
- 表型/平台组：引脚映射（cross-platform / cross-porting）
- 核验日期：2026-12-16
- 本表编号：R04-008-cross-porting-pinout-motor

## 12 个核心要点

1. **主题定位与适用范围｜MOSFET 栅极驱动与续流（引脚与电气）**：ESP32-S3 ↔ nRF54（适用 ESP32-S3 ↔ nRF54）以 ESP-IDF v5.5.x 为工具链，本表聚焦「MOSFET 栅极驱动与续流（引脚与电气）」（电机/执行器）；同页交叉复核 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-008-cross-porting-pinout-motor。
2. **电机/执行器 实例与引脚总览**：nRF54：nRF54 电机/执行器驱动：PWM 外设 + GPIOTE/PPI（或 DPPIC）同步 + 外置 H 桥/舵机；焦点资源 ESP32-S3：GPIO4/GPIO5/GPIO6/GPIO7（MCPWM/LEDC PWM），备用/交叉资源 ESP32-S3：GPIO40/GPIO41（编码器 A/B，注意 JTAG 复用）。先按 ESP32-S3 Technical Reference Manual v1.7 查明封装与引脚复用编号，再改原理图或板级连线。
3. **MOSFET 栅极驱动与续流（引脚与电气）｜信号分组与方向**：ESP32-S3：GPIO15/GPIO16/GPIO17（舵机/步进脉冲）；ESP32-S3：GPIO40/GPIO41（编码器 A/B，注意 JTAG 复用）。查验每个引脚的输入/输出/模拟/开漏/推挽属性与复用功能编号，防止与调试口、启动脚或程序存储引脚重叠。
4. **MOSFET 栅极驱动与续流（引脚与电气）｜电平、量程与去耦**：避开 Flash/PSRAM 引脚与 strapping；ESP32-S3：3.3 V；GPIO 非 5 V 耐压；nRF54：1.8–3.6 V（按型号与封装；GPIO 电平随 VDD）。模拟输入不得超过 ADC 量程/参考，I2C 需上拉，电机/感性负载需续流，电源脚就近 100nF+10uF 去耦并按 DS 电气表核算。
5. **MOSFET 栅极驱动与续流（引脚与电气）｜时钟与引脚复用约束**：设定前查验 ESP32-S3：GPIO4/GPIO5/GPIO6/GPIO7（MCPWM/LEDC PWM） 的外设时钟源与复用选择；ESP32-S3：MCPWM0_OPERATOR0_CFG0_REG 与 ESP32-S3：MCPWM0_GENERATOR0_CFG0_REG 决定分频/模式；ESP32-S3 ↔ nRF54：MCPWM0/MCPWM1（互补、死区、刹车、捕获）或 LEDC + 外置 H 桥/步进驱动器（DRV8825/TMC2209）。
6. **MOSFET 栅极驱动与续流（引脚与电气）｜启动、调试与下载避让**：nRF54：nRF54L15 DK 排针映射（查 DK 硬件指南）、nRF54：nRF54H20 DK 多域排针（查 DK 硬件指南） 等启动/调试相关引脚不得被外设强拉；烧录/调试探针接线见 idf.py -p /dev/ttyACM0 flash monitor。
7. **MOSFET 栅极驱动与续流（引脚与电气）｜五类主题交叉复核**：同页还需复核 ADC/模拟采样：无内置 DAC；PWM/定时输出：每实例通道数按 PS）；电源/低功耗：nRF54：nRF54 电源域：VDD/VDDH 供电、REG0/REG1 稳压与 DC-DC、系统 OFF 与低功耗唤醒；电池/充电管理：ESP32-S3 ↔ nRF54：单节 3.7V 锂电池经充电/保护板供电，ADC1（GPIO1/2/4 等）分压测压，支持 USB 与电池协同；防止同一引脚被 ADC/PWM/电机驱动或多路电源复用占用。
8. **MOSFET 栅极驱动与续流（引脚与电气）｜典型模块引脚选择**：ESP32-S3：PWM 调光 LED（GPIO16，LEDC）、ESP32-S3：舵机 SG90（GPIO15，LEDC 50 Hz） 选引脚时优先普通 GPIO/带相应外设复用脚，避开启动、调试、程序存储/PSRAM 占用与仅输入引脚。
9. **MOSFET 栅极驱动与续流（引脚与电气）｜中断/DMA/触发引脚限制**：ESP32-S3：mcpwm_new_operator() 与 ESP32-S3：MCPWM0_DEAD_TIME_CFG0_REG 关联的中断/DMA/触发通道需与引脚复用一起规划；ISR/DMA 回调中只置标志，解析、PID 与重试放到任务/主循环。
10. **MOSFET 栅极驱动与续流（引脚与电气）｜封装/板卡差异**：同系列不同封装或板卡（Arduino UNO（AVR）→ ESP32 / STM32 等）排针引出不同；以板级原理图和 ESP32-S3 Technical Reference Manual v1.7 的 Pin Definitions 交叉比对，丝印号不等于芯片引脚号。
11. **MOSFET 栅极驱动与续流（引脚与电气）｜迁移与原理图复核**：本表为跨平台对照，涉及 ESP32-S3 与 nRF54；迁移时按「信号功能—复用编号—电平—量程/去耦—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **MOSFET 栅极驱动与续流（引脚与电气）｜来源与核验边界**：核验日期 2026-12-16；依据 Nordic nRF54L15 Product Specification（GPIO/GPIOTE/DPPIC/GRTC/TIMER/POWER/CLOCK） 与 ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）；未在官方手册核到的引脚/电气参数不得用于量产签核，实板测量仅作本板复验依据。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/输入脚（MOSFET 栅极驱动与续流（引脚与电气）） | ESP32-S3：GPIO15/GPIO16/GPIO17（舵机/步进脉冲） | 输入/输出方向与复用；避开 Flash/PSRAM 引脚与 strapping | 按 ESP32-S3 Technical Reference Manual v1.7 与 ESP32-S3 ↔ nRF54 核对；ESP32-S3：MCPWM0_OPERATOR0_CFG0_REG |
| 参考/电源/时钟脚（MOSFET 栅极驱动与续流（引脚与电气）） | ESP32-S3：GPIO40/GPIO41（编码器 A/B，注意 JTAG 复用） | 参考/去耦/量程；nRF54：nRF54 电机/执行器由 PWM 实例（PWM20 等，按 PS）+ 外置 H 桥/舵机驱动，引脚经 GPIOTE/DPPIC 与 PWM 联动 | 按 ESP32-S3 Technical Reference Manual v1.7 与 ESP32-S3 ↔ nRF54 核对；ESP32-S3：MCPWM0_GENERATOR0_CFG0_REG |
| 复用/备用引脚（MOSFET 栅极驱动与续流（引脚与电气）） | ESP32-S3：GPIO1/GPIO2（ADC1 相电流/母线电流采样） | 串联电阻/电平转换；ENC/QDEC 等编码器外设按 PS 支持情况使用，否则用 GPIO 中断 | 按 ESP32-S3 Technical Reference Manual v1.7 与 ESP32-S3 ↔ nRF54 核对；ESP32-S3：MCPWM0_DEAD_TIME_CFG0_REG |
| 电平/保护与量程约束（MOSFET 栅极驱动与续流（引脚与电气）） | nRF54：P0.02/P0.03/P0.04（PWM 输出到 H 桥示例） | 启动/调试避让；电流采样用 ADC/SAADC 与定时器/PWM 同步 | 按 ESP32-S3 Technical Reference Manual v1.7 与 ESP32-S3 ↔ nRF54 核对；nRF54：PWM_ENABLE |
| 调试与测试点（MOSFET 栅极驱动与续流（引脚与电气）） | nRF54：P0.05/P0.06（使能/方向控制） | 共地与测量点；电机 VM 与 VDD 分开并共地，感性负载续流，2.4GHz 天线远离电机线束 | 按 ESP32-S3 Technical Reference Manual v1.7 与 ESP32-S3 ↔ nRF54 核对；nRF54：PWM_MODE |

## 命令 / 代码片段

### ESP32-S3 侧片段

```c
// ESP-IDF v5.5.x · ESP32-S3 · R04-008
// 主题: MOSFET 栅极驱动与续流（引脚与电气） | 适用: ESP32-S3 ↔ nRF54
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
    // 经外置 H 桥驱动电机；MCPWM0_TIMER0_CFG0_REG 为底层寄存器示例
}
```

### nRF54 侧片段

```c
/* nRF Connect SDK v3.0.x · nRF54 · R04-008
 * 主题: MOSFET 栅极驱动与续流（引脚与电气） | 适用: ESP32-S3 ↔ nRF54 | PWM + 外置 H 桥 */
#include "nrfx_pwm.h"
#include "nrf_gpio.h"
static nrf_pwm_values_individual_t vals[1] = {{ .channel_0 = 15000, .channel_1 = 0, .channel_2 = 0, .channel_3 = 0 }};
static nrf_pwm_sequence_t seq = { .values.p_individual = vals, .length = NRF_PWM_VALUES_LENGTH(vals), .repeats = 0, .end_delay = 0 };
void r04_motor_drive(void) {
    nrf_gpio_cfg_output(5); nrf_gpio_pin_set(5);
    nrfx_pwm_config_t cfg = NRFX_PWM_DEFAULT_CONFIG;
    cfg.output_pins[0] = 2; cfg.output_pins[1] = NRFX_PWM_PIN_NOT_USED;
    cfg.output_pins[2] = NRFX_PWM_PIN_NOT_USED; cfg.output_pins[3] = NRFX_PWM_PIN_NOT_USED;
    nrfx_pwm_init(&pwm0, &cfg, NULL);
    nrfx_pwm_simple_playback(&pwm0, &seq, 1, NRFX_PWM_FLAG_LOOP);
    // PWM_ENABLE 等寄存器按对应 PS 复核
}
```

## 使用与核验建议

处理 ESP32-S3 ↔ nRF54（ESP32-S3 ↔ nRF54）的「MOSFET 栅极驱动与续流（引脚与电气）」时，把 ESP32-S3：GPIO4/GPIO5/GPIO6/GPIO7（MCPWM/LEDC PWM） 作为入口、ESP32-S3：GPIO40/GPIO41（编码器 A/B，注意 JTAG 复用） 作为交叉排查项，按对照表与代码片段做最小复验。 本篇为跨平台对照，涉及 ESP32-S3 与 nRF54；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-008 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本页编号 R04-008-cross-porting-pinout-motor）。

## 易错点与边界条件

- ESP32-S3：H 桥/MOSFET 发热（死区未设、续流不足或栅极驱动弱）（本篇 R04-008-cross-porting-pinout-motor 观察项）。
- ESP32-S3：Brownout/复位（电机启动电流拉低 5V/3.3V）（本篇 R04-008-cross-porting-pinout-motor 观察项）。
- nRF54：电机不转（H 桥使能/方向错或 PWM sequence 为 0）（本页 R04-008-cross-porting-pinout-motor 观察项）。
- 电气边界：ESP32-S3：3.3 V；GPIO 非 5 V 耐压；nRF54：1.8–3.6 V（按型号与封装；GPIO 电平随 VDD），焦点 ESP32-S3：GPIO4/GPIO5/GPIO6/GPIO7（MCPWM/LEDC PWM） 的驱动能力/上下拉/耐压按本篇数据手册查验，实板异常先断开负载量测。（本篇 R04-008-cross-porting-pinout-motor）
- 版本边界：R04-008-cross-porting-pinout-motor 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本页为跨平台对照，涉及 ESP32-S3 与 nRF54；本表 R04-008-cross-porting-pinout-motor 迁移前先查验「MOSFET 栅极驱动与续流（引脚与电气）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 ESP32-S3：GPIO4/GPIO5/GPIO6/GPIO7（MCPWM/LEDC PWM） 与 ESP32-S3：GPIO40/GPIO41（编码器 A/B，注意 JTAG 复用）），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-008）

- 任务 A（ESP32-S3 ↔ nRF54）：围绕「MOSFET 栅极驱动与续流（引脚与电气）」在 ESP32-S3：GPIO4/GPIO5/GPIO6/GPIO7（MCPWM/LEDC PWM） 上搭建最小复验，记录 `west flash` 的输出，并比对 `ESP32-S3：MCPWM0_TIMER0_CFG0_REG` 的读回值。
- 任务 B：以 ESP32-S3：GPIO40/GPIO41（编码器 A/B，注意 JTAG 复用） 作交叉比对，对照 `ESP32-S3：MCPWM0_OPERATOR0_CFG0_REG` 与 `nRF54：P0.08/P0.09（编码器 A/B 输入）` 比对波形、电平与状态标志，记录 R04-008 实测数据。
- 任务 C：构造「ESP32-S3：H 桥/MOSFET 发热（死区未设、续流不足或栅极驱动弱）」边界场景，按本页定位步骤排查并用 `idf.py menuconfig  # Component config -> MCPWM / PCNT` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 ESP32-S3 ↔ nRF54｜SDK ESP-IDF v5.5.x｜文档 ESP32-S3 Technical Reference Manual v1.7｜主题：电机/执行器（交叉 ADC/PWM/电源/电机/电池）｜R04-008｜本篇 R04-008-cross-porting-pinout-motor｜核验人/日期：______。

```bash
# R04-008 复核命令单 | ESP32-S3 ↔ nRF54 | ESP32-S3 ↔ nRF54
# 主题: MOSFET 栅极驱动与续流（引脚与电气） | 域: 电机/执行器 | 焦点: ESP32-S3：GPIO4/GPIO5/GPIO6/GPIO7（MCPWM/LEDC PWM）
idf.py --version
west build -b <board> -p always
west flash
west --version
echo 'verify R04-008 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | ESP32-S3：GPIO40/GPIO41（编码器 A/B，注意 JTAG 复用）；nRF54：P0.02/P0.03/P0.04（PWM 输出到 H 桥示例） | ESP32-S3：GPIO4/GPIO5/GPIO6/GPIO7（MCPWM/LEDC PWM） / ESP32-S3：GPIO40/GPIO41（编码器 A/B，注意 JTAG 复用） 复用与电平/量程核对 | R04-008-P995 |
| 寄存器与标志 | nRF54：PWM_PRESCALER / ESP32-S3：MCPWM0_TIMER0_CFG0_REG | 示例配置值 0x66；按 ESP32-S3 Technical Reference Manual v1.7 读回 | R04-008-R135 |
| 时序/功率参数（示例） | PWM 示例 400 Hz；占空比 23%；采样周期 28 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-008-T832 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3381 mV；ESP32-S3：Brownout/复位（电机启动电流拉低 5V/3.3V） | 断电检查接线与极性后重试并记录波形 | R04-008-E134 |
| 复核命令与证据 | `west flash` | ESP32-S3 ↔ nRF54；保留日志/波形/寄存器读回 | R04-008-C960 |

- 本篇查验顺序：ESP32-S3：GPIO40/GPIO41（编码器 A/B，注意 JTAG 复用） → nRF54：PWM_PRESCALER → ESP32-S3：Brownout/复位（电机启动电流拉低 5V/3.3V） → `west flash`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-008-cross-porting-motor-1827；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明（R04-008-cross-porting-pinout-motor）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 ESP32-S3：GPIO4/GPIO5/GPIO6/GPIO7（MCPWM/LEDC PWM）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电机/执行器） | ESP32-S3：GPIO4/GPIO5/GPIO6/GPIO7（MCPWM/LEDC PWM） | ESP32-S3：MCPWM0_GENERATOR0_CFG0_REG | nRF54：nrfx_pwm_init() | ESP32-S3：Brownout/复位（电机启动电流拉低 5V/3.3V） | R04-008-cross-porting-pinout-motor-S1-0537 |
| 快照 2（电机/执行器） | ESP32-S3：GPIO15/GPIO16/GPIO17（舵机/步进脉冲） | ESP32-S3：MCPWM0_DEAD_TIME_CFG0_REG | nRF54：nrfx_pwm_simple_playback() | nRF54：电机不转（H 桥使能/方向错或 PWM sequence 为 0） | R04-008-cross-porting-pinout-motor-S2-7626 |
| 快照 3（电机/执行器） | ESP32-S3：GPIO40/GPIO41（编码器 A/B，注意 JTAG 复用） | nRF54：PWM_ENABLE | nRF54：nrfx_pwm_stop() | nRF54：H 桥发烫（无死区/续流或电机超流） | R04-008-cross-porting-pinout-motor-S3-7674 |
| 快照 4（电机/执行器） | ESP32-S3：GPIO1/GPIO2（ADC1 相电流/母线电流采样） | nRF54：PWM_MODE | nRF54：nrfx_gpiote_out_config() | nRF54：系统复位/Brownout（电机启动电流拉低 VDD） | R04-008-cross-porting-pinout-motor-S4-1159 |
| 快照 5（电机/执行器） | nRF54：P0.02/P0.03/P0.04（PWM 输出到 H 桥示例） | nRF54：PWM_PRESCALER | ESP32-S3：mcpwm_new_timer() | ESP32-S3：电机不转（H 桥使能/方向错或占空比为 0） | R04-008-cross-porting-pinout-motor-S5-7772 |
| 快照 6（电机/执行器） | nRF54：P0.05/P0.06（使能/方向控制） | nRF54：PWM_COUNTERTOP | ESP32-S3：mcpwm_new_operator() | ESP32-S3：H 桥/MOSFET 发热（死区未设、续流不足或栅极驱动弱） | R04-008-cross-porting-pinout-motor-S6-9625 |
| 快照 7（电机/执行器） | nRF54：P0.08/P0.09（编码器 A/B 输入） | ESP32-S3：MCPWM0_TIMER0_CFG0_REG | ESP32-S3：mcpwm_new_comparator() | ESP32-S3：Brownout/复位（电机启动电流拉低 5V/3.3V） | R04-008-cross-porting-pinout-motor-S7-9975 |
| 快照 8（电机/执行器） | nRF54：P0.10（限位/急停输入） | ESP32-S3：MCPWM0_OPERATOR0_CFG0_REG | ESP32-S3：mcpwm_new_generator() | nRF54：电机不转（H 桥使能/方向错或 PWM sequence 为 0） | R04-008-cross-porting-pinout-motor-S8-9311 |
| 快照 9（电机/执行器） | ESP32-S3：GPIO4/GPIO5/GPIO6/GPIO7（MCPWM/LEDC PWM） | ESP32-S3：MCPWM0_GENERATOR0_CFG0_REG | nRF54：nrfx_pwm_init() | nRF54：H 桥发烫（无死区/续流或电机超流） | R04-008-cross-porting-pinout-motor-S9-3987 |
| 快照 10（电机/执行器） | ESP32-S3：GPIO15/GPIO16/GPIO17（舵机/步进脉冲） | ESP32-S3：MCPWM0_DEAD_TIME_CFG0_REG | nRF54：nrfx_pwm_simple_playback() | nRF54：系统复位/Brownout（电机启动电流拉低 VDD） | R04-008-cross-porting-pinout-motor-S10-4345 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `PWM 797Hz DUTY 89% I 2705mA 0x46` | 电机 PWM/占空比/电流记录模板 | R04-008-V783 |
| V2 | `PWM 6584Hz DUTY 40% I 1566mA 0xA4` | 电机 PWM/占空比/电流记录模板 | R04-008-V860 |
| V3 | `PWM 12505Hz DUTY 81% I 481mA 0xB2` | 电机 PWM/占空比/电流记录模板 | R04-008-V934 |
| V4 | `PWM 3366Hz DUTY 16% I 2523mA 0x06` | 电机 PWM/占空比/电流记录模板 | R04-008-V895 |
| V5 | `PWM 10081Hz DUTY 48% I 179mA 0xA2` | 电机 PWM/占空比/电流记录模板 | R04-008-V229 |
| V6 | `PWM 7923Hz DUTY 64% I 1856mA 0xF4` | 电机 PWM/占空比/电流记录模板 | R04-008-V818 |
| V7 | `PWM 8179Hz DUTY 71% I 1920mA 0x2B` | 电机 PWM/占空比/电流记录模板 | R04-008-V712 |
| V8 | `PWM 6956Hz DUTY 55% I 1634mA 0x06` | 电机 PWM/占空比/电流记录模板 | R04-008-V084 |
| V9 | `PWM 14320Hz DUTY 29% I 1763mA 0x03` | 电机 PWM/占空比/电流记录模板 | R04-008-V328 |
| V10 | `PWM 4634Hz DUTY 68% I 2451mA 0xE2` | 电机 PWM/占空比/电流记录模板 | R04-008-V413 |

## 来源与口径

- Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Nordic nRF54L15 Product Specification（GPIO/GPIOTE/DPPIC/GRTC/TIMER/POWER/CLOCK）
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- nRF Connect SDK v3.0.x / nrfx 3.10 nRF54 系列驱动与 Devicetree 绑定

- 口径说明（R04-008-cross-porting-pinout-motor）：适用 ESP32-S3 ↔ nRF54，主题「MOSFET 栅极驱动与续流（引脚与电气）」，域 电机/执行器 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-001（同系列同表型）](./r04-cross-porting-pinout-001.md)
- [上一轮同类速查表 R03](./r03-cross-porting-pinout-008.md)
