---
title: "nRF54 引脚映射速查表：步进电机脉冲与方向（引脚与电气）（nRF54L15 DK · R04-006）"
description: "nRF54 引脚映射速查表：步进电机脉冲与方向（引脚与电气）；适用 nRF54L15 DK 与 nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/引脚映射"
  - "series/nrf54"
  - "topic/motor"
  - "motor"
  - "round/r04"
category: "硬件速查表"
platform: "nrf"
sheet_type: "引脚映射"
series: "nrf54"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "nRF54 / nRF54L15 DK / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x"
sources:
  - "Nordic nRF54L15 Product Specification（GPIO/GPIOTE/DPPIC/GRTC/TIMER/POWER/CLOCK）"
  - "Nordic nRF54H20 Product Specification（多核/外设域）"
  - "nRF Connect SDK v3.0.x / nrfx 3.10 nRF54 系列驱动与 Devicetree 绑定"
  - "Nordic nRF54 系列 Errata 与 migration guide（2026-12 核验）"
---

# nRF54 引脚映射速查表：步进电机脉冲与方向（引脚与电气）（nRF54L15 DK · R04-006）

> **适用型号/版本**：nRF54（代表：nRF54L15 DK）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-006 ｜ **本页**：R04-006-nrf54-pinout-motor

## 适用范围与版本

- 适用型号：nRF54L15 DK
- 芯片/内核：nRF54L15：Cortex-M33 128 MHz + RISC-V 协处理器；nRF54H20：多核 Cortex-M33 + RISC-V 射频/外设核（按型号）
- 存储与 SDK：nRF54L15：1.5 MB NVM + 256 KB RAM；nRF54H20：2 MB NVM + 512 KB RAM + 独立核存储（按型号）；nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x
- 文档版本：nRF54L15 Product Specification（2026-12 核验版）/ nRF54H20 PS / nRF54 系列 Errata
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 电机/执行器：nRF54 电机/执行器驱动：PWM 外设 + GPIOTE/PPI（或 DPPIC）同步 + 外置 H 桥/舵机
- 表型/平台组：引脚映射（nrf / nrf54）
- 核验日期：2026-12-16
- 本篇编号：R04-006-nrf54-pinout-motor

## 12 个核心要点

