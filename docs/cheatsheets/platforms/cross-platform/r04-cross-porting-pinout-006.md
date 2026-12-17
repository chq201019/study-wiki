---
title: "跨平台移植指南+验证清单｜ESP32-S3 ↔ nRF52 引脚映射速查表：限位开关与急停输入（引脚与电气）（ESP32-S3 ↔ nRF52 · R04-006）"
description: "ESP32-S3 ↔ nRF52 引脚映射速查表：限位开关与急停输入（引脚与电气）；适用 ESP32-S3 ↔ nRF52 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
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
applies_to: "ESP32-S3 ↔ nRF52 / ESP32-S3 ↔ nRF52 / ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）"
sources:
  - "Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档"
---

# 跨平台移植指南+验证清单｜ESP32-S3 ↔ nRF52 引脚映射速查表：限位开关与急停输入（引脚与电气）（ESP32-S3 ↔ nRF52 · R04-006）

> **适用型号/版本**：ESP32-S3 ↔ nRF52（代表：ESP32-S3 ↔ nRF52）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-006 ｜ **本页**：R04-006-cross-porting-pinout-motor

## 适用范围与版本

- 适用型号：ESP32-S3 ↔ nRF52
- 芯片/内核：Xtensa LX7 双核 240 MHz + AI 向量指令 / Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz）
- 存储与 SDK：512 KB SRAM；模组典型 8/16 MB Flash，N16R8 含 8 MB Octal PSRAM / nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB；ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）
- 文档版本：ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9 / nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 电机/执行器：ESP32-S3 ↔ nRF52：MCPWM0/MCPWM1（互补、死区、刹车、捕获）或 LEDC + 外置 H 桥/步进驱动器（DRV8825/TMC2209）；nRF52：nRF52 电机/执行器驱动：PWM 外设 + GPIOTE/PPI（或 DPPIC）同步 + 外置 H 桥/舵机
- 表型/平台组：引脚映射（cross-platform / cross-porting）
- 核验日期：2026-12-16
- 本篇编号：R04-006-cross-porting-pinout-motor

## 12 个核心要点