1. **主题定位与适用范围｜步进电机脉冲与方向（引脚与电气）**：nRF54（适用 nRF54L15 DK）以 nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x 为工具链，本表聚焦「步进电机脉冲与方向（引脚与电气）」（电机/执行器）；同页交叉复核 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-006-nrf54-pinout-motor。
2. **电机/执行器 实例与引脚总览**：nRF54 电机/执行器驱动：PWM 外设 + GPIOTE/PPI（或 DPPIC）同步 + 外置 H 桥/舵机；焦点资源 P0.05/P0.06（使能/方向控制），备用/交叉资源 P0.10（限位/急停输入）。先按 nRF54L15 Product Specification（2026-12 核验版）/ nRF54H20 PS 校验封装与引脚复用编号，再改原理图或板级连线。
3. **步进电机脉冲与方向（引脚与电气）｜信号分组与方向**：P0.08/P0.09（编码器 A/B 输入）；P0.10（限位/急停输入）。查验每个引脚的输入/输出/模拟/开漏/推挽属性与复用功能编号，以免与调试口、启动脚或程序存储引脚重叠。
4. **步进电机脉冲与方向（引脚与电气）｜电平、量程与去耦**：电流采样用 ADC/SAADC 与定时器/PWM 同步；1.8–3.6 V（按型号与封装；GPIO 电平随 VDD）。模拟输入不得超过 ADC 量程/参考，I2C 需上拉，电机/感性负载需续流，电源脚就近 100nF+10uF 去耦并按 DS 电气表核算。
5. **步进电机脉冲与方向（引脚与电气）｜时钟与引脚复用约束**：写代码前先锁定 P0.05/P0.06（使能/方向控制） 的外设时钟源与复用选择；PWM_PRESCALER 与 PWM_COUNTERTOP 决定分频/模式；nRF54 电机/执行器驱动：PWM 外设 + GPIOTE/PPI（或 DPPIC）同步 + 外置 H 桥/舵机。
6. **步进电机脉冲与方向（引脚与电气）｜启动、调试与下载避让**：SWDIO/SWCLK 调试、RESET 引脚（按 DK） 等启动/调试相关引脚不得被外设强拉；烧录/调试探针接线见 nrfjprog --ids。
7. **步进电机脉冲与方向（引脚与电气）｜五类主题交叉查验**：同页还需查验 ADC/模拟采样：ADC/SAADC（nRF54L/H 系列，实例与通道按相应 PS；PWM/定时输出：每实例通道数按 PS）；电源/低功耗：nRF54 电源域：VDD/VDDH 供电、REG0/REG1 稳压与 DC-DC、系统 OFF 与低功耗唤醒；电池/充电管理：nRF54 电池供电与充电管理：VDD/VDDH 接锂电池/纽扣电池、SAADC 分压测压、系统 OFF 低功耗；防止同一引脚被 ADC/PWM/电机驱动或多路电源复用占用。
8. **步进电机脉冲与方向（引脚与电气）｜典型模块引脚选择**：超声波 HC-SR04（GPIO + 分压）、低功耗唤醒按键（GRTC/GPIO 唤醒） 选引脚时优先普通 GPIO/带相应外设复用脚，避开启动、调试、程序存储/PSRAM 占用与仅输入引脚。
9. **步进电机脉冲与方向（引脚与电气）｜中断/DMA/触发引脚限制**：nrfx_pwm_stop() 与 PWM_SEQ0_PTR 关联的中断/DMA/触发通道需与引脚复用一起规划；ISR/DMA 回调中只置标志，解析、PID 与重试放到任务/主循环。
10. **步进电机脉冲与方向（引脚与电气）｜封装/板卡差异**：同系列不同封装或板卡（nRF54H20 DK 等）排针引出不同；以板级原理图和 nRF54L15 Product Specification（2026-12 核验版）/ nRF54H20 PS 的 Pin Definitions 交叉查验，丝印号不等于芯片引脚号。
11. **步进电机脉冲与方向（引脚与电气）｜迁移与原理图复核**：迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；迁移时按「信号功能—复用编号—电平—量程/去耦—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **步进电机脉冲与方向（引脚与电气）｜来源与核验边界**：核验日期 2026-12-16；根据 Nordic nRF54L15 Product Specification（GPIO/GPIOTE/DPPIC/GRTC/TIMER/POWER/CLOCK） 与 Nordic nRF54H20 Product Specification（多核/外设域）；未在官方手册核到的引脚/电气参数不得用于量产签核，实板测量仅作本板测试根据。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/输入脚（步进电机脉冲与方向（引脚与电气）） | P0.08/P0.09（编码器 A/B 输入） | 输入/输出方向与复用；电机 VM 与 VDD 分开并共地，感性负载续流，2.4GHz 天线远离电机线束 | 按 nRF54L15 Product Specification（2026-12 核验版）/ nRF54H20 PS 与 nRF54L15 DK 核对；PWM_PRESCALER |
| 参考/电源/时钟脚（步进电机脉冲与方向（引脚与电气）） | P0.10（限位/急停输入） | 参考/去耦/量程；NCS v3.0.x 设备树按板级配置 | 按 nRF54L15 Product Specification（2026-12 核验版）/ nRF54H20 PS 与 nRF54L15 DK 核对；PWM_COUNTERTOP |
| 复用/备用引脚（步进电机脉冲与方向（引脚与电气）） | AIN0/AIN1（ADC 电流采样，按型号引脚） | 串联电阻/电平转换；nRF54 电机/执行器由 PWM 实例（PWM20 等，按 PS）+ 外置 H 桥/舵机驱动，引脚经 GPIOTE/DPPIC 与 PWM 联动 | 按 nRF54L15 Product Specification（2026-12 核验版）/ nRF54H20 PS 与 nRF54L15 DK 核对；PWM_SEQ0_PTR |
| 电平/保护与量程约束（步进电机脉冲与方向（引脚与电气）） | VDD/GND（3.3V 逻辑与共地） | 启动/调试避让；ENC/QDEC 等编码器外设按 PS 支持情况使用，否则用 GPIO 中断 | 按 nRF54L15 Product Specification（2026-12 核验版）/ nRF54H20 PS 与 nRF54L15 DK 核对；PWM_SEQ0_LEN |
| 调试与测试点（步进电机脉冲与方向（引脚与电气）） | P0.02/P0.03/P0.04（PWM 输出到 H 桥示例） | 共地与测量点；电流采样用 ADC/SAADC 与定时器/PWM 同步 | 按 nRF54L15 Product Specification（2026-12 核验版）/ nRF54H20 PS 与 nRF54L15 DK 核对；GPIOTE_CONFIG[0] |

## 命令 / 代码片段

```c
/* nRF Connect SDK v3.0.x · nRF54 · R04-006
 * 主题: 步进电机脉冲与方向（引脚与电气） | 适用: nRF54L15 DK | PWM + 外置 H 桥 */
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

本篇面向 nRF54（nRF54L15 DK）的「步进电机脉冲与方向（引脚与电气）」场景，先锁定焦点资源 P0.05/P0.06（使能/方向控制） 与 P0.10（限位/急停输入），再用对照表规划引脚、电平、寄存器与命令。 迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-006 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-006-nrf54-pinout-motor）。

## 易错点与边界条件

- 系统复位/Brownout（电机启动电流拉低 VDD）（本篇 R04-006-nrf54-pinout-motor 观察项）。
- 编码器丢步（无上拉/抖动或 QDEC 设定错）（本篇 R04-006-nrf54-pinout-motor 观察项）。
- PWM EasyDMA 序列缓冲被覆盖导致波形乱（本页 R04-006-nrf54-pinout-motor 观察项）。
- 电气边界：1.8–3.6 V（按型号与封装；GPIO 电平随 VDD）；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「步进电机脉冲与方向（引脚与电气）」结果，超出本篇手册范围的操作不得作为量产依据。（本篇 R04-006-nrf54-pinout-motor）
- 版本边界：R04-006-nrf54-pinout-motor 以 nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本篇 R04-006-nrf54-pinout-motor 迁移前先复核「步进电机脉冲与方向（引脚与电气）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 P0.05/P0.06（使能/方向控制） 与 P0.10（限位/急停输入）），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-006）

- 任务 A（nRF54L15 DK）：围绕「步进电机脉冲与方向（引脚与电气）」在 P0.05/P0.06（使能/方向控制） 上搭建最小测试，记录 `nrfutil device list` 的输出，并比对 `PWM_ENABLE` 的读回值。
- 任务 B：以 P0.10（限位/急停输入） 作交叉排查，对照 `PWM_MODE` 与 `P0.05/P0.06（使能/方向控制）` 排查波形、电平与状态标志，记录 R04-006 实测数据。
- 任务 C：构造「系统复位/Brownout（电机启动电流拉低 VDD）」边界场景，按本页定位步骤排查并用 `west build -t menuconfig` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 nRF54L15 DK｜SDK nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x｜文档 nRF54L15 Product Specification（2026-12 核验版）/ nRF54H20 PS｜主题：电机/执行器（交叉 ADC/PWM/电源/电机/电池）｜R04-006｜本篇 R04-006-nrf54-pinout-motor｜核验人/日期：______。

```bash
# R04-006 复核命令单 | nRF54 | nRF54L15 DK
# 主题: 步进电机脉冲与方向（引脚与电气） | 域: 电机/执行器 | 焦点: P0.05/P0.06（使能/方向控制）
west build -b nrf54h20dk/nrf54h20/cpuapp -p
west build -b <board> -p always
west flash
west --version
echo 'verify R04-006 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | P0.05/P0.06（使能/方向控制）；P0.10（限位/急停输入） | P0.05/P0.06（使能/方向控制） / P0.10（限位/急停输入） 复用与电平/量程核对 | R04-006-P893 |
| 寄存器与标志 | PWM_SEQ0_LEN / PPI_CHEN | 示例配置值 0x46；按 nRF54L15 Product Specification（2026-12 核验版）/ nRF54H20 PS 读回 | R04-006-R704 |
| 时序/功率参数（示例） | PWM 示例 1500 Hz；占空比 62%；采样周期 47 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-006-T099 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3233 mV；编码器丢步（无上拉/抖动或 QDEC 配置错） | 断电检查接线与极性后重试并记录波形 | R04-006-E523 |
| 复核命令与证据 | `west build -b nrf54l15dk/nrf54l15/cpuapp -p` | nRF54L15 DK；保留日志/波形/寄存器读回 | R04-006-C484 |