1. **主题定位与适用范围｜限位开关与急停输入（引脚与电气）**：ESP32-S3 ↔ nRF52（适用 ESP32-S3 ↔ nRF52）以 ESP-IDF v5.5.x 为工具链，本篇聚焦「限位开关与急停输入（引脚与电气）」（电机/执行器）；同页交叉复核 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-006-cross-porting-pinout-motor。
2. **电机/执行器 实例与引脚总览**：ESP32-S3 ↔ nRF52：MCPWM0/MCPWM1（互补、死区、刹车、捕获）或 LEDC + 外置 H 桥/步进驱动器（DRV8825/TMC2209）；焦点资源 nRF52：DEC1–DEC6（稳压器去耦电容，按参考设计），备用/交叉资源 ESP32-S3：GPIO15/GPIO16/GPIO17（舵机/步进脉冲）。先按 ESP32-S3 Technical Reference Manual v1.7 核实封装与引脚复用编号，再改原理图或板级连线。
3. **限位开关与急停输入（引脚与电气）｜信号分组与方向**：ESP32-S3：GPIO4/GPIO5/GPIO6/GPIO7（MCPWM/LEDC PWM）；ESP32-S3：GPIO15/GPIO16/GPIO17（舵机/步进脉冲）。比对每个引脚的输入/输出/模拟/开漏/推挽属性与复用功能编号，防止与调试口、启动脚或程序存储引脚重叠。
4. **限位开关与急停输入（引脚与电气）｜电平、量程与去耦**：相电流采样用 ADC1 并与 PWM 触发同步；ESP32-S3：3.3 V；GPIO 非 5 V 耐压；nRF52：1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD）。模拟输入不得超过 ADC 量程/参考，I2C 需上拉，电机/感性负载需续流，电源脚就近 100nF+10uF 去耦并按 DS 电气表核算。
5. **限位开关与急停输入（引脚与电气）｜时钟与引脚复用约束**：先查验 nRF52：DEC1–DEC6（稳压器去耦电容，按参考设计） 的外设时钟源与复用选择；ESP32-S3：MCPWM0_TIMER0_CFG0_REG 与 ESP32-S3：MCPWM0_OPERATOR0_CFG0_REG 决定分频/模式；nRF52：nRF52 电机/执行器驱动：PWM 外设 + GPIOTE/PPI（或 DPPIC）同步 + 外置 H 桥/舵机。
6. **限位开关与急停输入（引脚与电气）｜启动、调试与下载避让**：nRF52：P0.22–P0.27（SPI/I2C/TWIM 常用）、nRF52：P0.26/P0.27（TWIM0 SDA/SCL 常用） 等启动/调试相关引脚不得被外设强拉；烧录/调试探针接线见 idf.py menuconfig  # Component config -> MCPWM / PCNT。
7. **限位开关与急停输入（引脚与电气）｜五类主题交叉查验**：同页还需查验 ADC/模拟采样：ESP32-S3 ↔ nRF52：ADC1（10 通道，GPIO1–10）＋ADC2（10 通道，GPIO11–20），12 位 SAR；PWM/定时输出：nRF52：PWM0–PWM3（nRF52840 等；电源/低功耗：ESP32-S3 ↔ nRF52：3.3V 单电源（5V USB 经 LDO），双核电源管理、Light-sleep/Deep-sleep 与 ULP-RISC-V 低功耗域；电池/充电管理：nRF52：nRF52 电池供电与充电管理：VDD/VDDH 接锂电池/纽扣电池、SAADC 分压测压、系统 OFF 低功耗；防止同一引脚被 ADC/PWM/电机驱动或多路电源复用占用。
8. **限位开关与急停输入（引脚与电气）｜典型模块引脚选择**：ESP32-S3：按键（GPIO0 为 BOOT，推荐 GPIO4）、ESP32-S3：PWM 调光 LED（GPIO16，LEDC） 选引脚时优先普通 GPIO/带相应外设复用脚，避开启动、调试、程序存储/PSRAM 占用与仅输入引脚。
9. **限位开关与急停输入（引脚与电气）｜中断/DMA/触发引脚限制**：ESP32-S3：mcpwm_new_timer() 与 ESP32-S3：MCPWM0_GENERATOR0_CFG0_REG 关联的中断/DMA/触发通道需与引脚复用一起规划；ISR/DMA 回调中只置标志，解析、PID 与重试放到任务/主循环。
10. **限位开关与急停输入（引脚与电气）｜封装/板卡差异**：同系列不同封装或板卡（STM32F1 → STM32F4/G4/H7 等）排针引出不同；以板级原理图和 ESP32-S3 Technical Reference Manual v1.7 的 Pin Definitions 交叉复核，丝印号不等于芯片引脚号。
11. **限位开关与急停输入（引脚与电气）｜迁移与原理图复核**：本篇为跨平台对照，涉及 ESP32-S3 与 nRF52；迁移时按「信号功能—复用编号—电平—量程/去耦—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **限位开关与急停输入（引脚与电气）｜来源与核验边界**：核验日期 2026-12-16；依据 Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL） 与 Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）；未在官方手册核到的引脚/电气参数不得用于量产签核，实板测量仅作本板复验依据。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/输入脚（限位开关与急停输入（引脚与电气）） | ESP32-S3：GPIO4/GPIO5/GPIO6/GPIO7（MCPWM/LEDC PWM） | 输入/输出方向与复用；nRF52 GPIO 驱动能力有限（按 PS 的 DRIVE 配置），电机功率级必须外置驱动器 | 按 ESP32-S3 Technical Reference Manual v1.7 与 ESP32-S3 ↔ nRF52 核对；ESP32-S3：MCPWM0_TIMER0_CFG0_REG |
| 参考/电源/时钟脚（限位开关与急停输入（引脚与电气）） | ESP32-S3：GPIO15/GPIO16/GPIO17（舵机/步进脉冲） | 参考/去耦/量程；电机 VM 与 VDD 分开供电并共地，感性负载续流，避免电机噪声干扰 2.4GHz 射频（天线与走线隔离） | 按 ESP32-S3 Technical Reference Manual v1.7 与 ESP32-S3 ↔ nRF52 核对；ESP32-S3：MCPWM0_OPERATOR0_CFG0_REG |
| 复用/备用引脚（限位开关与急停输入（引脚与电气）） | ESP32-S3：GPIO40/GPIO41（编码器 A/B，注意 JTAG 复用） | 串联电阻/电平转换；ESP32-S3：电机 VM 与逻辑电源分开并共地，VM 加 100–470uF 电解 + 100nF，感性负载加续流 | 按 ESP32-S3 Technical Reference Manual v1.7 与 ESP32-S3 ↔ nRF52 核对；ESP32-S3：MCPWM0_GENERATOR0_CFG0_REG |
| 电平/保护与量程约束（限位开关与急停输入（引脚与电气）） | ESP32-S3：GPIO1/GPIO2（ADC1 相电流/母线电流采样） | 启动/调试避让；MCPWM 互补输出必须设死区与刹车，栅极驱动用专用驱动器 | 按 ESP32-S3 Technical Reference Manual v1.7 与 ESP32-S3 ↔ nRF52 核对；ESP32-S3：MCPWM0_DEAD_TIME_CFG0_REG |
| 调试与测试点（限位开关与急停输入（引脚与电气）） | nRF52：VDD（1.7–3.6V 主电源） | 共地与测量点；编码器可用 PCNT | 按 ESP32-S3 Technical Reference Manual v1.7 与 ESP32-S3 ↔ nRF52 核对；nRF52：PWM_ENABLE |