- 本篇查验顺序：P0.05/P0.06（使能/方向控制） → PWM_SEQ0_LEN → 编码器丢步（无上拉/抖动或 QDEC 设定错） → `west build -b nrf54l15dk/nrf54l15/cpuapp -p`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-006-nrf54-motor-5885；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明（R04-006-nrf54-pinout-motor）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 P0.05/P0.06（使能/方向控制）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电机/执行器） | P0.10（限位/急停输入） | SAADC_ENABLE | nrfx_pwm_simple_playback() | 编码器丢步（无上拉/抖动或 QDEC 配置错） | R04-006-nrf54-pinout-motor-S1-8215 |
| 快照 2（电机/执行器） | AIN0/AIN1（ADC 电流采样，按型号引脚） | PWM_ENABLE | nrfx_pwm_stop() | PWM EasyDMA 序列缓冲被覆盖导致波形乱 | R04-006-nrf54-pinout-motor-S2-4513 |
| 快照 3（电机/执行器） | VDD/GND（3.3V 逻辑与共地） | PWM_MODE | nrfx_gpiote_out_config() | nRF 引脚超过 VDD 或驱动电流不足（GPIO 最大驱动有限） | R04-006-nrf54-pinout-motor-S3-1497 |
| 快照 4（电机/执行器） | P0.02/P0.03/P0.04（PWM 输出到 H 桥示例） | PWM_PRESCALER | nrf_drv_gpiote_out_set() | 电机不转（H 桥使能/方向错或 PWM sequence 为 0） | R04-006-nrf54-pinout-motor-S4-9863 |
| 快照 5（电机/执行器） | P0.05/P0.06（使能/方向控制） | PWM_COUNTERTOP | nrf_gpio_cfg_output() | H 桥发烫（无死区/续流或电机超流） | R04-006-nrf54-pinout-motor-S5-7139 |
| 快照 6（电机/执行器） | P0.08/P0.09（编码器 A/B 输入） | PWM_SEQ0_PTR | nrf_saadc_...() (按 nrfx_saadc API) | 系统复位/Brownout（电机启动电流拉低 VDD） | R04-006-nrf54-pinout-motor-S6-4174 |
| 快照 7（电机/执行器） | P0.10（限位/急停输入） | PWM_SEQ0_LEN | nrfx_ppi_channel_alloc() | 编码器丢步（无上拉/抖动或 QDEC 配置错） | R04-006-nrf54-pinout-motor-S7-6511 |
| 快照 8（电机/执行器） | AIN0/AIN1（ADC 电流采样，按型号引脚） | GPIOTE_CONFIG[0] | nrfx_ppi_channel_enable() | PWM EasyDMA 序列缓冲被覆盖导致波形乱 | R04-006-nrf54-pinout-motor-S8-3183 |
| 快照 9（电机/执行器） | VDD/GND（3.3V 逻辑与共地） | PPI_CHEN | nrfx_pwm_init() | nRF 引脚超过 VDD 或驱动电流不足（GPIO 最大驱动有限） | R04-006-nrf54-pinout-motor-S9-4760 |
| 快照 10（电机/执行器） | P0.02/P0.03/P0.04（PWM 输出到 H 桥示例） | SAADC_ENABLE | nrfx_pwm_simple_playback() | 电机不转（H 桥使能/方向错或 PWM sequence 为 0） | R04-006-nrf54-pinout-motor-S10-1715 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `PWM 7154Hz DUTY 46% I 2747mA 0x1F` | 电机 PWM/占空比/电流记录模板 | R04-006-V076 |
| V2 | `PWM 9451Hz DUTY 42% I 2307mA 0xA3` | 电机 PWM/占空比/电流记录模板 | R04-006-V872 |
| V3 | `PWM 7047Hz DUTY 22% I 2757mA 0xE0` | 电机 PWM/占空比/电流记录模板 | R04-006-V587 |
| V4 | `PWM 13807Hz DUTY 52% I 107mA 0x3F` | 电机 PWM/占空比/电流记录模板 | R04-006-V984 |
| V5 | `PWM 9157Hz DUTY 52% I 829mA 0x43` | 电机 PWM/占空比/电流记录模板 | R04-006-V467 |
| V6 | `PWM 19807Hz DUTY 14% I 2691mA 0x5B` | 电机 PWM/占空比/电流记录模板 | R04-006-V377 |
| V7 | `PWM 7829Hz DUTY 16% I 577mA 0xE4` | 电机 PWM/占空比/电流记录模板 | R04-006-V608 |
| V8 | `PWM 7891Hz DUTY 72% I 1670mA 0x18` | 电机 PWM/占空比/电流记录模板 | R04-006-V060 |
| V9 | `PWM 17877Hz DUTY 65% I 2186mA 0xCE` | 电机 PWM/占空比/电流记录模板 | R04-006-V976 |
| V10 | `PWM 16670Hz DUTY 81% I 117mA 0xBC` | 电机 PWM/占空比/电流记录模板 | R04-006-V214 |

## 来源与口径

- Nordic nRF54L15 Product Specification（GPIO/GPIOTE/DPPIC/GRTC/TIMER/POWER/CLOCK）
- Nordic nRF54H20 Product Specification（多核/外设域）
- nRF Connect SDK v3.0.x / nrfx 3.10 nRF54 系列驱动与 Devicetree 绑定
- Nordic nRF54 系列 Errata 与 migration guide（2026-12 核验）

- 口径说明（R04-006-nrf54-pinout-motor）：适用 nRF54L15 DK，主题「步进电机脉冲与方向（引脚与电气）」，域 电机/执行器 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-007（同系列同表型）](./r04-nrf54-pinout-007.md)
- [上一轮同类速查表 R03](./r03-nrf54-pinout-006.md)