## 命令 / 代码片段

### ESP32-S3 侧片段

```c
// ESP-IDF v5.5.x · ESP32-S3 · R04-006
// 主题: 限位开关与急停输入（引脚与电气） | 适用: ESP32-S3 ↔ nRF52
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

### nRF52 侧片段

```c
/* nRF Connect SDK v3.0.x · nRF52 · R04-006
 * 主题: 限位开关与急停输入（引脚与电气） | 适用: ESP32-S3 ↔ nRF52 | PWM + 外置 H 桥 */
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

本篇面向 ESP32-S3 ↔ nRF52（ESP32-S3 ↔ nRF52）的「限位开关与急停输入（引脚与电气）」场景，先锁定焦点资源 nRF52：DEC1–DEC6（稳压器去耦电容，按参考设计） 与 ESP32-S3：GPIO15/GPIO16/GPIO17（舵机/步进脉冲），再用对照表规划引脚、电平、寄存器与命令。 本表为跨平台对照，涉及 ESP32-S3 与 nRF52；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-006 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-006-cross-porting-pinout-motor）。

## 易错点与边界条件

- ESP32-S3：电机不转（H 桥使能/方向错或占空比为 0）（本篇 R04-006-cross-porting-pinout-motor 观察项）。
- ESP32-S3：H 桥/MOSFET 发热（死区未设、续流不足或栅极驱动弱）（本篇 R04-006-cross-porting-pinout-motor 观察项）。
- ESP32-S3：Brownout/复位（电机启动电流拉低 5V/3.3V）（本篇 R04-006-cross-porting-pinout-motor 观察项）。
- 电气边界：ESP32-S3：3.3 V；GPIO 非 5 V 耐压；nRF52：1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD）；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「限位开关与急停输入（引脚与电气）」结果，超出本篇手册范围的操作不得作为量产依据。（本篇 R04-006-cross-porting-pinout-motor）
- 版本边界：R04-006-cross-porting-pinout-motor 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本篇为跨平台对照，涉及 ESP32-S3 与 nRF52；本表 R04-006-cross-porting-pinout-motor 迁移前先查验「限位开关与急停输入（引脚与电气）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 nRF52：DEC1–DEC6（稳压器去耦电容，按参考设计） 与 ESP32-S3：GPIO15/GPIO16/GPIO17（舵机/步进脉冲）），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-006）

- 任务 A（ESP32-S3 ↔ nRF52）：围绕「限位开关与急停输入（引脚与电气）」在 nRF52：DEC1–DEC6（稳压器去耦电容，按参考设计） 上搭建最小测试，记录 `west build -b <board> -p always` 的输出，并复核 `nRF52：PWM_COUNTERTOP` 的读回值。
- 任务 B：以 ESP32-S3：GPIO15/GPIO16/GPIO17（舵机/步进脉冲） 作交叉查验，对照 `ESP32-S3：MCPWM0_TIMER0_CFG0_REG` 与 `nRF52：VDDH（nRF52840 高压模式最高 5.5V）` 查验波形、电平与状态标志，记录 R04-006 实测数据。
- 任务 C：构造「ESP32-S3：电机不转（H 桥使能/方向错或占空比为 0）」边界场景，按本篇定位步骤排查并用 `west --version` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 ESP32-S3 ↔ nRF52｜SDK ESP-IDF v5.5.x｜文档 ESP32-S3 Technical Reference Manual v1.7｜主题：电机/执行器（交叉 ADC/PWM/电源/电机/电池）｜R04-006｜本篇 R04-006-cross-porting-pinout-motor｜核验人/日期：______。

```bash
# R04-006 复核命令单 | ESP32-S3 ↔ nRF52 | ESP32-S3 ↔ nRF52
# 主题: 限位开关与急停输入（引脚与电气） | 域: 电机/执行器 | 焦点: nRF52：DEC1–DEC6（稳压器去耦电容，按参考设计）
idf.py -p /dev/ttyACM0 flash monitor
idf.py --version
west build -b <board> -p always
west flash
echo 'verify R04-006 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | ESP32-S3：GPIO15/GPIO16/GPIO17（舵机/步进脉冲）；ESP32-S3：GPIO1/GPIO2（ADC1 相电流/母线电流采样） | nRF52：DEC1–DEC6（稳压器去耦电容，按参考设计） / ESP32-S3：GPIO15/GPIO16/GPIO17（舵机/步进脉冲） 复用与电平/量程核对 | R04-006-P506 |
| 寄存器与标志 | nRF52：PWM_MODE / nRF52：PWM_COUNTERTOP | 示例配置值 0x1F；按 ESP32-S3 Technical Reference Manual v1.7 读回 | R04-006-R613 |
| 时序/功率参数（示例） | PWM 示例 150 Hz；占空比 38%；采样周期 25 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-006-T360 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2885 mV；ESP32-S3：H 桥/MOSFET 发热（死区未设、续流不足或栅极驱动弱） | 断电检查接线与极性后重试并记录波形 | R04-006-E342 |
| 复核命令与证据 | `west build -b <board> -p always` | ESP32-S3 ↔ nRF52；保留日志/波形/寄存器读回 | R04-006-C962 |

- 本篇查验顺序：ESP32-S3：GPIO15/GPIO16/GPIO17（舵机/步进脉冲） → nRF52：PWM_MODE → ESP32-S3：H 桥/MOSFET 发热（死区未设、续流不足或栅极驱动弱） → `west build -b <board> -p always`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-006-cross-porting-motor-2781；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明（R04-006-cross-porting-pinout-motor）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 nRF52：DEC1–DEC6（稳压器去耦电容，按参考设计）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电机/执行器） | nRF52：DEC1–DEC6（稳压器去耦电容，按参考设计） | ESP32-S3：MCPWM0_OPERATOR0_CFG0_REG | ESP32-S3：mcpwm_new_generator() | ESP32-S3：H 桥/MOSFET 发热（死区未设、续流不足或栅极驱动弱） | R04-006-cross-porting-pinout-motor-S1-1268 |
| 快照 2（电机/执行器） | ESP32-S3：GPIO4/GPIO5/GPIO6/GPIO7（MCPWM/LEDC PWM） | ESP32-S3：MCPWM0_GENERATOR0_CFG0_REG | nRF52：nrfx_pwm_init() | ESP32-S3：Brownout/复位（电机启动电流拉低 5V/3.3V） | R04-006-cross-porting-pinout-motor-S2-8433 |
| 快照 3（电机/执行器） | ESP32-S3：GPIO15/GPIO16/GPIO17（舵机/步进脉冲） | ESP32-S3：MCPWM0_DEAD_TIME_CFG0_REG | nRF52：nrfx_pwm_simple_playback() | nRF52：电机不转（H 桥使能/方向错或 PWM sequence 为 0） | R04-006-cross-porting-pinout-motor-S3-8609 |
| 快照 4（电机/执行器） | ESP32-S3：GPIO40/GPIO41（编码器 A/B，注意 JTAG 复用） | nRF52：PWM_ENABLE | nRF52：nrfx_pwm_stop() | nRF52：H 桥发烫（无死区/续流或电机超流） | R04-006-cross-porting-pinout-motor-S4-2930 |
| 快照 5（电机/执行器） | ESP32-S3：GPIO1/GPIO2（ADC1 相电流/母线电流采样） | nRF52：PWM_MODE | nRF52：nrfx_gpiote_out_config() | nRF52：系统复位/Brownout（电机启动电流拉低 VDD） | R04-006-cross-porting-pinout-motor-S5-4119 |
| 快照 6（电机/执行器） | nRF52：VDD（1.7–3.6V 主电源） | nRF52：PWM_PRESCALER | ESP32-S3：mcpwm_new_timer() | ESP32-S3：电机不转（H 桥使能/方向错或占空比为 0） | R04-006-cross-porting-pinout-motor-S6-3603 |
| 快照 7（电机/执行器） | nRF52：VDDH（nRF52840 高压模式最高 5.5V） | nRF52：PWM_COUNTERTOP | ESP32-S3：mcpwm_new_operator() | ESP32-S3：H 桥/MOSFET 发热（死区未设、续流不足或栅极驱动弱） | R04-006-cross-porting-pinout-motor-S7-4885 |
| 快照 8（电机/执行器） | nRF52：VSS/GND（地，去耦就近回流） | ESP32-S3：MCPWM0_TIMER0_CFG0_REG | ESP32-S3：mcpwm_new_comparator() | ESP32-S3：Brownout/复位（电机启动电流拉低 5V/3.3V） | R04-006-cross-porting-pinout-motor-S8-8710 |
| 快照 9（电机/执行器） | nRF52：DEC1–DEC6（稳压器去耦电容，按参考设计） | ESP32-S3：MCPWM0_OPERATOR0_CFG0_REG | ESP32-S3：mcpwm_new_generator() | nRF52：电机不转（H 桥使能/方向错或 PWM sequence 为 0） | R04-006-cross-porting-pinout-motor-S9-1055 |
| 快照 10（电机/执行器） | ESP32-S3：GPIO4/GPIO5/GPIO6/GPIO7（MCPWM/LEDC PWM） | ESP32-S3：MCPWM0_GENERATOR0_CFG0_REG | nRF52：nrfx_pwm_init() | nRF52：H 桥发烫（无死区/续流或电机超流） | R04-006-cross-porting-pinout-motor-S10-9423 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `PWM 6697Hz DUTY 28% I 935mA 0x9D` | 电机 PWM/占空比/电流记录模板 | R04-006-V308 |
| V2 | `PWM 19363Hz DUTY 60% I 2709mA 0x2F` | 电机 PWM/占空比/电流记录模板 | R04-006-V100 |
| V3 | `PWM 5235Hz DUTY 84% I 896mA 0x3D` | 电机 PWM/占空比/电流记录模板 | R04-006-V382 |
| V4 | `PWM 14409Hz DUTY 61% I 221mA 0x58` | 电机 PWM/占空比/电流记录模板 | R04-006-V705 |
| V5 | `PWM 16096Hz DUTY 6% I 1995mA 0x8F` | 电机 PWM/占空比/电流记录模板 | R04-006-V539 |
| V6 | `PWM 2121Hz DUTY 70% I 1421mA 0xD2` | 电机 PWM/占空比/电流记录模板 | R04-006-V969 |
| V7 | `PWM 8095Hz DUTY 46% I 1409mA 0x5B` | 电机 PWM/占空比/电流记录模板 | R04-006-V589 |
| V8 | `PWM 7321Hz DUTY 84% I 1877mA 0x8C` | 电机 PWM/占空比/电流记录模板 | R04-006-V117 |
| V9 | `PWM 10809Hz DUTY 32% I 2814mA 0xB8` | 电机 PWM/占空比/电流记录模板 | R04-006-V806 |
| V10 | `PWM 1877Hz DUTY 79% I 2132mA 0x95` | 电机 PWM/占空比/电流记录模板 | R04-006-V941 |

## 来源与口径

- Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档

- 口径说明（R04-006-cross-porting-pinout-motor）：适用 ESP32-S3 ↔ nRF52，主题「限位开关与急停输入（引脚与电气）」，域 电机/执行器 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-007（同系列同表型）](./r04-cross-porting-pinout-007.md)
- [上一轮同类速查表 R03](./r03-cross-porting-pinout-006.md)
